"""Check a self checking exercise. Offline, no API key, standard library only.

Usage:
  python scripts/check_exercise.py --list                        list the exercises
  python scripts/check_exercise.py 3-agents/agent-loop           check your work in exercises/3-agents/agent-loop/
  python scripts/check_exercise.py 3-agents/agent-loop --solution   check the reference solution instead
  python scripts/check_exercise.py --all --solution              check every reference solution

Each exercise folder has a `check.py` with `check(folder) -> list of (passed, message)`.
Each test has a time limit (common.TEST_SECONDS) and so does the whole check (CHECK_SECONDS), so an endless loop
in your code becomes a failed check instead of a hang. The exit code is 0 when every check passes, 1 otherwise.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.dont_write_bytecode = True   # keep exercise folders clean of __pycache__

import common  # noqa: E402

CHECK_SECONDS = 60   # a whole exercise; each single test also has its own limit (common.TEST_SECONDS)


def find(name: str) -> dict | None:
    name = name.replace("\\", "/").strip("/")
    for prefix in ("exercises/solutions/", "exercises/"):
        if name.startswith(prefix):
            name = name[len(prefix):]
    for ex in common.exercises():
        if ex["id"] == name or ex["id"].split("/", 1)[1] == name:
            return ex
    return None


def run(ex: dict, solution: bool = False) -> list[tuple[bool, str]]:
    """Run the exercise checks on the starter folder (default) or on the reference solution."""
    folder = ex["_solution"] if solution else ex["_folder"]
    if not folder.is_dir():
        return [(False, f"folder not found: {folder.relative_to(common.ROOT).as_posix()}")]
    checker = common.load_module(ex["_folder"] / "check.py", "check")
    # The whole check runs with a time limit too, so code that loops while it loads cannot hang the run.
    status, value = common.run_with_timeout(lambda: list(checker.check(folder)), CHECK_SECONDS)
    if status == "timeout":
        return [(False, f"the check was still running after {CHECK_SECONDS} seconds; look for a loop that never "
                        "ends, also at the top level of your file")]
    if status == "error":  # the checker must never crash on bad student work, but just in case
        return [(False, f"the checker stopped: {type(value).__name__}: {value}")]
    return value or [(False, "no checks ran")]


def report(ex: dict, results: list[tuple[bool, str]], solution: bool) -> bool:
    where = "solution" if solution else "your work"
    print(f"\n{ex['id']} ({where}): {ex['title']}")
    for ok, message in results:
        print(f"  {'ok  ' if ok else 'FAIL'}  {message}")
    passed = sum(ok for ok, _ in results)
    done = passed == len(results)
    print(f"  {passed} of {len(results)} checks pass." + (" Well done." if done and not solution else ""))
    return done


def main(argv: list[str]) -> int:
    solution = "--solution" in argv
    names = [a for a in argv if not a.startswith("--")]
    all_ex = common.exercises()
    if "--list" in argv or (not names and "--all" not in argv):
        print("Exercises (run: python scripts/check_exercise.py <id>):")
        for ex in all_ex:
            print(f"  {ex['id']:<40} {ex['title']}")
        return 0 if "--list" in argv else 2
    chosen = all_ex if "--all" in argv else []
    for name in names:
        ex = find(name)
        if ex is None:
            print(f"Unknown exercise `{name}`. Run with --list to see them.")
            return 2
        chosen.append(ex)
    ok = [report(ex, run(ex, solution), solution) for ex in chosen]
    return 0 if all(ok) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
