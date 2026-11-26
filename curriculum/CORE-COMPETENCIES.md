# What completion must demonstrate

Passing a lesson means producing evidence, not reading a page. The eight-milestone sequence is a foundation course in the selected language; frameworks and professional specialization remain separate. The same conceptual exercise can be reused across languages, but another language's progress never proves syntax fluency here.

## Required evidence

| Skill | Learner demonstration | Verification |
|---|---|---|
| Syntax and toolchain literacy | Write a short program from a blank file; explain source vs output and locate a compiler diagnostic | Native parser/compiler, then an unseen edit |
| Values and types | Explain reassignment, integer/real division, boolean comparisons, null/optional values and relevant coercions | Predict outputs before execution; test zero and boundary values |
| Control flow | Trace branches and loop state, explain termination, handle empty input | Boundary and unseen cases; one deliberately broken comparison |
| Functions | Separate parameters, local state, return values and side effects; compose helpers | Behavior tests plus independent explanation |
| Collections and algorithms | Select sequence/map/set representations, search/count without dropping duplicates, explain ordering and mutation | Empty, duplicate, shuffled and tie cases; compare linear search with sorting plus binary search |
| Domain modeling | State invariants, validate before mutation, represent errors explicitly | Rejected transitions preserve accepted state |
| Input/output | Parse a complete grammar, preserve useful errors, clean up resources, distinguish domain rejection from tool failure | Malformed/partial input, missing fixture, restart and rollback checks |
| Testing and debugging | Predict first, minimize a failing input, repair a seeded defect, retain a regression test | Mutant fails before repair and complete suite passes afterward |
| Independent transfer | Plan and implement a fresh feature in the capstone without a generated solution | New requirements, unseen cases, explain a live change |

Programming/shell milestone 4 includes a required search tradeoff lab: a worked linear-versus-binary trace, sorted-input preconditions, six empty/absent/endpoint fixtures, a non-shrinking-loop mutant, and an explanation of sorting cost across one versus repeated queries. Its completion evidence is part of the competency map. Internal probe traces belong to the supplied algorithm exercise; they are not hidden shape requirements on alternative correct solutions.

For HTML/CSS, use document structure, cascade/layout and accessibility evidence instead of pretending they have procedural branches/functions. SQL requires relational/cardinality/NULL/transaction reasoning. Verilog requires widths, clock/reset traces and combinational completeness. Assembly requires bounded addresses, register traces and the named calling convention.

## The practice sequence

Read an explanation and small worked example; close it and reconstruct the idea. Record a prediction, implement from a blank file, inspect deterministic feedback, and explain the smallest repair. After that succeeds, an AI reviewer may ask about decomposition or a fresh change. The reviewer must not supply a complete answer as proof of learning.

The executable bank adds twelve small projects across the progression: receipts, durations, fares, running totals, temperature conversion, clamping, token counts, stable deduplication, stock invariants, strict parsing, interval regressions and ranked search. These are **twelve reusable designs**, not hundreds of unique projects merely because multiple languages reference them. Three further portfolio projects per track apply the concepts to larger deliverables.

## Retention and completion

Require all required projects, every deterministic case, checkpoint at least 80%, project at least 80/100, and every critical constraint. Also require a prediction, debugging explanation and unseen capstone change. Missing checks or unavailable runtimes never count as passes. Store source/contract hashes with evidence; editing code or affected contracts invalidates stale check results.

Revisit a small fresh problem after 1, 3, 7, 14 and 30 days. This is a content scheduling policy; a deployed scheduler is still needed. Due review does not erase earned progress. Separate an internal completion record from independently verified fluency or any provider credential.
