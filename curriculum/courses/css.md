# CSS

**Category:** style · **Sequence:** 8 milestones · **Level:** foundations to applied capstone

**Toolchain target:** Current browser

**Preparation:** HTML fundamentals or bridge

**Source coverage:** Substantive written course/handbook anchors verified. Modern extensions and exact lesson-to-reading mapping still need editorial review; this is not a provider-authored certification.

> CSS is a style language; accessibility and responsive behavior are observable requirements, not screenshots alone.

> Content status: 8 required milestone projects plus 3 optional portfolio projects. The checker provides source diagnostics, structured test plans and a CI-tested isolated Python/JavaScript runner. Other runtime adapters remain incomplete.

## Getting started

Choose this language independently. Work in milestone order. Complete three distinct lesson sessions and the required project before attempting the next milestone. Finish optional portfolio projects after the capstone for additional transfer practice. See [progression rules](<../DESIGN.md>) and [bridges](<../BRIDGES.md>).

## Written sources

**Checker coverage for this track:** source diagnostics: adapter_required; behavior: adapter_required. No track is fully automated yet.

- [The CSS Handbook: A Handy Guide to CSS for Developers](https://www.freecodecamp.org/news/the-css-handbook-a-handy-guide-to-css-for-developers-b56695917d11/) — freeCodeCamp. HTTP200; inspected written article headings, prose, and code blocks; no video resource included.

- [Responsive Web Design: CSS](https://www.freecodecamp.org/learn/responsive-web-design-v9/) — freeCodeCamp. Official README identifies interactive lessons/workshops/labs/reviews/quizzes. Inspected source index and one Markdown instructional challenge; source-index validation, not a live runtime test or full challenge inventory.

## Original first example

```css
/* Apply to the supplied semantic HTML fixture. */
* { box-sizing: border-box; }
main { max-width: 60rem; margin-inline: auto; padding: 1rem; }
a:focus-visible { outline: 3px solid currentColor; outline-offset: 3px; }
```

Predict the result before running. For arithmetic examples the computed numeric value is **2250**; whitespace/presentation may differ by runtime. Change the quantity to 0 and then 4; explain the new result. HTML/CSS examples are inspected in the browser rather than treated as numeric programs.

## Syntax reference

Selectors choose elements; declarations set properties. Cascade, specificity and source order determine the winner. Focus must survive reset rules.

These fragments need the language context stated above; they are a reference across milestones, not all prerequisites for the first lesson. Reconstruct each relevant construct from memory during its unit.

**Bindings / domain structure:**

```css
* { box-sizing: border-box; }
main { max-width: 60rem; margin-inline: auto; }
```

**Control / procedure or composition:**

```css
.cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 16rem), 1fr)); }
```

**Collections / domain data:**

```css
a:focus-visible { outline: 3px solid currentColor; outline-offset: 3px; }
```

## 1. Cascade and selectors

**Unit ID:** `css-m01` · **Before this unit:** preparation bridge only

Several declarations can target one element. Determine the winning rule from cascade origin/layer/importance, specificity and order rather than scattering !important.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Selectors — read-and-retrieve

Read the assigned text/code. Write a minimal CSS syntax example for selectors from memory. Predict the first case before running anything, then record the parser/compiler result. Explain: Which observable requirement distinguishes a correct solution from one that only looks right?

**Exercise:** Syntax and prediction drill: write the smallest valid CSS construct for selectors, predict the result for the first case, then use the local diagnostic adapter when available. A missing adapter is not a learner failure.

**Written/code reading:** [The CSS Handbook: A Handy Guide to CSS for Developers](https://www.freecodecamp.org/news/the-css-handbook-a-handy-guide-to-css-for-developers-b56695917d11/) — SELECTORS; CASCADE; SPECIFICITY; INHERITANCE; ATTRIBUTE SELECTORS. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Written/code reading:** [Responsive Web Design: CSS](https://www.freecodecamp.org/learn/responsive-web-design-v9/) — Use Attribute Selectors to Style Elements. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Which observable requirement distinguishes a correct solution from one that only looks right?

**Answer check:** Text remains readable at 200% zoom; no !important needed; explain the winning declaration for two conflicting selectors.

### 2. Cascade and inheritance — implement

Implement the stated behavior from a blank file in CSS. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Style supplied semantic markup with type/class selectors; set readable body text and section spacing without changing HTML meaning.

**Implementation cases:**

```json
[
  {
    "id": "css-m01-l02-case-01",
    "scenario": "Inspect or execute the required exercise",
    "expected": "Text remains readable at 200% zoom; no !important needed; explain the winning declaration for two conflicting selectors.",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to cascade and inheritance in CSS; the result must agree with the first implementation case.

### 3. Specificity and source order — debug-and-explain

Track regression exercise: The contract requires blue paragraphs. Append p{color:red} after p{color:blue} with equal origin/layer/specificity. Witness: Compute the color, then repair the unintended override. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: The contract requires blue paragraphs. Append p{color:red} after p{color:blue} with equal origin/layer/specificity. Witness: Compute the color, then repair the unintended override. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "source-order",
  "mutation": "The contract requires blue paragraphs. Append p{color:red} after p{color:blue} with equal origin/layer/specificity.",
  "witness": "Compute the color, then repair the unintended override.",
  "expected": "The final winning declaration makes the paragraph blue.",
  "mutant_result": "The seeded later red rule wins, violating the blue contract.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Why does the named source-order defect violate its contract?

**Answer check:** Expected: The final winning declaration makes the paragraph blue. Seeded faulty behavior: The seeded later red rule wins, violating the blue contract.

### Mastery checkpoint (five questions, 20 points each)

- **explain:** Which observable requirement distinguishes a correct solution from one that only looks right? Answer criterion: Text remains readable at 200% zoom; no !important needed; explain the winning declaration for two conflicting selectors.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: Text remains readable at 200% zoom; no !important needed; explain the winning declaration for two conflicting selectors.

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Use the documented project case and state the boundary or invariant it exercises.

- **diagnose:** Seed this fault: The contract requires blue paragraphs. Append p{color:red} after p{color:blue} with equal origin/layer/specificity. Explain what the witness demonstrates: Compute the color, then repair the unintended override. Answer criterion: Correct: The final winning declaration makes the paragraph blue. Mutant: The seeded later red rule wins, violating the blue contract.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Readable study page

Style supplied semantic markup with type/class selectors; set readable body text and section spacing without changing HTML meaning.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Check the full milestone deliverable",
    "expected": "Text remains readable at 200% zoom; no !important needed; explain the winning declaration for two conflicting selectors.",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 2. Boxes and sizing

**Unit ID:** `css-m02` · **Before this unit:** css-m01

A box includes content, padding, border and margins. border-box changes width accounting. Let content grow rather than assigning fixed heights to text containers.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Box model — read-and-retrieve

Read the assigned text/code. Write a minimal CSS syntax example for box model from memory. Predict the first case before running anything, then record the parser/compiler result. Explain: Which observable requirement distinguishes a correct solution from one that only looks right?

**Exercise:** Syntax and prediction drill: write the smallest valid CSS construct for box model, predict the result for the first case, then use the local diagnostic adapter when available. A missing adapter is not a learner failure.

**Written/code reading:** [The CSS Handbook: A Handy Guide to CSS for Developers](https://www.freecodecamp.org/news/the-css-handbook-a-handy-guide-to-css-for-developers-b56695917d11/) — BOX MODEL; BOX SIZING. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Which observable requirement distinguishes a correct solution from one that only looks right?

**Answer check:** No clipped text or horizontal page scroll at 320px; a 200-character label wraps; padding does not unexpectedly exceed declared width.

### 2. border-box — implement

Implement the stated behavior from a blank file in CSS. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Style three cards with padding, borders and long content. Use a max-width container and preserve complete text.

**Implementation cases:**

```json
[
  {
    "id": "css-m02-l02-case-01",
    "scenario": "Inspect or execute the required exercise",
    "expected": "No clipped text or horizontal page scroll at 320px; a 200-character label wraps; padding does not unexpectedly exceed declared width.",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to border-box in CSS; the result must agree with the first implementation case.

### 3. Intrinsic sizing and overflow — debug-and-explain

Track regression exercise: Give a text card height:20px and overflow:hidden. Witness: Render the card with a 200-character label at 320px width. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: Give a text card height:20px and overflow:hidden. Witness: Render the card with a 200-character label at 320px width. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "fixed-height-clipping",
  "mutation": "Give a text card height:20px and overflow:hidden.",
  "witness": "Render the card with a 200-character label at 320px width.",
  "expected": "All text remains available without clipping.",
  "mutant_result": "Text is clipped.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Why does the named fixed-height-clipping defect violate its contract?

**Answer check:** Expected: All text remains available without clipping. Seeded faulty behavior: Text is clipped.

### Mastery checkpoint (five questions, 20 points each)

- **explain:** Which observable requirement distinguishes a correct solution from one that only looks right? Answer criterion: No clipped text or horizontal page scroll at 320px; a 200-character label wraps; padding does not unexpectedly exceed declared width.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: No clipped text or horizontal page scroll at 320px; a 200-character label wraps; padding does not unexpectedly exceed declared width.

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Use the documented project case and state the boundary or invariant it exercises.

- **diagnose:** Seed this fault: Give a text card height:20px and overflow:hidden. Explain what the witness demonstrates: Render the card with a 200-character label at 320px width. Answer criterion: Correct: All text remains available without clipping. Mutant: Text is clipped.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Flexible resource cards

Style three cards with padding, borders and long content. Use a max-width container and preserve complete text.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Check the full milestone deliverable",
    "expected": "No clipped text or horizontal page scroll at 320px; a 200-character label wraps; padding does not unexpectedly exceed declared width.",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 3. Responsive layout

**Unit ID:** `css-m03` · **Before this unit:** css-m02

Flexbox aligns a sequence on one main axis; grid organizes two-dimensional tracks. Select breakpoints based on content failure, not assumed device models.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Flexbox — read-and-retrieve

Read the assigned text/code. Write a minimal CSS syntax example for flexbox from memory. Predict the first case before running anything, then record the parser/compiler result. Explain: Which observable requirement distinguishes a correct solution from one that only looks right?

**Exercise:** Syntax and prediction drill: write the smallest valid CSS construct for flexbox, predict the result for the first case, then use the local diagnostic adapter when available. A missing adapter is not a learner failure.

**Written/code reading:** [The CSS Handbook: A Handy Guide to CSS for Developers](https://www.freecodecamp.org/news/the-css-handbook-a-handy-guide-to-css-for-developers-b56695917d11/) — CSS GRID; More grid configuration; FLEXBOX; Enable Flexbox; MEDIA QUERIES AND RESPONSIVE DESIGN. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Which observable requirement distinguishes a correct solution from one that only looks right?

**Answer check:** At 320px/768px/1280px cards fit; source order remains reading order; no fixed height clips descriptions.

### 2. Grid — implement

Implement the stated behavior from a blank file in CSS. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Make a 1-column narrow, 2-column medium and 3-column wide directory using intrinsic sizes. Keep DOM reading order logical.

**Implementation cases:**

```json
[
  {
    "id": "css-m03-l02-case-01",
    "scenario": "Inspect or execute the required exercise",
    "expected": "At 320px/768px/1280px cards fit; source order remains reading order; no fixed height clips descriptions.",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to grid in CSS; the result must agree with the first implementation case.

### 3. Media queries and reflow — debug-and-explain

Track regression exercise: Use three fixed300px columns at a320px viewport. Witness: Render the three-card directory at320px. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: Use three fixed300px columns at a320px viewport. Witness: Render the three-card directory at320px. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "fixed-grid",
  "mutation": "Use three fixed300px columns at a320px viewport.",
  "witness": "Render the three-card directory at320px.",
  "expected": "Cards fit without page overflow.",
  "mutant_result": "The fixed columns overflow the page.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Why does the named fixed-grid defect violate its contract?

**Answer check:** Expected: Cards fit without page overflow. Seeded faulty behavior: The fixed columns overflow the page.

### Mastery checkpoint (five questions, 20 points each)

- **explain:** Which observable requirement distinguishes a correct solution from one that only looks right? Answer criterion: At 320px/768px/1280px cards fit; source order remains reading order; no fixed height clips descriptions.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: At 320px/768px/1280px cards fit; source order remains reading order; no fixed height clips descriptions.

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Use the documented project case and state the boundary or invariant it exercises.

- **diagnose:** Seed this fault: Use three fixed300px columns at a320px viewport. Explain what the witness demonstrates: Render the three-card directory at320px. Answer criterion: Correct: Cards fit without page overflow. Mutant: The fixed columns overflow the page.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Responsive lesson directory

Make a 1-column narrow, 2-column medium and 3-column wide directory using intrinsic sizes. Keep DOM reading order logical.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Check the full milestone deliverable",
    "expected": "At 320px/768px/1280px cards fit; source order remains reading order; no fixed height clips descriptions.",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 4. Tokens and interaction

**Unit ID:** `css-m04` · **Before this unit:** css-m03

Custom properties centralize design values. Focus is not identical to hover; keyboard users need a visible indicator that is not removed by reset styles.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Custom properties — read-and-retrieve

Read the assigned text/code. Write a minimal CSS syntax example for custom properties from memory. Predict the first case before running anything, then record the parser/compiler result. Explain: Which observable requirement distinguishes a correct solution from one that only looks right?

**Exercise:** Syntax and prediction drill: write the smallest valid CSS construct for custom properties, predict the result for the first case, then use the local diagnostic adapter when available. A missing adapter is not a learner failure.

**Written/code reading:** [The CSS Handbook: A Handy Guide to CSS for Developers](https://www.freecodecamp.org/news/the-css-handbook-a-handy-guide-to-css-for-developers-b56695917d11/) — PSEUDO-CLASSES; PSEUDO-ELEMENTS; COLORS; CUSTOM PROPERTIES. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Which observable requirement distinguishes a correct solution from one that only looks right?

**Answer check:** Keyboard focus always visible; hover is not the only signal; normal text contrast meets 4.5:1 and large text 3:1.

### 2. Pseudo-classes — implement

Implement the stated behavior from a blank file in CSS. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Create text/space/color tokens and link/button states for normal, hover, focus-visible and disabled states.

**Implementation cases:**

```json
[
  {
    "id": "css-m04-l02-case-01",
    "scenario": "Inspect or execute the required exercise",
    "expected": "Keyboard focus always visible; hover is not the only signal; normal text contrast meets 4.5:1 and large text 3:1.",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to pseudo-classes in CSS; the result must agree with the first implementation case.

### 3. Visible focus and contrast — debug-and-explain

Track regression exercise: Remove outline without an equivalent focus-visible indicator. Witness: Tab to the component link. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: Remove outline without an equivalent focus-visible indicator. Witness: Tab to the component link. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "hidden-focus",
  "mutation": "Remove outline without an equivalent focus-visible indicator.",
  "witness": "Tab to the component link.",
  "expected": "Keyboard focus has a visible indicator.",
  "mutant_result": "Focus location cannot be seen.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Why does the named hidden-focus defect violate its contract?

**Answer check:** Expected: Keyboard focus has a visible indicator. Seeded faulty behavior: Focus location cannot be seen.

### Mastery checkpoint (five questions, 20 points each)

- **explain:** Which observable requirement distinguishes a correct solution from one that only looks right? Answer criterion: Keyboard focus always visible; hover is not the only signal; normal text contrast meets 4.5:1 and large text 3:1.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: Keyboard focus always visible; hover is not the only signal; normal text contrast meets 4.5:1 and large text 3:1.

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Use the documented project case and state the boundary or invariant it exercises.

- **diagnose:** Seed this fault: Remove outline without an equivalent focus-visible indicator. Explain what the witness demonstrates: Tab to the component link. Answer criterion: Correct: Keyboard focus has a visible indicator. Mutant: Focus location cannot be seen.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Accessible component theme

Create text/space/color tokens and link/button states for normal, hover, focus-visible and disabled states.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Check the full milestone deliverable",
    "expected": "Keyboard focus always visible; hover is not the only signal; normal text contrast meets 4.5:1 and large text 3:1.",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 5. Language-specific abstraction

**Unit ID:** `css-m05` · **Before this unit:** css-m04

Flexbox and grid express layout constraints; responsiveness is not a pile of fixed pixel positions.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Layout and cascade requirements — read-and-retrieve

Before coding Responsive component system, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant. Read the assigned explanation and connect each requirement to an observable check.

**Exercise:** Before coding Responsive component system, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant.

**Written/code reading:** [The CSS Handbook: A Handy Guide to CSS for Developers](https://www.freecodecamp.org/news/the-css-handbook-a-handy-guide-to-css-for-developers-b56695917d11/) — CUSTOM PROPERTIES; CSS GRID; More grid configuration; FLEXBOX; Enable Flexbox. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Which project invariant must hold before and after this operation, and which case demonstrates it?

**Answer check:** Name a requirement from this project brief, its preconditions, and the corresponding normal/rejected observation; do not invent a new rule.

### 2. Reflow, focus and state visibility — implement

Implement the stated behavior from a blank file in CSS. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Implement the smallest valid operation for Responsive component system; then implement the rejected-input behavior before adding the remaining features. Required project contract: flex/grid with intrinsic sizing; custom properties; no text clipping at narrow widths.

**Implementation cases:**

```json
[
  {
    "id": "css-m05-l02-case-01",
    "scenario": "Use 320px,768px,1280px with long labels",
    "expected": "Cards fit and text does not clip",
    "method": "manual reproducible check"
  },
  {
    "id": "css-m05-l02-case-02",
    "scenario": "Zoom200% and tab through components",
    "expected": "Content reflows and focus remains visible",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which observable native-domain requirement is implemented here, and how does this track express it?

**Answer check:** Flexbox and grid express layout constraints; responsiveness is not a pile of fixed pixel positions.

### 3. Browser fixture comparison — debug-and-explain

Track regression exercise: Hard-code one card border color instead of using the documented --border token. Witness: Change --border in the root theme. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: Hard-code one card border color instead of using the documented --border token. Witness: Change --border in the root theme. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "token-bypass",
  "mutation": "Hard-code one card border color instead of using the documented --border token.",
  "witness": "Change --border in the root theme.",
  "expected": "Every intended card border updates consistently.",
  "mutant_result": "The hard-coded card keeps its old color.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Why does the named token-bypass defect violate its contract?

**Answer check:** Expected: Every intended card border updates consistently. Seeded faulty behavior: The hard-coded card keeps its old color.

### Mastery checkpoint (five questions, 20 points each)

- **explain:** Name a native-domain requirement from this project, the relevant language construct, and its witness. Answer criterion: Flexbox and grid express layout constraints; responsiveness is not a pile of fixed pixel positions.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: Cards fit and text does not clip

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Content reflows and focus remains visible

- **diagnose:** Seed this fault: Hard-code one card border color instead of using the documented --border token. Explain what the witness demonstrates: Change --border in the root theme. Answer criterion: Correct: Every intended card border updates consistently. Mutant: The hard-coded card keeps its old color.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Responsive component system

flex/grid with intrinsic sizing; custom properties; no text clipping at narrow widths. Implement each semicolon-separated requirement, not only the project name.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Use 320px,768px,1280px with long labels",
    "expected": "Cards fit and text does not clip",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Zoom200% and tab through components",
    "expected": "Content reflows and focus remains visible",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Change one custom property",
    "expected": "All dependent intended components update consistently",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 6. Inputs, outputs and boundaries

**Unit ID:** `css-m06` · **Before this unit:** css-m05

Use local HTML fixtures and stylesheets; reduced motion and keyboard focus remain visible.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Layout and cascade requirements — read-and-retrieve

Before coding Accessible state styling, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant. Read the assigned explanation and connect each requirement to an observable check.

**Exercise:** Before coding Accessible state styling, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant.

**Written/code reading:** [The CSS Handbook: A Handy Guide to CSS for Developers](https://www.freecodecamp.org/news/the-css-handbook-a-handy-guide-to-css-for-developers-b56695917d11/) — PSEUDO-CLASSES; PSEUDO-ELEMENTS; TRANSITIONS; ANIMATIONS. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Which project invariant must hold before and after this operation, and which case demonstrates it?

**Answer check:** Name a requirement from this project brief, its preconditions, and the corresponding normal/rejected observation; do not invent a new rule.

### 2. Reflow, focus and state visibility — implement

Implement the stated behavior from a blank file in CSS. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Implement the smallest valid operation for Accessible state styling; then implement the rejected-input behavior before adding the remaining features. Required project contract: visible focus; hover not sole state signal; reduced-motion support and adequate contrast.

**Implementation cases:**

```json
[
  {
    "id": "css-m06-l02-case-01",
    "scenario": "Navigate the deliverable using keyboard",
    "expected": "Meaningful controls reachable; focus visible",
    "method": "manual reproducible check"
  },
  {
    "id": "css-m06-l02-case-02",
    "scenario": "Inspect every requirement in the project brief",
    "expected": "Every required structure/style behavior demonstrated",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which observable native-domain requirement is implemented here, and how does this track express it?

**Answer check:** Use local HTML fixtures and stylesheets; reduced motion and keyboard focus remain visible.

### 3. Browser fixture comparison — debug-and-explain

Track regression exercise: Keep a nonessential infinite animation active in prefers-reduced-motion:reduce. Witness: Enable reduced motion. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: Keep a nonessential infinite animation active in prefers-reduced-motion:reduce. Witness: Enable reduced motion. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "reduced-motion",
  "mutation": "Keep a nonessential infinite animation active in prefers-reduced-motion:reduce.",
  "witness": "Enable reduced motion.",
  "expected": "Nonessential animation stops while content remains available.",
  "mutant_result": "The animation continues.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Why does the named reduced-motion defect violate its contract?

**Answer check:** Expected: Nonessential animation stops while content remains available. Seeded faulty behavior: The animation continues.

### Mastery checkpoint (five questions, 20 points each)

- **explain:** Name a native-domain requirement from this project, the relevant language construct, and its witness. Answer criterion: Use local HTML fixtures and stylesheets; reduced motion and keyboard focus remain visible.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: Meaningful controls reachable; focus visible

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Every required structure/style behavior demonstrated

- **diagnose:** Seed this fault: Keep a nonessential infinite animation active in prefers-reduced-motion:reduce. Explain what the witness demonstrates: Enable reduced motion. Answer criterion: Correct: Nonessential animation stops while content remains available. Mutant: The animation continues.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Accessible state styling

visible focus; hover not sole state signal; reduced-motion support and adequate contrast. Implement each semicolon-separated requirement, not only the project name.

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

**Unit ID:** `css-m07` · **Before this unit:** css-m06

Tests are examples of the contract, not proofs of all behavior. Separate expected results from observed results. A failure should identify the smallest reproducible input; never weaken a contract to make a faulty program pass.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Layout and cascade requirements — read-and-retrieve

Before coding Regression and repair lab, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant. Read the assigned explanation and connect each requirement to an observable check.

**Exercise:** Before coding Regression and repair lab, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant.

**Written/code reading:** [The CSS Handbook: A Handy Guide to CSS for Developers](https://www.freecodecamp.org/news/the-css-handbook-a-handy-guide-to-css-for-developers-b56695917d11/) — MEDIA QUERIES AND RESPONSIVE DESIGN; contrast(). Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Which project invariant must hold before and after this operation, and which case demonstrates it?

**Answer check:** Name a requirement from this project brief, its preconditions, and the corresponding normal/rejected observation; do not invent a new rule.

### 2. Reflow, focus and state visibility — implement

Implement the stated behavior from a blank file in CSS. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Implement the smallest valid operation for Regression and repair lab; then implement the rejected-input behavior before adding the remaining features. Required project contract: Revisit Responsive component system and Accessible state styling. Write reproducible checks for a normal case, boundary case and rejected case. Introduce one defect, prove a check detects it, repair it and add a regression check. Document the expected result rather than only reporting that a command exited..

**Implementation cases:**

```json
[
  {
    "id": "css-m07-l02-case-01",
    "scenario": "Use 320px,768px,1280px with long labels",
    "expected": "Cards fit and text does not clip",
    "method": "manual reproducible check"
  },
  {
    "id": "css-m07-l02-case-02",
    "scenario": "Zoom200% and tab through components",
    "expected": "Content reflows and focus remains visible",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which observable native-domain requirement is implemented here, and how does this track express it?

**Answer check:** Tests are examples of the contract, not proofs of all behavior. Separate expected results from observed results. A failure should identify the smallest reproducible input; never weaken a contract to make a faulty program pass.

### 3. Browser fixture comparison — debug-and-explain

Track regression exercise: Give a text card height:20px and overflow:hidden. Witness: Render the card with a 200-character label at 320px width. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: Give a text card height:20px and overflow:hidden. Witness: Render the card with a 200-character label at 320px width. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "fixed-height-clipping",
  "mutation": "Give a text card height:20px and overflow:hidden.",
  "witness": "Render the card with a 200-character label at 320px width.",
  "expected": "All text remains available without clipping.",
  "mutant_result": "Text is clipped.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Why does the named fixed-height-clipping defect violate its contract?

**Answer check:** Expected: All text remains available without clipping. Seeded faulty behavior: Text is clipped.

### Mastery checkpoint (five questions, 20 points each)

- **explain:** Name a native-domain requirement from this project, the relevant language construct, and its witness. Answer criterion: Tests are examples of the contract, not proofs of all behavior. Separate expected results from observed results. A failure should identify the smallest reproducible input; never weaken a contract to make a faulty program pass.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: Cards fit and text does not clip

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Content reflows and focus remains visible

- **diagnose:** Seed this fault: Give a text card height:20px and overflow:hidden. Explain what the witness demonstrates: Render the card with a 200-character label at 320px width. Answer criterion: Correct: All text remains available without clipping. Mutant: Text is clipped.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Regression and repair lab

Revisit Responsive component system and Accessible state styling. Write reproducible checks for a normal case, boundary case and rejected case. Introduce one defect, prove a check detects it, repair it and add a regression check. Document the expected result rather than only reporting that a command exited.. Implement each semicolon-separated requirement, not only the project name.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Use 320px,768px,1280px with long labels",
    "expected": "Cards fit and text does not clip",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Zoom200% and tab through components",
    "expected": "Content reflows and focus remains visible",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Change one custom property",
    "expected": "All dependent intended components update consistently",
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

**Unit ID:** `css-m08` · **Before this unit:** css-m07

Start from a blank project, write the accepted input grammar and domain rules first, then implement one verified behavior at a time. Reuse your own earlier components only when their contracts fit. Record the toolchain and every assumption; no production deployment is required.

**Reading coverage:** Original activity/teaching note; no matching external topic claimed. Consult broader source only as optional reference.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. State the domain contract — read-and-retrieve

Before coding Responsive learning dashboard, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant. Read the assigned explanation and connect each requirement to an observable check.

**Exercise:** Before coding Responsive learning dashboard, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant.

**Retrieval:** Which project invariant must hold before and after this operation, and which case demonstrates it?

**Answer check:** Name a requirement from this project brief, its preconditions, and the corresponding normal/rejected observation; do not invent a new rule.

### 2. Build an independent deliverable — implement

Implement the stated behavior from a blank file in CSS. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Implement the smallest valid operation for Responsive learning dashboard; then implement the rejected-input behavior before adding the remaining features. Required project contract: use supplied semantic HTML; narrow/wide/reflow checks; consistent tokens; keyboard focus and reduced motion.

**Implementation cases:**

```json
[
  {
    "id": "css-m08-l02-case-01",
    "scenario": "Navigate the deliverable using keyboard",
    "expected": "Meaningful controls reachable; focus visible",
    "method": "manual reproducible check"
  },
  {
    "id": "css-m08-l02-case-02",
    "scenario": "Inspect every requirement in the project brief",
    "expected": "Every required structure/style behavior demonstrated",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which observable native-domain requirement is implemented here, and how does this track express it?

**Answer check:** Start from a blank project, write the accepted input grammar and domain rules first, then implement one verified behavior at a time. Reuse your own earlier components only when their contracts fit. Record the toolchain and every assumption; no production deployment is required.

### 3. Explain and verify an unseen change — debug-and-explain

Track regression exercise: Give the final dashboard min-width:900px. Witness: Use a320px-wide viewport. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: Give the final dashboard min-width:900px. Witness: Use a320px-wide viewport. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "mobile-overflow",
  "mutation": "Give the final dashboard min-width:900px.",
  "witness": "Use a320px-wide viewport.",
  "expected": "Dashboard content reflows without horizontal page scrolling.",
  "mutant_result": "The dashboard overflows the viewport.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Why does the named mobile-overflow defect violate its contract?

**Answer check:** Expected: Dashboard content reflows without horizontal page scrolling. Seeded faulty behavior: The dashboard overflows the viewport.

### Mastery checkpoint (five questions, 20 points each)

- **explain:** Name a native-domain requirement from this project, the relevant language construct, and its witness. Answer criterion: Start from a blank project, write the accepted input grammar and domain rules first, then implement one verified behavior at a time. Reuse your own earlier components only when their contracts fit. Record the toolchain and every assumption; no production deployment is required.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: Meaningful controls reachable; focus visible

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Every required structure/style behavior demonstrated

- **diagnose:** Seed this fault: Give the final dashboard min-width:900px. Explain what the witness demonstrates: Use a320px-wide viewport. Answer criterion: Correct: Dashboard content reflows without horizontal page scrolling. Mutant: The dashboard overflows the viewport.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Responsive learning dashboard

use supplied semantic HTML; narrow/wide/reflow checks; consistent tokens; keyboard focus and reduced motion. Implement each semicolon-separated requirement, not only the project name.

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

### Responsive resource directory

Style supplied semantic HTML containing three cards and a 200-character label. Use intrinsic sizing, border-box, and Grid/Flexbox; preserve DOM reading order.

**Language focus:** Flexbox and grid express layout constraints; responsiveness is not a pile of fixed pixel positions.

**Runner contract:** `browser_fixture_v1` — Serve only the supplied local fixture in an isolated headless browser; assert DOM/accessibility properties, not pixel identity.

**Cases:**

```json
[
  {
    "scenario": "Render at widths 320,768,1280 CSS pixels",
    "expected": "No page overflow or clipped text; cards fit their container.",
    "oracle_kind": "manual_track_fixture"
  },
  {
    "scenario": "Zoom to 200% and enlarge text",
    "expected": "Content remains available and controls stay usable.",
    "oracle_kind": "manual_track_fixture"
  }
]
```

### Keyboard and contrast theme

Create reusable color/space tokens and normal, hover, focus-visible, and disabled states for supplied links/buttons. Hover must not be the only state signal.

**Language focus:** Flexbox and grid express layout constraints; responsiveness is not a pile of fixed pixel positions.

**Runner contract:** `browser_fixture_v1` — Serve only the supplied local fixture in an isolated headless browser; assert DOM/accessibility properties, not pixel identity.

**Cases:**

```json
[
  {
    "scenario": "Use Tab without a mouse",
    "expected": "Focus is visible on every interactive element.",
    "oracle_kind": "manual_track_fixture"
  },
  {
    "scenario": "Measure contrast",
    "expected": "Normal text is at least 4.5:1, large text 3:1, and required control boundaries 3:1.",
    "oracle_kind": "manual_track_fixture"
  }
]
```

### Reduced-motion component kit

Style an accordion fixture using open/closed HTML details states. Keep summaries usable and ensure motion responds to prefers-reduced-motion.

**Language focus:** Flexbox and grid express layout constraints; responsiveness is not a pile of fixed pixel positions.

**Runner contract:** `browser_fixture_v1` — Serve only the supplied local fixture in an isolated headless browser; assert DOM/accessibility properties, not pixel identity.

**Cases:**

```json
[
  {
    "scenario": "Enable prefers-reduced-motion",
    "expected": "Nonessential motion is removed without hiding content.",
    "oracle_kind": "manual_track_fixture"
  },
  {
    "scenario": "Open/close by keyboard with long content",
    "expected": "Focus stays visible and no fixed height truncates expanded content.",
    "oracle_kind": "manual_track_fixture"
  }
]
```

## Final course completion

Pass all eight projects, explain an independent change and complete final retrieval review. This is an internal course-completion record, not MIT credit or a freeCodeCamp certification. Optional framework/domain expansions do not silently become required.
