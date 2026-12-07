"""Render one saved MCCoder task and its verified evidence on one A4 page."""

from hashlib import sha256
from html import escape
from io import BytesIO
import json
from os import environ, path as ospath
from pathlib import Path
import re
from urllib.parse import quote

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Paragraph


INK = colors.HexColor("#142238")
MUTED = colors.HexColor("#465973")
ACCENT = colors.HexColor("#184B81")
PALE = colors.HexColor("#EFF4FA")
LINE = colors.HexColor("#D5DFEA")
OUTCOMES = {"pass": "通过", "fail": "失败", "not_run": "未运行",
            "unknown": "待验证", "insufficient_evidence": "证据不足"}
TINTS = {"pass": colors.HexColor("#176343"), "fail": colors.HexColor("#A63137")}


def body_font() -> str:
    supplied = environ.get("M6_PDF_FONT")
    local = Path(supplied).expanduser() if supplied else Path.home() / "Library/Fonts/SimHei.ttf"
    if local.is_file():
        pdfmetrics.registerFont(TTFont("M6Body", str(local)))
        return "M6Body"
    if supplied:
        raise FileNotFoundError(f"M6_PDF_FONT does not exist: {local}")
    pdfmetrics.registerFont(UnicodeCIDFont("STSong-Light"))
    return "STSong-Light"


def verified_source(info: dict | None) -> Path | None:
    if not info:
        return None
    source = Path(info["path"])
    if sha256(source.read_bytes()).hexdigest() != info["sha256"]:
        raise ValueError(f"Source changed after the evidence record was created: {source.name}")
    return source


def excerpt(source: Path, whole: bool) -> str:
    code = source.read_text(encoding="utf-8-sig")
    if not whole:
        parts = re.findall(r"^[ \t]*// <TASK_(MEMBERS|BODY)>[ \t]*\n(.*?)^[ \t]*// </TASK_\1>",
                           code, flags=re.MULTILINE | re.DOTALL)
        if parts:
            return "\n\n".join(part.strip("\n") for _, part in parts)
    return code.rstrip()


def number(value: int | float | None) -> str:
    return "-" if value is None else f"{value:.6g}"


def wrap_code_line(raw: str, face: str, available: float) -> list[str]:
    indent = raw[:len(raw) - len(raw.lstrip())] + "    "
    result = []
    while pdfmetrics.stringWidth(raw, face, 7.1) > available:
        fit = next(i for i in range(len(raw)) if pdfmetrics.stringWidth(raw[:i + 1], face, 7.1) > available)
        breaks = [match.end() for match in re.finditer(r"\s+|::", raw[:fit]) if raw[:match.end()].strip()]
        if not breaks:
            clipped = next(i for i in range(fit) if pdfmetrics.stringWidth(raw[:i + 1] + "...", face, 7.1) > available)
            return [*result, raw[:clipped] + "..."]
        split = breaks[-1]
        result.append(raw[:split].rstrip())
        raw = indent + raw[split:].lstrip()
    return [*result, raw]


def render_task_pdf(output: Path, title: str, task: dict, trace: dict | None) -> bytes:
    font = body_font()
    stream = BytesIO()
    page = Canvas(stream, pagesize=A4, pageCompression=1)
    page.setTitle(title)
    width, height = A4
    margin = 34
    usable = width - 2 * margin
    sources = task["sources"]
    definition = verified_source(sources.get("task_definition"))
    solution = verified_source(sources.get("solution"))
    program = verified_source(sources.get("generated_code"))
    execution = verified_source(sources.get("execution_report"))
    reference = verified_source((sources.get("traces") or {}).get("reference"))
    code_path = solution or program
    candidate_log = None
    if execution:
        log_path = execution.parent / "wmx3_task_log.txt"
        if log_path.is_file() and log_path.resolve().is_relative_to(execution.parent):
            embedded = json.loads(execution.read_bytes()).get("logs") or []
            if any(row.get("relative_path") == log_path.name and isinstance(row.get("content"), str)
                   and row["content"].encode("utf-8") == log_path.read_bytes() for row in embedded):
                candidate_log = log_path

    def label(value, x, y, size=10, color=INK):
        page.setFillColor(color)
        page.setFont(font, size)
        page.drawString(x, y, value)

    def wrap(value, x, top, available, size=10, limit=4, color=INK):
        style = ParagraphStyle("M6", fontName=font, fontSize=size, leading=size * 1.38,
                               textColor=color, wordWrap="CJK")
        text = " ".join(value.split())
        paragraph = Paragraph(escape(text), style)
        _, block_height = paragraph.wrap(available, height)
        if block_height > style.leading * limit:
            lo, hi = 0, len(text)
            while lo < hi:
                mid = (lo + hi + 1) // 2
                clipped = Paragraph(escape(text[:mid].rstrip() + "…"), style)
                if clipped.wrap(available, height)[1] <= style.leading * limit:
                    lo = mid
                else:
                    hi = mid - 1
            paragraph = Paragraph(escape(text[:lo].rstrip() + "…"), style)
            _, block_height = paragraph.wrap(available, height)
        paragraph.drawOn(page, x, top - block_height)
        return top - block_height

    page.setFillColor(ACCENT)
    page.rect(0, height - 8, width, 8, stroke=0, fill=1)
    label(f"MCCODER / WMX3   ·   单题执行报告   ·   TASK {task['task_id']}", margin, height - 43, 10, ACCENT)
    heading_end = wrap(title.replace("：", " · ", 1), margin, height - 58, usable, size=23, limit=2)

    trace_metric = task.get("trajectory_check") or {}
    metric_outcome = "pass" if trace_metric.get("passed") is True else "fail" if trace_metric.get("passed") is False else "unknown"
    skipped = task.get("execution_skipped_after_build")
    execution_outcome = "not_run" if skipped else task["outcomes"]["execution"]
    statuses = (("编译", task["outcomes"]["build"]), ("执行", execution_outcome), ("轨迹比对", metric_outcome))
    status_top = heading_end - 17
    for index, (name, outcome) in enumerate(statuses):
        box = (usable - 16) / 3
        x = margin + index * (box + 8)
        page.setFillColor(PALE)
        page.roundRect(x, status_top - 32, box, 32, 5, stroke=0, fill=1)
        label(name, x + 11, status_top - 20, 10, MUTED)
        label(OUTCOMES.get(outcome, "待验证"), x + box - 58, status_top - 20, 11, TINTS.get(outcome, INK))

    label("任务要求", margin, status_top - 54, 12, ACCENT)
    question = task.get("instruction") or "任务描述未收录。"
    if definition:
        question = str(json.loads(definition.read_bytes()).get("Instruction") or question)
    top = wrap(question, margin, status_top - 62, usable, limit=5) - 24
    gutter, code_width = 16, 282
    right = margin + code_width + gutter
    right_width = usable - code_width - gutter

    build_failed = task["outcomes"]["build"] == "fail"
    diagnostic = task.get("compile_diagnostic") or {}
    label("本次 C++", margin, top, 13, ACCENT)
    label("编译诊断" if build_failed else "运行轨迹", right, top, 13, ACCENT)
    panel_top = top - 10
    panel_bottom = max(146, panel_top - 368)
    page.setFillColor(PALE)
    page.roundRect(margin, panel_bottom, code_width, panel_top - panel_bottom, 5, stroke=0, fill=1)
    if code_path:
        lines = []
        text = excerpt(code_path, code_path == solution or code_path.name == "Solution.cpp")
        if program is not None and diagnostic.get("file", "").lower() == program.name.lower():
            submitted = program.read_text(encoding="utf-8-sig").splitlines()
            error_line = diagnostic["line"]
            if 1 <= error_line <= len(submitted):
                start, end = max(1, error_line - 5), min(len(submitted), error_line + 6)
                text = "\n".join(f"{line:4}  {submitted[line - 1]}" for line in range(start, end + 1))
        for raw in text.expandtabs(4).splitlines():
            face = "Courier" if raw.isascii() else font
            lines.extend((segment, face) for segment in wrap_code_line(raw, face, code_width - 20))
        rows = int((panel_top - panel_bottom - 26) // 9)
        displayed = lines
        if len(lines) > rows:
            tail = min(8, rows // 3)
            gap = ("    // ...", "Courier")
            displayed = lines[:rows - tail - 1] + [gap] + lines[-tail:]
            triggers = [index for index, (line, _) in enumerate(lines) if "triggerValue" in line]
            if triggers and rows >= 24:
                first = max(0, triggers[0] - 5)
                last = min(len(lines) - tail, max(triggers[:2]) + 6, first + rows - tail - 8)
                if first < last:
                    head = min(first, rows - tail - (last - first) - 2)
                    displayed = lines[:head] + [gap] + lines[first:last] + [gap] + lines[-tail:]
        for index, (line, face) in enumerate(displayed):
            page.setFillColor(INK)
            page.setFont(face, 7.1)
            page.drawString(margin + 10, panel_top - 15 - index * 9, line)
        if len(lines) > rows:
            label("节选，完整源码见页底。", margin + 10, panel_bottom + 9, 7.5, MUTED)
    else:
        label("未提供本次生成的 C++。", margin + 10, panel_top - 20, 10, MUTED)

    traces = task.get("traces") or {}
    recorded = traces.get("candidate") or {}
    if build_failed:
        next_y = panel_top - 9
        if diagnostic:
            next_y = wrap(f"{diagnostic['file']} 第 {diagnostic['line']} 行", right, next_y,
                          right_width, size=10, color=ACCENT) - 9
            next_y = wrap(diagnostic["message"], right, next_y, right_width, size=10, limit=7) - 11
        else:
            next_y = wrap("编译器返回非零状态，详细输出见执行记录。", right, next_y, right_width) - 11
        if skipped:
            wrap("程序未运行，未生成本次运动轨迹。", right, next_y, right_width, color=MUTED)
    elif trace:
        plotted = trace["series"]["candidate"]["signals"]
        transitioned = next((name for name in plotted if (recorded.get("transitions", {}).get(name) or {}).get("count")), None)
        image = ImageReader(str(output / trace["figure"]))
        iw, ih = image.getSize()
        info_height = 132 if transitioned else 84
        scale = min(right_width / iw, 218 / ih, (panel_top - panel_bottom - info_height) / ih)
        plot_height = ih * scale
        page.drawImage(image, right + (right_width - iw * scale) / 2, panel_top - plot_height,
                       width=iw * scale, height=plot_height, mask="auto")
        next_y = panel_top - plot_height - 15
        matched = traces.get("reference") or {}
        sample_note = f"日志采样数    本次 {recorded['samples']}"
        if "reference" in trace["series"] and matched:
            sample_note += f" / 参考 {matched['samples']}"
        label(sample_note, right, next_y, 9, MUTED)

        names = list(dict.fromkeys([trace["x_axis"], *plotted]))
        names = [name for name in names if name in recorded["signals"]][:3]
        if transitioned and len(names) > 1:
            names = [name for name in names if name != transitioned][:2]
        columns = (right, right + right_width * .37, right + right_width * .59, right + right_width * .82)
        for index, name in enumerate(("终点信号", "参考", "本次", "差值")):
            label(name, columns[index], next_y - 20, 9, MUTED)
        for index, name in enumerate(names):
            candidate = recorded["signals"][name]["last"]
            baseline = (matched.get("signals", {}).get(name) or {}).get("last")
            delta = None if baseline is None else candidate - baseline
            for column, value in enumerate((name, number(baseline), number(candidate), number(delta))):
                label(value, columns[column], next_y - 38 - index * 16, 9, INK)
        if transitioned:
            events_y = next_y - 46 - 16 * len(names)
            label(f"{transitioned} 跳变周期偏移", right, events_y, 9, MUTED)
            candidate_edges = recorded["transitions"][transitioned]["events"]
            reference_edges = (matched.get("transitions", {}).get(transitioned) or {}).get("events", [])
            for index, event in enumerate(candidate_edges[:2]):
                target = event["value"]
                reference_event = reference_edges[index] if index < len(reference_edges) else {}
                reference_offset = reference_event.get("offset") if reference_event.get("value") == target else None
                line = f"{1 - target} → {target}     参考 {number(reference_offset)} / 本次 {event['offset']}"
                label(line, right, events_y - 15 * (index + 1), 9)
    else:
        message = "本次执行已返回日志，所选图表缺少同一次执行的曲线。" if recorded else "本次没有可供绘图的执行日志。"
        wrap(message, right, panel_top - 9, right_width, size=10, limit=4, color=MUTED)

    divider = panel_bottom - 18
    page.setStrokeColor(LINE)
    page.line(margin, divider, width - margin, divider)
    label("结果核对", margin, divider - 20, 12, ACCENT)
    if build_failed:
        conclusion = "本次候选编译失败。执行记录包含完整编译输出。"
    elif trace_metric.get("passed") is True:
        signals = trace_metric.get("dtw_distances") or {}
        has_position = any(name.startswith("CMDPOS") for name in signals)
        has_io = any(re.fullmatch(r"(in|out)_\d+\.\d+", name) for name in signals)
        kind = "指令位置和 I/O 信号" if has_position and has_io else "参与比对的信号"
        conclusion = f"本次执行日志通过严格轨迹比对。端点一致，{kind}经 DTW 时间对齐后的距离为 0。"
    elif trace_metric.get("passed") is False:
        conclusion = "本次运行未通过严格轨迹比对。" + str(trace_metric.get("reason") or "")
    else:
        conclusion = "本次还没有可确认的轨迹比对结果。" + str(task.get("error") or "")
    wrap(conclusion, margin, divider - 28, usable, limit=3)

    x = margin
    for name, target in (("题目原文", definition), ("完整源码", code_path), ("提交程序", program if program != code_path else None),
                         ("执行记录", execution), ("本次日志", candidate_log), ("参考日志", reference)):
        if target is None:
            continue
        label(name, x, 45, 9, ACCENT)
        span = pdfmetrics.stringWidth(name, font, 9)
        url = quote(ospath.relpath(target, output), safe="/._-")
        page.linkURL(url, (x, 43, x + span, 55), relative=0, thickness=0)
        x += span + 22
    page.showPage()
    page.save()
    return stream.getvalue()
