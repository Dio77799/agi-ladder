"""Regression checks for the exercise runner. Run with python scripts/test_timeouts.py."""
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase, main
from unittest.mock import patch

import check_exercise


class TimeoutTests(TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.folder = Path(directory.name)

    def run_checker(self, source, seconds=10):
        (self.folder / "check.py").write_text(source, encoding="utf-8")
        with patch.object(check_exercise, "CHECK_SECONDS", seconds):
            return check_exercise.run({"_folder": self.folder})

    def test_timeout_stops_the_work_and_continues(self):
        results = self.run_checker("""
import time
from common import attempt

def check(folder):
    log = folder / "runs"
    def once():
        with log.open("a") as f:
            f.write("first ")

    def stuck():
        with log.open("a") as f:
            f.write("stuck ")
        time.sleep(0.6)
        (folder / "too_late").touch()

    results = []
    attempt(results, "first", once)
    attempt(results, "slow", stuck, seconds=0.2)
    attempt(results, "next", lambda: time.sleep(0.8))
    return results
""")
        self.assertEqual(results, [
            (True, "first"),
            (False, "slow: still running after 0.2 seconds; look for a loop that never ends"),
            (True, "next"),
        ])
        self.assertEqual((self.folder / "runs").read_text(), "first stuck ")
        self.assertFalse((self.folder / "too_late").exists())

    def test_repeated_timeouts_and_identical_messages(self):
        results = self.run_checker("""
from common import attempt

def check(folder):
    def spin():
        while True:
            pass

    results = []
    for test in (spin, lambda: None, spin, lambda: "last"):
        attempt(results, "case", test, seconds=0.15)
    return results
""")
        slow = (False, "case: still running after 0.15 seconds; look for a loop that never ends")
        self.assertEqual(results, [slow, (True, "case"), slow, (False, "case: last")])

    def test_reordered_cases_keep_the_right_hints(self):
        results = self.run_checker("""
import time
from common import attempt

def check(folder):
    marker = folder / "resume"
    cases = [("first", lambda: "before"), ("slow", lambda: time.sleep(2)), ("last", lambda: None)]
    if marker.exists():
        cases.reverse()
    marker.touch()
    results = []
    for name, test in cases:
        attempt(results, name, test, seconds=0.2)
    return results
""")
        self.assertEqual(results, [
            (True, "last"),
            (False, "slow: still running after 0.2 seconds; look for a loop that never ends"),
            (False, "first: before"),
        ])

    def test_errors_keep_their_hints(self):
        results = self.run_checker("""
from common import attempt

def check(folder):
    results = []
    def fail():
        raise SystemExit(7)
    def missing():
        raise NotImplementedError
    attempt(results, "exit", fail)
    attempt(results, "missing", missing)
    attempt(results, "crash", lambda: 1 / 0)
    return results
""")
        self.assertEqual(results, [
            (False, "exit: crashed with SystemExit: 7"),
            (False, "missing: not written yet (the function still raises NotImplementedError)"),
            (False, "crash: crashed with ZeroDivisionError: division by zero"),
        ])

    def test_worker_exit_is_a_failed_check(self):
        results = self.run_checker("import os\ndef check(folder): os._exit(3)")
        self.assertEqual(results, [(False, "the checker stopped: worker exited without a result")])

    def test_whole_deadline_survives_restart(self):
        results = self.run_checker("""
from common import attempt
import time

def check(folder):
    results = []
    attempt(results, "short", lambda: time.sleep(3), seconds=1.2)
    attempt(results, "long", lambda: time.sleep(1.3))
    return results
""", seconds=2)
        self.assertEqual(results, [(False, "the check was still running after 2 seconds; look for a loop that "
                                           "never ends, also at the top level of your file")])

    def test_whole_check_includes_import(self):
        results = self.run_checker("""
import time
time.sleep(3)
def check(folder):
    return [(True, "too late")]
""", seconds=2)
        self.assertEqual(results, [(False, "the check was still running after 2 seconds; look for a loop that "
                                           "never ends, also at the top level of your file")])


if __name__ == "__main__":
    main()
