# Curriculum design contract

## Product intent

A learner chooses **a programming language**, like choosing a language in Duolingo. They are not forced into a web-development or automation career track. Each choice has its own ordered course, projects, progress, assessment and capstone. Switching languages preserves progress in the original course; completing Python does not automatically complete Java.

This pack includes learning material, content structure and local checking infrastructure. It does not include the learner application interface. No video lessons, transcripts, audio lessons, paid courses or scraped copies of external books are bundled.

## What “full course” means here

A finite foundations-to-capstone course: environment literacy; language fundamentals; decisions and repetition; decomposition and collections; language-specific abstractions; I/O or domain boundaries; testing and debugging; an independent final project. It does not mean exhaustive coverage of every language feature, framework, career specialty or university degree.

Written source readings provide the extended explanations and examples. Original lesson briefs specify what to learn, retrieve from memory and implement. Original projects and acceptance cases turn those readings into a course rather than an unordered link list. These are organized syllabi and activity specifications with linked readings. Where provider foundations are sparse, an original eight-chapter written companion can supply the explanations/examples; provider evidence is still labeled supplemental. The checker core, Python/JavaScript Docker provider, local API and a twelve-task executable bank are implemented. The other runtime providers, original project invocation adapters and complete starter repositories remain incomplete; read [checker coverage](<checker/ARCHITECTURE.md>). Original chapter presence, hashes and remaining foundation gaps are visible separately from source depth.

## Language eligibility and catalog honesty

1. Include a selectable programming language when an inspected freeCodeCamp written tutorial/interactive curriculum or MIT OCW notes/assignments substantively teach it.
2. Include HTML, CSS and SQL as separately labeled markup, style and query courses, not falsely as general-purpose programming languages.
3. Do not treat React, Node.js, Flutter, NumPy, Git or an IDE as languages. They may be later extensions.
4. A video announcement with only a synopsis is not a written course source. A page with an optional video can qualify only on its independent written instructional content; the reading selection explicitly excludes the embed.
5. Do not infer support from tags, incidental mentions, guest code samples or Rosetta Code's enormous language list alone.
6. A source-backed course is an original sequence assembled using one or both providers. Neither provider is claimed to offer this exact course, project or certification.
7. Sparse, historical and advanced sources receive visible warnings. Original extensions do not inherit the authority of an adjacent source link.
8. The two providers publish changing catalogs, and freeCodeCamp's publication covers more languages than its certification curriculum. Discovery coverage is recorded explicitly. **A bounded inventory cannot be called “every language ever available.”** Undiscovered languages remain an expansion task, not a fabricated course.

## Course graph

Course → ordered milestones → ordered lessons → retrieval question + coding practice → milestone project → mastery gate → capstone.

A course has a language ID, language kind, target toolchain family, recommended preparation, source IDs, warning labels, ordered milestone IDs and completion policy. All identifiers are stable lowercase slugs. Version the content separately from learner progress.

### Language selection and placement

- Always allow choosing any catalog entry and previewing its syllabus and prerequisites.
- First-time learners start at milestone 1. “Already know programming” may offer placement, but not a blanket completion grant.
- A prerequisite may be demonstrated by completing a linked bridge or passing the same competency diagnostic; it must not force enrollment in a different entire language course.
- HTML precedes CSS page projects; JavaScript fundamentals precede TypeScript. Scientific courses disclose algebra/linear-algebra preparation. Low-level and functional courses are not deceptively marked easiest.
- HTML/CSS deliverables may contain the complementary technology after its prerequisite bridge; logic courses should not require a second programming language to finish.
- Paths are independent. Goal preferences can recommend a language or capstone theme without changing required concepts.

## Lesson loop

1. Read the assigned **text/code section**, not a video or whole university course indiscriminately.
2. Explain the objective in one sentence; compare with the provided expected answer.
3. Make a prediction before running any example.
4. Implement the coding practice from a blank file/query/document.
5. Check the acceptance cases and repair one defect deliberately introduced by the learner.
6. Record a short explanation of the fix. Revisit the skill during subsequent milestones.

Short reading/practice sessions may be 10–20 minutes; projects deliberately need multiple sessions. These are planning estimates, not researched guarantees about learning speed.

## Advancement and review

Required lessons complete **and** retrieval ≥80% **and** coding acceptance cases all pass **and** project rubric ≥80/100 **and** every critical constraint satisfied. XP, attendance, streaks and reading-link clicks alone never unlock a milestone.

A wrong answer provides a concept hint, then a worked *different* example if needed, then a fresh variant. Unlimited retries; no lives, paywalls or streak penalties. A failed project remains editable.

Review scheduling is a proposal, not a implemented scheduler: revisit after 1, 3, 7, 14 and 30 days. Due review does not erase completion or block unrelated earned material. A learner can resume after absence without losing knowledge records.

### Common project rubric

- Required observable behavior: 40 points.
- Boundary/error cases: 20 points.
- Appropriate language constructs and decomposition: 15 points.
- Tests or documented reproducible checks: 15 points.
- Explainability, setup and usability: 10 points.

Critical failures include unsafe unbounded input in memory-unsafe code, unauthorized file deletion/network activity, secrets committed to a project, unrecoverable corruption of the supplied data and a non-running/non-rendering submission. For early milestones, check behavior manually with the supplied cases; introduce automated test syntax only once taught. For UI milestones include keyboard and semantic checks; for numeric work compare with explicit tolerances; for SQL compare row sets unless ordering is specified.

## Completion

Complete every required milestone project, pass final review, finish the capstone and explain one change without copying a solution. This earns only an internal course-completion record. It is **not** an MIT credential or a freeCodeCamp certification.

## Publication boundary

Content may be browsed as a local guide now. Before an app release: complete editorial review, validate current toolchains, implement and adversarially test graders, test accessibility, review external links and settle redistribution/licensing permissions. Material-pack validation does not execute learner code. Separate checker tests execute only repository-authored fixtures in isolated containers.

## Evidence before completion

Use the [competency gate](<CORE-COMPETENCIES.md>) alongside milestone rules. Require predictions, a detected/repaired seeded fault and an unseen capstone change. Deterministic failures or unavailable checks block AI review; an AI opinion cannot override a required check. Extra portfolio projects are optional transfer work, adapted to the language category.
