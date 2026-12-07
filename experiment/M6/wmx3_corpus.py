"""Read the packaged WMX3 Markdown and its page-relative illustrations."""

from dataclasses import dataclass
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

from markdown_it import MarkdownIt


DEFAULT_DOC_ROOT = Path(__file__).resolve().parents[2] / "doc" / "WMX3_SDK_3.7_Illustrated_Markdown"
TOPIC_DIRECTORIES = ("api", "guide")
EDITION = re.compile(r"^Reference edition:[ \t]*([^\n]+)", re.MULTILINE)
TOC = re.compile(r"^TOC:[ \t]*([^\n]+)", re.MULTILINE)
METADATA_PREFIXES = ("Reference edition:", "Target SDK:", "TOC:", "Scope:", "Source:")


@dataclass(frozen=True)
class Illustration:
    path: str
    alt_text: str
    line: int
    section: str


@dataclass(frozen=True)
class Topic:
    path: str
    title: str
    edition: str
    toc: str
    markdown: str
    context: str
    images: tuple[Illustration, ...]


class WMX3Corpus:
    def __init__(self, root: Path = DEFAULT_DOC_ROOT):
        self.root = root.expanduser().resolve()
        self.parser = MarkdownIt("commonmark")
        for name in (*TOPIC_DIRECTORIES, "illustrations"):
            if not (self.root / name).is_dir():
                raise FileNotFoundError(f"WMX3 corpus directory not found: {self.root / name}")

    def _local_file(self, path: Path, source: str) -> Path:
        resolved = path.resolve()
        if not resolved.is_relative_to(self.root) or not resolved.is_file():
            raise ValueError(f"{source}: file is missing or outside the WMX3 corpus: {path}")
        return resolved

    def _image_path(self, source: Path, link: str, line: int) -> str:
        parts = urlsplit(link)
        relative = Path(unquote(parts.path))
        location = f"{source.relative_to(self.root)}:{line}"
        if parts.scheme or parts.netloc or relative.is_absolute():
            raise ValueError(f"{location}: expected a local relative image path: {link}")
        image = self._local_file(source.parent / relative, location)
        if not image.is_relative_to(self.root / "illustrations"):
            raise ValueError(f"{location}: image must be under illustrations/: {link}")
        return image.relative_to(self.root).as_posix()

    def _parse(self, source: Path, text: str, edition: str) -> Topic:
        tokens = self.parser.parse(text)
        title = source.stem
        toc = TOC.search(text)
        headings, context, figures = [], [], []
        section = ""
        lines = text.splitlines()
        illustration_start = len(lines)
        for index, token in enumerate(tokens):
            if token.type == "heading_open":
                section = tokens[index + 1].content
                if token.tag == "h1" and not headings:
                    title = section
                if section.startswith("Illustrations from "):
                    illustration_start = min(illustration_start, token.map[0])
                else:
                    headings.append(section)
            if token.type != "inline" or token.map is None:
                continue
            if len(context) < 2 and tokens[index - 1].type == "paragraph_open":
                prose = token.content.strip()
                if prose and not prose.startswith(METADATA_PREFIXES) and token.map[0] < illustration_start:
                    context.append(prose)
            for child in token.children or []:
                if child.type != "image":
                    continue
                line = token.map[0] + 1
                image = self._image_path(source, child.attrGet("src"), line)
                if Path(image).name.casefold() != "doxygen.png":
                    figures.append(Illustration(image, child.content, line, section))

        return Topic(
            path=source.relative_to(self.root).as_posix(),
            title=title,
            edition=edition,
            toc=toc.group(1).strip() if toc else "",
            markdown="\n".join(lines[:illustration_start]).rstrip() + "\n",
            context="\n\n".join(context)[:2400],
            images=tuple(figures),
        )

    def topics(self):
        """Yield the API and guide topics in stable path order."""
        for group in TOPIC_DIRECTORIES:
            for candidate in sorted((self.root / group).rglob("*.md")):
                source = self._local_file(candidate, candidate.name)
                text = source.read_text(encoding="utf-8")
                edition = EDITION.search(text)
                if edition:
                    yield self._parse(source, text, edition.group(1).strip())

    def topic(self, relative_path: str) -> Topic:
        relative = Path(relative_path)
        if not relative.parts or relative.parts[0] not in TOPIC_DIRECTORIES or relative.suffix != ".md":
            raise ValueError("Choose a Markdown topic relative to api/ or guide/.")
        source = self._local_file(self.root / relative, relative_path)
        if source.relative_to(self.root).parts[0] not in TOPIC_DIRECTORIES:
            raise ValueError("Choose a Markdown topic under api/ or guide/.")
        text = source.read_text(encoding="utf-8")
        edition = EDITION.search(text)
        if not edition:
            raise ValueError(f"{relative_path} is a navigation page, not a WMX3 topic.")
        return self._parse(source, text, edition.group(1).strip())
