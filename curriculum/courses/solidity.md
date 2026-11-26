# Solidity

**Category:** programming · **Sequence:** 8 milestones · **Level:** foundations to applied capstone

**Toolchain target:** Solidity 0.8.x; local test VM only

**Preparation:** Programming basics and integer arithmetic bridge

**Source coverage:** Substantive written course/handbook anchors verified. Modern extensions and exact lesson-to-reading mapping still need editorial review; this is not a provider-authored certification.

> This is an educational local-only course, not a security audit or production/deployment recommendation.

> Content status: 8 required milestone projects plus 3 optional portfolio projects. The checker provides source diagnostics, structured test plans and a CI-tested isolated Python/JavaScript runner. Other runtime adapters remain incomplete.

## Getting started

Choose this language independently. Work in milestone order. Complete three distinct lesson sessions and the required project before attempting the next milestone. Finish optional portfolio projects after the capstone for additional transfer practice. See [progression rules](<../DESIGN.md>) and [bridges](<../BRIDGES.md>).

## Written sources

**Checker coverage for this track:** source diagnostics: adapter_required; behavior: adapter_required. No track is fully automated yet.

- [Learn Solidity – A Handbook for Smart Contract Development](https://www.freecodecamp.org/news/learn-solidity-handbook/) — freeCodeCamp. Manual HTTP200 article inspection confirms 29 written topic sections with inline code, HTML table code examples and images. Optional video links are excluded.

## Original first example

```solidity
// SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.20;
contract Receipt {
    function totalCents() external pure returns (uint256) {
        return 750 * 3;
    }
}
```

Predict the result before running. For arithmetic examples the computed numeric value is **2250**; whitespace/presentation may differ by runtime. Change the quantity to 0 and then 4; explain the new result. HTML/CSS examples are inspected in the browser rather than treated as numeric programs.

## Syntax reference

Place these in a local Solidity0.8.x test contract. Checked arithmetic reverts on overflow; mappings do not enumerate their keys.

These fragments need the language context stated above; they are a reference across milestones, not all prerequisites for the first lesson. Reconstruct each relevant construct from memory during its unit.

**Bindings / domain structure:**

```solidity
uint256 count = 3;
if (count > 0) { count -= 1; }
```

**Control / procedure or composition:**

```solidity
function twice(uint256 value) public pure returns(uint256) { return value * 2; }
```

**Collections / domain data:**

```solidity
uint256[] memory items = new uint256[](2);
items[0] = 1; items[1] = 2;
```

## 1. First program and values

**Unit ID:** `solidity-m01` · **Before this unit:** preparation bridge only

Contracts execute against state; uint arithmetic is checked in ordinary Solidity 0.8 code. Every external input is untrusted.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Running source and reading errors — read-and-retrieve

Read the assigned text/code. Write a minimal Solidity syntax example for running source and reading errors from memory. Predict the first case before running anything, then record the parser/compiler result. Explain: Why keep this exercise in integer cents rather than round floating-point money after every operation?

**Exercise:** Syntax and prediction drill: write the smallest valid Solidity construct for running source and reading errors, predict the result for the first case, then use the local diagnostic adapter when available. A missing adapter is not a learner failure.

**Written/code reading:** [Learn Solidity – A Handbook for Smart Contract Development](https://www.freecodecamp.org/news/learn-solidity-handbook/) — How to Declare Variables and Functions in Solidity; Variable Scope in Smart Contracts. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Why keep this exercise in integer cents rather than round floating-point money after every operation?

**Answer check:** The contract uses whole cents. Integer arithmetic preserves the exact subtotal; decimal display can be handled separately.

### 2. Values, types and arithmetic — implement

Implement the stated behavior from a blank file in Solidity. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Calculate subtotal_cents = price_cents * quantity for the three supplied cases. Change only the values, not the arithmetic expression. Call the function on a local test VM only.

**Implementation cases:**

```json
[
  {
    "id": "solidity-m01-l02-case-01",
    "input": {
      "price_cents": 750,
      "quantity": 3
    },
    "expected": 2250
  },
  {
    "id": "solidity-m01-l02-case-02",
    "input": {
      "price_cents": 750,
      "quantity": 0
    },
    "expected": 0
  },
  {
    "id": "solidity-m01-l02-case-03",
    "input": {
      "price_cents": 1000,
      "quantity": 3
    },
    "expected": 3000
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to values, types and arithmetic in Solidity; the result must agree with the first implementation case.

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

Build a receipt from named price_cents and quantity values using nonnegative integer literal fixtures. Print a labeled subtotal and a total with a fixed 100-cent fee. Input parsing and invalid-input rejection are introduced in later milestones. Express operations as pure/view functions in a local test contract; no ordinary console stdin or file access is assumed.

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

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract. Local VM only; no production contracts, real funds, wallet secrets or network deployment.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 2. Decisions and repeated work

**Unit ID:** `solidity-m02` · **Before this unit:** solidity-m01

Contracts execute against state; uint arithmetic is checked in ordinary Solidity 0.8 code. Every external input is untrusted. Repetition must have a documented termination condition; in functional courses express it with recursive cases.

**Reading coverage:** Original activity/teaching note; no matching external topic claimed. Consult broader source only as optional reference.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Comparisons and truth values — read-and-retrieve

Read the assigned text/code. Write a minimal Solidity syntax example for comparisons and truth values from memory. Predict the first case before running anything, then record the parser/compiler result. Explain: Why test ages 11, 12, 64 and 65 rather than only age 30?

**Exercise:** Syntax and prediction drill: write the smallest valid Solidity construct for comparisons and truth values, predict the result for the first case, then use the local diagnostic adapter when available. A missing adapter is not a learner failure.

**Retrieval:** Why test ages 11, 12, 64 and 65 rather than only age 30?

**Answer check:** They lie on either side of the category boundaries and reveal misplaced comparisons or overlapping branches.

### 2. Exclusive branches and boundary values — implement

Implement the stated behavior from a blank file in Solidity. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Implement the single-traveler fare rule before processing a list. Call the function on a local test VM only.

**Implementation cases:**

```json
[
  {
    "id": "solidity-m02-l02-case-01",
    "input": 11,
    "expected": 200
  },
  {
    "id": "solidity-m02-l02-case-02",
    "input": 12,
    "expected": 500
  },
  {
    "id": "solidity-m02-l02-case-03",
    "input": 65,
    "expected": 300
  },
  {
    "id": "solidity-m02-l02-case-04",
    "input": -1,
    "expected": "invalid age"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to exclusive branches and boundary values in Solidity; the result must agree with the first implementation case.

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

For integer age 0–120, charge 200 cents below 12, 500 cents from 12 through 64, and 300 cents from 65 onward. Reject other ages. Produce one fare per traveler and the total for a list, including the empty list. Use explicit branches and bounded repetition. Express operations as pure/view functions in a local test contract; no ordinary console stdin or file access is assumed.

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

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract. Local VM only; no production contracts, real funds, wallet secrets or network deployment.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 3. Functions and contracts

**Unit ID:** `solidity-m03` · **Before this unit:** solidity-m02

Use int256 parameters and return values with an explicit hundredths-of-a-degree scale. Pure functions cannot read or update storage. Multiply before signed division, which truncates toward zero; there is no floating-point runtime arithmetic in this exercise.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Parameters versus arguments — read-and-retrieve

Read the assigned text/code. Write a minimal Solidity syntax example for parameters versus arguments from memory. Predict the first case before running anything, then record the parser/compiler result. Explain: Why does a signed fixed-point conversion need explicit units and a rounding rule?

**Exercise:** Syntax and prediction drill: write the smallest valid Solidity construct for parameters versus arguments, predict the result for the first case, then use the local diagnostic adapter when available. A missing adapter is not a learner failure.

**Written/code reading:** [Learn Solidity – A Handbook for Smart Contract Development](https://www.freecodecamp.org/news/learn-solidity-handbook/) — How to Declare Variables and Functions in Solidity; Variable Scope in Smart Contracts; What are Function Modifiers?; Inheritance with Constructor Parameters; How to Call Contracts and Use the Fallback Function. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Why does a signed fixed-point conversion need explicit units and a rounding rule?

**Answer check:** The integer 1750 represents 17.50 degrees, not 1750 degrees. Signed integer division truncates toward zero, so inverse conversion may lose a hundredth; tests assert the stated integer result exactly.

### 2. Return values and local scope — implement

Implement the stated behavior from a blank file in Solidity. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Implement the two signed, scaled-integer pure functions. Predict cToF(-1)=3199 and fToC(3199)=0 before running, then explain why truncation toward zero is not floor division. Call the function on a local test VM only.

**Implementation cases:**

```json
[
  {
    "id": "solidity-m03-l02-case-01",
    "input": {
      "operation": "c_to_f",
      "value_hundredths": -1
    },
    "expected": 3199
  },
  {
    "id": "solidity-m03-l02-case-02",
    "input": {
      "operation": "f_to_c",
      "value_hundredths": 3199
    },
    "expected": 0
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to return values and local scope in Solidity; the result must agree with the first implementation case.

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
    "operation": "f_to_c",
    "values_hundredths": [
      -4000,
      3200,
      21200,
      6350,
      3199,
      3201
    ]
  },
  "expected": [
    -4000,
    0,
    10000,
    1750,
    0,
    0
  ],
  "mutant_result": [
    -4000,
    3200,
    21200,
    6350,
    3199,
    3201
  ],
  "evaluation": "automated_if_project_runner_is_available"
}
```

**Retrieval:** Which named defect did the witness case expose, and why did the smallest repair restore the contract?

**Answer check:** The mutated rule conflicts with its witness case; repair changes that rule only and leaves other accepted cases passing. automated_if_project_runner_is_available

**Additional interactive mini-projects:** `clamp`. Full contracts and cases are in [the executable exercise bank](<../data/interactive-tasks.json>). For this track these are manual/conceptual transfer tasks until its isolated runtime adapter is verified; the CLI currently executes Python/JavaScript only.

### Predict before running

- **Return and caller** (language-neutral pseudocode; not executable source): define double(x): return x * 2; a = 5; result = double(a); report [a, result]

- **Composition** (language-neutral pseudocode; not executable source): define increment(x): return x + 1; report increment(increment(3))

- **Local scope** (language-neutral pseudocode; not executable source): x = 8; define local(): x = 2; return x; report [local(), x] (local binding is independent)

Record the JSON value and explanation before checking the answer; the course data contains the exact expected value for deterministic comparison.

### Mastery checkpoint (five questions, 20 points each)

- **explain:** Why does a signed fixed-point conversion need explicit units and a rounding rule? Answer criterion: The integer 1750 represents 17.50 degrees, not 1750 degrees. Signed integer division truncates toward zero, so inverse conversion may lose a hundredth; tests assert the stated integer result exactly.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: 3199

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: [-4000, 0, 10000, 1750, 0, 0]

- **diagnose:** Apply the seeded fault: Temporarily return the first case result for every input instead of applying the rule. Which witness case exposes it, and what is the smallest repair? Answer criterion: Witness expected: [-4000, 0, 10000, 1750, 0, 0]; mutant result: [-4000, 3200, 21200, 6350, 3199, 3201]. Restore the stated rule and rerun regression cases.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Signed fixed-point temperature toolkit

Implement external pure cToF(int256 c100) and fToC(int256 f100), returning int256 values in hundredths of a degree. Inputs are signed integers from -1000000 through 1000000. Use cToF(c100) = (c100 * 9) / 5 + 3200 and fToC(f100) = ((f100 - 3200) * 5) / 9. Solidity integer division truncates toward zero; multiply before dividing. Do not use floating-point variables or a tolerance. Test each function independently on a local VM; rounding can lose one hundredth on a roundtrip. Express operations as pure/view functions in a local test contract; no ordinary console stdin or file access is assumed.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "input": {
      "operation": "c_to_f",
      "values_hundredths": [
        -4000,
        0,
        10000,
        1750,
        -1,
        1
      ]
    },
    "expected": [
      -4000,
      3200,
      21200,
      6350,
      3199,
      3201
    ]
  },
  {
    "input": {
      "operation": "f_to_c",
      "values_hundredths": [
        -4000,
        3200,
        21200,
        6350,
        3199,
        3201
      ]
    },
    "expected": [
      -4000,
      0,
      10000,
      1750,
      0,
      0
    ]
  },
  {
    "input": {
      "operation": "roundtrip",
      "value_hundredths": 1751
    },
    "expected": 1750
  },
  {
    "input": {
      "operation": "c_to_f",
      "values_hundredths": [
        -1000000,
        1000000
      ]
    },
    "expected": [
      -1796800,
      1803200
    ]
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract. Local VM only; no production contracts, real funds, wallet secrets or network deployment.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 4. Collections and data transformation

**Unit ID:** `solidity-m04` · **Before this unit:** solidity-m03

Storage, memory and calldata have different lifetimes and costs; mappings do not provide general key enumeration.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Sequences and keyed data — read-and-retrieve

Read the assigned text/code. Write a minimal Solidity syntax example for sequences and keyed data from memory. Predict the first case before running anything, then record the parser/compiler result. Explain: Why explicitly sort keys before producing a report?

**Exercise:** Syntax and prediction drill: write the smallest valid Solidity construct for sequences and keyed data, predict the result for the first case, then use the local diagnostic adapter when available. A missing adapter is not a learner failure.

**Written/code reading:** [Learn Solidity – A Handbook for Smart Contract Development](https://www.freecodecamp.org/news/learn-solidity-handbook/) — How to Declare and Initialize Arrays in Solidity; Hashing, ABI Encoding and Decoding. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Why explicitly sort keys before producing a report?

**Answer check:** A map or hash may not promise the report order. Explicit ordering makes output predictable across runs and implementations.

### 2. Search, counting and duplicate policy — implement

Implement the stated behavior from a blank file in Solidity. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Produce the frequency map for the supplied token arrays; the result may be represented as a map or sorted key/count records. Call the function on a local test VM only.

**Implementation cases:**

```json
[
  {
    "id": "solidity-m04-l02-case-01",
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
    "id": "solidity-m04-l02-case-02",
    "input": [],
    "expected": {}
  },
  {
    "id": "solidity-m04-l02-case-03",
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

**Answer check:** Use a construct appropriate to search, counting and duplicate policy in Solidity; the result must agree with the first implementation case.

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

Complete the [linear/binary search tradeoff lab](<../ALGORITHM-LABS.md>) in this language. Record its boundary cases, mutant repair and strategy explanation under `solidity-m04-search-tradeoff` before completing this milestone. Its canonical contract is shared across courses; execution remains manual until a dedicated adapter is enabled.

### Mastery checkpoint (five questions, 20 points each)

- **explain:** Why explicitly sort keys before producing a report? Answer criterion: A map or hash may not promise the report order. Explicit ordering makes output predictable across runs and implementations.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: {'code': 2, 'learn': 1}

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: {'counts': [], 'total_tokens': 0, 'unique_tokens': 0}

- **diagnose:** Apply the seeded fault: Temporarily return the first case result for every input instead of applying the rule. Which witness case exposes it, and what is the smallest repair? Answer criterion: Witness expected: {'counts': [], 'total_tokens': 0, 'unique_tokens': 0}; mutant result: {'counts': [['code', 2], ['learn', 1]], 'total_tokens': 3, 'unique_tokens': 2}. Restore the stated rule and rerun regression cases.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Token frequency report

Count already-tokenized lowercase ASCII words. Do not introduce a full Unicode tokenizer yet. Return keys in lexicographic order and their counts; include total_tokens and unique_tokens. Processing must not modify the supplied token sequence. Express operations as pure/view functions in a local test contract; no ordinary console stdin or file access is assumed.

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

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract. Local VM only; no production contracts, real funds, wallet secrets or network deployment.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 5. Language-specific abstraction

**Unit ID:** `solidity-m05` · **Before this unit:** solidity-m04

State transitions, access control and checks-effects-interactions matter more than merely getting a contract to compile.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Domain model — read-and-retrieve

Before coding Local role-based registry, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant. Read the assigned explanation and connect each requirement to an observable check.

**Exercise:** Before coding Local role-based registry, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant.

**Written/code reading:** [Learn Solidity – A Handbook for Smart Contract Development](https://www.freecodecamp.org/news/learn-solidity-handbook/) — Interfaces and Abstract Contracts. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Which project invariant must hold before and after this operation, and which case demonstrates it?

**Answer check:** Name a requirement from this project brief, its preconditions, and the corresponding normal/rejected observation; do not invent a new rule.

### 2. Valid state and invariants — implement

Implement the stated behavior from a blank file in Solidity. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Implement the smallest valid operation for Local role-based registry; then implement the rejected-input behavior before adding the remaining features. Required project contract: explicit admin/member roles; checks before updates; rejected calls preserve storage.

**Implementation cases:**

```json
[
  {
    "id": "solidity-m05-l02-case-01",
    "scenario": "Authorized test admin updates local registry",
    "expected": "Allowed update",
    "method": "manual reproducible check"
  },
  {
    "id": "solidity-m05-l02-case-02",
    "scenario": "Non-admin attempts same update",
    "expected": "Revert; previous storage unchanged",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to valid state and invariants in Solidity; the result must agree with the first implementation case.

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
  "witness_input": "Non-admin attempts same update",
  "expected": "Revert; previous storage unchanged",
  "mutant_result": "Allowed update",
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

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: Allowed update

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Revert; previous storage unchanged

- **diagnose:** Apply the seeded fault: Temporarily return the first case result for every input instead of applying the rule. Which witness case exposes it, and what is the smallest repair? Answer criterion: Witness expected: Revert; previous storage unchanged; mutant result: Allowed update. Restore the stated rule and rerun regression cases.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Local role-based registry

explicit admin/member roles; checks before updates; rejected calls preserve storage. Implement each semicolon-separated requirement, not only the project name.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Authorized test admin updates local registry",
    "expected": "Allowed update",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Non-admin attempts same update",
    "expected": "Revert; previous storage unchanged",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Malformed or repeated prohibited request",
    "expected": "Rejected; no real chain or assets involved",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract. Local VM only; no production contracts, real funds, wallet secrets or network deployment.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 6. Inputs, outputs and boundaries

**Unit ID:** `solidity-m06` · **Before this unit:** solidity-m05

Exercise only on a local simulated chain with test accounts and no real assets, wallet keys or paid RPC.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Fixture parsing or domain inputs — read-and-retrieve

Before coding Simulated escrow transitions, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant. Read the assigned explanation and connect each requirement to an observable check.

**Exercise:** Before coding Simulated escrow transitions, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant.

**Written/code reading:** [Learn Solidity – A Handbook for Smart Contract Development](https://www.freecodecamp.org/news/learn-solidity-handbook/) — Error Handling in Solidity - Require, Assert, Revert. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Which project invariant must hold before and after this operation, and which case demonstrates it?

**Answer check:** Name a requirement from this project brief, its preconditions, and the corresponding normal/rejected observation; do not invent a new rule.

### 2. Validation and failure outcomes — implement

Implement the stated behavior from a blank file in Solidity. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Implement the smallest valid operation for Simulated escrow transitions; then implement the rejected-input behavior before adding the remaining features. Required project contract: local VM only; assert state transitions; reject duplicate settlement and unauthorized withdrawal.

**Implementation cases:**

```json
[
  {
    "id": "solidity-m06-l02-case-01",
    "scenario": "Test admin accepts local reservation A",
    "expected": "Valid state/event observed",
    "method": "manual reproducible check"
  },
  {
    "id": "solidity-m06-l02-case-02",
    "scenario": "Unauthorized account calls restricted operation",
    "expected": "Revert with unchanged storage",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to validation and failure outcomes in Solidity; the result must agree with the first implementation case.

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
  "witness_input": "Unauthorized account calls restricted operation",
  "expected": "Revert with unchanged storage",
  "mutant_result": "Valid state/event observed",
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

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: Valid state/event observed

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Revert with unchanged storage

- **diagnose:** Apply the seeded fault: Temporarily return the first case result for every input instead of applying the rule. Which witness case exposes it, and what is the smallest repair? Answer criterion: Witness expected: Revert with unchanged storage; mutant result: Valid state/event observed. Restore the stated rule and rerun regression cases.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Simulated escrow transitions

local VM only; assert state transitions; reject duplicate settlement and unauthorized withdrawal. Implement each semicolon-separated requirement, not only the project name.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Test admin accepts local reservation A",
    "expected": "Valid state/event observed",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Unauthorized account calls restricted operation",
    "expected": "Revert with unchanged storage",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Repeat completed settlement or invalid amount",
    "expected": "Rejected; no double payout or real assets",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract. Local VM only; no production contracts, real funds, wallet secrets or network deployment.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 7. Testing, debugging and reliability

**Unit ID:** `solidity-m07` · **Before this unit:** solidity-m06

Tests are examples of the contract, not proofs of all behavior. Separate expected results from observed results. A failure should identify the smallest reproducible input; never weaken a contract to make a faulty program pass.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Example-based checks — read-and-retrieve

Before coding Regression and repair lab, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant. Read the assigned explanation and connect each requirement to an observable check.

**Exercise:** Before coding Regression and repair lab, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant.

**Written/code reading:** [Learn Solidity – A Handbook for Smart Contract Development](https://www.freecodecamp.org/news/learn-solidity-handbook/) — Error Handling in Solidity - Require, Assert, Revert. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Which project invariant must hold before and after this operation, and which case demonstrates it?

**Answer check:** Name a requirement from this project brief, its preconditions, and the corresponding normal/rejected observation; do not invent a new rule.

### 2. Boundary/failure regression — implement

Implement the stated behavior from a blank file in Solidity. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Implement the smallest valid operation for Regression and repair lab; then implement the rejected-input behavior before adding the remaining features. Required project contract: Revisit Local role-based registry and Simulated escrow transitions. Write reproducible checks for a normal case, boundary case and rejected case. Introduce one defect, prove a check detects it, repair it and add a regression check. Document the expected result rather than only reporting that a command exited..

**Implementation cases:**

```json
[
  {
    "id": "solidity-m07-l02-case-01",
    "scenario": "Authorized test admin updates local registry",
    "expected": "Allowed update",
    "method": "manual reproducible check"
  },
  {
    "id": "solidity-m07-l02-case-02",
    "scenario": "Non-admin attempts same update",
    "expected": "Revert; previous storage unchanged",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to boundary/failure regression in Solidity; the result must agree with the first implementation case.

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
  "witness_input": "Non-admin attempts same update",
  "expected": "Revert; previous storage unchanged",
  "mutant_result": "Allowed update",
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

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: Allowed update

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Revert; previous storage unchanged

- **diagnose:** Apply the seeded fault: Temporarily return the first case result for every input instead of applying the rule. Which witness case exposes it, and what is the smallest repair? Answer criterion: Witness expected: Revert; previous storage unchanged; mutant result: Allowed update. Restore the stated rule and rerun regression cases.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Regression and repair lab

Revisit Local role-based registry and Simulated escrow transitions. Write reproducible checks for a normal case, boundary case and rejected case. Introduce one defect, prove a check detects it, repair it and add a regression check. Document the expected result rather than only reporting that a command exited.. Implement each semicolon-separated requirement, not only the project name.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Authorized test admin updates local registry",
    "expected": "Allowed update",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Non-admin attempts same update",
    "expected": "Revert; previous storage unchanged",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Malformed or repeated prohibited request",
    "expected": "Rejected; no real chain or assets involved",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Test admin accepts local reservation A",
    "expected": "Valid state/event observed",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Unauthorized account calls restricted operation",
    "expected": "Revert with unchanged storage",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Repeat completed settlement or invalid amount",
    "expected": "Rejected; no double payout or real assets",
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

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract. Local VM only; no production contracts, real funds, wallet secrets or network deployment.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 8. Independent capstone

**Unit ID:** `solidity-m08` · **Before this unit:** solidity-m07

Start from a blank project, write the accepted input grammar and domain rules first, then implement one verified behavior at a time. Reuse your own earlier components only when their contracts fit. Record the toolchain and every assumption; no production deployment is required.

**Reading coverage:** Original activity/teaching note; no matching external topic claimed. Consult broader source only as optional reference.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Plan and decompose — read-and-retrieve

Before coding Local-only reservation contract, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant. Read the assigned explanation and connect each requirement to an observable check.

**Exercise:** Before coding Local-only reservation contract, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant.

**Retrieval:** Which project invariant must hold before and after this operation, and which case demonstrates it?

**Answer check:** Name a requirement from this project brief, its preconditions, and the corresponding normal/rejected observation; do not invent a new rule.

### 2. Build and verify — implement

Implement the stated behavior from a blank file in Solidity. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Implement the smallest valid operation for Local-only reservation contract; then implement the rejected-input behavior before adding the remaining features. Required project contract: roles; bounded booking state; event assertions; revert tests; no real deployment, keys or assets.

**Implementation cases:**

```json
[
  {
    "id": "solidity-m08-l02-case-01",
    "scenario": "Test admin accepts local reservation A",
    "expected": "Valid state/event observed",
    "method": "manual reproducible check"
  },
  {
    "id": "solidity-m08-l02-case-02",
    "scenario": "Unauthorized account calls restricted operation",
    "expected": "Revert with unchanged storage",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to build and verify in Solidity; the result must agree with the first implementation case.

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
  "witness_input": "Unauthorized account calls restricted operation",
  "expected": "Revert with unchanged storage",
  "mutant_result": "Valid state/event observed",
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

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: Valid state/event observed

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Revert with unchanged storage

- **diagnose:** Apply the seeded fault: Temporarily return the first case result for every input instead of applying the rule. Which witness case exposes it, and what is the smallest repair? Answer criterion: Witness expected: Revert with unchanged storage; mutant result: Valid state/event observed. Restore the stated rule and rerun regression cases.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Local-only reservation contract

roles; bounded booking state; event assertions; revert tests; no real deployment, keys or assets. Implement each semicolon-separated requirement, not only the project name.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Test admin accepts local reservation A",
    "expected": "Valid state/event observed",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Unauthorized account calls restricted operation",
    "expected": "Revert with unchanged storage",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Repeat completed settlement or invalid amount",
    "expected": "Rejected; no double payout or real assets",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract. Local VM only; no production contracts, real funds, wallet secrets or network deployment.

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
