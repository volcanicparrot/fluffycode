import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from curriculum.checker.cli import main
from curriculum.checker.model import CheckResult, Evaluation, Handoff, Status, TestResult


class CliTests(unittest.TestCase):
    def test_grade_project_reports_manual_completion_as_pending(self):
        evaluation = Evaluation(
            "python",
            CheckResult("syntax", Status.PASS, "parsed"),
            (TestResult("case", Status.PASS),),
            (),
            Handoff("review", "deterministic behavior passed", True),
        )
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "submission.py"
            source.write_text("def solve(value): return value\n", encoding="utf-8")
            argv = [
                "fluffycode-checker",
                "grade-project",
                "--course",
                "python",
                "--milestone",
                "python-m05",
                "--language",
                "python",
                "--source",
                str(source),
            ]
            with patch.object(sys, "argv", argv), patch("curriculum.checker.cli.evaluate_submission", return_value=evaluation), patch("curriculum.checker.cli.DockerSandbox"):
                with self.assertRaises(SystemExit) as raised:
                    main()
        self.assertEqual(raised.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
