# Deterministic Checker Core

The checker separates fast source diagnostics from behavioral grading. Current local adapters parse Python, check JavaScript with `node --check`, type-check TypeScript when `tsc` is installed, and defer Java until its filename/package/classpath contract is explicit. These diagnostics never run the learner's program. Other languages return `unavailable` until an explicit adapter is installed.

`plans.py` converts only structured input/expected-value acceptance cases into machine-oracle cases. Prose requirements remain manual; the loader does not guess intended outputs or implementation names. Projects without a declared `runner_contract` are not executable yet.

The implemented `DockerSandbox` provides Python3.12 and Node22 execution for the twelve-task bank, with a fresh container per case, generated domain cases and input-preservation checks. Behavior checks use the `SandboxExecutor` protocol. A production provider must isolate each run, disable network access, confine filesystem access, enforce CPU/memory/time limits, and return a terminal observation for every case. Do not implement this protocol with `eval`, an in-process language VM, or a local subprocess running learner code.

Statuses are `pass`, `fail`, `unavailable`, and `skipped`. Only a completed output that contradicts an explicit oracle is a behavioral failure. A timeout, missing compiler, incomplete output, or provider error is unavailable, not a learner failure. Float tolerances are honored only when a case declares one; object keys are order-independent, array order is preserved, and booleans never compare equal to numbers.

AI handoff runs only after every required deterministic check passes. Deterministic failures provide compiler messages and failing examples directly. AI cannot alter check results or unlock mastery. Failed, unavailable, or skipped stages block handoff.

The project selector now exposes only the deterministic subset of a trusted course contract. For Python and JavaScript milestones 1–4, the builder publishes a versioned `json_function_v1` behavior runner; standalone printing, named-function/presentation requirements, predictions and transfer explanations remain required manual evidence. Python/JavaScript JSON portfolio contracts use the same isolated runner when their contract explicitly says so. File, browser, SQL, HDL, assembly and shell protocols remain unavailable until their native providers are implemented.

Commands from the repository root:

```text
python -m curriculum.checker.cli check-source --language python --source submission.py
python -m curriculum.checker.cli plan --course python --milestone python-m01
python -m curriculum.checker.cli grade-project --course python --milestone python-m01 --language python --source submission.py
python -m curriculum.checker.cli grade-project --course python --portfolio python-portfolio-study-planner --language python --source submission.py
```

Prepare the runtime images deliberately, then grade a task:

```text
docker pull python:3.12-slim
docker pull node:22-slim
python -B -m curriculum.checker.cli grade --task receipt --language python --source submission.py
python -B -m unittest discover -s curriculum/checker/tests -v
```

Set `FLUFFYCODE_DOCKER_TESTS=1` to include real container regressions. Linux CI does this after pulling the images. See [architecture and API](<ARCHITECTURE.md>) for the authenticated local `/check` service and per-course coverage limits. The checker does not claim that all 31 language runtimes or original projects are automated.

## License

The original checker source and documentation are licensed under **CC BY-NC 4.0**. Commercial use requires separate written permission. See the repository [LICENSE](../../LICENSE).
