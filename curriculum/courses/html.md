# HTML

**Category:** markup · **Sequence:** 8 milestones · **Level:** foundations to applied capstone

**Toolchain target:** Current browser and plain text editor

**Preparation:** None

**Source coverage:** Substantive written course/handbook anchors verified. Modern extensions and exact lesson-to-reading mapping still need editorial review; this is not a provider-authored certification.

> No JavaScript or CSS required for initial semantic milestones; visual polish is a separate course.

> Content status: 8 required milestone projects plus 3 optional portfolio projects. The checker provides non-executing syntax adapters and structured test plans; an isolated behavior runner is not deployed.

## Getting started

Choose this language independently. Work in milestone order. Complete three distinct lesson sessions and the required project before attempting the next milestone. Finish optional portfolio projects after the capstone for additional transfer practice. See [progression rules](<../DESIGN.md>) and [bridges](<../BRIDGES.md>).

## Written sources

- [The HTML Handbook – Learn HTML for Beginners](https://www.freecodecamp.org/news/the-html-handbook/) — freeCodeCamp. Fetched HTTP 200 HTML; inspected article headings, prose length, and preformatted code blocks. Video embeds are not curriculum resources.

- [Responsive Web Design: HTML](https://www.freecodecamp.org/learn/responsive-web-design-v9/) — freeCodeCamp. Official README identifies interactive lessons/workshops/labs/reviews/quizzes. Inspected source index and one Markdown instructional challenge; source-index validation, not a live runtime test or full challenge inventory.

## Original first example

```html
<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>Study log</title></head>
<body><main><h1>Study log</h1><p>First session: 20 minutes.</p></main></body>
</html>
```

Predict the result before running. For arithmetic examples the computed numeric value is **2250**; whitespace/presentation may differ by runtime. Change the quantity to 0 and then 4; explain the new result. HTML/CSS examples are inspected in the browser rather than treated as numeric programs.

## Syntax reference

HTML conveys document meaning; labels refer to element IDs. Void elements such as input have no closing tag; do not invent procedural HTML syntax.

These fragments need the language context stated above; they are a reference across milestones, not all prerequisites for the first lesson. Reconstruct each relevant construct from memory during its unit.

**Bindings / domain structure:**

```html
<!doctype html>
<html lang="en"><head><title>Study</title></head><body><main><h1>Study</h1></main></body></html>
```

**Control / procedure or composition:**

```html
<label for="email">Email</label>
<input id="email" type="email" required>
```

**Collections / domain data:**

```html
<ul><li><a href="notes.html">Study notes</a></li></ul>
```

## 1. Document structure

**Unit ID:** `html-m01` · **Before this unit:** preparation bridge only

Create a document with a title, declared language, one main region and one h1. Meaning is encoded in elements, not invented visual tags.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Document skeleton and language — read-and-retrieve

Read the assigned text/code. Write a minimal HTML syntax example for document skeleton and language from memory. Predict the first case before running anything, then record the parser/compiler result. Explain: Which observable requirement distinguishes a correct solution from one that only looks right?

**Exercise:** Syntax and prediction drill: write the smallest valid HTML construct for document skeleton and language, predict the result for the first case, then use the local diagnostic adapter when available. A missing adapter is not a learner failure.

**Written/code reading:** [The HTML Handbook – Learn HTML for Beginners](https://www.freecodecamp.org/news/the-html-handbook/) — THE DOCUMENT HEADING; The  title  tag; THE DOCUMENT BODY; The heading tags; header; Column headers; Row headings; Use semantic HTML. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Written/code reading:** [Responsive Web Design: HTML](https://www.freecodecamp.org/learn/responsive-web-design-v9/) — Define the Head and Body of an HTML Document. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Which observable requirement distinguishes a correct solution from one that only looks right?

**Answer check:** DOM has exactly one main and one h1; browser title is Study log; document language is en.

### 2. Head metadata and title — implement

Implement the stated behavior from a blank file in HTML. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Use the supplied example as a syntax reference, then rebuild from a blank document. Add two h2 sections with text paragraphs.

**Implementation cases:**

```json
[
  {
    "id": "html-m01-l02-case-01",
    "scenario": "Inspect or execute the required exercise",
    "expected": "DOM has exactly one main and one h1; browser title is Study log; document language is en.",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to head metadata and title in HTML; the result must agree with the first implementation case.

### 3. Semantic main content — debug-and-explain

Track regression exercise: Remove the lang attribute from html. Witness: Inspect the root of the study page. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: Remove the lang attribute from html. Witness: Inspect the root of the study page. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "document-language",
  "mutation": "Remove the lang attribute from html.",
  "witness": "Inspect the root of the study page.",
  "expected": "html declares lang=en.",
  "mutant_result": "The document language is unspecified.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Which named defect did the witness case expose, and why did the smallest repair restore the contract?

**Answer check:** The mutated rule conflicts with its witness case; repair changes that rule only and leaves other accepted cases passing. manual_review_required

### Mastery checkpoint (five questions, 20 points each)

- **explain:** Which observable requirement distinguishes a correct solution from one that only looks right? Answer criterion: DOM has exactly one main and one h1; browser title is Study log; document language is en.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: DOM has exactly one main and one h1; browser title is Study log; document language is en.

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Use the documented project case and state the boundary or invariant it exercises.

- **diagnose:** Seed this fault: Remove the lang attribute from html. Explain what the witness demonstrates: Inspect the root of the study page. Answer criterion: Correct: html declares lang=en. Mutant: The document language is unspecified.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Semantic study page

Use the supplied example as a syntax reference, then rebuild from a blank document. Add two h2 sections with text paragraphs.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Check the full milestone deliverable",
    "expected": "DOM has exactly one main and one h1; browser title is Study log; document language is en.",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 2. Text and navigation

**Unit ID:** `html-m02` · **Before this unit:** html-m01

Headings describe section hierarchy, while lists group related items. A meaningful link label explains its destination without surrounding context.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Heading hierarchy — read-and-retrieve

Read the assigned text/code. Write a minimal HTML syntax example for heading hierarchy from memory. Predict the first case before running anything, then record the parser/compiler result. Explain: Which observable requirement distinguishes a correct solution from one that only looks right?

**Exercise:** Syntax and prediction drill: write the smallest valid HTML construct for heading hierarchy, predict the result for the first case, then use the local diagnostic adapter when available. A missing adapter is not a learner failure.

**Written/code reading:** [The HTML Handbook – Learn HTML for Beginners](https://www.freecodecamp.org/news/the-html-handbook/) — THE DOCUMENT HEADING; The  link  tag; The heading tags; Lists; Other text tags; The  textarea  tag; Row headings. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Which observable requirement distinguishes a correct solution from one that only looks right?

**Answer check:** Six links have distinct meaningful labels; each destination opens locally; no heading level is skipped.

### 2. Lists and meaningful links — implement

Implement the stated behavior from a blank file in HTML. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Create three topic sections, each with a list of two local resource links. Preserve heading levels and working relative destinations.

**Implementation cases:**

```json
[
  {
    "id": "html-m02-l02-case-01",
    "scenario": "Inspect or execute the required exercise",
    "expected": "Six links have distinct meaningful labels; each destination opens locally; no heading level is skipped.",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to lists and meaningful links in HTML; the result must agree with the first implementation case.

### 3. Relative paths — debug-and-explain

Track regression exercise: Change one local link destination to missing.html. Witness: Follow that resource link. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: Change one local link destination to missing.html. Witness: Follow that resource link. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "relative-link",
  "mutation": "Change one local link destination to missing.html.",
  "witness": "Follow that resource link.",
  "expected": "The expected local resource opens.",
  "mutant_result": "The local destination does not exist.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Which named defect did the witness case expose, and why did the smallest repair restore the contract?

**Answer check:** The mutated rule conflicts with its witness case; repair changes that rule only and leaves other accepted cases passing. manual_review_required

### Mastery checkpoint (five questions, 20 points each)

- **explain:** Which observable requirement distinguishes a correct solution from one that only looks right? Answer criterion: Six links have distinct meaningful labels; each destination opens locally; no heading level is skipped.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: Six links have distinct meaningful labels; each destination opens locally; no heading level is skipped.

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Use the documented project case and state the boundary or invariant it exercises.

- **diagnose:** Seed this fault: Change one local link destination to missing.html. Explain what the witness demonstrates: Follow that resource link. Answer criterion: Correct: The expected local resource opens. Mutant: The local destination does not exist.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Resource directory

Create three topic sections, each with a list of two local resource links. Preserve heading levels and working relative destinations.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Check the full milestone deliverable",
    "expected": "Six links have distinct meaningful labels; each destination opens locally; no heading level is skipped.",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 3. Images and tabular data

**Unit ID:** `html-m03` · **Before this unit:** html-m02

Alternative text conveys an informative image’s purpose. A decorative image has empty alt text. Table headers identify relationships, not visual bolding.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Purpose-driven alternative text — read-and-retrieve

Read the assigned text/code. Write a minimal HTML syntax example for purpose-driven alternative text from memory. Predict the first case before running anything, then record the parser/compiler result. Explain: Which observable requirement distinguishes a correct solution from one that only looks right?

**Exercise:** Syntax and prediction drill: write the smallest valid HTML construct for purpose-driven alternative text, predict the result for the first case, then use the local diagnostic adapter when available. A missing adapter is not a learner failure.

**Written/code reading:** [The HTML Handbook – Learn HTML for Beginners](https://www.freecodecamp.org/news/the-html-handbook/) — The  table  tag; The table content; More tags to organize the table; Table caption; Responsive images using  srcset; Use  alt  attributes for images. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Which observable requirement distinguishes a correct solution from one that only looks right?

**Answer check:** Informative alt describes the image; decorative alt is empty; every table column has a header; caption names the data.

### 2. Decorative images — implement

Implement the stated behavior from a blank file in HTML. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Add one informative local image, one decorative image and a table of day/topic/minutes with caption and associated headers.

**Implementation cases:**

```json
[
  {
    "id": "html-m03-l02-case-01",
    "scenario": "Inspect or execute the required exercise",
    "expected": "Informative alt describes the image; decorative alt is empty; every table column has a header; caption names the data.",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to decorative images in HTML; the result must agree with the first implementation case.

### 3. Tables with captions and headers — debug-and-explain

Track regression exercise: Replace the minutes column th with td. Witness: Inspect the study-report header row. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: Replace the minutes column th with td. Witness: Inspect the study-report header row. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "table-headers",
  "mutation": "Replace the minutes column th with td.",
  "witness": "Inspect the study-report header row.",
  "expected": "Every data column has its associated header.",
  "mutant_result": "The minutes column has no semantic header.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Which named defect did the witness case expose, and why did the smallest repair restore the contract?

**Answer check:** The mutated rule conflicts with its witness case; repair changes that rule only and leaves other accepted cases passing. manual_review_required

### Mastery checkpoint (five questions, 20 points each)

- **explain:** Which observable requirement distinguishes a correct solution from one that only looks right? Answer criterion: Informative alt describes the image; decorative alt is empty; every table column has a header; caption names the data.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: Informative alt describes the image; decorative alt is empty; every table column has a header; caption names the data.

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Use the documented project case and state the boundary or invariant it exercises.

- **diagnose:** Seed this fault: Replace the minutes column th with td. Explain what the witness demonstrates: Inspect the study-report header row. Answer criterion: Correct: Every data column has its associated header. Mutant: The minutes column has no semantic header.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Accessible study report

Add one informative local image, one decorative image and a table of day/topic/minutes with caption and associated headers.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Check the full milestone deliverable",
    "expected": "Informative alt describes the image; decorative alt is empty; every table column has a header; caption names the data.",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 4. Forms and validation

**Unit ID:** `html-m04` · **Before this unit:** html-m03

A label’s for attribute must match a control ID. Related choices need a group name and legend. Client validation helps users but cannot validate data on a future server.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Labels and input types — read-and-retrieve

Read the assigned text/code. Write a minimal HTML syntax example for labels and input types from memory. Predict the first case before running anything, then record the parser/compiler result. Explain: Which observable requirement distinguishes a correct solution from one that only looks right?

**Exercise:** Syntax and prediction drill: write the smallest valid HTML construct for labels and input types, predict the result for the first case, then use the local diagnostic adapter when available. A missing adapter is not a learner failure.

**Written/code reading:** [The HTML Handbook – Learn HTML for Beginners](https://www.freecodecamp.org/news/the-html-handbook/) — The  input  tag; Hidden field; Form submit; Form validation; Set fields as required; Enforce a specific format; Other fields; aria-label. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Which observable requirement distinguishes a correct solution from one that only looks right?

**Answer check:** Keyboard reaches all controls; labels activate correct inputs; invalid email and minutes outside 5–120 are rejected by browser constraints.

### 2. Fieldsets and legends — implement

Implement the stated behavior from a blank file in HTML. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Build name/email/topic/minutes inputs with explicit labels, required fields, and a 5–120 minutes numeric constraint. No submission backend is required.

**Implementation cases:**

```json
[
  {
    "id": "html-m04-l02-case-01",
    "scenario": "Inspect or execute the required exercise",
    "expected": "Keyboard reaches all controls; labels activate correct inputs; invalid email and minutes outside 5–120 are rejected by browser constraints.",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to fieldsets and legends in HTML; the result must agree with the first implementation case.

### 3. Instructions and constraints — debug-and-explain

Track regression exercise: Change a label's for attribute to an ID that does not exist. Witness: Activate the label for the email input. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: Change a label's for attribute to an ID that does not exist. Witness: Activate the label for the email input. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "label-reference",
  "mutation": "Change a label's for attribute to an ID that does not exist.",
  "witness": "Activate the label for the email input.",
  "expected": "The email input receives focus.",
  "mutant_result": "No associated input receives focus.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Which named defect did the witness case expose, and why did the smallest repair restore the contract?

**Answer check:** The mutated rule conflicts with its witness case; repair changes that rule only and leaves other accepted cases passing. manual_review_required

### Mastery checkpoint (five questions, 20 points each)

- **explain:** Which observable requirement distinguishes a correct solution from one that only looks right? Answer criterion: Keyboard reaches all controls; labels activate correct inputs; invalid email and minutes outside 5–120 are rejected by browser constraints.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: Keyboard reaches all controls; labels activate correct inputs; invalid email and minutes outside 5–120 are rejected by browser constraints.

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Use the documented project case and state the boundary or invariant it exercises.

- **diagnose:** Seed this fault: Change a label's for attribute to an ID that does not exist. Explain what the witness demonstrates: Activate the label for the email input. Answer criterion: Correct: The email input receives focus. Mutant: No associated input receives focus.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Study preference form

Build name/email/topic/minutes inputs with explicit labels, required fields, and a 5–120 minutes numeric constraint. No submission backend is required.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Check the full milestone deliverable",
    "expected": "Keyboard reaches all controls; labels activate correct inputs; invalid email and minutes outside 5–120 are rejected by browser constraints.",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 5. Language-specific abstraction

**Unit ID:** `html-m05` · **Before this unit:** html-m04

Forms associate labels with controls; browser constraint validation is not server-side security.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Domain model — read-and-retrieve

Before coding Accessible form document, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant. Read the assigned explanation and connect each requirement to an observable check.

**Exercise:** Before coding Accessible form document, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant.

**Written/code reading:** [The HTML Handbook – Learn HTML for Beginners](https://www.freecodecamp.org/news/the-html-handbook/) — The  input  tag; Form submit; Form validation; Enforce a specific format; aria-label; aria-labelledby. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** What must remain true when this operation rejects invalid input?

**Answer check:** Previously accepted state stays valid and unchanged, unless a documented transaction/recovery contract explicitly specifies otherwise; the caller receives a useful failure outcome.

### 2. Valid state and invariants — implement

Implement the stated behavior from a blank file in HTML. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Implement the smallest valid operation for Accessible form document; then implement the rejected-input behavior before adding the remaining features. Required project contract: label each control; group related inputs; meaningful validation and error instructions.

**Implementation cases:**

```json
[
  {
    "id": "html-m05-l02-case-01",
    "scenario": "Activate every label",
    "expected": "Correct unique input receives focus",
    "method": "manual reproducible check"
  },
  {
    "id": "html-m05-l02-case-02",
    "scenario": "Use keyboard to complete form",
    "expected": "Every control reachable with meaningful instruction",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to valid state and invariants in HTML; the result must agree with the first implementation case.

### 3. Representation and API boundaries — debug-and-explain

Track regression exercise: Change a label's for attribute to an ID that does not exist. Witness: Activate the label for the email input. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: Change a label's for attribute to an ID that does not exist. Witness: Activate the label for the email input. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "label-reference",
  "mutation": "Change a label's for attribute to an ID that does not exist.",
  "witness": "Activate the label for the email input.",
  "expected": "The email input receives focus.",
  "mutant_result": "No associated input receives focus.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Which named defect did the witness case expose, and why did the smallest repair restore the contract?

**Answer check:** The mutated rule conflicts with its witness case; repair changes that rule only and leaves other accepted cases passing. manual_review_required

### Mastery checkpoint (five questions, 20 points each)

- **explain:** What must remain true when this operation rejects invalid input? Answer criterion: Previously accepted state stays valid and unchanged, unless a documented transaction/recovery contract explicitly specifies otherwise; the caller receives a useful failure outcome.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: Correct unique input receives focus

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Every control reachable with meaningful instruction

- **diagnose:** Seed this fault: Change a label's for attribute to an ID that does not exist. Explain what the witness demonstrates: Activate the label for the email input. Answer criterion: Correct: The email input receives focus. Mutant: No associated input receives focus.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Accessible form document

label each control; group related inputs; meaningful validation and error instructions. Implement each semicolon-separated requirement, not only the project name.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Activate every label",
    "expected": "Correct unique input receives focus",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Use keyboard to complete form",
    "expected": "Every control reachable with meaningful instruction",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Submit invalid email/minutes",
    "expected": "Browser constraints reject invalid values; no backend falsely implied",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 6. Inputs, outputs and boundaries

**Unit ID:** `html-m06` · **Before this unit:** html-m05

Use local images/text and relative paths; no network embeds or tracking.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Fixture parsing or domain inputs — read-and-retrieve

Before coding Linked document collection, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant. Read the assigned explanation and connect each requirement to an observable check.

**Exercise:** Before coding Linked document collection, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant.

**Written/code reading:** [The HTML Handbook – Learn HTML for Beginners](https://www.freecodecamp.org/news/the-html-handbook/) — The  link  tag; URL; Responsive images using  srcset; Use  alt  attributes for images. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** What must remain true when this operation rejects invalid input?

**Answer check:** Previously accepted state stays valid and unchanged, unless a documented transaction/recovery contract explicitly specifies otherwise; the caller receives a useful failure outcome.

### 2. Validation and failure outcomes — implement

Implement the stated behavior from a blank file in HTML. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Implement the smallest valid operation for Linked document collection; then implement the rejected-input behavior before adding the remaining features. Required project contract: relative links; local assets with useful alt text; no broken navigation or heading hierarchy.

**Implementation cases:**

```json
[
  {
    "id": "html-m06-l02-case-01",
    "scenario": "Navigate the deliverable using keyboard",
    "expected": "Meaningful controls reachable; focus visible",
    "method": "manual reproducible check"
  },
  {
    "id": "html-m06-l02-case-02",
    "scenario": "Inspect every requirement in the project brief",
    "expected": "Every required structure/style behavior demonstrated",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to validation and failure outcomes in HTML; the result must agree with the first implementation case.

### 3. Safe local I/O or domain integration — debug-and-explain

Track regression exercise: Change a label's for attribute to an ID that does not exist. Witness: Activate the label for the email input. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: Change a label's for attribute to an ID that does not exist. Witness: Activate the label for the email input. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "label-reference",
  "mutation": "Change a label's for attribute to an ID that does not exist.",
  "witness": "Activate the label for the email input.",
  "expected": "The email input receives focus.",
  "mutant_result": "No associated input receives focus.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Which named defect did the witness case expose, and why did the smallest repair restore the contract?

**Answer check:** The mutated rule conflicts with its witness case; repair changes that rule only and leaves other accepted cases passing. manual_review_required

### Mastery checkpoint (five questions, 20 points each)

- **explain:** What must remain true when this operation rejects invalid input? Answer criterion: Previously accepted state stays valid and unchanged, unless a documented transaction/recovery contract explicitly specifies otherwise; the caller receives a useful failure outcome.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: Meaningful controls reachable; focus visible

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Every required structure/style behavior demonstrated

- **diagnose:** Seed this fault: Change a label's for attribute to an ID that does not exist. Explain what the witness demonstrates: Activate the label for the email input. Answer criterion: Correct: The email input receives focus. Mutant: No associated input receives focus.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Linked document collection

relative links; local assets with useful alt text; no broken navigation or heading hierarchy. Implement each semicolon-separated requirement, not only the project name.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Navigate the deliverable using keyboard",
    "expected": "Meaningful controls reachable; focus visible",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Inspect every requirement in the project brief",
    "expected": "Every required structure/style behavior demonstrated",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Use relative/local assets or long text fixture",
    "expected": "No broken local links or clipped content",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 7. Testing, debugging and reliability

**Unit ID:** `html-m07` · **Before this unit:** html-m06

Tests are examples of the contract, not proofs of all behavior. Separate expected results from observed results. A failure should identify the smallest reproducible input; never weaken a contract to make a faulty program pass.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Example-based checks — read-and-retrieve

Before coding Regression and repair lab, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant. Read the assigned explanation and connect each requirement to an observable check.

**Exercise:** Before coding Regression and repair lab, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant.

**Written/code reading:** [The HTML Handbook – Learn HTML for Beginners](https://www.freecodecamp.org/news/the-html-handbook/) — Form validation; Use semantic HTML. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** What must remain true when this operation rejects invalid input?

**Answer check:** Previously accepted state stays valid and unchanged, unless a documented transaction/recovery contract explicitly specifies otherwise; the caller receives a useful failure outcome.

### 2. Boundary/failure regression — implement

Implement the stated behavior from a blank file in HTML. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Implement the smallest valid operation for Regression and repair lab; then implement the rejected-input behavior before adding the remaining features. Required project contract: Revisit Accessible form document and Linked document collection. Write reproducible checks for a normal case, boundary case and rejected case. Introduce one defect, prove a check detects it, repair it and add a regression check. Document the expected result rather than only reporting that a command exited..

**Implementation cases:**

```json
[
  {
    "id": "html-m07-l02-case-01",
    "scenario": "Activate every label",
    "expected": "Correct unique input receives focus",
    "method": "manual reproducible check"
  },
  {
    "id": "html-m07-l02-case-02",
    "scenario": "Use keyboard to complete form",
    "expected": "Every control reachable with meaningful instruction",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to boundary/failure regression in HTML; the result must agree with the first implementation case.

### 3. Reproducibility and explanatory review — debug-and-explain

Track regression exercise: Change a label's for attribute to an ID that does not exist. Witness: Activate the label for the email input. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: Change a label's for attribute to an ID that does not exist. Witness: Activate the label for the email input. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "label-reference",
  "mutation": "Change a label's for attribute to an ID that does not exist.",
  "witness": "Activate the label for the email input.",
  "expected": "The email input receives focus.",
  "mutant_result": "No associated input receives focus.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Which named defect did the witness case expose, and why did the smallest repair restore the contract?

**Answer check:** The mutated rule conflicts with its witness case; repair changes that rule only and leaves other accepted cases passing. manual_review_required

### Mastery checkpoint (five questions, 20 points each)

- **explain:** What must remain true when this operation rejects invalid input? Answer criterion: Previously accepted state stays valid and unchanged, unless a documented transaction/recovery contract explicitly specifies otherwise; the caller receives a useful failure outcome.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: Correct unique input receives focus

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Every control reachable with meaningful instruction

- **diagnose:** Seed this fault: Change a label's for attribute to an ID that does not exist. Explain what the witness demonstrates: Activate the label for the email input. Answer criterion: Correct: The email input receives focus. Mutant: No associated input receives focus.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Regression and repair lab

Revisit Accessible form document and Linked document collection. Write reproducible checks for a normal case, boundary case and rejected case. Introduce one defect, prove a check detects it, repair it and add a regression check. Document the expected result rather than only reporting that a command exited.. Implement each semicolon-separated requirement, not only the project name.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Activate every label",
    "expected": "Correct unique input receives focus",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Use keyboard to complete form",
    "expected": "Every control reachable with meaningful instruction",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Submit invalid email/minutes",
    "expected": "Browser constraints reject invalid values; no backend falsely implied",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Navigate the deliverable using keyboard",
    "expected": "Meaningful controls reachable; focus visible",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Inspect every requirement in the project brief",
    "expected": "Every required structure/style behavior demonstrated",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Use relative/local assets or long text fixture",
    "expected": "No broken local links or clipped content",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Introduce and repair a deliberate defect",
    "expected": "At least one regression check fails before repair and passes afterward; expected contract is unchanged",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 8. Independent capstone

**Unit ID:** `html-m08` · **Before this unit:** html-m07

Start from a blank project, write the accepted input grammar and domain rules first, then implement one verified behavior at a time. Reuse your own earlier components only when their contracts fit. Record the toolchain and every assumption; no production deployment is required.

**Reading coverage:** Original activity/teaching note; no matching external topic claimed. Consult broader source only as optional reference.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Plan and decompose — read-and-retrieve

Before coding Semantic learning resource site, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant. Read the assigned explanation and connect each requirement to an observable check.

**Exercise:** Before coding Semantic learning resource site, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant.

**Retrieval:** What must remain true when this operation rejects invalid input?

**Answer check:** Previously accepted state stays valid and unchanged, unless a documented transaction/recovery contract explicitly specifies otherwise; the caller receives a useful failure outcome.

### 2. Build and verify — implement

Implement the stated behavior from a blank file in HTML. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Implement the smallest valid operation for Semantic learning resource site; then implement the rejected-input behavior before adding the remaining features. Required project contract: three linked local pages; navigable headings; accessible form markup; no required script, embed or CSS.

**Implementation cases:**

```json
[
  {
    "id": "html-m08-l02-case-01",
    "scenario": "Navigate the deliverable using keyboard",
    "expected": "Meaningful controls reachable; focus visible",
    "method": "manual reproducible check"
  },
  {
    "id": "html-m08-l02-case-02",
    "scenario": "Inspect every requirement in the project brief",
    "expected": "Every required structure/style behavior demonstrated",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to build and verify in HTML; the result must agree with the first implementation case.

### 3. Explain and deliver — debug-and-explain

Track regression exercise: Change a label's for attribute to an ID that does not exist. Witness: Activate the label for the email input. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: Change a label's for attribute to an ID that does not exist. Witness: Activate the label for the email input. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "label-reference",
  "mutation": "Change a label's for attribute to an ID that does not exist.",
  "witness": "Activate the label for the email input.",
  "expected": "The email input receives focus.",
  "mutant_result": "No associated input receives focus.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Which named defect did the witness case expose, and why did the smallest repair restore the contract?

**Answer check:** The mutated rule conflicts with its witness case; repair changes that rule only and leaves other accepted cases passing. manual_review_required

### Mastery checkpoint (five questions, 20 points each)

- **explain:** What must remain true when this operation rejects invalid input? Answer criterion: Previously accepted state stays valid and unchanged, unless a documented transaction/recovery contract explicitly specifies otherwise; the caller receives a useful failure outcome.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: Meaningful controls reachable; focus visible

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Every required structure/style behavior demonstrated

- **diagnose:** Seed this fault: Change a label's for attribute to an ID that does not exist. Explain what the witness demonstrates: Activate the label for the email input. Answer criterion: Correct: The email input receives focus. Mutant: No associated input receives focus.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Semantic learning resource site

three linked local pages; navigable headings; accessible form markup; no required script, embed or CSS. Implement each semicolon-separated requirement, not only the project name.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Navigate the deliverable using keyboard",
    "expected": "Meaningful controls reachable; focus visible",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Inspect every requirement in the project brief",
    "expected": "Every required structure/style behavior demonstrated",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Use relative/local assets or long text fixture",
    "expected": "No broken local links or clipped content",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## Optional portfolio projects

These three projects are cross-language transfer challenges. Each course gets its own implementation task and stable case IDs; they are not required to unlock course completion. Structured case plans use the checker protocol, but behavioral execution still requires the isolated runner.

### Linked resource handbook

Build three local HTML pages with a shared navigation list, one main/h1 per page, meaningful headings, working relative links, and informative/empty decorative alt text as appropriate.

**Language focus:** Forms associate labels with controls; browser constraint validation is not server-side security.

**Runner contract:** `browser_fixture_v1` — Serve only the supplied local fixture in an isolated headless browser; assert DOM/accessibility properties, not pixel identity.

**Cases:**

```json
[
  {
    "scenario": "Follow each navigation link using only the keyboard",
    "expected": "Each destination exists; the page title and h1 identify the selected topic.",
    "oracle_kind": "manual_track_fixture"
  },
  {
    "scenario": "Inspect the document tree",
    "expected": "Every page has a declared language, one main, one h1, and sequential section headings.",
    "oracle_kind": "manual_track_fixture"
  }
]
```

### Accessible study preference form

Build a form with name/email and minutes fields, associated labels, a fieldset/legend for topic choices, required fields, and numeric minutes between 5 and 120. No JavaScript or backend is required.

**Language focus:** Forms associate labels with controls; browser constraint validation is not server-side security.

**Runner contract:** `browser_fixture_v1` — Serve only the supplied local fixture in an isolated headless browser; assert DOM/accessibility properties, not pixel identity.

**Cases:**

```json
[
  {
    "scenario": "Activate every label and navigate controls with Tab",
    "expected": "Each label focuses its own control; all controls are reachable.",
    "oracle_kind": "manual_track_fixture"
  },
  {
    "scenario": "Enter invalid email or minutes 4/121",
    "expected": "Native browser constraint validation rejects the values; 5 and 120 are valid.",
    "oracle_kind": "manual_track_fixture"
  }
]
```

### Semantic progress report

Create a local table of day/topic/minutes with caption, column headers, and a separate ordered list of next actions. Explain which markup conveys each relationship.

**Language focus:** Forms associate labels with controls; browser constraint validation is not server-side security.

**Runner contract:** `browser_fixture_v1` — Serve only the supplied local fixture in an isolated headless browser; assert DOM/accessibility properties, not pixel identity.

**Cases:**

```json
[
  {
    "scenario": "Inspect table relationships",
    "expected": "Caption names the table; th/scope associates every column with a header.",
    "oracle_kind": "manual_track_fixture"
  },
  {
    "scenario": "Read the page without CSS",
    "expected": "Content order and relationships remain understandable.",
    "oracle_kind": "manual_track_fixture"
  }
]
```

## Final course completion

Pass all eight projects, explain an independent change and complete final retrieval review. This is an internal course-completion record, not MIT credit or a freeCodeCamp certification. Optional framework/domain expansions do not silently become required.
