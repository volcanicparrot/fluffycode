# Optional Side Quests

This folder adds optional, full milestone units alongside the existing FluffyCode courses. It contains **three side quests for each of eight milestones in every one of the 31 current courses**: 744 complete activity units in total.

Each course gets its own quirky library strand. Every unit has three guided sessions (plan/predict, build, debug/transfer), original concept notes, course alignment and reading links, a starter packet, fixture data with expected observations, step-by-step project work, a seeded debugging task, hints, five checkpoint questions, a 100-point project rubric, and a mastery gate. The three sessions total about 85 minutes; the project can take longer. SQL, HTML, CSS, Beta assembly, Bash, Solidity, Verilog, concurrency-oriented courses, and scientific-data courses use task formats for those tracks.

## Files

- `catalog.json` contains complete unit specifications, including project briefs, deliverables, checks, fixture packets, teaching sequence, assessment, constraints, and per-quest completeness audits.
- `author_side_quests.py` rebuilds the catalog from the current files under `curriculum/data/courses/` and performs the editorial structure audit.
- `review-report.json` records review findings and revisions, counts, completeness scores, and audit errors.

## Completion and runtime boundary

Side quests are complete optional practice units. They do not replace required lessons, original milestone projects, checkpoint scores, mastery gates, or capstones. Their specifications assume the local toolchains already named by the courses; this folder does not install tools, add runtime adapters, or claim the quests have been executed. Every brief is scoped to local disposable fixtures, with no credentials, paid services, or external network dependency.

## Completeness and review

Each unit is checked from 0 to 10 across milestone alignment, instructional sequence, project and fixtures, assessment and debugging, and mastery and safety. The 8.5 threshold measures authored completeness and internal consistency; it is not a runtime correctness or learning-outcome score. Independent reviewer findings and subsequent revisions are recorded separately in the report.

Rebuild and audit from the repository root with:

```text
python -B side-quests/author_side_quests.py
```
