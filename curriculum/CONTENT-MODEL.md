# Content model for the future app

This describes the **organized material**, includes a local checker API and isolated Python/JavaScript runner; the learner UI and review scheduler remain to be implemented. It lets the app be built later without mixing source rights, content completeness, assessment or learner progress.

## Files and responsibilities

- [Catalog](<data/catalog.json>): independently selectable languages, accurate language categories, preparation, source depth and material readiness.
- Per-course JSON referenced by the catalog: ordered milestones, lessons, reading assignments, original chapters, checkpoints, projects and gates.
- [Source registry](<data/sources.json>): provider identity, exact URL, observed topics, verification limits, authors/instructors and eligibility. It stores metadata, not copied lesson bodies.
- [Readable source register](<SOURCE-REGISTER.md>): human-readable form of that source evidence.
- [Project fixtures](<PROJECT-FIXTURES.md>): the original shared observable contracts. A future grader must implement these contracts rather than invent additional requirements.
- [Course schema](<data/course.schema.json>): additive content-format structure. The current validation utility also applies explicit semantic/consistency checks; it is not a general JSON Schema engine.
- [Validation manifest](<validation/manifest.json>): exact bytes/hashes of the material delivered together.

## Two different kinds of reading

An external reading assignment has `source_id`, the verified `source_url`, an `observed_heading_or_topic` selector or explicitly labeled `verified_course_index`, selected heading strings, media policy and coverage limits. A title/heading match identifies where to read; it is not a claim that every linked download or modern language feature was tested.

An original reading has a local `path`, chapter `section`, `authorship`, `sha256`, `chapter_count`, content status and runtime-verification flag. Original written teaching does **not** upgrade a supplemental freeCodeCamp article into a full provider-authored course.

Example structure (illustrative, not a promise of these exact hash bytes):

```json
{
  "source_id": "fcc-kotlin-kotlin-programming-basics-for-beginners",
  "selector_type": "observed_heading_or_topic",
  "selectors": ["Getting Started with Kotlin"],
  "media": "text_and_code_only",
  "coverage": "Observed source navigation; retain source-specific limits"
}
```

Use actual retained selectors/hashes from the generated JSON, not this illustrative selector. A learner should see a labeled external reference and a separately labeled original chapter, never a falsely attributed merged page.

## Source depth versus material completeness

`coverage_tier` measures **provider evidence**, not whether original writing exists:

- `substantial_written_anchor`: a substantive written course, handbook or instructional section was verified.
- `supplemental_only`: only a narrower provider source was verified.

`original_foundation` records the presence and hash of a complete eight-chapter authored foundation text. It can fill the course's explanation gap while `coverage_tier` remains `supplemental_only`.

`release_readiness` is separate. Written material may be organized now while compiler/runtime, assessment, accessibility and rights reviews remain. The app must not display a source-backed claim or verified runnable badge solely because a file exists.

## Selection and progression

A learner chooses a course ID—not a framework or a required career path. Existing language progress is preserved on switching. A diagnostic records demonstrated skills; it does not grant completion of another language's syntax or every downstream project.

A milestone references the previous required milestone explicitly. Each has three ordered sessions: read/retrieve, implement, debug/explain. A five-question checkpoint has 20 points per question. The project rubric separately totals100 points.

A milestone passes only when all required lesson evidence is complete, checkpoint≥80%, all required practice/project cases pass, project≥80/100 and all critical rules are satisfied. Streaks, XP and time spent are optional motivation signals—not proof of learning.

## Assessment records belong outside content

The content files specify expected behavior; they must not contain a particular learner's answers, private code, grades, tokens or credentials. A future learner record might have:

```json
{
  "course_id": "kotlin",
  "content_schema_version": "1.0.0",
  "milestone_id": "kotlin-m03",
  "status": "in_progress",
  "checkpoint_points": 60,
  "project_points": null,
  "required_case_results": [],
  "critical_constraints_passed": false
}
```

This example remains in progress. It does not unlock milestone4, even if the learner has a long streak. Do not treat null grades, skipped tests or unavailable runners as passes. Content edits should retain stable IDs and invalidate only affected stale evidence through an explicit content-version/hash policy.

## A future grader must be language-aware

- Numeric checks use the stated tolerance, units and accepted domain.
- SQL compares row sets unless ORDER BY is part of the contract and uses the specified dialect.
- HTML/CSS needs semantic, keyboard, contrast, zoom and reflow checks, not screenshot similarity alone.
- Verilog needs the named clock/reset/timing trace and selected HDL version; a hardware description is not run as a software loop.
- Beta uses its educational ISA/convention, not an x86 ABI.
- Concurrency compares declared terminal outcomes and required ordering rather than sorting away duplicate events.
- File projects use disposable fixtures; malformed data must not corrupt previously accepted state.

The original milestone contracts are still manually assessed unless their invocation adapter is explicitly defined. The new [task bank](<data/interactive-tasks.json>) defines exact oracles and input domains for twelve reusable designs. The [checker](<checker/ARCHITECTURE.md>) supports two isolated runtimes, generated domain cases, input-preservation rules and strict AI gating. Other compiler/browser/simulator providers and learner progress storage remain incomplete.

## Content-only completion boundary

For the present work, completion means a supported course has an ordered sequence, written reading/explanation route, exercises, milestone projects, expected cases and mastery rules, with explicit source/provenance limits. It does not require building the app or claiming every language ever mentioned in an unbounded historical publication. The separate inventory gap file records any undiscovered/unsupported choices honestly.

## Additive interactive fields

`syntax_reference` records contextual syntax fragments with separate verification status. `competency_map` binds each skill group to lesson/project evidence and review intervals. `reasoning_practice` stores exact prediction answers and explanations. `interactive_exercise_ids` references the shared bank instead of duplicating its contracts. `portfolio_projects` uses track-appropriate domains. Each bank case declares `oracle_kind: json_value`; prose cases remain manual. Only the server loads expected answers. Source/contract hashes bind review packets to the code that actually passed.
