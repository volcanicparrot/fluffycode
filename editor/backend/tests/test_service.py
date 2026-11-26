
"""Real HTTP regressions for the local editor API, without requiring Docker."""

import http.client
import json
import threading
import time
import unittest
from unittest.mock import patch

from editor.backend.contracts import Submission
from editor.backend.runner import execute, parse_diagnostics
from editor.backend.runtimes import RUNTIMES
from editor.backend.server import EditorServer
from curriculum.checker.model import CheckResult, Evaluation, Handoff, Status, TestResult


def payload(**changes):
    return {"language": "python", "entry": "main.py", "files": [{"path": "main.py", "content": "print('hello')\n"}],
            "stdin": "", "action": "run", **changes}


class SubmissionTests(unittest.TestCase):
    def test_normal_project_has_a_stable_source_fingerprint(self):
        first = Submission.parse(payload(), RUNTIMES)
        second = Submission.parse(payload(), RUNTIMES)
        self.assertEqual(first.fingerprint, second.fingerprint)
        self.assertNotEqual(first.fingerprint, Submission.parse(payload(stdin="different"), RUNTIMES).fingerprint)

    def test_unsafe_and_colliding_paths_are_rejected(self):
        for path in ("../secret.py", "/main.py", "C:/main.py", "a/../../main.py", ".fluffycode/main.py", "a//b.py", "a\\b.py", "NUL.py", "a/CON.txt"):
            with self.subTest(path=path), self.assertRaises(ValueError):
                Submission.parse(payload(entry=path, files=[{"path": path, "content": ""}]), RUNTIMES)
        for paths in (("main.py", "MAIN.py"), ("main.py", "main.py/helper.py")):
            with self.subTest(paths=paths), self.assertRaises(ValueError):
                Submission.parse(payload(files=[{"path": path, "content": ""} for path in paths]), RUNTIMES)

    def test_invalid_language_entry_and_size_never_reach_a_runtime(self):
        cases = [payload(language="made-up"), payload(entry="missing.py"), payload(action="install"),
                 payload(files=[]), payload(stdin="x" * 16001),
                 payload(files=[{"path": "main.py", "content": "x" * 128001}])]
        for value in cases:
            with self.subTest(value=str(value)[:90]), self.assertRaises(ValueError):
                Submission.parse(value, RUNTIMES)

    def test_missing_docker_is_unavailable_and_never_a_host_fallback(self):
        with patch("editor.backend.runner.shutil.which", return_value=None), patch("editor.backend.runner.subprocess.Popen") as process:
            result = execute(Submission.parse(payload(), RUNTIMES), threading.Event(), "unused")
        self.assertEqual(result["status"], "unavailable")
        process.assert_not_called()

    def test_proprietary_or_specialized_runtimes_are_not_fake_successes(self):
        for language in ("matlab", "mathematica", "beta-assembly"):
            with self.subTest(language=language):
                result = execute(Submission.parse(payload(language=language), RUNTIMES), threading.Event(), "unused")
                self.assertEqual(result["status"], "unavailable")

    def test_compiler_locations_resolve_to_only_submitted_files(self):
        submission = Submission.parse(payload(language="typescript", entry="main.ts", files=[{"path": "main.ts", "content": "const x: number = 'bad';"}]), RUNTIMES)
        result = parse_diagnostics("/workspace/main.ts(1,7): error TS2322: wrong type\nother.ts:3:4: error: ignore", submission)
        self.assertEqual(len(result), 1)
        self.assertEqual((result[0]["path"], result[0]["line"], result[0]["column"]), ("main.ts", 1, 7))


class ServiceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = EditorServer(0)
        cls.port = cls.server.server_address[1]
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=2)

    def request(self, method, route, value=None, *, auth=True, headers=None):
        connection = http.client.HTTPConnection("127.0.0.1", self.port, timeout=5)
        metadata = {"Content-Type": "application/json"}
        if auth:
            metadata["Authorization"] = "Bearer " + self.server.token
        metadata.update(headers or {})
        try:
            connection.request(method, route, None if value is None else json.dumps(value), metadata)
            response = connection.getresponse()
            return response.status, json.loads(response.read()), dict(response.getheaders())
        finally:
            connection.close()

    def test_session_bootstrap_and_authenticated_routes(self):
        status, body, headers = self.request("GET", "/api/session", auth=False)
        self.assertEqual(status, 200)
        self.assertEqual(body["token"], self.server.token)
        self.assertEqual(headers["Cache-Control"], "no-store")
        self.assertNotIn("Access-Control-Allow-Origin", headers)
        self.assertEqual(self.request("GET", "/api/capabilities", auth=False)[0], 401)

    def test_invalid_hosts_origins_and_credentials_are_rejected(self):
        for headers in ({"Host": "attacker.invalid"}, {"Origin": "https://attacker.invalid"}, {"Sec-Fetch-Site": "cross-site"}):
            with self.subTest(headers=headers):
                self.assertEqual(self.request("GET", "/api/session", headers=headers)[0], 403)
        for supplied in ("Bearer wrong", "Bearer caf\u00e9"):
            with self.subTest(supplied=supplied):
                self.assertEqual(self.request("GET", "/api/capabilities", headers={"Authorization": supplied})[0], 401)

    def test_invalid_submissions_return_actionable_json(self):
        self.assertEqual(self.request("POST", "/api/jobs", payload(entry="missing.py"))[0], 400)
        self.assertEqual(self.request("POST", "/api/jobs", payload(), headers={"Content-Type": "text/plain"})[0], 415)

    def test_job_completes_with_explicit_unavailable_status(self):
        status, accepted, _ = self.request("POST", "/api/jobs", payload(language="matlab"))
        self.assertEqual(status, 202)
        self.assertEqual(len(accepted["fingerprint"]), 64)
        route = "/api/jobs/" + accepted["id"]
        for _ in range(100):
            _, job, _ = self.request("GET", route)
            if job["result"]:
                break
            time.sleep(0.01)
        self.assertEqual(job["result"]["status"], "unavailable")
        self.assertEqual(self.request("DELETE", route)[0], 202)

    def test_authenticated_project_check_uses_trusted_curriculum_contract(self):
        evaluation = Evaluation(
            "python",
            CheckResult("syntax", Status.PASS, "parsed"),
            (TestResult("python-m01-project-case-01", Status.PASS),),
            ("python-m01-project-manual-01",),
            Handoff("review", "All deterministic checks passed; AI may review reasoning and explainability.", True),
        )
        with patch("editor.backend.server.evaluate_submission", return_value=evaluation) as evaluate, patch("editor.backend.server.DockerSandbox"):
            status, body, _ = self.request("POST", "/api/check", {
                "course_id": "python", "milestone_id": "python-m01", "language": "python",
                "source": "def solve(value): return {'subtotal_cents': value['price_cents'] * value['quantity'], 'total_cents': value['price_cents'] * value['quantity'] + 100}\n",
                "explanation": "I kept cents as integers and checked the empty quantity boundary.",
            })
        self.assertEqual(status, 200, body)
        self.assertEqual(body["execution_status"], "partial_behavior_only")
        self.assertEqual(body["project_completion_status"], "behavior_and_manual_review_required")
        self.assertFalse(body["project_complete_after_behavior"])
        self.assertTrue(body["learner_explanation_received"])
        self.assertEqual(len(body["source_sha256"]), 64)
        evaluate.assert_called_once()

    def test_project_check_rejects_untrusted_language_or_selector(self):
        for value in (
            {"course_id": "python", "milestone_id": "python-m01", "language": "rust", "source": "fn main() {}"},
            {"course_id": "python", "language": "python", "source": "x=1"},
        ):
            with self.subTest(value=value):
                self.assertEqual(self.request("POST", "/api/check", value)[0], 400)


if __name__ == "__main__":
    unittest.main()
