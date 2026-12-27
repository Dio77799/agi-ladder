"""Prove that every exercise checks itself: the reference solution passes and the empty starter fails.

Also checks the structure: front matter, a check.py, a solution folder and a link from the level lesson.
Used in CI. Exit 1 if something is wrong.
"""
from __future__ import annotations

import sys
import unittest

sys.dont_write_bytecode = True

import check_exercise  # noqa: E402
import common  # noqa: E402


def main() -> int:
    errors: list[str] = []
    exercises = common.exercises()
    levels = {lvl["number"]: lvl for lvl in common.levels()}
    covered = set()
    for ex in exercises:
        where = f"exercises/{ex['id']}"
        for key in ("title", "lesson", "summary"):
            if not ex["_meta"].get(key):
                errors.append(f"{where}/README.md: missing `{key}` in front matter")
        if not (ex["_folder"] / "check.py").is_file():
            errors.append(f"{where}: missing check.py")
            continue
        if not ex["_solution"].is_dir():
            errors.append(f"{where}: missing reference solution in exercises/solutions/{ex['id']}/")
            continue
        level = levels.get(ex["level"])
        if level is None:
            errors.append(f"{where}: no level {ex['level']}")
            continue
        lesson_text = common.read(common.ROOT / level["path"] / "README.md")
        if f"exercises/{ex['id']}" not in lesson_text:
            errors.append(f"{level['path']}README.md: link the exercise `exercises/{ex['id']}/`")
        covered.add(ex["level"])

        solution = check_exercise.run(ex, solution=True)
        starter = check_exercise.run(ex, solution=False)
        sol_ok = all(ok for ok, _ in solution)
        start_fails = sum(not ok for ok, _ in starter)
        print(f"{ex['id']:<40} solution {sum(ok for ok, _ in solution)}/{len(solution)} pass, "
              f"starter {start_fails}/{len(starter)} fail")
        if not sol_ok:
            errors += [f"{where}: solution fails `{m}`" for ok, m in solution if not ok]
        if not start_fails:
            errors.append(f"{where}: the empty starter passes every check, so the checks prove nothing")

    for n in common.LEVEL_NAMES:
        if n not in covered:
            errors.append(f"exercises/: level {n} has no self checking exercise")
    for e in errors:
        print("ERROR", e)
    print(f"test_exercises: {len(exercises)} exercise(s), {len(errors)} problem(s)")
    suite = unittest.defaultTestLoader.loadTestsFromName("test_timeouts")
    timeouts = unittest.TextTestRunner().run(suite)
    return 1 if errors or not timeouts.wasSuccessful() else 0


if __name__ == "__main__":
    sys.exit(main())
