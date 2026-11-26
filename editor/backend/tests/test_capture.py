"""Exercise bounded process capture using fixed trusted fixtures, never learner code."""

import sys
import threading
import unittest

from editor.backend.runner import OUTPUT_LIMIT, capture_command


class CaptureTests(unittest.TestCase):
    def test_stdout_stderr_and_exit_code_are_preserved(self):
        phase, reason = capture_command([sys.executable, "-I", "-c", "import sys; print('out'); print('err', file=sys.stderr); sys.exit(3)"], threading.Event(), 5)
        self.assertIsNone(reason)
        self.assertEqual(phase["exitCode"], 3)
        self.assertEqual(phase["stdout"].strip(), "out")
        self.assertEqual(phase["stderr"].strip(), "err")

    def test_stdin_is_forwarded_and_closed(self):
        phase, reason = capture_command([sys.executable, "-I", "-c", "import sys; print(sys.stdin.read().upper())"], threading.Event(), 5, "Nubi\n42")
        self.assertIsNone(reason)
        self.assertEqual(phase["stdout"].replace("\r\n", "\n").strip(), "NUBI\n42")

    def test_output_limit_bounds_captured_bytes(self):
        phase, reason = capture_command([sys.executable, "-I", "-c", "import sys; sys.stdout.write('x' * 200000)"], threading.Event(), 5)
        self.assertEqual(reason, "output_limit")
        self.assertLessEqual(len(phase["stdout"].encode()) + len(phase["stderr"].encode()), OUTPUT_LIMIT)

    def test_deadline_and_cancellation_are_terminal(self):
        phase, reason = capture_command([sys.executable, "-I", "-c", "import time; time.sleep(5)"], threading.Event(), 0.15)
        self.assertEqual(reason, "timeout")
        self.assertIsNotNone(phase["exitCode"])
        cancel = threading.Event()
        cancel.set()
        phase, reason = capture_command(["this-command-must-never-start"], cancel, 5)
        self.assertEqual(reason, "cancelled")
        self.assertIsNone(phase["exitCode"])


if __name__ == "__main__":
    unittest.main()
