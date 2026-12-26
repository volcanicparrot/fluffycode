# Optional Side Quests

This folder adds optional project briefs alongside the existing FluffyCode courses. It contains **three side quests for each of eight milestones in every one of the 31 current courses**: 744 project/activity specifications in total.

Each course gets its own quirky library strand. The quests follow the concepts and project constraints of their milestone, use explicit acceptance checks, and offer a small stretch goal. SQL, HTML, CSS, Beta assembly, Bash, Solidity, Verilog, concurrency-oriented courses, and scientific-data courses have task formats suited to those tracks.

## Files

- `catalog.json` contains the course and milestone map, themed quest briefs, deliverables, checks, local-scope constraints, and per-quest editorial scores.
- `author_side_quests.py` rebuilds the catalog from the current files under `curriculum/data/courses/` and performs the editorial structure audit.
- `review-report.json` records both review rounds, counts, rubric results, and any audit errors.

## Completion and runtime boundary

Side quests are extra practice. They do not replace required lessons, original milestone projects, checkpoint scores, mastery gates, or capstones. Their specifications assume the local toolchains already named by the courses; this folder does not install tools, add runtime adapters, or claim the quests have been executed. Every brief is scoped to local disposable fixtures, with no credentials, paid services, or external network dependency.

## Editorial rubric

Each quest is scored from 0 to 10 across five dimensions: milestone fit, distinctive prompt, observable checks, feasible scope, and safe boundaries. The requested threshold is 8.5. These scores assess the written activity specification, not runtime correctness or learning outcomes. The report records the audit scope and limitations.

Rebuild and audit from the repository root with:

```text
python -B side-quests/author_side_quests.py
```

## License

The original side-quest briefs and source are licensed under **CC BY-NC 4.0**. Commercial use requires separate written permission. See the repository [LICENSE](../LICENSE).
