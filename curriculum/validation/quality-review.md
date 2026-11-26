# Independent curriculum and checker review

Reviewed on **November 26, 2026**. The user limited this resumed session to three reviewer passes. This records those passes and the resulting fixes; it does not mark the original interactive-course goal complete.

## Independent results

| Pass | Reviewer | Inspected state | Rating and scope |
|---|---|---|---|
| 1 | `checker_review` | `2b0c7aa`, CI failure logs, and the developing startup correction | **8.3/10**, enabled twelve-task Python/JavaScript checker foundation |
| 2 | `curriculum_audit` | Generated content at `77c9bab`, subsequent checker changes, and successful baseline CI | **8.6/10**, educational content and assessment contracts |
| 3 | `checker_review` | `41a2806`, source/API tests, and resource-handling changes | **8.5/10**, enabled checker foundation; conditional on a successful full CI run, subsequently confirmed |

The reviewers did not award a score for full catalog automation or production readiness. The final pass also identified JavaScript stack exhaustion as a resource-policy inconsistency. Its repair and the two content-consistency repairs were implemented afterward and verified by fixtures/tests, without commissioning a fourth review or inventing a new score.

## Fixes from these passes

- Replaced required Solidity milestone 3 with signed integer hundredths, explicit truncation, exact results, a rounding-loss example and independently recomputed fixed-point fixtures. Added the corresponding shared-fixture exception.
- Corrected the SQL debit/credit mutant to use a successful zero-row update whose row count is ignored. Its explanation distinguishes that application-level failure from a PostgreSQL statement error.
- Increased the container-inclusive wall budget to 15 seconds and retained separate CPU/resource bounds. A cold startup or exhausted resource cannot earn either completion credit or an incorrect-answer penalty.
- Fixed non-ASCII authorization handling, missing preservation snapshots and non-object runtime envelopes. Added actual HTTP and isolated-container regressions.
- Classified Python memory/recursion exhaustion and Node's specific native stack-exhaustion error as unavailable, while preserving learner failures for ordinary `NameError` and invalid-array `RangeError` defects.
- Added a required search tradeoff lab with a worked trace, sorted-input preconditions, empty/absent/endpoint fixtures and a non-shrinking-loop mutant. Its canonical material is shared once and referenced by each programming/shell milestone 4; assignment evidence appears in competency maps. The lab has fixture verification, not an enabled learner execution adapter.

## Verification evidence

- `python -B curriculum/authoring/build_curriculum.py`: 31 courses, 248 required projects, 93 optional portfolio assignments and 744 sessions generated.
- `python -B curriculum/authoring/verify_fixture_oracles.py`: **281/281** fixture calculations passed.
- `python -B curriculum/authoring/validate_curriculum.py`: **11,439** structural/content/link checks passed; manifest and material archive rebuilt and integrity-checked.
- Local unit discovery: **38 methods**, 23 passed and 15 Docker methods explicitly skipped because this workstation has no Docker. Local skips are not runtime verification.
- [Startup/content correction CI](https://github.com/volcanicparrot/fluffycode/actions/runs/45810918980), `77c9bab`: **success**.
- [Checker edge correction CI](https://github.com/volcanicparrot/fluffycode/actions/runs/45811240457), `41a2806`: **success**, meeting pass 3's CI condition.
- [Final review-fix CI](https://github.com/volcanicparrot/fluffycode/actions/runs/45812371346), `777dd04`: **success**, including all final review-fix container regressions.

CI runs the real Linux Docker tests after deliberately pulling Python 3.12 and Node 22 images. The suite checks every task's valid solutions, an alternative implementation, wrong boundaries, input mutation, API-to-container behavior, AI gating, resource classification, network/filesystem isolation and malformed results.

## Original goal: remaining work

The executable bank contains **12 reusable tasks in two languages**. **Zero of the 248 required milestone projects have a runner contract.** The 93 optional portfolio assignments reuse three designs per track with domain-specific variants; they are not 93 unrelated project designs. Most language runtimes and native browser/SQL/HDL/assembly fixture runners remain unavailable.

Therefore, deterministic checking of most curriculum code is **not achieved**. Prioritize native invocation contracts and valid/invalid/alternative-solution regressions for the required projects, then expand isolated runtime coverage. Integrate grading evidence and source/contract versions into the interactive client and connect the post-pass AI review provider. The API currently prepares that handoff packet; it does not call an AI service or persist learner mastery.

Language expansion recommendations are documented in `LANGUAGE-EXPANSION.md`; they are recommendations rather than falsely enabled courses. Production worker deployment, multi-tenant hardening and cheating resistance are not certified by these ratings. Stop after this three-pass session and retain these gaps for resumption.
