"""Submit an existing task implementation through the shared WMX3 pipeline."""

from hashlib import sha256
import json
from pathlib import Path
import re

from ..mceval_metrics import evaluate_wmx3_run_log


SOLVER_ENTRY = "SolveM6Task"


def replace_region(program: str, name: str, contents: str) -> str:
    pattern = re.compile(
        rf"^(?P<open>[ \t]*// <{name}>[ \t]*\n).*?"
        rf"(?P<close>^[ \t]*// </{name}>[ \t]*$)",
        re.MULTILINE | re.DOTALL,
    )
    matches = list(pattern.finditer(program))
    if (len(matches) != 1 or program.count(f"// <{name}>") != 1
            or program.count(f"// </{name}>") != 1):
        raise ValueError(f"The task template must contain exactly one {name} region")
    match = matches[0]
    return program[:match.end("open")] + contents.rstrip() + "\n" + program[match.start("close"):]


def assemble_program(fragment: str, template: str, function: str, *, with_api: bool = False) -> str:
    if not re.fullmatch(r"[A-Za-z_][A-Za-z_0-9]*", function):
        raise ValueError("The entry function must be a C++ identifier")
    if not re.search(rf"\bint\s+{re.escape(function)}\s*\(", fragment):
        raise ValueError(f"The candidate must define the int function {function}")
    # The task template already includes CoreMotionApi.h. Keep the fragment as submitted.
    with_members = replace_region(template, "TASK_MEMBERS", fragment)
    arguments = "Wmx3Lib, Wmx3Lib_cm" if with_api else "Wmx3Lib_cm"
    return replace_region(with_members, "TASK_BODY", f'    CheckCoreMotion({function}({arguments}), "{function}");')


def run_candidate(dataset: Path, task_id: int, candidate: Path, destination: Path,
                  function: str | None = None, *, with_api: bool = False) -> dict:
    from experiment.shared.userlib.eval_wmx3_pipeline import execute_generated_cpp_pipeline, save_task_outputs

    definition = dataset / f"{task_id}_Task.json"
    if json.loads(definition.read_bytes()).get("TaskId") != task_id:
        raise ValueError("The selected task does not match the dataset definition")
    raw = candidate.read_bytes()
    program = raw.decode("utf-8-sig")
    if function is not None:
        template = dataset / f"{task_id}_Program.cpp"
        program = assemble_program(program, template.read_text(encoding="utf-8-sig"), function, with_api=with_api)
    program = program.rstrip() + "\n"
    task = destination / f"task{task_id}"
    task.mkdir(parents=True, exist_ok=False)
    (task / "Solution.cpp").write_bytes(raw)
    (task / "Program.cpp").write_text(program, encoding="utf-8")
    outcome = execute_generated_cpp_pipeline(program, [], artifacts_dir=task)
    result = {"generated_code": program, "wmx3_run": outcome.wmx3_run}
    if outcome.ok:
        metric = evaluate_wmx3_run_log(task_id, outcome.wmx3_run, dataset / f"{task_id}_CanonicalCode_log.txt")
        result["mceval_metrics"] = metric.to_dict()
    save_task_outputs(result, task, outcome.codereturn, program_already_persisted=True)
    manifest = {
        "task_id": task_id,
        "solution_sha256": sha256(raw).hexdigest(),
        "program_sha256": sha256(program.encode("utf-8")).hexdigest(),
        "task_definition_sha256": sha256(definition.read_bytes()).hexdigest(),
        "entry_function": function,
    }
    (task / "submission.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return result["execution"]
