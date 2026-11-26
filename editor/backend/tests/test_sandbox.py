"""Real compiler/run checks; opt in only after deliberately building the images."""

import os
import threading
import unittest
import uuid

from editor.backend.contracts import Submission
from editor.backend.runner import docker_images, execute
from editor.backend.runtimes import RUNTIMES


@unittest.skipUnless(os.environ.get("FLUFFYCODE_EDITOR_DOCKER_TESTS") == "1", "Docker integration is opt-in")
class SandboxTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        ready, images = docker_images()
        required = {f"fluffycode/{name}:1" for name in ("python", "node", "gcc", "native")}
        if not ready or not required.issubset(images):
            raise RuntimeError("Build the python, node, gcc and native editor images before running Docker integration.")

    def run_program(self, language, entry, source, *, stdin="", extra=None, action="run"):
        value = {"language": language, "entry": entry, "files": [{"path": entry, "content": source},
                 *[{"path": path, "content": content} for path, content in (extra or {}).items()]], "stdin": stdin, "action": action}
        outcome = execute(Submission.parse(value, RUNTIMES), threading.Event(), "fluffycode-editor-test-" + uuid.uuid4().hex)
        return outcome, "\n".join(phase["stdout"] + phase["stderr"] for phase in outcome["phases"])

    def assert_success(self, language, entry, source, expected="Hello, FluffyCode!", **kwargs):
        outcome, output = self.run_program(language, entry, source, **kwargs)
        self.assertEqual(outcome["status"], "success", outcome)
        self.assertIn(expected, output)

    def test_python_multifile_and_input(self):
        self.assert_success("python", "main.py", "from helper import greet\nprint(greet(input()))\n", stdin="Nubi\n",
                            extra={"helper.py": "def greet(name):\n    return 'Hello, ' + name + '!'\n"}, expected="Hello, Nubi!")

    def test_javascript_multifile_and_input(self):
        self.assert_success("javascript", "main.js", "import { greet } from './helper.js'; import fs from 'node:fs'; console.log(greet(fs.readFileSync(0, 'utf8').trim()));",
                            stdin="Nubi\n", extra={"helper.js": "export const greet = name => `Hello, ${name}!`;"}, expected="Hello, Nubi!")

    def test_typescript_strict_multifile_emission(self):
        self.assert_success("typescript", "main.ts", "import { greet } from './helper.js'; console.log(greet('FluffyCode'));",
                            extra={"helper.ts": "export const greet = (name: string): string => `Hello, ${name}!`;"})
        outcome, _ = self.run_program("typescript", "main.ts", "const value: number = 'wrong'; console.log(value);")
        self.assertEqual(outcome["status"], "compile_error", outcome)
        self.assertTrue(outcome["diagnostics"], outcome)

    def test_compiled_c_and_cpp(self):
        self.assert_success("c", "main.c", '#include <stdio.h>\nint main(void) { puts("Hello, FluffyCode!"); return 0; }\n')
        self.assert_success("cpp", "main.cpp", '#include <iostream>\nint main() { std::cout << "Hello, FluffyCode!\\n"; }\n')

    def test_bash_fortran_scheme_and_verilog(self):
        self.assert_success("bash", "main.sh", "printf 'Hello, FluffyCode!\\n'\n")
        self.assert_success("fortran", "main.f90", 'program greeting\nimplicit none\nprint *, "Hello, FluffyCode!"\nend program greeting\n')
        self.assert_success("scheme", "main.scm", '(display "Hello, FluffyCode!")\n(newline)\n')
        self.assert_success("verilog", "main.v", 'module main; initial begin $display("Hello, FluffyCode!"); $finish; end endmodule\n')

    def test_compile_failures_do_not_execute_the_program(self):
        for language, entry, source in (("python", "main.py", "print('MUST_NOT_RUN')\nif :\n"),
                                        ("javascript", "main.js", "console.log('MUST_NOT_RUN'); const broken = ;"),
                                        ("c", "main.c", "not valid C")):
            with self.subTest(language=language):
                outcome, output = self.run_program(language, entry, source)
                self.assertEqual(outcome["status"], "compile_error", outcome)
                self.assertNotIn("run", [phase["name"] for phase in outcome["phases"]], output)

    def test_runtime_errors_and_limits_are_not_successes(self):
        for source, status in (("raise RuntimeError('useful error')", "runtime_error"),
                               ("while True: pass", "timeout"),
                               ("while True: print('x' * 10000)", "output_limit")):
            with self.subTest(status=status):
                outcome, _ = self.run_program("python", "main.py", source)
                self.assertEqual(outcome["status"], status, outcome)


if __name__ == "__main__":
    unittest.main()
