# Wolfram Language (Mathematica)

**Category:** programming · **Sequence:** 8 milestones · **Level:** foundations to applied capstone

**Toolchain target:** Mathematica/Wolfram Language runtime

**Preparation:** Algebra; symbolic/numerical bridge

**Source coverage:** Substantive written course/handbook anchors verified. Modern extensions and exact lesson-to-reading mapping still need editorial review; this is not a provider-authored certification.

> MIT calls this Mathematica; it is not an open-source runtime and Wolfram licensing/access must be checked.

> Content status: 8 required milestone projects plus 3 optional portfolio projects. The checker provides source diagnostics, structured test plans and a CI-tested isolated Python/JavaScript runner. Other runtime adapters remain incomplete.

## Getting started

Choose this language independently. Work in milestone order. Complete three distinct lesson sessions and the required project before attempting the next milestone. Finish optional portfolio projects after the capstone for additional transfer practice. See [progression rules](<../DESIGN.md>) and [bridges](<../BRIDGES.md>).

## Written sources

**Checker coverage for this track:** source diagnostics: adapter_required; behavior: adapter_required. No track is fully automated yet.

- [12.010 Computational Methods of Scientific Programming — Fall 2011 (Fortran anchor)](https://ocw.mit.edu/courses/12-010-computational-methods-of-scientific-programming-fall-2011/) — MIT OpenCourseWare. Lecture index provides Fortran PDF notes for lectures 3–7 with .f examples. Homework 2 index lists multiple Fortran .f starter files and input data. Also contains C/C++ examples, Mathematica NB files and MATLAB M-files.

  - [Text/code material index](https://ocw.mit.edu/courses/12-010-computational-methods-of-scientific-programming-fall-2011/pages/lecture-notes/)

  - [Text/code material index](https://ocw.mit.edu/courses/12-010-computational-methods-of-scientific-programming-fall-2011/pages/assignments/)

  - [Text/code material index](https://ocw.mit.edu/courses/12-010-computational-methods-of-scientific-programming-fall-2011/pages/syllabus/)

- [12.010 Mathematica programming section — Fall 2011](https://ocw.mit.edu/courses/12-010-computational-methods-of-scientific-programming-fall-2011/) — MIT OpenCourseWare. This is substantive explicit Mathematica instruction, not an incidental notebook. The Lecture 12 resource describes scientific programming with Mathematica, its structure, symbols, exact and machine numbers, lists, vectors and matrices. The notes index assigns lectures 12–13 to Mathematica, numerical/symbolic calculations, graphics and import/export, supplies two example NB notebooks, and identifies lecture 21 ODE examples. Assignment index has Homework 4 PDF and HW04_11.nb. The source uses the label Mathematica; Wolfram Language is the modern catalog label for the language used in Mathematica, not a literal source heading.

  - [Text/code material index](https://ocw.mit.edu/courses/12-010-computational-methods-of-scientific-programming-fall-2011/resources/mit12_010f11_lec12/)

  - [Text/code material index](https://ocw.mit.edu/courses/12-010-computational-methods-of-scientific-programming-fall-2011/resources/12010lec12/)

  - [Text/code material index](https://ocw.mit.edu/courses/12-010-computational-methods-of-scientific-programming-fall-2011/pages/assignments/)

## Syntax reference

Wolfram Language uses square brackets for function calls and braces for lists. = assigns; == is equality; := delays evaluation. Clear prior definitions before reproducible runs.

These fragments need the language context stated above; they are a reference across milestones, not all prerequisites for the first lesson. Reconstruct each relevant construct from memory during its unit.

**Bindings / domain structure:**

```mathematica
count = 3;
next = If[count > 0, count - 1, count];
```

**Control / procedure or composition:**

```mathematica
twice[value_] := value * 2
```

**Collections / domain data:**

```mathematica
items = {1, 2};
counts = <|"code" -> 2|>;
```

## 1. Expressions and exact values

**Unit ID:** `mathematica-m01` · **Before this unit:** preparation bridge only

Wolfram Language manipulates expressions. Exact fractions can remain symbolic rather than becoming floating-point approximations; clear definitions before a reproducible run.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Expression heads — read-and-retrieve

Read the assigned text/code. Write a minimal Wolfram Language (Mathematica) syntax example for expression heads from memory. Predict the first case before running anything, then record the parser/compiler result. Explain: Which observable requirement distinguishes a correct solution from one that only looks right?

**Exercise:** Syntax and prediction drill: write the smallest valid Wolfram Language (Mathematica) construct for expression heads, predict the result for the first case, then use the local diagnostic adapter when available. A missing adapter is not a learner failure.

**Written/code reading:** [12.010 Computational Methods of Scientific Programming — Fall 2011 (Fortran anchor)](https://ocw.mit.edu/courses/12-010-computational-methods-of-scientific-programming-fall-2011/) — compilation/linking; variables and parameters; runtime errors. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Which observable requirement distinguishes a correct solution from one that only looks right?

**Answer check:** Receipt total=2250; exact 1/3 retained before approximation; rerun after clearing symbols has same result.

### 2. Symbols and definitions — implement

Implement the stated behavior from a blank file in Wolfram Language (Mathematica). Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Use named exact integer values 750 and 3 to compute 2250; compare exact 1/3 with its numerical approximation.

**Implementation cases:**

```json
[
  {
    "id": "mathematica-m01-l02-case-01",
    "scenario": "Inspect or execute the required exercise",
    "expected": "Receipt total=2250; exact 1/3 retained before approximation; rerun after clearing symbols has same result.",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to symbols and definitions in Wolfram Language (Mathematica); the result must agree with the first implementation case.

### 3. Exact versus machine arithmetic — debug-and-explain

Debug from evidence, not guesswork. Seed this named defect: Remove one named boundary or rejection check from the implementation. Run the witness case, record its expected and observed results, repair the smallest cause, then rerun the complete project suite.

**Exercise:** Seed this named defect: Remove one named boundary or rejection check from the implementation. The witness case must fail before repair and pass afterward; keep the contract unchanged.

**Named debugging witness:**

```json
{
  "kind": "manual",
  "mutation": "Remove one named boundary or rejection check from the implementation.",
  "witness_case_index": null,
  "expected": "The relevant contract requirement is restored after repair.",
  "evaluation": "manual_review_required"
}
```

**Retrieval:** Which named defect did the witness case expose, and why did the smallest repair restore the contract?

**Answer check:** The mutated rule conflicts with its witness case; repair changes that rule only and leaves other accepted cases passing. manual_review_required

**Additional interactive mini-projects:** `receipt`, `duration`. Full contracts and cases are in [the executable exercise bank](<../data/interactive-tasks.json>). For this track these are manual/conceptual transfer tasks until its isolated runtime adapter is verified; the CLI currently executes Python/JavaScript only.

### Predict before running

- **Reassignment** (language-neutral pseudocode; not executable source): price = 120; count = 3; total = price * count; count = 4; report total

- **Operator precedence** (language-neutral pseudocode; not executable source): report 2 + 3 * 4

- **Exact cents** (language-neutral pseudocode; not executable source): subtotal = 199 * 4; fee = 100; report subtotal + fee

Record the JSON value and explanation before checking the answer; the course data contains the exact expected value for deterministic comparison.

### Mastery checkpoint (five questions, 20 points each)

- **explain:** Which observable requirement distinguishes a correct solution from one that only looks right? Answer criterion: Receipt total=2250; exact 1/3 retained before approximation; rerun after clearing symbols has same result.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: Receipt total=2250; exact 1/3 retained before approximation; rerun after clearing symbols has same result.

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Use the documented project case and state the boundary or invariant it exercises.

- **diagnose:** Apply the seeded fault: Remove one named boundary or rejection check from the implementation. Which witness case exposes it, and what is the smallest repair? Answer criterion: Witness expected: The relevant contract requirement is restored after repair.; mutant result: None. Restore the stated rule and rerun regression cases.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Exact receipt worksheet

Use named exact integer values 750 and 3 to compute 2250; compare exact 1/3 with its numerical approximation.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Check the full milestone deliverable",
    "expected": "Receipt total=2250; exact 1/3 retained before approximation; rerun after clearing symbols has same result.",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 2. Rules and conditional calculation

**Unit ID:** `mathematica-m02` · **Before this unit:** mathematica-m01

A conditional calculation must cover every allowed case. Table can generate a finite sequence; it is not unbounded notebook reexecution.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Comparisons — read-and-retrieve

Read the assigned text/code. Write a minimal Wolfram Language (Mathematica) syntax example for comparisons from memory. Predict the first case before running anything, then record the parser/compiler result. Explain: Which observable requirement distinguishes a correct solution from one that only looks right?

**Exercise:** Syntax and prediction drill: write the smallest valid Wolfram Language (Mathematica) construct for comparisons, predict the result for the first case, then use the local diagnostic adapter when available. A missing adapter is not a learner failure.

**Written/code reading:** [12.010 Computational Methods of Scientific Programming — Fall 2011 (Fortran anchor)](https://ocw.mit.edu/courses/12-010-computational-methods-of-scientific-programming-fall-2011/) — control flow. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Which observable requirement distinguishes a correct solution from one that only looks right?

**Answer check:** Boundary fares and empty total correct; invalid age rejected explicitly.

### 2. Piecewise or conditional rules — implement

Implement the stated behavior from a blank file in Wolfram Language (Mathematica). Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Compute fares for ages 11,12,65 as 200,500,300; reject ages outside integer 0–120; total fares for an empty list is0.

**Implementation cases:**

```json
[
  {
    "id": "mathematica-m02-l02-case-01",
    "scenario": "Inspect or execute the required exercise",
    "expected": "Boundary fares and empty total correct; invalid age rejected explicitly.",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to piecewise or conditional rules in Wolfram Language (Mathematica); the result must agree with the first implementation case.

### 3. Table-based repetition — debug-and-explain

Debug from evidence, not guesswork. Seed this named defect: Remove one named boundary or rejection check from the implementation. Run the witness case, record its expected and observed results, repair the smallest cause, then rerun the complete project suite.

**Exercise:** Seed this named defect: Remove one named boundary or rejection check from the implementation. The witness case must fail before repair and pass afterward; keep the contract unchanged.

**Named debugging witness:**

```json
{
  "kind": "manual",
  "mutation": "Remove one named boundary or rejection check from the implementation.",
  "witness_case_index": null,
  "expected": "The relevant contract requirement is restored after repair.",
  "evaluation": "manual_review_required"
}
```

**Retrieval:** Which named defect did the witness case expose, and why did the smallest repair restore the contract?

**Answer check:** The mutated rule conflicts with its witness case; repair changes that rule only and leaves other accepted cases passing. manual_review_required

**Additional interactive mini-projects:** `fare`, `running-total`. Full contracts and cases are in [the executable exercise bank](<../data/interactive-tasks.json>). For this track these are manual/conceptual transfer tasks until its isolated runtime adapter is verified; the CLI currently executes Python/JavaScript only.

### Predict before running

- **Boundary branch** (language-neutral pseudocode; not executable source): age = 12; if age < 12 return 200; else if age < 65 return 500; else return 300

- **Empty repetition** (language-neutral pseudocode; not executable source): total = 0; for each item in [] add item to total; report total

- **Loop trace** (language-neutral pseudocode; not executable source): n = 4; total = 0; while n > 0: total = total + n; n = n - 1; report total

Record the JSON value and explanation before checking the answer; the course data contains the exact expected value for deterministic comparison.

### Mastery checkpoint (five questions, 20 points each)

- **explain:** Which observable requirement distinguishes a correct solution from one that only looks right? Answer criterion: Boundary fares and empty total correct; invalid age rejected explicitly.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: Boundary fares and empty total correct; invalid age rejected explicitly.

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Use the documented project case and state the boundary or invariant it exercises.

- **diagnose:** Apply the seeded fault: Remove one named boundary or rejection check from the implementation. Which witness case exposes it, and what is the smallest repair? Answer criterion: Witness expected: The relevant contract requirement is restored after repair.; mutant result: None. Restore the stated rule and rerun regression cases.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Fare rule table

Compute fares for ages 11,12,65 as 200,500,300; reject ages outside integer 0–120; total fares for an empty list is0.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Check the full milestone deliverable",
    "expected": "Boundary fares and empty total correct; invalid age rejected explicitly.",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 3. Functions and evaluation

**Unit ID:** `mathematica-m03` · **Before this unit:** mathematica-m02

A delayed definition evaluates its right side when used. Module localizes helper symbols so function calls do not corrupt unrelated notebook state.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Patterns and delayed definitions — read-and-retrieve

Read the assigned text/code. Write a minimal Wolfram Language (Mathematica) syntax example for patterns and delayed definitions from memory. Predict the first case before running anything, then record the parser/compiler result. Explain: Which observable requirement distinguishes a correct solution from one that only looks right?

**Exercise:** Syntax and prediction drill: write the smallest valid Wolfram Language (Mathematica) construct for patterns and delayed definitions, predict the result for the first case, then use the local diagnostic adapter when available. A missing adapter is not a learner failure.

**Written/code reading:** [12.010 Computational Methods of Scientific Programming — Fall 2011 (Fortran anchor)](https://ocw.mit.edu/courses/12-010-computational-methods-of-scientific-programming-fall-2011/) — variables and parameters; subroutines/functions. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Which observable requirement distinguishes a correct solution from one that only looks right?

**Answer check:** All conversions correct and a17.5C roundtrip differs by less than0.000001; outside helper symbol unchanged.

### 2. Module-local scope — implement

Implement the stated behavior from a blank file in Wolfram Language (Mathematica). Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Define c_to_f and f_to_c with local helper symbols; 0C->32F,100C->212F,-40C->-40F.

**Implementation cases:**

```json
[
  {
    "id": "mathematica-m03-l02-case-01",
    "scenario": "Inspect or execute the required exercise",
    "expected": "All conversions correct and a17.5C roundtrip differs by less than0.000001; outside helper symbol unchanged.",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to module-local scope in Wolfram Language (Mathematica); the result must agree with the first implementation case.

### 3. Returned expressions — debug-and-explain

Debug from evidence, not guesswork. Seed this named defect: Remove one named boundary or rejection check from the implementation. Run the witness case, record its expected and observed results, repair the smallest cause, then rerun the complete project suite.

**Exercise:** Seed this named defect: Remove one named boundary or rejection check from the implementation. The witness case must fail before repair and pass afterward; keep the contract unchanged.

**Named debugging witness:**

```json
{
  "kind": "manual",
  "mutation": "Remove one named boundary or rejection check from the implementation.",
  "witness_case_index": null,
  "expected": "The relevant contract requirement is restored after repair.",
  "evaluation": "manual_review_required"
}
```

**Retrieval:** Which named defect did the witness case expose, and why did the smallest repair restore the contract?

**Answer check:** The mutated rule conflicts with its witness case; repair changes that rule only and leaves other accepted cases passing. manual_review_required

**Additional interactive mini-projects:** `temperature`, `clamp`. Full contracts and cases are in [the executable exercise bank](<../data/interactive-tasks.json>). For this track these are manual/conceptual transfer tasks until its isolated runtime adapter is verified; the CLI currently executes Python/JavaScript only.

### Predict before running

- **Return and caller** (language-neutral pseudocode; not executable source): define double(x): return x * 2; a = 5; result = double(a); report [a, result]

- **Composition** (language-neutral pseudocode; not executable source): define increment(x): return x + 1; report increment(increment(3))

- **Local scope** (language-neutral pseudocode; not executable source): x = 8; define local(): x = 2; return x; report [local(), x] (local binding is independent)

Record the JSON value and explanation before checking the answer; the course data contains the exact expected value for deterministic comparison.

### Mastery checkpoint (five questions, 20 points each)

- **explain:** Which observable requirement distinguishes a correct solution from one that only looks right? Answer criterion: All conversions correct and a17.5C roundtrip differs by less than0.000001; outside helper symbol unchanged.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: All conversions correct and a17.5C roundtrip differs by less than0.000001; outside helper symbol unchanged.

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Use the documented project case and state the boundary or invariant it exercises.

- **diagnose:** Apply the seeded fault: Remove one named boundary or rejection check from the implementation. Which witness case exposes it, and what is the smallest repair? Answer criterion: Witness expected: The relevant contract requirement is restored after repair.; mutant result: None. Restore the stated rule and rerun regression cases.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Local temperature functions

Define c_to_f and f_to_c with local helper symbols; 0C->32F,100C->212F,-40C->-40F.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Check the full milestone deliverable",
    "expected": "All conversions correct and a17.5C roundtrip differs by less than0.000001; outside helper symbol unchanged.",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 4. Lists and symbolic transformation

**Unit ID:** `mathematica-m04` · **Before this unit:** mathematica-m03

Nested lists can represent matrices; Part indexing starts at1. Transformation rules need explicit domains/assumptions so symbolic simplification is not mistaken for numerical evidence.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Lists and Part indexing — read-and-retrieve

Read the assigned text/code. Write a minimal Wolfram Language (Mathematica) syntax example for lists and part indexing from memory. Predict the first case before running anything, then record the parser/compiler result. Explain: Which observable requirement distinguishes a correct solution from one that only looks right?

**Exercise:** Syntax and prediction drill: write the smallest valid Wolfram Language (Mathematica) construct for lists and part indexing, predict the result for the first case, then use the local diagnostic adapter when available. A missing adapter is not a learner failure.

**Written/code reading:** [12.010 Mathematica programming section — Fall 2011](https://ocw.mit.edu/courses/12-010-computational-methods-of-scientific-programming-fall-2011/) — lists/vectors/matrices. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Which observable requirement distinguishes a correct solution from one that only looks right?

**Answer check:** Roots are{-2,2}; substitutions satisfy equation; empty measurements produce no-data rather than mean0.

### 2. Map and reductions — implement

Implement the stated behavior from a blank file in Wolfram Language (Mathematica). Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** For {2,4,6} calculate length3,total12,mean4; solve x^2==4 exactly and substitute both roots to verify.

**Implementation cases:**

```json
[
  {
    "id": "mathematica-m04-l02-case-01",
    "scenario": "Inspect or execute the required exercise",
    "expected": "Roots are{-2,2}; substitutions satisfy equation; empty measurements produce no-data rather than mean0.",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to map and reductions in Wolfram Language (Mathematica); the result must agree with the first implementation case.

### 3. Symbolic rules and assumptions — debug-and-explain

Debug from evidence, not guesswork. Seed this named defect: Remove one named boundary or rejection check from the implementation. Run the witness case, record its expected and observed results, repair the smallest cause, then rerun the complete project suite.

**Exercise:** Seed this named defect: Remove one named boundary or rejection check from the implementation. The witness case must fail before repair and pass afterward; keep the contract unchanged.

**Named debugging witness:**

```json
{
  "kind": "manual",
  "mutation": "Remove one named boundary or rejection check from the implementation.",
  "witness_case_index": null,
  "expected": "The relevant contract requirement is restored after repair.",
  "evaluation": "manual_review_required"
}
```

**Retrieval:** Which named defect did the witness case expose, and why did the smallest repair restore the contract?

**Answer check:** The mutated rule conflicts with its witness case; repair changes that rule only and leaves other accepted cases passing. manual_review_required

**Additional interactive mini-projects:** `tokens`, `stable-unique`. Full contracts and cases are in [the executable exercise bank](<../data/interactive-tasks.json>). For this track these are manual/conceptual transfer tasks until its isolated runtime adapter is verified; the CLI currently executes Python/JavaScript only.

### Predict before running

- **Duplicate counting** (language-neutral pseudocode; not executable source): count each token in [a, b, a, a]; report sorted [token,count] records

- **Search termination** (language-neutral pseudocode; not executable source): Find the first index of x in [a, x, x]; indices start at 0; report the index

- **No aliasing assumption** (language-neutral pseudocode; not executable source): a = [1,2]; b = an independent copy of a; append 3 to b; report [a,b]

Record the JSON value and explanation before checking the answer; the course data contains the exact expected value for deterministic comparison.

### Required algorithm lab

Complete the [linear/binary search tradeoff lab](<../ALGORITHM-LABS.md>) in this language. Record its boundary cases, mutant repair and strategy explanation under `mathematica-m04-search-tradeoff` before completing this milestone. Its canonical contract is shared across courses; execution remains manual until a dedicated adapter is enabled.

### Mastery checkpoint (five questions, 20 points each)

- **explain:** Which observable requirement distinguishes a correct solution from one that only looks right? Answer criterion: Roots are{-2,2}; substitutions satisfy equation; empty measurements produce no-data rather than mean0.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: Roots are{-2,2}; substitutions satisfy equation; empty measurements produce no-data rather than mean0.

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Use the documented project case and state the boundary or invariant it exercises.

- **diagnose:** Apply the seeded fault: Remove one named boundary or rejection check from the implementation. Which witness case exposes it, and what is the smallest repair? Answer criterion: Witness expected: The relevant contract requirement is restored after repair.; mutant result: None. Restore the stated rule and rerun regression cases.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Measurement expression report

For {2,4,6} calculate length3,total12,mean4; solve x^2==4 exactly and substitute both roots to verify.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Check the full milestone deliverable",
    "expected": "Roots are{-2,2}; substitutions satisfy equation; empty measurements produce no-data rather than mean0.",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 5. Language-specific abstraction

**Unit ID:** `mathematica-m05` · **Before this unit:** mathematica-m04

Rules and symbolic transformations require explicit assumptions and careful evaluation order.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Domain model — read-and-retrieve

Before coding Scoped symbolic model, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant. Read the assigned explanation and connect each requirement to an observable check.

**Exercise:** Before coding Scoped symbolic model, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant.

**Written/code reading:** [12.010 Mathematica programming section — Fall 2011](https://ocw.mit.edu/courses/12-010-computational-methods-of-scientific-programming-fall-2011/) — Mathematica structure. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Which project invariant must hold before and after this operation, and which case demonstrates it?

**Answer check:** Name a requirement from this project brief, its preconditions, and the corresponding normal/rejected observation; do not invent a new rule.

### 2. Valid state and invariants — implement

Implement the stated behavior from a blank file in Wolfram Language (Mathematica). Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Implement the smallest valid operation for Scoped symbolic model; then implement the rejected-input behavior before adding the remaining features. Required project contract: Module-local symbols; exact values first; explicit transformation assumptions.

**Implementation cases:**

```json
[
  {
    "id": "mathematica-m05-l02-case-01",
    "scenario": "Call scoped model with exact1/3 then inspect its expression",
    "expected": "Exact rational retained unless N explicitly requested",
    "method": "manual reproducible check"
  },
  {
    "id": "mathematica-m05-l02-case-02",
    "scenario": "Define outside helper=99 then call Module-local computation",
    "expected": "Outside helper remains99",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to valid state and invariants in Wolfram Language (Mathematica); the result must agree with the first implementation case.

### 3. Representation and API boundaries — debug-and-explain

Debug from evidence, not guesswork. Seed this named defect: Temporarily return the first case result for every input instead of applying the rule. Run the witness case, record its expected and observed results, repair the smallest cause, then rerun the complete project suite.

**Exercise:** Seed this named defect: Temporarily return the first case result for every input instead of applying the rule. The witness case must fail before repair and pass afterward; keep the contract unchanged.

**Named debugging witness:**

```json
{
  "kind": "hard-coded-first-result",
  "mutation": "Temporarily return the first case result for every input instead of applying the rule.",
  "seed_case_index": 0,
  "witness_case_index": 1,
  "witness_input": "Define outside helper=99 then call Module-local computation",
  "expected": "Outside helper remains99",
  "mutant_result": "Exact rational retained unless N explicitly requested",
  "evaluation": "manual_review_required"
}
```

**Retrieval:** Which named defect did the witness case expose, and why did the smallest repair restore the contract?

**Answer check:** The mutated rule conflicts with its witness case; repair changes that rule only and leaves other accepted cases passing. manual_review_required

**Additional interactive mini-projects:** `inventory`. Full contracts and cases are in [the executable exercise bank](<../data/interactive-tasks.json>). For this track these are manual/conceptual transfer tasks until its isolated runtime adapter is verified; the CLI currently executes Python/JavaScript only.

### Predict before running

- **Rejected transition** (language-neutral pseudocode; not executable source): state = available; borrow changes available to borrowed; a second borrow rejects unchanged; report state

- **Unique identity** (language-neutral pseudocode; not executable source): accepted IDs = [A]; attempt to add A rejects; then add B; report accepted IDs

- **Validation order** (language-neutral pseudocode; not executable source): balance = 500; withdraw 600 only if balance >= 600; reject otherwise; report balance

Record the JSON value and explanation before checking the answer; the course data contains the exact expected value for deterministic comparison.

### Mastery checkpoint (five questions, 20 points each)

- **explain:** What must remain true when this operation rejects invalid input? Answer criterion: Previously accepted state stays valid and unchanged, unless a documented transaction/recovery contract explicitly specifies otherwise; the caller receives a useful failure outcome.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: Exact rational retained unless N explicitly requested

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Outside helper remains99

- **diagnose:** Apply the seeded fault: Temporarily return the first case result for every input instead of applying the rule. Which witness case exposes it, and what is the smallest repair? Answer criterion: Witness expected: Outside helper remains99; mutant result: Exact rational retained unless N explicitly requested. Restore the stated rule and rerun regression cases.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Scoped symbolic model

Module-local symbols; exact values first; explicit transformation assumptions. Implement each semicolon-separated requirement, not only the project name.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Call scoped model with exact1/3 then inspect its expression",
    "expected": "Exact rational retained unless N explicitly requested",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Define outside helper=99 then call Module-local computation",
    "expected": "Outside helper remains99",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Repeat after clearing source symbols",
    "expected": "Same exact result from same input",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 6. Inputs, outputs and boundaries

**Unit ID:** `mathematica-m06` · **Before this unit:** mathematica-m05

Import/export only local fixtures; record exact versus approximate numeric computation and notebook state.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Fixture parsing or domain inputs — read-and-retrieve

Before coding Local measurement notebook, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant. Read the assigned explanation and connect each requirement to an observable check.

**Exercise:** Before coding Local measurement notebook, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant.

**Written/code reading:** [12.010 Computational Methods of Scientific Programming — Fall 2011 (Fortran anchor)](https://ocw.mit.edu/courses/12-010-computational-methods-of-scientific-programming-fall-2011/) — formatted I/O; runtime errors; MATLAB M-files. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Written/code reading:** [12.010 Mathematica programming section — Fall 2011](https://ocw.mit.edu/courses/12-010-computational-methods-of-scientific-programming-fall-2011/) — import/export. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Which project invariant must hold before and after this operation, and which case demonstrates it?

**Answer check:** Name a requirement from this project brief, its preconditions, and the corresponding normal/rejected observation; do not invent a new rule.

### 2. Validation and failure outcomes — implement

Implement the stated behavior from a blank file in Wolfram Language (Mathematica). Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Implement the smallest valid operation for Local measurement notebook; then implement the rejected-input behavior before adding the remaining features. Required project contract: import supplied numeric list; validate shape; distinguish exact from approximate result.

**Implementation cases:**

```json
[
  {
    "id": "mathematica-m06-l02-case-01",
    "scenario": "Solve x^2==4 and substitute roots",
    "expected": "Exactly roots -2 and2 satisfy equation",
    "method": "manual reproducible check"
  },
  {
    "id": "mathematica-m06-l02-case-02",
    "scenario": "Import numeric list{2,4,6}",
    "expected": "count3,sum12,mean4",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to validation and failure outcomes in Wolfram Language (Mathematica); the result must agree with the first implementation case.

### 3. Safe local I/O or domain integration — debug-and-explain

Debug from evidence, not guesswork. Seed this named defect: Temporarily return the first case result for every input instead of applying the rule. Run the witness case, record its expected and observed results, repair the smallest cause, then rerun the complete project suite.

**Exercise:** Seed this named defect: Temporarily return the first case result for every input instead of applying the rule. The witness case must fail before repair and pass afterward; keep the contract unchanged.

**Named debugging witness:**

```json
{
  "kind": "hard-coded-first-result",
  "mutation": "Temporarily return the first case result for every input instead of applying the rule.",
  "seed_case_index": 0,
  "witness_case_index": 1,
  "witness_input": "Import numeric list{2,4,6}",
  "expected": "count3,sum12,mean4",
  "mutant_result": "Exactly roots -2 and2 satisfy equation",
  "evaluation": "manual_review_required"
}
```

**Retrieval:** Which named defect did the witness case expose, and why did the smallest repair restore the contract?

**Answer check:** The mutated rule conflicts with its witness case; repair changes that rule only and leaves other accepted cases passing. manual_review_required

**Additional interactive mini-projects:** `parse-integers`. Full contracts and cases are in [the executable exercise bank](<../data/interactive-tasks.json>). For this track these are manual/conceptual transfer tasks until its isolated runtime adapter is verified; the CLI currently executes Python/JavaScript only.

### Predict before running

- **Parsing is not coercion** (language-neutral pseudocode; not executable source): An integer parser accepts optional '-' followed by one or more ASCII digits; classify ['12','12x','-3',''] as valid booleans

- **Atomic input** (language-neutral pseudocode; not executable source): accepted = [A]; import batch [B, invalid C] with all-or-nothing policy; report accepted

- **Partial input** (language-neutral pseudocode; not executable source): accepted = [A]; import batch [B, invalid C] with per-record policy; report accepted

Record the JSON value and explanation before checking the answer; the course data contains the exact expected value for deterministic comparison.

### Mastery checkpoint (five questions, 20 points each)

- **explain:** What must remain true when this operation rejects invalid input? Answer criterion: Previously accepted state stays valid and unchanged, unless a documented transaction/recovery contract explicitly specifies otherwise; the caller receives a useful failure outcome.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: Exactly roots -2 and2 satisfy equation

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: count3,sum12,mean4

- **diagnose:** Apply the seeded fault: Temporarily return the first case result for every input instead of applying the rule. Which witness case exposes it, and what is the smallest repair? Answer criterion: Witness expected: count3,sum12,mean4; mutant result: Exactly roots -2 and2 satisfy equation. Restore the stated rule and rerun regression cases.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Local measurement notebook

import supplied numeric list; validate shape; distinguish exact from approximate result. Implement each semicolon-separated requirement, not only the project name.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Solve x^2==4 and substitute roots",
    "expected": "Exactly roots -2 and2 satisfy equation",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Import numeric list{2,4,6}",
    "expected": "count3,sum12,mean4",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Approximate exact result and rerun",
    "expected": "Absolute error <=0.000001; recorded assumptions and cleared state reproduce result",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 7. Testing, debugging and reliability

**Unit ID:** `mathematica-m07` · **Before this unit:** mathematica-m06

Tests are examples of the contract, not proofs of all behavior. Separate expected results from observed results. A failure should identify the smallest reproducible input; never weaken a contract to make a faulty program pass.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Example-based checks — read-and-retrieve

Before coding Regression and repair lab, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant. Read the assigned explanation and connect each requirement to an observable check.

**Exercise:** Before coding Regression and repair lab, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant.

**Written/code reading:** [12.010 Computational Methods of Scientific Programming — Fall 2011 (Fortran anchor)](https://ocw.mit.edu/courses/12-010-computational-methods-of-scientific-programming-fall-2011/) — scientific problem formulation/verification; runtime errors. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Which project invariant must hold before and after this operation, and which case demonstrates it?

**Answer check:** Name a requirement from this project brief, its preconditions, and the corresponding normal/rejected observation; do not invent a new rule.

### 2. Boundary/failure regression — implement

Implement the stated behavior from a blank file in Wolfram Language (Mathematica). Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Implement the smallest valid operation for Regression and repair lab; then implement the rejected-input behavior before adding the remaining features. Required project contract: Revisit Scoped symbolic model and Local measurement notebook. Write reproducible checks for a normal case, boundary case and rejected case. Introduce one defect, prove a check detects it, repair it and add a regression check. Document the expected result rather than only reporting that a command exited..

**Implementation cases:**

```json
[
  {
    "id": "mathematica-m07-l02-case-01",
    "scenario": "Call scoped model with exact1/3 then inspect its expression",
    "expected": "Exact rational retained unless N explicitly requested",
    "method": "manual reproducible check"
  },
  {
    "id": "mathematica-m07-l02-case-02",
    "scenario": "Define outside helper=99 then call Module-local computation",
    "expected": "Outside helper remains99",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to boundary/failure regression in Wolfram Language (Mathematica); the result must agree with the first implementation case.

### 3. Reproducibility and explanatory review — debug-and-explain

Debug from evidence, not guesswork. Seed this named defect: Temporarily return the first case result for every input instead of applying the rule. Run the witness case, record its expected and observed results, repair the smallest cause, then rerun the complete project suite.

**Exercise:** Seed this named defect: Temporarily return the first case result for every input instead of applying the rule. The witness case must fail before repair and pass afterward; keep the contract unchanged.

**Named debugging witness:**

```json
{
  "kind": "hard-coded-first-result",
  "mutation": "Temporarily return the first case result for every input instead of applying the rule.",
  "seed_case_index": 0,
  "witness_case_index": 1,
  "witness_input": "Define outside helper=99 then call Module-local computation",
  "expected": "Outside helper remains99",
  "mutant_result": "Exact rational retained unless N explicitly requested",
  "evaluation": "manual_review_required"
}
```

**Retrieval:** Which named defect did the witness case expose, and why did the smallest repair restore the contract?

**Answer check:** The mutated rule conflicts with its witness case; repair changes that rule only and leaves other accepted cases passing. manual_review_required

**Additional interactive mini-projects:** `intervals`. Full contracts and cases are in [the executable exercise bank](<../data/interactive-tasks.json>). For this track these are manual/conceptual transfer tasks until its isolated runtime adapter is verified; the CLI currently executes Python/JavaScript only.

### Predict before running

- **Find a counterexample** (language-neutral pseudocode; not executable source): Spec: age < 12 gets 200; mutant: age <= 12 gets 200. Choose the smallest counterexample from [11,12,13]

- **Regression witness** (language-neutral pseudocode; not executable source): Spec: sum([])=0; mutant initializes total=1. Predict mutant outputs for [] and [2,3]

- **Property reasoning** (language-neutral pseudocode; not executable source): A pure token counter sees [a,b,a]. Append b; report [new total, new unique count]

Record the JSON value and explanation before checking the answer; the course data contains the exact expected value for deterministic comparison.

### Mastery checkpoint (five questions, 20 points each)

- **explain:** What must remain true when this operation rejects invalid input? Answer criterion: Previously accepted state stays valid and unchanged, unless a documented transaction/recovery contract explicitly specifies otherwise; the caller receives a useful failure outcome.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: Exact rational retained unless N explicitly requested

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Outside helper remains99

- **diagnose:** Apply the seeded fault: Temporarily return the first case result for every input instead of applying the rule. Which witness case exposes it, and what is the smallest repair? Answer criterion: Witness expected: Outside helper remains99; mutant result: Exact rational retained unless N explicitly requested. Restore the stated rule and rerun regression cases.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Regression and repair lab

Revisit Scoped symbolic model and Local measurement notebook. Write reproducible checks for a normal case, boundary case and rejected case. Introduce one defect, prove a check detects it, repair it and add a regression check. Document the expected result rather than only reporting that a command exited.. Implement each semicolon-separated requirement, not only the project name.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Call scoped model with exact1/3 then inspect its expression",
    "expected": "Exact rational retained unless N explicitly requested",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Define outside helper=99 then call Module-local computation",
    "expected": "Outside helper remains99",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Repeat after clearing source symbols",
    "expected": "Same exact result from same input",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Solve x^2==4 and substitute roots",
    "expected": "Exactly roots -2 and2 satisfy equation",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Import numeric list{2,4,6}",
    "expected": "count3,sum12,mean4",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Approximate exact result and rerun",
    "expected": "Absolute error <=0.000001; recorded assumptions and cleared state reproduce result",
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

**Unit ID:** `mathematica-m08` · **Before this unit:** mathematica-m07

Start from a blank project, write the accepted input grammar and domain rules first, then implement one verified behavior at a time. Reuse your own earlier components only when their contracts fit. Record the toolchain and every assumption; no production deployment is required.

**Reading coverage:** Original activity/teaching note; no matching external topic claimed. Consult broader source only as optional reference.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Plan and decompose — read-and-retrieve

Before coding Symbolic and numerical experiment, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant. Read the assigned explanation and connect each requirement to an observable check.

**Exercise:** Before coding Symbolic and numerical experiment, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant.

**Retrieval:** Which project invariant must hold before and after this operation, and which case demonstrates it?

**Answer check:** Name a requirement from this project brief, its preconditions, and the corresponding normal/rejected observation; do not invent a new rule.

### 2. Build and verify — implement

Implement the stated behavior from a blank file in Wolfram Language (Mathematica). Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Implement the smallest valid operation for Symbolic and numerical experiment; then implement the rejected-input behavior before adding the remaining features. Required project contract: solve x^2=4 symbolically; verify roots -2 and 2; approximate with declared tolerance; reproducible cleared state.

**Implementation cases:**

```json
[
  {
    "id": "mathematica-m08-l02-case-01",
    "scenario": "Solve x^2==4 and substitute roots",
    "expected": "Exactly roots -2 and2 satisfy equation",
    "method": "manual reproducible check"
  },
  {
    "id": "mathematica-m08-l02-case-02",
    "scenario": "Import numeric list{2,4,6}",
    "expected": "count3,sum12,mean4",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to build and verify in Wolfram Language (Mathematica); the result must agree with the first implementation case.

### 3. Explain and deliver — debug-and-explain

Debug from evidence, not guesswork. Seed this named defect: Temporarily return the first case result for every input instead of applying the rule. Run the witness case, record its expected and observed results, repair the smallest cause, then rerun the complete project suite.

**Exercise:** Seed this named defect: Temporarily return the first case result for every input instead of applying the rule. The witness case must fail before repair and pass afterward; keep the contract unchanged.

**Named debugging witness:**

```json
{
  "kind": "hard-coded-first-result",
  "mutation": "Temporarily return the first case result for every input instead of applying the rule.",
  "seed_case_index": 0,
  "witness_case_index": 1,
  "witness_input": "Import numeric list{2,4,6}",
  "expected": "count3,sum12,mean4",
  "mutant_result": "Exactly roots -2 and2 satisfy equation",
  "evaluation": "manual_review_required"
}
```

**Retrieval:** Which named defect did the witness case expose, and why did the smallest repair restore the contract?

**Answer check:** The mutated rule conflicts with its witness case; repair changes that rule only and leaves other accepted cases passing. manual_review_required

**Additional interactive mini-projects:** `search`. Full contracts and cases are in [the executable exercise bank](<../data/interactive-tasks.json>). For this track these are manual/conceptual transfer tasks until its isolated runtime adapter is verified; the CLI currently executes Python/JavaScript only.

### Predict before running

- **Decompose an unseen rule** (language-neutral pseudocode; not executable source): Booking A=[540,600), B=[600,660), C=[570,630). Report which pairs overlap: [AB,AC,BC]

- **Deterministic tie** (language-neutral pseudocode; not executable source): Sort records [(B,2),(A,2),(C,3)] by descending score then ascending ID; report IDs

- **Conservation** (language-neutral pseudocode; not executable source): A=500, B=100; atomically move 100 from A to B; report [A,B,A+B]

Record the JSON value and explanation before checking the answer; the course data contains the exact expected value for deterministic comparison.

### Mastery checkpoint (five questions, 20 points each)

- **explain:** What must remain true when this operation rejects invalid input? Answer criterion: Previously accepted state stays valid and unchanged, unless a documented transaction/recovery contract explicitly specifies otherwise; the caller receives a useful failure outcome.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: Exactly roots -2 and2 satisfy equation

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: count3,sum12,mean4

- **diagnose:** Apply the seeded fault: Temporarily return the first case result for every input instead of applying the rule. Which witness case exposes it, and what is the smallest repair? Answer criterion: Witness expected: count3,sum12,mean4; mutant result: Exactly roots -2 and2 satisfy equation. Restore the stated rule and rerun regression cases.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Symbolic and numerical experiment

solve x^2=4 symbolically; verify roots -2 and 2; approximate with declared tolerance; reproducible cleared state. Implement each semicolon-separated requirement, not only the project name.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Solve x^2==4 and substitute roots",
    "expected": "Exactly roots -2 and2 satisfy equation",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Import numeric list{2,4,6}",
    "expected": "count3,sum12,mean4",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Approximate exact result and rerun",
    "expected": "Absolute error <=0.000001; recorded assumptions and cleared state reproduce result",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## Optional portfolio projects

These three projects are cross-language transfer challenges. Each course gets its own implementation task and stable case IDs; they are not required to unlock course completion. Structured case plans use the checker protocol, but behavioral execution still requires the isolated runner.

### Study planner

Build a planner that accepts appointments in input order. Each appointment has a unique non-empty id and integer start/end minutes in 0..1440. Intervals are half-open [start,end): adjacent appointments are allowed. Reject duplicate IDs, invalid intervals, and appointments that overlap already accepted appointments. Rejections must not alter accepted appointments. Return accepted IDs and rejection records in input order; overlap conflict IDs use accepted input order. Inputs are arrays of objects with string IDs and JSON numeric times. Validation priority is invalid_id (missing/non-string/empty id), duplicate_id (an already accepted id), invalid_interval (non-integer/boolean/out-of-range time or end<=start), then overlap. Rejected IDs are echoed as supplied, or null when missing; all non-overlap rejections use conflicts_with:[]. Only accepted records reserve their IDs.

**Language focus:** Use the course's language-specific data abstraction and error/result conventions.

**Runner contract:** `json_function_v1` — Call the learner's solve(input) entry point once per case in a fresh isolated process and compare its JSON value.

**Cases:**

```json
[
  {
    "input": {
      "appointments": [
        {
          "id": "A",
          "start": 540,
          "end": 600
        },
        {
          "id": "B",
          "start": 600,
          "end": 660
        }
      ]
    },
    "expected": {
      "accepted_ids": [
        "A",
        "B"
      ],
      "rejected": []
    },
    "tags": [
      "normal",
      "adjacent-boundary"
    ],
    "oracle_kind": "json_value"
  },
  {
    "input": {
      "appointments": [
        {
          "id": "A",
          "start": 540,
          "end": 600
        },
        {
          "id": "B",
          "start": 600,
          "end": 660
        },
        {
          "id": "C",
          "start": 570,
          "end": 630
        }
      ]
    },
    "expected": {
      "accepted_ids": [
        "A",
        "B"
      ],
      "rejected": [
        {
          "id": "C",
          "reason": "overlap",
          "conflicts_with": [
            "A",
            "B"
          ]
        }
      ]
    },
    "tags": [
      "overlap",
      "state-preservation"
    ],
    "oracle_kind": "json_value"
  },
  {
    "input": {
      "appointments": [
        {
          "id": "A",
          "start": 700,
          "end": 650
        },
        {
          "id": "B",
          "start": 1380,
          "end": 1440
        }
      ]
    },
    "expected": {
      "accepted_ids": [
        "B"
      ],
      "rejected": [
        {
          "id": "A",
          "reason": "invalid_interval",
          "conflicts_with": []
        }
      ]
    },
    "tags": [
      "invalid",
      "day-boundary"
    ],
    "oracle_kind": "json_value"
  },
  {
    "input": {
      "appointments": []
    },
    "expected": {
      "accepted_ids": [],
      "rejected": []
    },
    "tags": [
      "empty"
    ],
    "oracle_kind": "json_value"
  },
  {
    "input": {
      "appointments": [
        {
          "id": "A",
          "start": 0,
          "end": 1
        },
        {
          "id": "A",
          "start": 2,
          "end": 3
        },
        {
          "id": "",
          "start": 2,
          "end": 3
        },
        {
          "id": "B",
          "start": true,
          "end": 3
        }
      ]
    },
    "expected": {
      "accepted_ids": [
        "A"
      ],
      "rejected": [
        {
          "id": "A",
          "reason": "duplicate_id",
          "conflicts_with": []
        },
        {
          "id": "",
          "reason": "invalid_id",
          "conflicts_with": []
        },
        {
          "id": "B",
          "reason": "invalid_interval",
          "conflicts_with": []
        }
      ]
    },
    "tags": [
      "duplicate",
      "invalid-id",
      "boolean-time"
    ],
    "oracle_kind": "json_value"
  },
  {
    "input": {
      "appointments": [
        {
          "id": "A",
          "start": -1,
          "end": 2
        },
        {
          "id": "A",
          "start": 0,
          "end": 1440
        }
      ]
    },
    "expected": {
      "accepted_ids": [
        "A"
      ],
      "rejected": [
        {
          "id": "A",
          "reason": "invalid_interval",
          "conflicts_with": []
        }
      ]
    },
    "tags": [
      "range",
      "rejected-id-reuse"
    ],
    "oracle_kind": "json_value"
  }
]
```

### Offline expense ledger

Validate a supplied list of expense records. Each record needs a non-empty unique id, non-empty category, and nonnegative integer amount_cents. Reject each invalid record without losing other valid records. Return accepted/rejected IDs in input order and category totals sorted by category; use integer cents throughout. Validate in this order: invalid_id (missing/non-string/empty), duplicate_id (already accepted ID), invalid_category (missing/non-string/empty), invalid_amount (missing/non-integer/boolean/negative). Echo a rejected record's id as supplied, or null if missing. Only accepted records reserve IDs. Amounts are bounded0..1000000 and there are at most100 records; no string-to-number coercion.

**Language focus:** Use the course's language-specific file/data boundary and validation features; keep parsing separate from totals.

**Runner contract:** `json_function_v1` — Call the learner's solve(input) entry point once per case in a fresh isolated process and compare its JSON value.

**Cases:**

```json
[
  {
    "input": {
      "entries": [
        {
          "id": "A",
          "category": "food",
          "amount_cents": 200
        },
        {
          "id": "B",
          "category": "food",
          "amount_cents": 300
        },
        {
          "id": "C",
          "category": "books",
          "amount_cents": 125
        }
      ]
    },
    "expected": {
      "accepted_ids": [
        "A",
        "B",
        "C"
      ],
      "rejected": [],
      "category_totals": [
        [
          "books",
          125
        ],
        [
          "food",
          500
        ]
      ],
      "total_cents": 625
    },
    "tags": [
      "normal",
      "aggregation",
      "stable-order"
    ],
    "oracle_kind": "json_value"
  },
  {
    "input": {
      "entries": []
    },
    "expected": {
      "accepted_ids": [],
      "rejected": [],
      "category_totals": [],
      "total_cents": 0
    },
    "tags": [
      "empty"
    ],
    "oracle_kind": "json_value"
  },
  {
    "input": {
      "entries": [
        {
          "id": "A",
          "category": "food",
          "amount_cents": 200
        },
        {
          "id": "A",
          "category": "travel",
          "amount_cents": 50
        },
        {
          "id": "B",
          "category": "food",
          "amount_cents": -1
        }
      ]
    },
    "expected": {
      "accepted_ids": [
        "A"
      ],
      "rejected": [
        {
          "id": "A",
          "reason": "duplicate_id"
        },
        {
          "id": "B",
          "reason": "invalid_amount"
        }
      ],
      "category_totals": [
        [
          "food",
          200
        ]
      ],
      "total_cents": 200
    },
    "tags": [
      "duplicate",
      "invalid",
      "partial-acceptance"
    ],
    "oracle_kind": "json_value"
  },
  {
    "input": {
      "entries": [
        {
          "id": "A",
          "category": "",
          "amount_cents": 0
        },
        {
          "id": "A",
          "category": "food",
          "amount_cents": 0
        },
        {
          "id": "B",
          "category": "food",
          "amount_cents": true
        }
      ]
    },
    "expected": {
      "accepted_ids": [
        "A"
      ],
      "rejected": [
        {
          "id": "A",
          "reason": "invalid_category"
        },
        {
          "id": "B",
          "reason": "invalid_amount"
        }
      ],
      "category_totals": [
        [
          "food",
          0
        ]
      ],
      "total_cents": 0
    },
    "tags": [
      "category",
      "boolean-amount",
      "rejected-id-reuse"
    ],
    "oracle_kind": "json_value"
  },
  {
    "input": {
      "entries": [
        {
          "category": "food",
          "amount_cents": 1
        },
        {
          "id": "",
          "category": "food",
          "amount_cents": 1
        }
      ]
    },
    "expected": {
      "accepted_ids": [],
      "rejected": [
        {
          "id": null,
          "reason": "invalid_id"
        },
        {
          "id": "",
          "reason": "invalid_id"
        }
      ],
      "category_totals": [],
      "total_cents": 0
    },
    "tags": [
      "missing-id",
      "empty-id"
    ],
    "oracle_kind": "json_value"
  }
]
```

### Text search index

Index already-tokenized lowercase ASCII terms in documents with unique non-empty IDs. For a query term, return matching documents ordered by descending frequency, then ascending document ID. Include total occurrences and matching-document count. Do not mutate the supplied documents; do not tokenize unrestricted prose.

**Language focus:** Use the course's language-specific collection, ordering, and pure-transformation features.

**Runner contract:** `json_function_v1` — Call the learner's solve(input) entry point once per case in a fresh isolated process and compare its JSON value.

**Cases:**

```json
[
  {
    "input": {
      "documents": [
        {
          "id": "A",
          "tokens": [
            "code",
            "learn",
            "code"
          ]
        },
        {
          "id": "B",
          "tokens": [
            "learn",
            "code"
          ]
        },
        {
          "id": "C",
          "tokens": []
        }
      ],
      "query": "code"
    },
    "expected": {
      "matches": [
        {
          "id": "A",
          "count": 2
        },
        {
          "id": "B",
          "count": 1
        }
      ],
      "total_occurrences": 3,
      "documents_matched": 2
    },
    "tags": [
      "normal",
      "frequency-order"
    ],
    "oracle_kind": "json_value"
  },
  {
    "input": {
      "documents": [
        {
          "id": "A",
          "tokens": [
            "code"
          ]
        },
        {
          "id": "B",
          "tokens": [
            "code"
          ]
        }
      ],
      "query": "missing"
    },
    "expected": {
      "matches": [],
      "total_occurrences": 0,
      "documents_matched": 0
    },
    "tags": [
      "no-match"
    ],
    "oracle_kind": "json_value"
  },
  {
    "input": {
      "documents": [
        {
          "id": "B",
          "tokens": [
            "learn"
          ]
        },
        {
          "id": "A",
          "tokens": [
            "learn"
          ]
        }
      ],
      "query": "learn"
    },
    "expected": {
      "matches": [
        {
          "id": "A",
          "count": 1
        },
        {
          "id": "B",
          "count": 1
        }
      ],
      "total_occurrences": 2,
      "documents_matched": 2
    },
    "tags": [
      "tie-break",
      "input-order-independence"
    ],
    "oracle_kind": "json_value"
  }
]
```

## Final course completion

Pass all eight projects, explain an independent change and complete final retrieval review. This is an internal course-completion record, not MIT credit or a freeCodeCamp certification. Optional framework/domain expansions do not silently become required.
