# Checker contract and integration

## Request flow

1. The application selects an authored task ID and the declared language/runtime; it does not submit its own expected answers.
2. Source diagnostics reject syntax errors. Type checking is claimed only for an installed native type checker; Python parsing alone proves no typing property.
3. The service loads trusted task cases and invokes a fresh isolated container per case. Source mounts are read-only; containers are unprivileged with no network, bounded process count, memory, wall time and output.
4. The checker compares only declared observable results. It ignores variable names, formatting, algorithm shape and object-key order. Arrays remain ordered; booleans differ from numeric values; numeric tolerances must be explicit.
5. A completed wrong result or a reported learner exception fails its case. Missing tools, a container startup error, timeout, resource exhaustion or ambiguous output is unavailable and earns no pass or penalty.
6. Only after **all required deterministic checks pass** may the application receive an AI-review packet. The packet treats source as untrusted data. AI assesses explanation, decomposition and a fresh change; it cannot override deterministic results or independently unlock progress.

The development harness redirects ordinary learner output and exit calls away from the result stream and writes the final envelope after the entry point returns. Learner code still runs in the harness process, so this is not a hostile-code boundary: native descriptor introspection or runtime-specific escape APIs may be able to interfere with the in-process channel. The runner must therefore treat this as an educational deterministic checker, not an anti-cheat or multi-tenant security boundary. A production hostile-code provider must execute learner code in a separate process or VM with an authenticated parent-owned result channel before making security or completion-integrity claims.

The development Docker runner allows 15 seconds of wall time per case, including daemon/container startup, and a three-second CPU limit per process, alongside the existing memory/process/output limits. Startup delay is infrastructure uncertainty: exhausting either budget returns `unavailable`, blocks AI handoff and never records an incorrect answer. The application should offer a retry and distinguish this outcome from a completed failing example.

## Runtime coverage

The runnable `json_function_v1` adapter currently supports Python 3.12 and Node 22 JavaScript ES modules. Python exports `def solve(input): ...`; JavaScript exports `function solve(input)`. Early lessons provide the function scaffold so transport syntax is not an untaught mastery requirement. The language-native task code itself is the learner's work.

The current twelve-task bank has explicit domains, exact output shapes and independent fixture oracles. Required course projects retain their original contracts, including early print-oriented work: they are not silently reinterpreted as JSON functions. `project_plan()` flags their missing invocation adapter. HTML/CSS/SQL/HDL/assembly portfolios use applicable domain contracts and remain manual until their fixture runners exist. No claim is made that two runtimes automate the entire 31-course catalog.

`SandboxExecutor` is the boundary for additional providers. Add versioned source/build/entrypoint contracts, native diagnostics, ordinary/boundary tests, valid alternative solutions, and known faulty submissions before enabling a provider. Pin deployed image digests using `FLUFFYCODE_IMAGE_PYTHON` / `FLUFFYCODE_IMAGE_JAVASCRIPT`; default version tags are development conveniences and `--pull=never` prevents implicit downloads during grading.

## Local API

`POST /check` accepts exactly one trusted selector: `task_id`, or `course_id` plus `milestone_id`, or `course_id` plus `portfolio_id`. Expected values are always loaded from repository data; caller-supplied expected answers are ignored/rejected. Project responses include `execution_status`, source/contract hashes, `project_complete_after_behavior` and manual requirements. A partial behavior pass never claims project completion and does not expose an AI packet while manual project requirements remain.

Set a random `FLUFFYCODE_CHECKER_TOKEN` of at least 24 characters, prepare the documented images intentionally, then run:

```text
python -B -m curriculum.checker.service --port 8765
```

`POST http://127.0.0.1:8765/check` requires `Content-Type: application/json`, bearer authentication and a body containing `task_id`, `language`, and `source`. Source is capped at 256,000 bytes; request concurrency is bounded. `/health` reports the API's status, not proof that Docker images are installed. The server does not call an AI provider, store learner data or issue completion awards. The consuming app must bind evidence to a source/contract hash and protect its own progress records.

Example request shape:

```json
{"task_id":"receipt","language":"python","source":"def solve(data):\n    subtotal = data['price_cents'] * data['quantity']\n    return {'subtotal_cents': subtotal, 'total_cents': subtotal + 100}\n"}
```

No real learner submission is executed on the host. Docker is an isolation foundation; an internet-facing multi-tenant deployment still needs its own worker hosts, image lifecycle, authentication, quotas and monitoring. The current service is local infrastructure, not that deployment.
