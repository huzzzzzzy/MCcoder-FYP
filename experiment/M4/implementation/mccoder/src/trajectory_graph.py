"""Materialize observed episodes; keep complete learning inputs outside prompts."""
from __future__ import annotations

import hashlib
import json

from experiment.M4.implementation.mccoder.src.import_retrieval_routes import index_session
from .graph_memory import GraphError, add_edge, add_node, canonical, digest, node_id


def add_trajectory(conn, task, source):
    """Only accept the already verified learning task, never evaluation records."""
    number = task["task_id"]
    task_key = source + f"#task{number}"
    instruction = task["instruction"]
    origin = {"source": source, "task_id": number}
    task_node = add_node(conn, "task", task_key, f"Task {number}", instruction,
                         source=source + "#/instruction", source_sha256=digest(instruction),
                         payload={"task_id": number, "instruction_sha256": hashlib.sha256(instruction.encode()).hexdigest()})
    for session_index, session in enumerate(task.get("sessions", [])):
        run = session["source_run"]
        run_key = task_key + "/" + run
        run_node = add_node(conn, "run", run_key, run,
                            source=source + f"#/sessions/{session_index}",
                            source_sha256=digest(session),
                            payload={"task_id": number, "source_run": run,
                                     "conditions": task.get("conditions", {}),
                                     "training_source": task.get("training_source", {}),
                                     "correctness": "unverified"})
        add_edge(conn, run_node, task_node, "EXECUTION_OF", origin)
        calls, _, results = index_session(session["records"])
        previous = None
        positions = {str(record.get("seq")): index for index, record in enumerate(session["records"])}
        for event_id, call in calls.items():
            result = results.get(call["call_id"])
            step = add_node(conn, "step", run_key + "/" + event_id,
                            f"{call['tool']} · event {event_id}", canonical(call),
                            source=source + f"#/sessions/{session_index}/records/{positions[event_id]}",
                            source_sha256=digest({"call": call, "result": result}),
                            payload={"task_id": number, "source_run": run, "event_id": event_id,
                                     "call_id": call["call_id"], "tool": call["tool"],
                                     "result_event_id": result["seq"] if result else None})
            add_edge(conn, run_node, step, "HAS_STEP", origin)
            if previous:
                add_edge(conn, previous, step, "NEXT", {**origin, "basis": "persisted call order; not a causal claim"})
            previous = step
            if result is not None:
                observation = add_node(conn, "observation", run_key + "/result/" + result["seq"],
                    f"Result for event {event_id}", result["text"][:2000],
                    source=source + f"#/sessions/{session_index}/records/{positions[result['seq']]}",
                    source_sha256=hashlib.sha256(result["text"].encode()).hexdigest(),
                    payload={"task_id": number, "full_text_in_source": True,
                             "excerpt_truncated": len(result["text"]) > 2000})
                add_edge(conn, step, observation, "OBSERVED", {**origin, "call_id": call["call_id"]})
        # Bind only the retained retrieval steps to their exact occurrences.
        for row in conn.execute("SELECT id,payload FROM nodes WHERE kind='experience'").fetchall():
            payload = json.loads(row["payload"])
            if number not in payload["source_task_ids"]:
                continue
            record = payload["record"]
            matched = [s for s in record["steps"] if s["source_run"] == run]
            if not matched:
                continue
            add_edge(conn, row["id"], run_node, "DERIVED_FROM", {**origin, "path_id": record["path_id"]})
            for retained in matched:
                event = retained["event_id"]
                if event not in calls:
                    raise GraphError("Experience refers to a missing trajectory step")
                add_edge(conn, row["id"], node_id("step", run_key + "/" + event),
                         "SUPPORTED_BY_STEP", {**origin, "event_id": event})
    for index, attempt in enumerate(task.get("attempts", [])):
        code = attempt.get("code", "")
        if not isinstance(code, str):
            raise GraphError("Trajectory attempt has no verified source code")
        sha = hashlib.sha256(code.encode()).hexdigest()
        if sha != attempt.get("code_sha256"):
            raise GraphError("Trajectory code differs from its recorded hash")
        from experiment.M4.implementation.mccoder.src.task_code import extract_task_sections
        try:
            preview = extract_task_sections(code)["TASK_BODY"][:2000]
            preview_section = "TASK_BODY"
        except ValueError:
            preview, preview_section = code[:2000], "program_start"
        code_node = add_node(conn, "code", task_key + "/code/" + sha, f"Task {number} code {sha[:10]}",
                             preview, source=source + f"#/attempts/{index}/code", source_sha256=sha,
                             payload={"task_id": number, "program_sha256": sha, "full_code_in_source": True,
                                      "preview_section": preview_section})
        outcome = {key: attempt.get(key) for key in
                   ("attempt_id", "candidate_index", "ok", "error_kind", "wmx3_run", "codereturn")}
        outcome_text = canonical(outcome)
        evidence = add_node(conn, "execution", task_key + f"/attempt/{index}",
                            f"Task {number} attempt {index + 1}", outcome_text[:2000],
                            source=source + f"#/attempts/{index}", source_sha256=digest(attempt),
                            payload={"task_id": number, "execution_ok": attempt.get("ok"), "correctness": "unverified",
                                     "full_feedback_in_source": True, "excerpt_truncated": len(outcome_text) > 2000})
        add_edge(conn, task_node, evidence, "HAS_ATTEMPT", {**origin, "attempt_index": index})
        add_edge(conn, evidence, code_node, "EXECUTED_CODE", origin)
        for row in conn.execute("SELECT id,payload FROM nodes WHERE kind='experience'").fetchall():
            record = json.loads(row["payload"])["record"]
            if (record.get("implementation") or {}).get("program_sha256") == sha:
                add_edge(conn, row["id"], code_node, "REUSES_CODE", {**origin, "program_sha256": sha})


def add_document_versions(conn):
    """Use content identities; do not infer a vendor SDK release from prose."""
    for row in conn.execute("SELECT id,source,source_sha256 FROM nodes WHERE kind='document'").fetchall():
        version = add_node(conn, "document_version", row["source"] + ":" + row["source_sha256"],
            row["source"] + " @ " + row["source_sha256"][:12],
            source=row["source"], source_sha256=row["source_sha256"],
            payload={"document_sha256": row["source_sha256"], "sdk_release": "unknown"})
        add_edge(conn, row["id"], version, "HAS_DOCUMENT_VERSION", {"source": row["source"], "sha256": row["source_sha256"]})
