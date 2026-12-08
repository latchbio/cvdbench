#!/usr/bin/env python3
"""submit_answer: submit your answer for the current step.

Installed in the agent sandbox as `submit_answer`. Fill the field(s) the step asks for.
Only the first submission in a step counts, and it closes the step: no further
information can be requested until the next step, if there is one.

Usage:
    submit_answer --field diagnosis "..." --field management "..."
    submit_answer --file management plan.md          # read a field from a file
    submit_answer --diagnosis "..."                  # shorthand for --field diagnosis "..."

The field names are set by the eval (the prompt names them). Prints one JSON object:
{"recorded": bool, "message": str}.
"""

# Harbor port of the multistep `submit_answer`. On the Latch platform this command
# posts to an information sidecar that keeps the answer ledger. A Harbor task has no
# sidecar, so this version records the same thing locally: each step's setup writes
# the open step to STATE_DIR/current_step, and the first non-empty submission of that
# step is stored under "step_<k>" in STATE_DIR/eval_answer.json, the step-keyed answer
# the verifier grades. Field handling and the replies match the sidecar's.

from __future__ import annotations

import argparse
import fcntl
import json
import os
import sys
import tempfile
from pathlib import Path

STATE_DIR = Path(os.environ.get("MULTISTEP_STATE_DIR") or "/var/lib/multistep")
CONFIG_PATH = Path(os.environ.get("MULTISTEP_CONFIG") or "/etc/multistep/config.json")
SHORTHANDS = ("diagnosis", "management", "answer")

RECORDED = "Recorded. The work-up for this step is closed; wait for the next prompt."
ALREADY_RECORDED = "Already recorded; only the first submission counts."
EMPTY = "Nothing to record: every field is empty."
UNKNOWN_FIELD = (
    "Unknown answer field {field!r}; the fields for this problem are {fields}."
)
NO_STEP = "No step is open; wait for the next prompt."


def answer_fields() -> list[str]:
    return list(json.loads(CONFIG_PATH.read_text())["answer_fields"])


def current_step() -> int | None:
    try:
        return int((STATE_DIR / "current_step").read_text().strip())
    except (OSError, ValueError):
        return None


def write_json_atomic(path: Path, payload: dict) -> None:
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)
        f.write("\n")
    os.replace(tmp, path)


def record(body: dict[str, str]) -> dict:
    """Record the answer for the current step; the first non-empty call counts."""
    fields = answer_fields()
    unknown = [f for f in body if f not in fields]
    if unknown:
        return {
            "recorded": False,
            "message": UNKNOWN_FIELD.format(field=unknown[0], fields=", ".join(fields)),
        }
    answer = {
        f: (None if body.get(f) is None else str(body[f]).strip() or None)
        for f in fields
    }
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    with open(STATE_DIR / ".lock", "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        step = current_step()
        if step is None:
            status, message = "no_step", NO_STEP
        else:
            path = STATE_DIR / "eval_answer.json"
            answers = json.loads(path.read_text()) if path.exists() else {}
            key = f"step_{step}"
            if answers.get(key) is not None:
                status, message = "already_recorded", ALREADY_RECORDED
            elif all(v is None for v in answer.values()):
                status, message = "empty", EMPTY
            else:
                status, message = "recorded", RECORDED
                answers[key] = answer
                write_json_atomic(path, answers)
        with open(STATE_DIR / "ledger.jsonl", "a", encoding="utf-8") as ledger:
            ledger.write(
                json.dumps(
                    {
                        "kind": "submit",
                        "step": step,
                        "status": status,
                        "answer": answer,
                        "message": message,
                    }
                )
                + "\n"
            )
    return {"recorded": status == "recorded", "message": message}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="submit_answer",
        description=(
            "Submit the answer for the current step; the first non-empty submission closes it."
        ),
    )
    ap.add_argument(
        "--field",
        "-f",
        nargs=2,
        action="append",
        default=[],
        metavar=("NAME", "TEXT"),
        help="an answer field and its text (repeatable)",
    )
    ap.add_argument(
        "--file",
        nargs=2,
        action="append",
        default=[],
        metavar=("NAME", "PATH"),
        help="an answer field read from a file (repeatable)",
    )
    for name in SHORTHANDS:
        ap.add_argument(f"--{name}", help=f'shorthand for --field {name} "..."')
    a = ap.parse_args(argv)
    body: dict[str, str] = {}
    for name in SHORTHANDS:
        value = getattr(a, name)
        if value is not None:
            body[name] = value
    for name, text in a.field:
        body[name] = text
    for name, path in a.file:
        with open(path, encoding="utf-8") as f:
            body[name] = f.read()
    if not any(v.strip() for v in body.values()):
        ap.error(
            "give at least one non-empty field (--field NAME TEXT or --file NAME PATH)"
        )
    r = record(body)
    print(
        json.dumps(
            {
                "recorded": bool(r.get("recorded")),
                "message": str(r.get("message") or ""),
            }
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
