# C#

**Category:** programming · **Sequence:** 8 milestones · **Level:** foundations to applied capstone

**Toolchain target:** .NET 8+ SDK, console-first

**Preparation:** None

**Source coverage:** Substantive written course/handbook anchors verified. Modern extensions and exact lesson-to-reading mapping still need editorial review; this is not a provider-authored certification.

> The Foundational C# certification includes Microsoft-hosted material; independently check its terms and skip optional videos.

> Content status: 8 required milestone projects plus 3 optional portfolio projects. The checker provides source diagnostics, structured test plans and a CI-tested isolated Python/JavaScript runner. Other runtime adapters remain incomplete.

## Getting started

Choose this language independently. Work in milestone order. Complete three distinct lesson sessions and the required project before attempting the next milestone. Finish optional portfolio projects after the capstone for additional transfer practice. See [progression rules](<../DESIGN.md>) and [bridges](<../BRIDGES.md>).

## Written sources

**Checker coverage for this track:** source diagnostics: adapter_required; behavior: adapter_required. No track is fully automated yet.

- [Learn the C# Programming Language – Full Book for Beginners](https://www.freecodecamp.org/news/learn-csharp-book/) — freeCodeCamp. Fetched HTTP 200 HTML; inspected article headings, prose length, and preformatted code blocks. Video embeds are not curriculum resources.

- [The C# Class Handbook – Types of Classes with Code Examples](https://www.freecodecamp.org/news/classes-in-c-sharp-handbook-with-examples/) — freeCodeCamp. Fetched HTTP 200 HTML; inspected article headings, prose length, and preformatted code blocks. Video embeds are not curriculum resources.

## Original first example

```csharp
int priceCents = 750;
int quantity = 3;
System.Console.WriteLine(priceCents * quantity);
```

Predict the result before running. For arithmetic examples the computed numeric value is **2250**; whitespace/presentation may differ by runtime. Change the quantity to 0 and then 4; explain the new result. HTML/CSS examples are inspected in the browser rather than treated as numeric programs.

## Syntax reference

Use System.Collections.Generic. Nullable reference types require explicit handling; decimal and binary floating point have different purposes.

These fragments need the language context stated above; they are a reference across milestones, not all prerequisites for the first lesson. Reconstruct each relevant construct from memory during its unit.

**Bindings / domain structure:**

```csharp
int count = 3;
if (count > 0) { count--; }
```

**Control / procedure or composition:**

```csharp
static int Twice(int value) => value * 2;
```

**Collections / domain data:**

```csharp
var items = new List<int> { 1, 2 };
var counts = new Dictionary<string,int> { ["code"] = 2 };
```

## 1. First program and values

**Unit ID:** `csharp-m01` · **Before this unit:** preparation bridge only

C# is statically typed; decimal is appropriate for decimal quantities and nullable references need explicit attention.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Running source and reading errors — read-and-retrieve

Read the assigned text/code. Write a minimal C# syntax example for running source and reading errors from memory. Predict the first case before running anything, then record the parser/compiler result. Explain: Why keep this exercise in integer cents rather than round floating-point money after every operation?

**Exercise:** Syntax and prediction drill: write the smallest valid C# construct for running source and reading errors, predict the result for the first case, then use the local diagnostic adapter when available. A missing adapter is not a learner failure.

**Written/code reading:** [Learn the C# Programming Language – Full Book for Beginners](https://www.freecodecamp.org/news/learn-csharp-book/) — C# Operators; Types of C# Operators; Constants and Read-only Variables; Introduction to Read-only Variables; Code Example Using a Read-only Variable; Code Example of the Incorrect Use of a Read-only Variable; The Private Member Variable. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Why keep this exercise in integer cents rather than round floating-point money after every operation?

**Answer check:** The contract uses whole cents. Integer arithmetic preserves the exact subtotal; decimal display can be handled separately.

### 2. Values, types and arithmetic — implement

Implement the stated behavior from a blank file in C#. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Calculate subtotal_cents = price_cents * quantity for the three supplied cases. Change only the values, not the arithmetic expression.

**Implementation cases:**

```json
[
  {
    "id": "csharp-m01-l02-case-01",
    "input": {
      "price_cents": 750,
      "quantity": 3
    },
    "expected": 2250
  },
  {
    "id": "csharp-m01-l02-case-02",
    "input": {
      "price_cents": 750,
      "quantity": 0
    },
    "expected": 0
  },
  {
    "id": "csharp-m01-l02-case-03",
    "input": {
      "price_cents": 1000,
      "quantity": 3
    },
    "expected": 3000
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to values, types and arithmetic in C#; the result must agree with the first implementation case.

### 3. Named values and formatted output — debug-and-explain

Debug from evidence, not guesswork. Seed this named defect: Temporarily return the first case result for every input instead of applying the rule. Run the witness case, record its expected and observed results, repair the smallest cause, then rerun the complete project suite.

**Exercise:** Seed this named defect: Temporarily return the first case result for every input instead of applying the rule. The witness case must fail before repair and pass afterward; keep the contract unchanged.

**Named debugging witness:**

```json
{
  "kind": "hard-coded-first-result",
  "mutation": "Temporarily return the first case result for every input instead of applying the rule.",
  "seed_case_index": 0,
  "witness_case_index": 1,
  "witness_input": {
    "price_cents": 750,
    "quantity": 0
  },
  "expected": {
    "subtotal_cents": 0,
    "total_cents": 100
  },
  "mutant_result": {
    "subtotal_cents": 2250,
    "total_cents": 2350
  },
  "evaluation": "automated_if_project_runner_is_available"
}
```

**Retrieval:** Which named defect did the witness case expose, and why did the smallest repair restore the contract?

**Answer check:** The mutated rule conflicts with its witness case; repair changes that rule only and leaves other accepted cases passing. automated_if_project_runner_is_available

**Additional interactive mini-projects:** `receipt`, `duration`. Full contracts and cases are in [the executable exercise bank](<../data/interactive-tasks.json>). For this track these are manual/conceptual transfer tasks until its isolated runtime adapter is verified; the CLI currently executes Python/JavaScript only.

### Predict before running

- **Reassignment** (language-neutral pseudocode; not executable source): price = 120; count = 3; total = price * count; count = 4; report total

- **Operator precedence** (language-neutral pseudocode; not executable source): report 2 + 3 * 4

- **Exact cents** (language-neutral pseudocode; not executable source): subtotal = 199 * 4; fee = 100; report subtotal + fee

Record the JSON value and explanation before checking the answer; the course data contains the exact expected value for deterministic comparison.

### Mastery checkpoint (five questions, 20 points each)

- **explain:** Why keep this exercise in integer cents rather than round floating-point money after every operation? Answer criterion: The contract uses whole cents. Integer arithmetic preserves the exact subtotal; decimal display can be handled separately.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: 2250

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: {'subtotal_cents': 0, 'total_cents': 100}

- **diagnose:** Apply the seeded fault: Temporarily return the first case result for every input instead of applying the rule. Which witness case exposes it, and what is the smallest repair? Answer criterion: Witness expected: {'subtotal_cents': 0, 'total_cents': 100}; mutant result: {'subtotal_cents': 2250, 'total_cents': 2350}. Restore the stated rule and rerun regression cases.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Receipt calculator

Build a receipt from named price_cents and quantity values using nonnegative integer literal fixtures. Print a labeled subtotal and a total with a fixed 100-cent fee. Input parsing and invalid-input rejection are introduced in later milestones.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "input": {
      "price_cents": 750,
      "quantity": 3
    },
    "expected": {
      "subtotal_cents": 2250,
      "total_cents": 2350
    }
  },
  {
    "input": {
      "price_cents": 750,
      "quantity": 0
    },
    "expected": {
      "subtotal_cents": 0,
      "total_cents": 100
    }
  },
  {
    "input": {
      "price_cents": 1000,
      "quantity": 3
    },
    "expected": {
      "subtotal_cents": 3000,
      "total_cents": 3100
    }
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 2. Decisions and repeated work

**Unit ID:** `csharp-m02` · **Before this unit:** csharp-m01

C# is statically typed; decimal is appropriate for decimal quantities and nullable references need explicit attention. Repetition must have a documented termination condition; in functional courses express it with recursive cases.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Comparisons and truth values — read-and-retrieve

Read the assigned text/code. Write a minimal C# syntax example for comparisons and truth values from memory. Predict the first case before running anything, then record the parser/compiler result. Explain: Why test ages 11, 12, 64 and 65 rather than only age 30?

**Exercise:** Syntax and prediction drill: write the smallest valid C# construct for comparisons and truth values, predict the result for the first case, then use the local diagnostic adapter when available. A missing adapter is not a learner failure.

**Written/code reading:** [Learn the C# Programming Language – Full Book for Beginners](https://www.freecodecamp.org/news/learn-csharp-book/) — Basic if/else Conditional Logic; Implementing if/else if/else Conditional Logic; More Complex Conditional Expressions; C# Loops; The for Loop; The while Loop; The do-while Loop; The foreach Loop. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Why test ages 11, 12, 64 and 65 rather than only age 30?

**Answer check:** They lie on either side of the category boundaries and reveal misplaced comparisons or overlapping branches.

### 2. Exclusive branches and boundary values — implement

Implement the stated behavior from a blank file in C#. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Implement the single-traveler fare rule before processing a list.

**Implementation cases:**

```json
[
  {
    "id": "csharp-m02-l02-case-01",
    "input": 11,
    "expected": 200
  },
  {
    "id": "csharp-m02-l02-case-02",
    "input": 12,
    "expected": 500
  },
  {
    "id": "csharp-m02-l02-case-03",
    "input": 65,
    "expected": 300
  },
  {
    "id": "csharp-m02-l02-case-04",
    "input": -1,
    "expected": "invalid age"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to exclusive branches and boundary values in C#; the result must agree with the first implementation case.

### 3. Bounded loops or recursive repetition — debug-and-explain

Debug from evidence, not guesswork. Seed this named defect: Temporarily return the first case result for every input instead of applying the rule. Run the witness case, record its expected and observed results, repair the smallest cause, then rerun the complete project suite.

**Exercise:** Seed this named defect: Temporarily return the first case result for every input instead of applying the rule. The witness case must fail before repair and pass afterward; keep the contract unchanged.

**Named debugging witness:**

```json
{
  "kind": "hard-coded-first-result",
  "mutation": "Temporarily return the first case result for every input instead of applying the rule.",
  "seed_case_index": 0,
  "witness_case_index": 1,
  "witness_input": [],
  "expected": {
    "fares": [],
    "total_cents": 0
  },
  "mutant_result": {
    "fares": [
      200,
      200,
      500,
      500,
      300,
      300
    ],
    "total_cents": 2000
  },
  "evaluation": "automated_if_project_runner_is_available"
}
```

**Retrieval:** Which named defect did the witness case expose, and why did the smallest repair restore the contract?

**Answer check:** The mutated rule conflicts with its witness case; repair changes that rule only and leaves other accepted cases passing. automated_if_project_runner_is_available

**Additional interactive mini-projects:** `fare`, `running-total`. Full contracts and cases are in [the executable exercise bank](<../data/interactive-tasks.json>). For this track these are manual/conceptual transfer tasks until its isolated runtime adapter is verified; the CLI currently executes Python/JavaScript only.

### Predict before running

- **Boundary branch** (language-neutral pseudocode; not executable source): age = 12; if age < 12 return 200; else if age < 65 return 500; else return 300

- **Empty repetition** (language-neutral pseudocode; not executable source): total = 0; for each item in [] add item to total; report total

- **Loop trace** (language-neutral pseudocode; not executable source): n = 4; total = 0; while n > 0: total = total + n; n = n - 1; report total

Record the JSON value and explanation before checking the answer; the course data contains the exact expected value for deterministic comparison.

### Mastery checkpoint (five questions, 20 points each)

- **explain:** Why test ages 11, 12, 64 and 65 rather than only age 30? Answer criterion: They lie on either side of the category boundaries and reveal misplaced comparisons or overlapping branches.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: 200

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: {'fares': [], 'total_cents': 0}

- **diagnose:** Apply the seeded fault: Temporarily return the first case result for every input instead of applying the rule. Which witness case exposes it, and what is the smallest repair? Answer criterion: Witness expected: {'fares': [], 'total_cents': 0}; mutant result: {'fares': [200, 200, 500, 500, 300, 300], 'total_cents': 2000}. Restore the stated rule and rerun regression cases.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Fare desk

For integer age 0–120, charge 200 cents below 12, 500 cents from 12 through 64, and 300 cents from 65 onward. Reject other ages. Produce one fare per traveler and the total for a list, including the empty list. Use explicit branches and bounded repetition.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "input": [
      0,
      11,
      12,
      64,
      65,
      120
    ],
    "expected": {
      "fares": [
        200,
        200,
        500,
        500,
        300,
        300
      ],
      "total_cents": 2000
    }
  },
  {
    "input": [],
    "expected": {
      "fares": [],
      "total_cents": 0
    }
  },
  {
    "input": [
      -1
    ],
    "expected": "invalid age"
  },
  {
    "input": [
      121
    ],
    "expected": "invalid age"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 3. Functions and contracts

**Unit ID:** `csharp-m03` · **Before this unit:** csharp-m02

Methods have declared contracts; prefer explicit return values over unnecessary ref or out parameters.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Parameters versus arguments — read-and-retrieve

Read the assigned text/code. Write a minimal C# syntax example for parameters versus arguments from memory. Predict the first case before running anything, then record the parser/compiler result. Explain: What is the difference between printing a result and returning it?

**Exercise:** Syntax and prediction drill: write the smallest valid C# construct for parameters versus arguments, predict the result for the first case, then use the local diagnostic adapter when available. A missing adapter is not a learner failure.

**Written/code reading:** [Learn the C# Programming Language – Full Book for Beginners](https://www.freecodecamp.org/news/learn-csharp-book/) — Useful C# Built-in String Methods; C# Methods; Introduction to Methods in C; The Structure of Methods. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Written/code reading:** [The C# Class Handbook – Types of Classes with Code Examples](https://www.freecodecamp.org/news/classes-in-c-sharp-handbook-with-examples/) — How to Use Static Methods in  Program.cs; When to Use Statice Classes vs Methods; Understanding Abstract Classes and Abstract Methods. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** What is the difference between printing a result and returning it?

**Answer check:** Printing is an output side effect; returning supplies a value that the caller can compose, check or display independently.

### 2. Return values and local scope — implement

Implement the stated behavior from a blank file in C#. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Implement c_to_f(c) = c * 9 / 5 + 32. Choose numeric types that do not accidentally perform integer-only division.

**Implementation cases:**

```json
[
  {
    "id": "csharp-m03-l02-case-01",
    "input": 0,
    "expected": 32
  },
  {
    "id": "csharp-m03-l02-case-02",
    "input": 100,
    "expected": 212
  },
  {
    "id": "csharp-m03-l02-case-03",
    "input": -40,
    "expected": -40
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to return values and local scope in C#; the result must agree with the first implementation case.

### 3. Decomposition and repeatable checks — debug-and-explain

Debug from evidence, not guesswork. Seed this named defect: Temporarily return the first case result for every input instead of applying the rule. Run the witness case, record its expected and observed results, repair the smallest cause, then rerun the complete project suite.

**Exercise:** Seed this named defect: Temporarily return the first case result for every input instead of applying the rule. The witness case must fail before repair and pass afterward; keep the contract unchanged.

**Named debugging witness:**

```json
{
  "kind": "hard-coded-first-result",
  "mutation": "Temporarily return the first case result for every input instead of applying the rule.",
  "seed_case_index": 0,
  "witness_case_index": 1,
  "witness_input": {
    "fahrenheit": 32
  },
  "expected": {
    "celsius": 0
  },
  "mutant_result": {
    "fahrenheit": [
      32,
      212,
      -40
    ]
  },
  "evaluation": "automated_if_project_runner_is_available"
}
```

**Retrieval:** Which named defect did the witness case expose, and why did the smallest repair restore the contract?

**Answer check:** The mutated rule conflicts with its witness case; repair changes that rule only and leaves other accepted cases passing. automated_if_project_runner_is_available

**Additional interactive mini-projects:** `temperature`, `clamp`. Full contracts and cases are in [the executable exercise bank](<../data/interactive-tasks.json>). For this track these are manual/conceptual transfer tasks until its isolated runtime adapter is verified; the CLI currently executes Python/JavaScript only.

### Predict before running

- **Return and caller** (language-neutral pseudocode; not executable source): define double(x): return x * 2; a = 5; result = double(a); report [a, result]

- **Composition** (language-neutral pseudocode; not executable source): define increment(x): return x + 1; report increment(increment(3))

- **Local scope** (language-neutral pseudocode; not executable source): x = 8; define local(): x = 2; return x; report [local(), x] (local binding is independent)

Record the JSON value and explanation before checking the answer; the course data contains the exact expected value for deterministic comparison.

### Mastery checkpoint (five questions, 20 points each)

- **explain:** What is the difference between printing a result and returning it? Answer criterion: Printing is an output side effect; returning supplies a value that the caller can compose, check or display independently.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: 32

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: {'celsius': 0}

- **diagnose:** Apply the seeded fault: Temporarily return the first case result for every input instead of applying the rule. Which witness case exposes it, and what is the smallest repair? Answer criterion: Witness expected: {'celsius': 0}; mutant result: {'fahrenheit': [32, 212, -40]}. Restore the stated rule and rerun regression cases.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Temperature toolkit

Create c_to_f and f_to_c operations that return numbers without printing. Add a separate presentation layer for a list of Celsius readings. Numeric input is supplied as literals; parsing comes later. Compare floating-point results with absolute tolerance 0.000001.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "input": {
      "celsius": [
        0,
        100,
        -40
      ]
    },
    "expected": {
      "fahrenheit": [
        32,
        212,
        -40
      ]
    }
  },
  {
    "input": {
      "fahrenheit": 32
    },
    "expected": {
      "celsius": 0
    }
  },
  {
    "input": {
      "roundtrip_celsius": 17.5
    },
    "expected": 17.5,
    "absolute_tolerance": 1e-06
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 4. Collections and data transformation

**Unit ID:** `csharp-m04` · **Before this unit:** csharp-m03

Use List<T> and Dictionary<TKey,TValue>; LINQ deferred execution means timing and enumeration matter.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Sequences and keyed data — read-and-retrieve

Read the assigned text/code. Write a minimal C# syntax example for sequences and keyed data from memory. Predict the first case before running anything, then record the parser/compiler result. Explain: Why explicitly sort keys before producing a report?

**Exercise:** Syntax and prediction drill: write the smallest valid C# construct for sequences and keyed data, predict the result for the first case, then use the local diagnostic adapter when available. A missing adapter is not a learner failure.

**Written/code reading:** [Learn the C# Programming Language – Full Book for Beginners](https://www.freecodecamp.org/news/learn-csharp-book/) — C# Arrays; One-dimensional Arrays; Multi-dimensional Arrays; Jagged Arrays. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Why explicitly sort keys before producing a report?

**Answer check:** A map or hash may not promise the report order. Explicit ordering makes output predictable across runs and implementations.

### 2. Search, counting and duplicate policy — implement

Implement the stated behavior from a blank file in C#. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Produce the frequency map for the supplied token arrays; the result may be represented as a map or sorted key/count records.

**Implementation cases:**

```json
[
  {
    "id": "csharp-m04-l02-case-01",
    "input": [
      "code",
      "learn",
      "code"
    ],
    "expected": {
      "code": 2,
      "learn": 1
    }
  },
  {
    "id": "csharp-m04-l02-case-02",
    "input": [],
    "expected": {}
  },
  {
    "id": "csharp-m04-l02-case-03",
    "input": [
      "a",
      "a",
      "b"
    ],
    "expected": {
      "a": 2,
      "b": 1
    }
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to search, counting and duplicate policy in C#; the result must agree with the first implementation case.

### 3. Stable output and empty inputs — debug-and-explain

Debug from evidence, not guesswork. Seed this named defect: Temporarily return the first case result for every input instead of applying the rule. Run the witness case, record its expected and observed results, repair the smallest cause, then rerun the complete project suite.

**Exercise:** Seed this named defect: Temporarily return the first case result for every input instead of applying the rule. The witness case must fail before repair and pass afterward; keep the contract unchanged.

**Named debugging witness:**

```json
{
  "kind": "hard-coded-first-result",
  "mutation": "Temporarily return the first case result for every input instead of applying the rule.",
  "seed_case_index": 0,
  "witness_case_index": 1,
  "witness_input": [],
  "expected": {
    "counts": [],
    "total_tokens": 0,
    "unique_tokens": 0
  },
  "mutant_result": {
    "counts": [
      [
        "code",
        2
      ],
      [
        "learn",
        1
      ]
    ],
    "total_tokens": 3,
    "unique_tokens": 2
  },
  "evaluation": "automated_if_project_runner_is_available"
}
```

**Retrieval:** Which named defect did the witness case expose, and why did the smallest repair restore the contract?

**Answer check:** The mutated rule conflicts with its witness case; repair changes that rule only and leaves other accepted cases passing. automated_if_project_runner_is_available

**Additional interactive mini-projects:** `tokens`, `stable-unique`. Full contracts and cases are in [the executable exercise bank](<../data/interactive-tasks.json>). For this track these are manual/conceptual transfer tasks until its isolated runtime adapter is verified; the CLI currently executes Python/JavaScript only.

### Predict before running

- **Duplicate counting** (language-neutral pseudocode; not executable source): count each token in [a, b, a, a]; report sorted [token,count] records

- **Search termination** (language-neutral pseudocode; not executable source): Find the first index of x in [a, x, x]; indices start at 0; report the index

- **No aliasing assumption** (language-neutral pseudocode; not executable source): a = [1,2]; b = an independent copy of a; append 3 to b; report [a,b]

Record the JSON value and explanation before checking the answer; the course data contains the exact expected value for deterministic comparison.

### Required algorithm lab

Complete the [linear/binary search tradeoff lab](<../ALGORITHM-LABS.md>) in this language. Record its boundary cases, mutant repair and strategy explanation under `csharp-m04-search-tradeoff` before completing this milestone. Its canonical contract is shared across courses; execution remains manual until a dedicated adapter is enabled.

### Mastery checkpoint (five questions, 20 points each)

- **explain:** Why explicitly sort keys before producing a report? Answer criterion: A map or hash may not promise the report order. Explicit ordering makes output predictable across runs and implementations.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: {'code': 2, 'learn': 1}

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: {'counts': [], 'total_tokens': 0, 'unique_tokens': 0}

- **diagnose:** Apply the seeded fault: Temporarily return the first case result for every input instead of applying the rule. Which witness case exposes it, and what is the smallest repair? Answer criterion: Witness expected: {'counts': [], 'total_tokens': 0, 'unique_tokens': 0}; mutant result: {'counts': [['code', 2], ['learn', 1]], 'total_tokens': 3, 'unique_tokens': 2}. Restore the stated rule and rerun regression cases.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Token frequency report

Count already-tokenized lowercase ASCII words. Do not introduce a full Unicode tokenizer yet. Return keys in lexicographic order and their counts; include total_tokens and unique_tokens. Processing must not modify the supplied token sequence.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "input": [
      "code",
      "learn",
      "code"
    ],
    "expected": {
      "counts": [
        [
          "code",
          2
        ],
        [
          "learn",
          1
        ]
      ],
      "total_tokens": 3,
      "unique_tokens": 2
    }
  },
  {
    "input": [],
    "expected": {
      "counts": [],
      "total_tokens": 0,
      "unique_tokens": 0
    }
  },
  {
    "input": [
      "z",
      "a",
      "z",
      "a",
      "b"
    ],
    "expected": {
      "counts": [
        [
          "a",
          2
        ],
        [
          "b",
          1
        ],
        [
          "z",
          2
        ]
      ],
      "total_tokens": 5,
      "unique_tokens": 3
    }
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 5. Language-specific abstraction

**Unit ID:** `csharp-m05` · **Before this unit:** csharp-m04

Records express data; interfaces express behavior; distinguish reference and value semantics.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Domain model — read-and-retrieve

Before coding Typed lending model, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant. Read the assigned explanation and connect each requirement to an observable check.

**Exercise:** Before coding Typed lending model, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant.

**Written/code reading:** [Learn the C# Programming Language – Full Book for Beginners](https://www.freecodecamp.org/news/learn-csharp-book/) — The Structure of Methods; C# Classes; The class keyword; C# Structs; Key differences between a Class and a Struct.; Use a Struct in Code; Enums and Switch Statements; Introduction to Enums. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Written/code reading:** [The C# Class Handbook – Types of Classes with Code Examples](https://www.freecodecamp.org/news/classes-in-c-sharp-handbook-with-examples/) — Static Classes in C Sharp; Example of a Static Class in C; When to Use Statice Classes vs Methods; Key Points to Remember About Static Classes in C; Sealed Classes in C Sharp; Example of a Sealed Class in C; How to Use the Sealed Rectangle Class in the Program.cs; When to Use Sealed Classes. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Which project invariant must hold before and after this operation, and which case demonstrates it?

**Answer check:** Name a requirement from this project brief, its preconditions, and the corresponding normal/rejected observation; do not invent a new rule.

### 2. Valid state and invariants — implement

Implement the stated behavior from a blank file in C#. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Implement the smallest valid operation for Typed lending model; then implement the rejected-input behavior before adding the remaining features. Required project contract: record-like data; interface service; nullable results handled explicitly.

**Implementation cases:**

```json
[
  {
    "id": "csharp-m05-l02-case-01",
    "scenario": "Demonstrate Typed lending model requirement: record-like data",
    "expected": "record-like data is observable in a normal case and explained",
    "method": "manual reproducible check"
  },
  {
    "id": "csharp-m05-l02-case-02",
    "scenario": "Demonstrate Typed lending model requirement: interface service",
    "expected": "interface service is observable in a normal case and explained",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to valid state and invariants in C#; the result must agree with the first implementation case.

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
  "witness_input": "Demonstrate Typed lending model requirement: interface service",
  "expected": "interface service is observable in a normal case and explained",
  "mutant_result": "record-like data is observable in a normal case and explained",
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

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: record-like data is observable in a normal case and explained

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: interface service is observable in a normal case and explained

- **diagnose:** Apply the seeded fault: Temporarily return the first case result for every input instead of applying the rule. Which witness case exposes it, and what is the smallest repair? Answer criterion: Witness expected: interface service is observable in a normal case and explained; mutant result: record-like data is observable in a normal case and explained. Restore the stated rule and rerun regression cases.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Typed lending model

record-like data; interface service; nullable results handled explicitly. Implement each semicolon-separated requirement, not only the project name.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Demonstrate Typed lending model requirement: record-like data",
    "expected": "record-like data is observable in a normal case and explained",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Demonstrate Typed lending model requirement: interface service",
    "expected": "interface service is observable in a normal case and explained",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Demonstrate Typed lending model requirement: nullable results handled explicitly",
    "expected": "nullable results handled explicitly is observable in a normal case and explained",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Malformed input or prohibited transition",
    "expected": "Rejected without corrupting previously accepted state",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 6. Inputs, outputs and boundaries

**Unit ID:** `csharp-m06` · **Before this unit:** csharp-m05

Use System.Text.Json and using/disposal; validate input before creating domain objects.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Fixture parsing or domain inputs — read-and-retrieve

Before coding JSON report importer, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant. Read the assigned explanation and connect each requirement to an observable check.

**Exercise:** Before coding JSON report importer, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant.

**Written/code reading:** [Learn the C# Programming Language – Full Book for Beginners](https://www.freecodecamp.org/news/learn-csharp-book/) — C# Exception Handling; Video on Asynchronous Programming in C. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Which project invariant must hold before and after this operation, and which case demonstrates it?

**Answer check:** Name a requirement from this project brief, its preconditions, and the corresponding normal/rejected observation; do not invent a new rule.

### 2. Validation and failure outcomes — implement

Implement the stated behavior from a blank file in C#. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Implement the smallest valid operation for JSON report importer; then implement the rejected-input behavior before adding the remaining features. Required project contract: System.Text.Json; domain validation; malformed input returns a useful diagnostic.

**Implementation cases:**

```json
[
  {
    "id": "csharp-m06-l02-case-01",
    "scenario": "Read two valid fixture records matching learner-documented schema",
    "expected": "Both imported with same IDs/values and deterministic order",
    "method": "manual reproducible check"
  },
  {
    "id": "csharp-m06-l02-case-02",
    "scenario": "Malformed third record or missing required field",
    "expected": "Record/line-specific diagnostic; no silent type coercion",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to validation and failure outcomes in C#; the result must agree with the first implementation case.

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
  "witness_input": "Malformed third record or missing required field",
  "expected": "Record/line-specific diagnostic; no silent type coercion",
  "mutant_result": "Both imported with same IDs/values and deterministic order",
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

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: Both imported with same IDs/values and deterministic order

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Record/line-specific diagnostic; no silent type coercion

- **diagnose:** Apply the seeded fault: Temporarily return the first case result for every input instead of applying the rule. Which witness case exposes it, and what is the smallest repair? Answer criterion: Witness expected: Record/line-specific diagnostic; no silent type coercion; mutant result: Both imported with same IDs/values and deterministic order. Restore the stated rule and rerun regression cases.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: JSON report importer

System.Text.Json; domain validation; malformed input returns a useful diagnostic. Implement each semicolon-separated requirement, not only the project name.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Read two valid fixture records matching learner-documented schema",
    "expected": "Both imported with same IDs/values and deterministic order",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Malformed third record or missing required field",
    "expected": "Record/line-specific diagnostic; no silent type coercion",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Missing/unreadable file",
    "expected": "Useful I/O failure; resources cleaned up and no success mislabeled",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 7. Testing, debugging and reliability

**Unit ID:** `csharp-m07` · **Before this unit:** csharp-m06

Tests are examples of the contract, not proofs of all behavior. Separate expected results from observed results. A failure should identify the smallest reproducible input; never weaken a contract to make a faulty program pass.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Example-based checks — read-and-retrieve

Before coding Regression and repair lab, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant. Read the assigned explanation and connect each requirement to an observable check.

**Exercise:** Before coding Regression and repair lab, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant.

**Written/code reading:** [Learn the C# Programming Language – Full Book for Beginners](https://www.freecodecamp.org/news/learn-csharp-book/) — C# Exception Handling. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Which project invariant must hold before and after this operation, and which case demonstrates it?

**Answer check:** Name a requirement from this project brief, its preconditions, and the corresponding normal/rejected observation; do not invent a new rule.

### 2. Boundary/failure regression — implement

Implement the stated behavior from a blank file in C#. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Implement the smallest valid operation for Regression and repair lab; then implement the rejected-input behavior before adding the remaining features. Required project contract: Revisit Typed lending model and JSON report importer. Write reproducible checks for a normal case, boundary case and rejected case. Introduce one defect, prove a check detects it, repair it and add a regression check. Document the expected result rather than only reporting that a command exited..

**Implementation cases:**

```json
[
  {
    "id": "csharp-m07-l02-case-01",
    "scenario": "Demonstrate Typed lending model requirement: record-like data",
    "expected": "record-like data is observable in a normal case and explained",
    "method": "manual reproducible check"
  },
  {
    "id": "csharp-m07-l02-case-02",
    "scenario": "Demonstrate Typed lending model requirement: interface service",
    "expected": "interface service is observable in a normal case and explained",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to boundary/failure regression in C#; the result must agree with the first implementation case.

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
  "witness_input": "Demonstrate Typed lending model requirement: interface service",
  "expected": "interface service is observable in a normal case and explained",
  "mutant_result": "record-like data is observable in a normal case and explained",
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

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: record-like data is observable in a normal case and explained

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: interface service is observable in a normal case and explained

- **diagnose:** Apply the seeded fault: Temporarily return the first case result for every input instead of applying the rule. Which witness case exposes it, and what is the smallest repair? Answer criterion: Witness expected: interface service is observable in a normal case and explained; mutant result: record-like data is observable in a normal case and explained. Restore the stated rule and rerun regression cases.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Regression and repair lab

Revisit Typed lending model and JSON report importer. Write reproducible checks for a normal case, boundary case and rejected case. Introduce one defect, prove a check detects it, repair it and add a regression check. Document the expected result rather than only reporting that a command exited.. Implement each semicolon-separated requirement, not only the project name.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Demonstrate Typed lending model requirement: record-like data",
    "expected": "record-like data is observable in a normal case and explained",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Demonstrate Typed lending model requirement: interface service",
    "expected": "interface service is observable in a normal case and explained",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Demonstrate Typed lending model requirement: nullable results handled explicitly",
    "expected": "nullable results handled explicitly is observable in a normal case and explained",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Malformed input or prohibited transition",
    "expected": "Rejected without corrupting previously accepted state",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Read two valid fixture records matching learner-documented schema",
    "expected": "Both imported with same IDs/values and deterministic order",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Malformed third record or missing required field",
    "expected": "Record/line-specific diagnostic; no silent type coercion",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Missing/unreadable file",
    "expected": "Useful I/O failure; resources cleaned up and no success mislabeled",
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

**Unit ID:** `csharp-m08` · **Before this unit:** csharp-m07

Start from a blank project, write the accepted input grammar and domain rules first, then implement one verified behavior at a time. Reuse your own earlier components only when their contracts fit. Record the toolchain and every assumption; no production deployment is required.

**Reading coverage:** Original activity/teaching note; no matching external topic claimed. Consult broader source only as optional reference.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Plan and decompose — read-and-retrieve

Before coding Console appointment planner, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant. Read the assigned explanation and connect each requirement to an observable check.

**Exercise:** Before coding Console appointment planner, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant.

**Retrieval:** Which project invariant must hold before and after this operation, and which case demonstrates it?

**Answer check:** Name a requirement from this project brief, its preconditions, and the corresponding normal/rejected observation; do not invent a new rule.

### 2. Build and verify — implement

Implement the stated behavior from a blank file in C#. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Implement the smallest valid operation for Console appointment planner; then implement the rejected-input behavior before adding the remaining features. Required project contract: validated bookings; conflict detection; JSON restart; nullable-aware compilation and tests.

**Implementation cases:**

```json
[
  {
    "id": "csharp-m08-l02-case-01",
    "scenario": "Add A=[540,600),B=[600,660) minutes",
    "expected": "Both accepted; adjacent half-open intervals do not overlap",
    "method": "manual reproducible check"
  },
  {
    "id": "csharp-m08-l02-case-02",
    "scenario": "Add C=[570,630) or end<=start",
    "expected": "Rejected; A/B unchanged",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to build and verify in C#; the result must agree with the first implementation case.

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
  "witness_input": "Add C=[570,630) or end<=start",
  "expected": "Rejected; A/B unchanged",
  "mutant_result": "Both accepted; adjacent half-open intervals do not overlap",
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

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: Both accepted; adjacent half-open intervals do not overlap

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Rejected; A/B unchanged

- **diagnose:** Apply the seeded fault: Temporarily return the first case result for every input instead of applying the rule. Which witness case exposes it, and what is the smallest repair? Answer criterion: Witness expected: Rejected; A/B unchanged; mutant result: Both accepted; adjacent half-open intervals do not overlap. Restore the stated rule and rerun regression cases.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Console appointment planner

validated bookings; conflict detection; JSON restart; nullable-aware compilation and tests. Implement each semicolon-separated requirement, not only the project name.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Add A=[540,600),B=[600,660) minutes",
    "expected": "Both accepted; adjacent half-open intervals do not overlap",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Add C=[570,630) or end<=start",
    "expected": "Rejected; A/B unchanged",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Save,reload,then duplicate A",
    "expected": "Accepted IDs/times preserved; duplicate rejected",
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
