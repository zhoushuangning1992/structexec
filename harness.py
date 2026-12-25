#!/usr/bin/env python3
"""Run one StructExec submission under the shared protocol.

The public release ships public inputs only. For a scored run, pass a private
case directory containing input.json and reference.json. A task-specific
grader.py may be added beside the case when exact field rules are needed.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import shutil
import subprocess
import sys
import tempfile
import time
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PROTOCOL = "structexec-v0.1.0"


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def finite_number(value) -> bool:
    return isinstance(value, (int, float, Decimal)) and math.isfinite(float(value))


def same(expected, actual, tolerance: float) -> bool:
    if isinstance(expected, list):
        return isinstance(actual, list) and len(expected) == len(actual) and all(
            same(e, a, tolerance) for e, a in zip(expected, actual)
        )
    if isinstance(expected, dict):
        return isinstance(actual, dict) and set(expected) == set(actual) and all(
            same(expected[k], actual[k], tolerance) for k in expected
        )
    if isinstance(expected, bool) or isinstance(expected, str) or expected is None:
        return type(expected) is type(actual) and expected == actual
    if isinstance(expected, int):
        return type(actual) is int and actual == expected
    return finite_number(actual) and abs(float(actual) - float(expected)) <= tolerance


def generic_grade(reference: Path, answer: Path, tolerance: float) -> dict:
    try:
        expected = json.loads(reference.read_text())
        actual = json.loads(answer.read_text())
    except (OSError, ValueError, TypeError):
        return {"status": "invalid_answer", "passed": False, "checks": {}}
    passed = same(expected, actual, tolerance)
    return {"status": "scored", "passed": passed, "checks": {"answer": passed}}


def run(args) -> int:
    task = Path(args.task).resolve()
    case = Path(args.case).resolve()
    source = Path(args.source).resolve()
    destination = Path(args.output).resolve()
    destination.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="structexec-") as work:
        workdir = Path(work)
        shutil.copy2(case / "input.json", workdir / "input.json")
        shutil.copy2(source, workdir / "solution.py")
        start = time.monotonic()
        try:
            proc = subprocess.run(
                [sys.executable, "-I", "-B", "solution.py"],
                cwd=workdir, stdin=subprocess.DEVNULL,
                stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                text=True, timeout=args.timeout,
            )
            status = "completed" if proc.returncode == 0 else "execution_failed"
            exit_code = proc.returncode
        except subprocess.TimeoutExpired as exc:
            proc = None
            status, exit_code = "execution_timeout", None
            stdout, stderr = exc.stdout or "", exc.stderr or ""
        else:
            stdout, stderr = proc.stdout, proc.stderr
        answer = workdir / "answer.json"
        result = {
            "protocol": PROTOCOL, "task": task.name, "case": case.name,
            "source_sha256": digest(source), "input_sha256": digest(case / "input.json"),
            "status": status, "exit_code": exit_code,
            "seconds": round(time.monotonic() - start, 3),
            "stdout": stdout[-262144:], "stderr": stderr[-262144:],
        }
        if status == "completed" and answer.is_file():
            shutil.copy2(answer, destination / "answer.json")
            reference = case / "reference.json"
            if reference.is_file():
                result["score"] = generic_grade(reference, answer, args.tolerance)
        elif status == "completed":
            result["status"] = "missing_answer"
    (destination / "run.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result.get("score", {}).get("passed", status == "completed") else 1


def freeze() -> int:
    tasks = []
    for task in sorted(ROOT.glob("*-L[1-4]")):
        tasks.append({
            "task": task.name,
            "task_sha256": digest(task / "task.md"),
            "input_sha256": digest(task / "input.json"),
        })
    manifest = {"protocol": PROTOCOL, "task_count": len(tasks), "tasks": tasks}
    path = ROOT / "FREEZE-MANIFEST.json"
    path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
    print(path)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)
    freeze_parser = sub.add_parser("freeze")
    freeze_parser.set_defaults(func=lambda _: freeze())
    run_parser = sub.add_parser("run")
    run_parser.add_argument("--task", required=True)
    run_parser.add_argument("--case", required=True)
    run_parser.add_argument("--source", required=True)
    run_parser.add_argument("--output", required=True)
    run_parser.add_argument("--timeout", type=int, default=1200)
    run_parser.add_argument("--tolerance", type=float, default=1e-6)
    run_parser.set_defaults(func=run)
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
