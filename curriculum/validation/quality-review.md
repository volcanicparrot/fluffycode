# Independent curriculum and checker review

Reviewed on **November 26, 2026**. This records the completed reviewer passes and the current-tree audit; it does not mark the original interactive-course goal complete.

## Independent results

| Pass | Reviewer | Inspected state | Rating and scope |
|---|---|---|---|
| 1 | `checker_review` | `2b0c7aa`, CI failure logs, and the developing startup correction | **8.3/10**, enabled twelve-task Python/JavaScript checker foundation |
| 2 | `curriculum_audit` | Generated content at `77c9bab`, subsequent checker changes, and successful baseline CI | **8.6/10**, educational content and assessment contracts |
| 3 | `checker_review` | `41a2806`, source/API tests, and resource-handling changes | **8.5/10**, enabled checker foundation; conditional on a successful full CI run, subsequently confirmed |
| Current-tree audit | `curriculum_audit` | Current generated curriculum, side-quest audit, checker tests, editor tests/build and browser evidence | **8.9/10 overall**; content/editor foundation **9.2**, deterministic curriculum grading **8.0**, release evidence **8.3** |

The reviewers did not award a score for full catalog automation or production readiness. The final pass also identified JavaScript stack exhaustion as a resource-policy inconsistency. Its repair and the two content-consistency repairs were implemented afterward and verified by fixtures/tests. The current audit confirms that the new Python M05/M06 contracts improve coverage but do not prove native dataclass or file-I/O workflows.

After that audit, the editor gained an authenticated `/api/check` route and a Grade project control that submit trusted Python/JavaScript selectors, source/contract hashes and manual requirements. This is an integration improvement, not a new independent rating; the 8.9 score remains the last external assessment recorded here.

## Fixes from these passes

- Replaced required Solidity milestone 3 with signed integer hundredths, explicit truncation, exact results, a rounding-loss example and independently recomputed fixed-point fixtures. Added the corresponding shared-fixture exception.
- Corrected the SQL debit/credit mutant to use a successful zero-row update whose row count is ignored. Its explanation distinguishes that application-level failure from a PostgreSQL statement error.
- Increased the container-inclusive wall budget to 15 seconds and retained separate CPU/resource bounds. A cold startup or exhausted resource cannot earn either completion credit or an incorrect-answer penalty.
- Fixed non-ASCII authorization handling, missing preservation snapshots and non-object runtime envelopes. Added actual HTTP and isolated-container regressions.
- Classified Python memory/recursion exhaustion and Node's specific native stack-exhaustion error as unavailable, while preserving learner failures for ordinary `NameError` and invalid-array `RangeError` defects.
- Added structured `json_function_v1` behavior slices for Python M05 inventory invariants and M06 CSV validation, while keeping native dataclass/file-I/O and unseen-input requirements manual.
- Corrected `grade-project` exit codes so deterministic failure is `1`, unavailable or manual-incomplete work is `2`, and `0` means the published behavior and completion gates are actually complete.
- Documented the same-process harness limitation: it is suitable for bounded educational feedback, not a hostile-code or multi-tenant anti-cheat boundary.
- Added a required search tradeoff lab with a worked trace, sorted-input preconditions, empty/absent/endpoint fixtures and a non-shrinking-loop mutant. Its canonical material is shared once and referenced by each programming/shell milestone 4; assignment evidence appears in competency maps. The lab has fixture verification, not an enabled learner execution adapter.

## Verification evidence

- `python -B curriculum/authoring/build_curriculum.py`: 31 courses, 248 required projects, 93 optional portfolio assignments and 744 sessions generated.
- `python -B curriculum/authoring/verify_fixture_oracles.py`: **352/352** fixture calculations passed.
- `python -B curriculum/authoring/validate_curriculum.py`: **11,455** structural/content/link checks passed; manifest and material archive rebuilt and integrity-checked.
- Local unit discovery: **50 checker methods** and **23 editor methods** passed; 20 checker and 7 editor Docker methods are explicitly skipped because this workstation has no Docker. Local skips are not runtime verification.
- `npm run build` in `editor/`: TypeScript, worker bundle and Vite production build passed. Browser verification recorded 17/17 checks on the successful run; the earlier reload/run attempt was flaky and remains a stability item.
- [Startup/content correction CI](https://github.com/volcanicparrot/fluffycode/actions/runs/45810918980), `77c9bab`: **success**.
- [Checker edge correction CI](https://github.com/volcanicparrot/fluffycode/actions/runs/45811240457), `41a2806`: **success**, meeting pass 3's CI condition.
- [Final review-fix CI](https://github.com/volcanicparrot/fluffycode/actions/runs/45812371346), `777dd04`: **success**, including all final review-fix container regressions.

CI runs the real Linux Docker tests after deliberately pulling Python 3.12 and Node 22 images. The suite checks every task's valid solutions, an alternative implementation, wrong boundaries, input mutation, API-to-container behavior, AI gating, resource classification, network/filesystem isolation and malformed results.

## Original goal: remaining work

The executable bank contains **12 reusable tasks in two languages**. **10 of the 248 required milestone projects now have runner contracts**: Python M01–M06 and JavaScript M01–M04. These are `json_function_v1` structured behavior slices, and each retains manual gates for native presentation, language constructs, file/browser behavior or transfer. The 93 optional portfolio assignments reuse three designs per track with domain-specific variants; they are not 93 unrelated project designs. Most language runtimes and native browser/SQL/HDL/assembly fixture runners remain unavailable.

Therefore, deterministic checking of most curriculum code is **not achieved**. Prioritize native invocation contracts and valid/invalid/alternative-solution regressions for the required projects, then expand isolated runtime coverage. Integrate grading evidence and source/contract versions into the interactive client and connect the post-pass AI review provider. The API currently prepares that handoff packet; it does not call an AI service or persist learner mastery.

Language expansion recommendations are documented in `LANGUAGE-EXPANSION.md`; they are recommendations rather than falsely enabled courses. Production worker deployment, multi-tenant hardening and cheating resistance are not certified by these ratings. The next review cycle should prioritize native Python M07/M08 and JavaScript browser/file adapters, then one non-Python/JavaScript native track with real CI evidence.
