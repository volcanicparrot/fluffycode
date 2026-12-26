# Learning material pack

A **language-selection course catalog**, not a compulsory career track and not an app. The learner chooses a language, works through an ordered sequence and builds a project at every milestone.

## Interactive assessment infrastructure

The repository now includes a [deterministic checker](<checker/README.md>), [local API contract](<checker/ARCHITECTURE.md>), and [twelve reusable executable mini-project designs](<data/interactive-tasks.json>). Python and JavaScript have Docker execution adapters. Other course runtimes and the original print/file/UI project invocation adapters remain explicit integration work; their presence in the catalog is not a runnable badge.

The updated courses have distinct syntax/design prediction, implementation, and seeded debugging activities, a competency map, 24 language-neutral reasoning predictions for programming/shell tracks, and three additional portfolio projects adapted to the language category. These are course assignments of reusable designs, not hundreds of independently invented problem domains. Read [completion competencies](<CORE-COMPETENCIES.md>) and [language expansion recommendations](<LANGUAGE-EXPANSION.md>).

## Start here

- [Choose a language](<LANGUAGE-CATALOG.md>) — course choices and visible source-depth/readiness labels.
- [Course and progression rules](<DESIGN.md>) — lesson loop, prerequisite graph, mastery gates and completion policy.
- [Entry bridges](<BRIDGES.md>) — short prerequisite exercises and placement checks.
- [Project fixture contracts](<PROJECT-FIXTURES.md>) — original data, domain rules and expected results.
- [Source rights and attribution](<SOURCES-AND-RIGHTS.md>) — link-only reuse, MIT noncommercial/share-alike restrictions and freeCodeCamp learning-content rights.
- [Readable source register](<SOURCE-REGISTER.md>) — attribution, exact resource URLs, observed topics and cautions.
- [Machine-readable catalog](<data/catalog.json>), [source registry](<data/sources.json>) and [course schema](<data/course.schema.json>) — reusable content for the future app.
- [Coverage gaps](<data/inventory-gaps.json>) — unverified candidates and outstanding editorial/release work.
- [Content model for the future app](<CONTENT-MODEL.md>) — source depth, original authorship, reading references and progression data.
- Original written foundations: [Kotlin](<foundations/kotlin.md>), [Dart](<foundations/dart.md>), [Haskell](<foundations/haskell.md>), [Scala](<foundations/scala.md>), [Rust](<foundations/rust.md>), [Ruby](<foundations/ruby.md>), [Elixir](<foundations/elixir.md>) and [Erlang](<foundations/erlang.md>).
- [Completion and handoff checklist](<COMPLETION-CHECKLIST.md>) — content-phase evidence versus future app requirements.
- [Validation report](<validation/report.json>) — generated after the structural/content consistency checks.
- [Independent review record](<validation/quality-review.md>) — three reviewer passes, scoped ratings, CI evidence and the unfinished automation requirements.

## What's organized

**31 course choices · 248 milestone projects · 744 guided read/code/debug sessions.** Each course has eight ordered milestones, three guided sessions per milestone, five checkpoint questions per milestone, a project brief, acceptance cases, a 100-point rubric and advancement criteria. Each ends in an independent capstone.

Choices include Python, JavaScript, TypeScript, C, C++, Java, C#, Go, Rust, Ruby, PHP, Swift, Kotlin, Dart, Scala, Haskell, Erlang, Elixir, Solidity, Bash, R, MATLAB, Julia, Fortran, Scheme, Wolfram Language/Mathematica, MIT Beta assembly and Verilog. HTML, CSS and SQL are separately labeled markup/style/query courses.

The pack links to freeCodeCamp written tutorials/interactive source material and MIT OpenCourseWare written notes/code/assignments. Lessons and projects here are an **independent original organization**, not copied provider lessons or certifications. No video, audio or transcript resources are assigned or bundled. Source host pages may still have their own video navigation/optional embeds; those are excluded from readings.

## Important completeness distinction

This is the **organized material/authoring pack**, not a claim that every course is already a fully reviewed standalone textbook or deployable graded experience.

- **23 choices have substantive written anchors.** Some MIT anchors are scientific course sections, old toolchains or notebook-based material; they still require lesson-level review and modern extensions.
- **8 choices have supplemental-only provider sources:** Kotlin, Dart, Haskell, Scala, Rust, Ruby, Erlang and Elixir. Each now has an original eight-chapter written companion with explanations, examples, exercises, expected cases and debugging. These **64 original chapters** fill the foundation gaps without upgrading or reattributing the providers' narrower source coverage.
- This is **not an exhaustive inventory of every language ever published by freeCodeCamp/MIT**. Discovery used official direct pages, publication/tag indexes and source indexes; search and some article requests were unavailable. Lua, Perl, OCaml and x86 assembly remain unverified candidates, not falsely advertised complete courses.
- Toolchain snippets, upstream downloads/notebooks, upstream starter repositories and learner-language toolchains have **not all** been runtime-validated. Checker evidence is recorded separately; do not infer full-catalog runtime support. The content validator checks structure and consistency; checker regression tests separately exercise deterministic feedback and the supported runtimes.
- Original milestone projects still need their specific invocation adapters; the new executable task bank has deterministic checks, with explanation/design reviewed after those pass. XP/streaks/read clicks alone do not complete a milestone; automatic tracking belongs to the future app.

## Using the material now

1. Pick a language in the catalog and inspect its source/preparation warning.
2. Follow the guide in milestone order and read the assigned **text/code** topics.
3. Answer retrieval prompts from memory; implement each exercise from a blank file/query/document.
4. Build the milestone project and compare against the original fixture contract.
5. Record expected versus observed behavior. Reach checkpoint ≥80%, pass required coding cases and project ≥80/100 with every critical rule satisfied before advancing.
6. Finish the capstone and explain an independent change. This is internal completion only—not MIT credit or a freeCodeCamp certificate.

Most exercises can be done locally. MATLAB/Mathematica runtime licensing and Beta/Verilog simulator availability require separate checking. No installers, paid services, account writes or app servers were started for this delivery.

## Rebuilding and validating

The material-pack utilities use Python's standard library only. Run from the repository root with your existing Python interpreter:

```text
python -B curriculum/authoring/build_curriculum.py
python -B curriculum/authoring/verify_fixture_oracles.py
python -B curriculum/authoring/validate_curriculum.py
```

The builder regenerates its own course guides and data from the original specifications and research metadata. It does not alter mascot assets or implement application behavior. The validator writes a structural report, a source index and a shareable archive. Do not rerun research acquisition utilities unless you intentionally want to recheck public sources; no research script is required to read this pack.

## Before the app

Extend discovery if literal all-language historical coverage is required; review actual source bodies and current runtime compatibility; settle reuse rights; complete the remaining project/runtime adapters; test their behavior; then design the selection/progress UI. Foundation explanation routes for every currently supported choice are organized, but this is not a claim of a tested deployed learning app.

## License

Original FluffyCode curriculum organization, project briefs, fixtures, assessments, and documentation are licensed under **CC BY-NC 4.0**. Commercial use requires separate written permission. Linked and bundled third-party resources remain under their respective licenses; see [Source rights and attribution](SOURCES-AND-RIGHTS.md) and the repository [LICENSE](../LICENSE).
