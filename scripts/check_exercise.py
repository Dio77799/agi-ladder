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

import json
import multiprocessing
import sys
from pathlib import Path
from time import monotonic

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


def _worker(sender, checker_path: Path, folder: Path, previous: dict):
    """A timeout kills this process. On restart, skip tests already reported."""
    # Only send plain data back. No pickling of learner results or exceptions.
    counts = {}

    def run_test(name, evaluate, seconds, timeout_hint):
        # Tests can run in shuffled order, and two attempts can share a message.
        counts[name] = counts.get(name, 0) + 1
        key = (name, counts[name])
        if key in previous:
            return previous[key]
        sender.send_bytes(json.dumps(["start", key, seconds, timeout_hint]).encode())
        hint = evaluate()
        sender.send_bytes(json.dumps(["hint", hint]).encode())
        return hint

    common.test_runner = run_test
    try:
        checker = common.load_module(checker_path, "check")
        results = list(checker.check(folder)) or [(False, "no checks ran")]
        data = json.dumps(["done", results])
    except BaseException as exc:
        data = json.dumps(["done", [(False, f"the checker stopped: {type(exc).__name__}: {exc}")]])
    sender.send_bytes(data.encode())


def _monitor(reader, previous: dict, deadline: float):
    """Wait for a report, shortening the deadline while an individual test runs."""
    limit = deadline
    while monotonic() < deadline and reader.poll(max(0, limit - monotonic())):
        event, *args = json.loads(reader.recv_bytes())
        if event == "done":
            return [tuple(row) for row in args[0]]
        if event == "start":
            key, seconds, timeout_hint = args
            pending = tuple(key)
            limit = min(deadline, monotonic() + seconds)
        elif event == "hint":
            previous[pending] = args[0]
            limit = deadline

    if limit < deadline and monotonic() < deadline:
        previous[pending] = timeout_hint
        return None  # the caller kills this worker and resumes the remaining tests
    raise TimeoutError


def run(ex: dict, solution: bool = False) -> list[tuple[bool, str]]:
    """Include imports in the time limit and keep one deadline across restarts."""
    folder = ex["_solution"] if solution else ex["_folder"]
    if not folder.is_dir():
        return [(False, f"folder not found: {folder.relative_to(common.ROOT).as_posix()}")]

    ctx = multiprocessing.get_context("spawn")
    deadline = monotonic() + CHECK_SECONDS
    previous = {}
    while True:
        reader, sender = ctx.Pipe(duplex=False)
        worker = ctx.Process(target=_worker, args=(sender, ex["_folder"] / "check.py", folder, previous))
        with reader, sender:
            worker.start()
            sender.close()
            try:
                results = _monitor(reader, previous, deadline)
                if results is not None:
                    worker.join(0.2)  # allow normal shutdown, but not a hang in user cleanup
                    return results
            except TimeoutError:
                return [(False, f"the check was still running after {CHECK_SECONDS} seconds; look for a loop that "
                                "never ends, also at the top level of your file")]
            except (EOFError, BrokenPipeError):
                return [(False, "the checker stopped: worker exited without a result")]
            finally:
                if worker.is_alive():
                    worker.kill()
                worker.join()
                worker.close()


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
