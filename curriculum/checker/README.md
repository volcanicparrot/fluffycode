# Deterministic Checker Core

The checker separates fast source diagnostics from behavioral grading. Current local adapters parse Python, check JavaScript with `node --check`, type-check TypeScript when `tsc` is installed, and compile Java without annotation processors when `javac` is installed. These diagnostics never run the learner's program. Other languages return `unavailable` until an explicit adapter is installed.

`plans.py` converts only structured input/expected-value acceptance cases into machine-oracle cases. Prose requirements remain manual; the loader does not guess intended outputs or implementation names. Projects without a declared `runner_contract` are not executable yet.

Behavior checks use the `SandboxExecutor` protocol. A production provider must isolate each run, disable network access, confine filesystem access, enforce CPU/memory/time limits, and return a terminal observation for every case. Do not implement this protocol with `eval`, an in-process language VM, or a local subprocess running learner code.

Statuses are `pass`, `fail`, `unavailable`, and `skipped`. Only a completed output that contradicts an explicit oracle is a behavioral failure. A timeout, missing compiler, incomplete output, or provider error is unavailable, not a learner failure. Float tolerances are honored only when a case declares one; object keys are order-independent, array order is preserved, and booleans never compare equal to numbers.

AI handoff runs only after every required deterministic check passes. Deterministic failures provide compiler messages and failing examples directly. AI cannot alter check results or unlock mastery. Failed, unavailable, or skipped stages block handoff.

Commands from the repository root:

```text
python -m curriculum.checker.cli check-source --language python --source submission.py
python -m curriculum.checker.cli plan --course python --milestone python-m01
```

The checker core is an integration foundation, not a deployed multi-language sandbox or a claim that all curriculum cases are automated.
