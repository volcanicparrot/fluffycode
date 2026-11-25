# Verilog

**Category:** hardware-description · **Sequence:** 8 milestones · **Level:** foundations to applied capstone

**Toolchain target:** Verilog-2001 compatible simulator (for example Icarus Verilog)

**Preparation:** Digital logic bridge

**Source coverage:** Substantive written course/handbook anchors verified. Modern extensions and exact lesson-to-reading mapping still need editorial review; this is not a provider-authored certification.

> Original simulation alternatives replace historic lab hardware. Do not advertise SystemVerilog or FPGA timing closure as covered.

> Content status: 8 required milestone projects plus 3 optional portfolio projects. The checker provides non-executing syntax adapters and structured test plans; an isolated behavior runner is not deployed.

## Getting started

Choose this language independently. Work in milestone order. Complete three distinct lesson sessions and the required project before attempting the next milestone. Finish optional portfolio projects after the capstone for additional transfer practice. See [progression rules](<../DESIGN.md>) and [bridges](<../BRIDGES.md>).

## Written sources

- [6.111 Introductory Digital Systems Laboratory — Spring 2006](https://ocw.mit.edu/courses/6-111-introductory-digital-systems-laboratory-spring-2006/) — MIT OpenCourseWare. Lecture index explicitly lists Introduction to Verilog - combinational logic (L3 PDF) and Simple sequential circuits and Verilog (L5 PDF). Labs explicitly state source files are template Verilog files to modify and list .v assets for digital design, traffic-light FSM, memory tester and Pong labs, plus written lab PDFs.

  - [Text/code material index](https://ocw.mit.edu/courses/6-111-introductory-digital-systems-laboratory-spring-2006/pages/lecture-notes/)

  - [Text/code material index](https://ocw.mit.edu/courses/6-111-introductory-digital-systems-laboratory-spring-2006/pages/labs/)

## Syntax reference

Verilog-2001 fragments describe concurrent hardware. Declare ports/register widths. Nonblocking assignments update clocked state; combinational blocks must assign every path.

These fragments need the language context stated above; they are a reference across milestones, not all prerequisites for the first lesson. Reconstruct each relevant construct from memory during its unit.

**Bindings / domain structure:**

```verilog
module gate(input a,b, output y);
  assign y = a ^ b;
endmodule
```

**Control / procedure or composition:**

```verilog
always @(posedge clk) begin
  if (reset) count <= 4'd0;
  else if (enable) count <= count + 4'd1;
end
```

**Collections / domain data:**

```verilog
wire [4:0] full_sum = {1'b0,a} + {1'b0,b};
```

## 1. Signals and combinational gates

**Unit ID:** `verilog-m01` · **Before this unit:** preparation bridge only

Signals represent hardware values. Continuous assignments describe combinational relationships; all input combinations should produce specified outputs.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Modules and ports — read-and-retrieve

Read the assigned text/code. Write a minimal Verilog syntax example for modules and ports from memory. Predict the first case before running anything, then record the parser/compiler result. Explain: Which observable requirement distinguishes a correct solution from one that only looks right?

**Exercise:** Syntax and prediction drill: write the smallest valid Verilog construct for modules and ports, predict the result for the first case, then use the local diagnostic adapter when available. A missing adapter is not a learner failure.

**Written/code reading:** [6.111 Introductory Digital Systems Laboratory — Spring 2006](https://ocw.mit.edu/courses/6-111-introductory-digital-systems-laboratory-spring-2006/) — combinational logic; Verilog combinational logic; sequential circuits and Verilog. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Which observable requirement distinguishes a correct solution from one that only looks right?

**Answer check:** AND outputs 0,0,0,1; XOR outputs 0,1,1,0 in that input order.

### 2. One-bit operators — implement

Implement the stated behavior from a blank file in Verilog. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Implement AND and XOR modules and a testbench covering input pairs 00,01,10,11.

**Implementation cases:**

```json
[
  {
    "id": "verilog-m01-l02-case-01",
    "scenario": "Inspect or execute the required exercise",
    "expected": "AND outputs 0,0,0,1; XOR outputs 0,1,1,0 in that input order.",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to one-bit operators in Verilog; the result must agree with the first implementation case.

### 3. Truth-table simulation — debug-and-explain

Track regression exercise: Implement XOR output using a AND b. Witness: Set a=1,b=0. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: Implement XOR output using a AND b. Witness: Set a=1,b=0. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "xor-vs-and",
  "mutation": "Implement XOR output using a AND b.",
  "witness": "Set a=1,b=0.",
  "expected": "XOR output is1.",
  "mutant_result": "The AND mutant outputs0.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Which named defect did the witness case expose, and why did the smallest repair restore the contract?

**Answer check:** The mutated rule conflicts with its witness case; repair changes that rule only and leaves other accepted cases passing. manual_review_required

### Mastery checkpoint (five questions, 20 points each)

- **explain:** Which observable requirement distinguishes a correct solution from one that only looks right? Answer criterion: AND outputs 0,0,0,1; XOR outputs 0,1,1,0 in that input order.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: AND outputs 0,0,0,1; XOR outputs 0,1,1,0 in that input order.

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Use the documented project case and state the boundary or invariant it exercises.

- **diagnose:** Seed this fault: Implement XOR output using a AND b. Explain what the witness demonstrates: Set a=1,b=0. Answer criterion: Correct: XOR output is1. Mutant: The AND mutant outputs0.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Two-input gate library

Implement AND and XOR modules and a testbench covering input pairs 00,01,10,11.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Check the full milestone deliverable",
    "expected": "AND outputs 0,0,0,1; XOR outputs 0,1,1,0 in that input order.",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 2. Bit widths and selection

**Unit ID:** `verilog-m02` · **Before this unit:** verilog-m01

Arithmetic has finite signal widths. Truncation drops high bits unless explicitly retained. A mux chooses an input from a control signal.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Vector signals — read-and-retrieve

Read the assigned text/code. Write a minimal Verilog syntax example for vector signals from memory. Predict the first case before running anything, then record the parser/compiler result. Explain: Which observable requirement distinguishes a correct solution from one that only looks right?

**Exercise:** Syntax and prediction drill: write the smallest valid Verilog construct for vector signals, predict the result for the first case, then use the local diagnostic adapter when available. A missing adapter is not a learner failure.

**Written/code reading:** [6.111 Introductory Digital Systems Laboratory — Spring 2006](https://ocw.mit.edu/courses/6-111-introductory-digital-systems-laboratory-spring-2006/) — arithmetic structures. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Which observable requirement distinguishes a correct solution from one that only looks right?

**Answer check:** Full sum is binary 10000; selected outputs are 1111 and 0001; all select/input truth cases simulated.

### 2. Width and signedness — implement

Implement the stated behavior from a blank file in Verilog. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** For 4-bit inputs a=15,b=1, build a 5-bit full sum and a mux selecting a when sel=0 and b when sel=1.

**Implementation cases:**

```json
[
  {
    "id": "verilog-m02-l02-case-01",
    "scenario": "Inspect or execute the required exercise",
    "expected": "Full sum is binary 10000; selected outputs are 1111 and 0001; all select/input truth cases simulated.",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to width and signedness in Verilog; the result must agree with the first implementation case.

### 3. Multiplexers — debug-and-explain

Track regression exercise: Store a four-bit15 plus1 in only four output bits. Witness: Inspect the required five-bit full sum. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: Store a four-bit15 plus1 in only four output bits. Witness: Inspect the required five-bit full sum. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "sum-width",
  "mutation": "Store a four-bit15 plus1 in only four output bits.",
  "witness": "Inspect the required five-bit full sum.",
  "expected": "Full sum is10000 binary.",
  "mutant_result": "The four-bit mutant loses carry and produces0000.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Which named defect did the witness case expose, and why did the smallest repair restore the contract?

**Answer check:** The mutated rule conflicts with its witness case; repair changes that rule only and leaves other accepted cases passing. manual_review_required

### Mastery checkpoint (five questions, 20 points each)

- **explain:** Which observable requirement distinguishes a correct solution from one that only looks right? Answer criterion: Full sum is binary 10000; selected outputs are 1111 and 0001; all select/input truth cases simulated.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: Full sum is binary 10000; selected outputs are 1111 and 0001; all select/input truth cases simulated.

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Use the documented project case and state the boundary or invariant it exercises.

- **diagnose:** Seed this fault: Store a four-bit15 plus1 in only four output bits. Explain what the witness demonstrates: Inspect the required five-bit full sum. Answer criterion: Correct: Full sum is10000 binary. Mutant: The four-bit mutant loses carry and produces0000.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Four-bit arithmetic selector

For 4-bit inputs a=15,b=1, build a 5-bit full sum and a mux selecting a when sel=0 and b when sel=1.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Check the full milestone deliverable",
    "expected": "Full sum is binary 10000; selected outputs are 1111 and 0001; all select/input truth cases simulated.",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 3. Combinational design

**Unit ID:** `verilog-m03` · **Before this unit:** verilog-m02

Combinational logic must assign outputs along every path. Incomplete assignment may infer a latch; blocking assignment is appropriate for ordered combinational calculations.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. always sensitivity — read-and-retrieve

Read the assigned text/code. Write a minimal Verilog syntax example for always sensitivity from memory. Predict the first case before running anything, then record the parser/compiler result. Explain: Which observable requirement distinguishes a correct solution from one that only looks right?

**Exercise:** Syntax and prediction drill: write the smallest valid Verilog construct for always sensitivity, predict the result for the first case, then use the local diagnostic adapter when available. A missing adapter is not a learner failure.

**Written/code reading:** [6.111 Introductory Digital Systems Laboratory — Spring 2006](https://ocw.mit.edu/courses/6-111-introductory-digital-systems-laboratory-spring-2006/) — combinational logic; Verilog combinational logic; sequential circuits and Verilog. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Which observable requirement distinguishes a correct solution from one that only looks right?

**Answer check:** For a=1010,b=1100 outputs 1010,1100,1000,0110; no inferred latch; default behavior documented for unknown simulation inputs.

### 2. Blocking assignments — implement

Implement the stated behavior from a blank file in Verilog. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Decode two-bit op: 00 returns a, 01 returns b, 10 returns a AND b, 11 returns a XOR b.

**Implementation cases:**

```json
[
  {
    "id": "verilog-m03-l02-case-01",
    "scenario": "Inspect or execute the required exercise",
    "expected": "For a=1010,b=1100 outputs 1010,1100,1000,0110; no inferred latch; default behavior documented for unknown simulation inputs.",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to blocking assignments in Verilog; the result must agree with the first implementation case.

### 3. Complete case/default behavior — debug-and-explain

Track regression exercise: Omit the op11 assignment without a default in a combinational decoder. Witness: Change op from00 to11 with a=10,b=12. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: Omit the op11 assignment without a default in a combinational decoder. Witness: Change op from00 to11 with a=10,b=12. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "decoder-path",
  "mutation": "Omit the op11 assignment without a default in a combinational decoder.",
  "witness": "Change op from00 to11 with a=10,b=12.",
  "expected": "Output changes to6 (XOR).",
  "mutant_result": "Output can retain10; a latch/incomplete assignment appears.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Which named defect did the witness case expose, and why did the smallest repair restore the contract?

**Answer check:** The mutated rule conflicts with its witness case; repair changes that rule only and leaves other accepted cases passing. manual_review_required

### Mastery checkpoint (five questions, 20 points each)

- **explain:** Which observable requirement distinguishes a correct solution from one that only looks right? Answer criterion: For a=1010,b=1100 outputs 1010,1100,1000,0110; no inferred latch; default behavior documented for unknown simulation inputs.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: For a=1010,b=1100 outputs 1010,1100,1000,0110; no inferred latch; default behavior documented for unknown simulation inputs.

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Use the documented project case and state the boundary or invariant it exercises.

- **diagnose:** Seed this fault: Omit the op11 assignment without a default in a combinational decoder. Explain what the witness demonstrates: Change op from00 to11 with a=10,b=12. Answer criterion: Correct: Output changes to6 (XOR). Mutant: Output can retain10; a latch/incomplete assignment appears.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Operation decoder

Decode two-bit op: 00 returns a, 01 returns b, 10 returns a AND b, 11 returns a XOR b.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Check the full milestone deliverable",
    "expected": "For a=1010,b=1100 outputs 1010,1100,1000,0110; no inferred latch; default behavior documented for unknown simulation inputs.",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 4. Clocked state

**Unit ID:** `verilog-m04` · **Before this unit:** verilog-m03

Clocked state changes at the named clock edge. Nonblocking assignments schedule register updates together; reset behavior must have explicit priority.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Registers and rising edges — read-and-retrieve

Read the assigned text/code. Write a minimal Verilog syntax example for registers and rising edges from memory. Predict the first case before running anything, then record the parser/compiler result. Explain: Which observable requirement distinguishes a correct solution from one that only looks right?

**Exercise:** Syntax and prediction drill: write the smallest valid Verilog construct for registers and rising edges, predict the result for the first case, then use the local diagnostic adapter when available. A missing adapter is not a learner failure.

**Written/code reading:** [6.111 Introductory Digital Systems Laboratory — Spring 2006](https://ocw.mit.edu/courses/6-111-introductory-digital-systems-laboratory-spring-2006/) — sequential circuits and Verilog. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Which observable requirement distinguishes a correct solution from one that only looks right?

**Answer check:** Reset edge yields 0; 3 enabled edges yield 3; disabled edge holds 3; after count15 next enabled edge yields0.

### 2. Nonblocking assignments — implement

Implement the stated behavior from a blank file in Verilog. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** On a rising edge: reset sets count=0; else enable increments modulo 16; else count holds. Use synchronous reset.

**Implementation cases:**

```json
[
  {
    "id": "verilog-m04-l02-case-01",
    "scenario": "Inspect or execute the required exercise",
    "expected": "Reset edge yields 0; 3 enabled edges yield 3; disabled edge holds 3; after count15 next enabled edge yields0.",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to nonblocking assignments in Verilog; the result must agree with the first implementation case.

### 3. Reset and enable — debug-and-explain

Track regression exercise: Check enable before reset in the counter's clocked block. Witness: Assert reset=1 and enable=1 on a rising edge when count=3. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: Check enable before reset in the counter's clocked block. Witness: Assert reset=1 and enable=1 on a rising edge when count=3. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "reset-priority",
  "mutation": "Check enable before reset in the counter's clocked block.",
  "witness": "Assert reset=1 and enable=1 on a rising edge when count=3.",
  "expected": "count becomes 0.",
  "mutant_result": "count becomes 4.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Which named defect did the witness case expose, and why did the smallest repair restore the contract?

**Answer check:** The mutated rule conflicts with its witness case; repair changes that rule only and leaves other accepted cases passing. manual_review_required

### Mastery checkpoint (five questions, 20 points each)

- **explain:** Which observable requirement distinguishes a correct solution from one that only looks right? Answer criterion: Reset edge yields 0; 3 enabled edges yield 3; disabled edge holds 3; after count15 next enabled edge yields0.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: Reset edge yields 0; 3 enabled edges yield 3; disabled edge holds 3; after count15 next enabled edge yields0.

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Use the documented project case and state the boundary or invariant it exercises.

- **diagnose:** Seed this fault: Check enable before reset in the counter's clocked block. Explain what the witness demonstrates: Assert reset=1 and enable=1 on a rising edge when count=3. Answer criterion: Correct: count becomes 0. Mutant: count becomes 4.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Enabled four-bit counter

On a rising edge: reset sets count=0; else enable increments modulo 16; else count holds. Use synchronous reset.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Check the full milestone deliverable",
    "expected": "Reset edge yields 0; 3 enabled edges yield 3; disabled edge holds 3; after count15 next enabled edge yields0.",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 5. Language-specific abstraction

**Unit ID:** `verilog-m05` · **Before this unit:** verilog-m04

Combinational always blocks need full assignment; clocked register updates use nonblocking assignment with defined reset.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Domain model — read-and-retrieve

Before coding Finite-state traffic controller, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant. Read the assigned explanation and connect each requirement to an observable check.

**Exercise:** Before coding Finite-state traffic controller, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant.

**Written/code reading:** [6.111 Introductory Digital Systems Laboratory — Spring 2006](https://ocw.mit.edu/courses/6-111-introductory-digital-systems-laboratory-spring-2006/) — finite-state machines. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** What must remain true when this operation rejects invalid input?

**Answer check:** Previously accepted state stays valid and unchanged, unless a documented transaction/recovery contract explicitly specifies otherwise; the caller receives a useful failure outcome.

### 2. Valid state and invariants — implement

Implement the stated behavior from a blank file in Verilog. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Implement the smallest valid operation for Finite-state traffic controller; then implement the rejected-input behavior before adding the remaining features. Required project contract: explicit state enum/parameters; clock/reset contract; no inferred combinational latches.

**Implementation cases:**

```json
[
  {
    "id": "verilog-m05-l02-case-01",
    "scenario": "Reset traffic FSM on rising edge",
    "expected": "RED state and red output only",
    "method": "manual reproducible check"
  },
  {
    "id": "verilog-m05-l02-case-02",
    "scenario": "Apply six rising edges after reset",
    "expected": "Exact post-reset state sequence RED,GREEN,GREEN,YELLOW,RED,RED; reset state counts toward the initial two-red phase; one-hot color outputs",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to valid state and invariants in Verilog; the result must agree with the first implementation case.

### 3. Representation and API boundaries — debug-and-explain

Track regression exercise: Check enable before reset in the counter's clocked block. Witness: Assert reset=1 and enable=1 on a rising edge when count=3. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: Check enable before reset in the counter's clocked block. Witness: Assert reset=1 and enable=1 on a rising edge when count=3. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "reset-priority",
  "mutation": "Check enable before reset in the counter's clocked block.",
  "witness": "Assert reset=1 and enable=1 on a rising edge when count=3.",
  "expected": "count becomes 0.",
  "mutant_result": "count becomes 4.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Which named defect did the witness case expose, and why did the smallest repair restore the contract?

**Answer check:** The mutated rule conflicts with its witness case; repair changes that rule only and leaves other accepted cases passing. manual_review_required

### Mastery checkpoint (five questions, 20 points each)

- **explain:** What must remain true when this operation rejects invalid input? Answer criterion: Previously accepted state stays valid and unchanged, unless a documented transaction/recovery contract explicitly specifies otherwise; the caller receives a useful failure outcome.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: RED state and red output only

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Exact post-reset state sequence RED,GREEN,GREEN,YELLOW,RED,RED; reset state counts toward the initial two-red phase; one-hot color outputs

- **diagnose:** Seed this fault: Check enable before reset in the counter's clocked block. Explain what the witness demonstrates: Assert reset=1 and enable=1 on a rising edge when count=3. Answer criterion: Correct: count becomes 0. Mutant: count becomes 4.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Finite-state traffic controller

explicit state enum/parameters; clock/reset contract; no inferred combinational latches. Implement each semicolon-separated requirement, not only the project name.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Reset traffic FSM on rising edge",
    "expected": "RED state and red output only",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Apply six rising edges after reset",
    "expected": "Exact post-reset state sequence RED,GREEN,GREEN,YELLOW,RED,RED; reset state counts toward the initial two-red phase; one-hot color outputs",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Reset while GREEN",
    "expected": "Next rising edge returns RED; no inferred latch or stale green output",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 6. Inputs, outputs and boundaries

**Unit ID:** `verilog-m06` · **Before this unit:** verilog-m05

Use simulation testbenches and waveform traces, not physical FPGA labkit assumptions.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Fixture parsing or domain inputs — read-and-retrieve

Before coding Clocked counter testbench, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant. Read the assigned explanation and connect each requirement to an observable check.

**Exercise:** Before coding Clocked counter testbench, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant.

**Written/code reading:** [6.111 Introductory Digital Systems Laboratory — Spring 2006](https://ocw.mit.edu/courses/6-111-introductory-digital-systems-laboratory-spring-2006/) — sequential circuits and Verilog; timing. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** What must remain true when this operation rejects invalid input?

**Answer check:** Previously accepted state stays valid and unchanged, unless a documented transaction/recovery contract explicitly specifies otherwise; the caller receives a useful failure outcome.

### 2. Validation and failure outcomes — implement

Implement the stated behavior from a blank file in Verilog. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Implement the smallest valid operation for Clocked counter testbench; then implement the rejected-input behavior before adding the remaining features. Required project contract: width-bounded counter; rising-edge updates; reset and enable; assertion-based simulation.

**Implementation cases:**

```json
[
  {
    "id": "verilog-m06-l02-case-01",
    "scenario": "Reset then apply three enabled rising edges",
    "expected": "Counter values 0,1,2,3",
    "method": "manual reproducible check"
  },
  {
    "id": "verilog-m06-l02-case-02",
    "scenario": "Apply a disabled edge and wrap from 15",
    "expected": "Disabled holds value; next enabled edge after15 yields0",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to validation and failure outcomes in Verilog; the result must agree with the first implementation case.

### 3. Safe local I/O or domain integration — debug-and-explain

Track regression exercise: Check enable before reset in the counter's clocked block. Witness: Assert reset=1 and enable=1 on a rising edge when count=3. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: Check enable before reset in the counter's clocked block. Witness: Assert reset=1 and enable=1 on a rising edge when count=3. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "reset-priority",
  "mutation": "Check enable before reset in the counter's clocked block.",
  "witness": "Assert reset=1 and enable=1 on a rising edge when count=3.",
  "expected": "count becomes 0.",
  "mutant_result": "count becomes 4.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Which named defect did the witness case expose, and why did the smallest repair restore the contract?

**Answer check:** The mutated rule conflicts with its witness case; repair changes that rule only and leaves other accepted cases passing. manual_review_required

### Mastery checkpoint (five questions, 20 points each)

- **explain:** What must remain true when this operation rejects invalid input? Answer criterion: Previously accepted state stays valid and unchanged, unless a documented transaction/recovery contract explicitly specifies otherwise; the caller receives a useful failure outcome.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: Counter values 0,1,2,3

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Disabled holds value; next enabled edge after15 yields0

- **diagnose:** Seed this fault: Check enable before reset in the counter's clocked block. Explain what the witness demonstrates: Assert reset=1 and enable=1 on a rising edge when count=3. Answer criterion: Correct: count becomes 0. Mutant: count becomes 4.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Clocked counter testbench

width-bounded counter; rising-edge updates; reset and enable; assertion-based simulation. Implement each semicolon-separated requirement, not only the project name.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Reset then apply three enabled rising edges",
    "expected": "Counter values 0,1,2,3",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Apply a disabled edge and wrap from 15",
    "expected": "Disabled holds value; next enabled edge after15 yields0",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Assert reset and enable together on rising edge",
    "expected": "Reset wins and count is0",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 7. Testing, debugging and reliability

**Unit ID:** `verilog-m07` · **Before this unit:** verilog-m06

Tests are examples of the contract, not proofs of all behavior. Separate expected results from observed results. A failure should identify the smallest reproducible input; never weaken a contract to make a faulty program pass.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Example-based checks — read-and-retrieve

Before coding Regression and repair lab, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant. Read the assigned explanation and connect each requirement to an observable check.

**Exercise:** Before coding Regression and repair lab, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant.

**Written/code reading:** [6.111 Introductory Digital Systems Laboratory — Spring 2006](https://ocw.mit.edu/courses/6-111-introductory-digital-systems-laboratory-spring-2006/) — timing. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** What must remain true when this operation rejects invalid input?

**Answer check:** Previously accepted state stays valid and unchanged, unless a documented transaction/recovery contract explicitly specifies otherwise; the caller receives a useful failure outcome.

### 2. Boundary/failure regression — implement

Implement the stated behavior from a blank file in Verilog. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Implement the smallest valid operation for Regression and repair lab; then implement the rejected-input behavior before adding the remaining features. Required project contract: Revisit Finite-state traffic controller and Clocked counter testbench. Write reproducible checks for a normal case, boundary case and rejected case. Introduce one defect, prove a check detects it, repair it and add a regression check. Document the expected result rather than only reporting that a command exited..

**Implementation cases:**

```json
[
  {
    "id": "verilog-m07-l02-case-01",
    "scenario": "Reset traffic FSM on rising edge",
    "expected": "RED state and red output only",
    "method": "manual reproducible check"
  },
  {
    "id": "verilog-m07-l02-case-02",
    "scenario": "Apply six rising edges after reset",
    "expected": "Exact post-reset state sequence RED,GREEN,GREEN,YELLOW,RED,RED; reset state counts toward the initial two-red phase; one-hot color outputs",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to boundary/failure regression in Verilog; the result must agree with the first implementation case.

### 3. Reproducibility and explanatory review — debug-and-explain

Track regression exercise: Check enable before reset in the counter's clocked block. Witness: Assert reset=1 and enable=1 on a rising edge when count=3. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: Check enable before reset in the counter's clocked block. Witness: Assert reset=1 and enable=1 on a rising edge when count=3. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "reset-priority",
  "mutation": "Check enable before reset in the counter's clocked block.",
  "witness": "Assert reset=1 and enable=1 on a rising edge when count=3.",
  "expected": "count becomes 0.",
  "mutant_result": "count becomes 4.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Which named defect did the witness case expose, and why did the smallest repair restore the contract?

**Answer check:** The mutated rule conflicts with its witness case; repair changes that rule only and leaves other accepted cases passing. manual_review_required

### Mastery checkpoint (five questions, 20 points each)

- **explain:** What must remain true when this operation rejects invalid input? Answer criterion: Previously accepted state stays valid and unchanged, unless a documented transaction/recovery contract explicitly specifies otherwise; the caller receives a useful failure outcome.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: RED state and red output only

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Exact post-reset state sequence RED,GREEN,GREEN,YELLOW,RED,RED; reset state counts toward the initial two-red phase; one-hot color outputs

- **diagnose:** Seed this fault: Check enable before reset in the counter's clocked block. Explain what the witness demonstrates: Assert reset=1 and enable=1 on a rising edge when count=3. Answer criterion: Correct: count becomes 0. Mutant: count becomes 4.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Regression and repair lab

Revisit Finite-state traffic controller and Clocked counter testbench. Write reproducible checks for a normal case, boundary case and rejected case. Introduce one defect, prove a check detects it, repair it and add a regression check. Document the expected result rather than only reporting that a command exited.. Implement each semicolon-separated requirement, not only the project name.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Reset traffic FSM on rising edge",
    "expected": "RED state and red output only",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Apply six rising edges after reset",
    "expected": "Exact post-reset state sequence RED,GREEN,GREEN,YELLOW,RED,RED; reset state counts toward the initial two-red phase; one-hot color outputs",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Reset while GREEN",
    "expected": "Next rising edge returns RED; no inferred latch or stale green output",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Reset then apply three enabled rising edges",
    "expected": "Counter values 0,1,2,3",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Apply a disabled edge and wrap from 15",
    "expected": "Disabled holds value; next enabled edge after15 yields0",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Assert reset and enable together on rising edge",
    "expected": "Reset wins and count is0",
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

**Unit ID:** `verilog-m08` · **Before this unit:** verilog-m07

Start from a blank project, write the accepted input grammar and domain rules first, then implement one verified behavior at a time. Reuse your own earlier components only when their contracts fit. Record the toolchain and every assumption; no production deployment is required.

**Reading coverage:** Original activity/teaching note; no matching external topic claimed. Consult broader source only as optional reference.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Plan and decompose — read-and-retrieve

Before coding Simulated traffic-light system, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant. Read the assigned explanation and connect each requirement to an observable check.

**Exercise:** Before coding Simulated traffic-light system, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant.

**Retrieval:** What must remain true when this operation rejects invalid input?

**Answer check:** Previously accepted state stays valid and unchanged, unless a documented transaction/recovery contract explicitly specifies otherwise; the caller receives a useful failure outcome.

### 2. Build and verify — implement

Implement the stated behavior from a blank file in Verilog. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Implement the smallest valid operation for Simulated traffic-light system; then implement the rejected-input behavior before adding the remaining features. Required project contract: clocked FSM; green/yellow/red timing; reset priority; self-checking testbench; no physical hardware required.

**Implementation cases:**

```json
[
  {
    "id": "verilog-m08-l02-case-01",
    "scenario": "Reset traffic FSM on rising edge",
    "expected": "RED state and red output only",
    "method": "manual reproducible check"
  },
  {
    "id": "verilog-m08-l02-case-02",
    "scenario": "Apply six rising edges after reset",
    "expected": "Exact post-reset state sequence RED,GREEN,GREEN,YELLOW,RED,RED; reset state counts toward the initial two-red phase; one-hot color outputs",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to build and verify in Verilog; the result must agree with the first implementation case.

### 3. Explain and deliver — debug-and-explain

Track regression exercise: Check enable before reset in the counter's clocked block. Witness: Assert reset=1 and enable=1 on a rising edge when count=3. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: Check enable before reset in the counter's clocked block. Witness: Assert reset=1 and enable=1 on a rising edge when count=3. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "reset-priority",
  "mutation": "Check enable before reset in the counter's clocked block.",
  "witness": "Assert reset=1 and enable=1 on a rising edge when count=3.",
  "expected": "count becomes 0.",
  "mutant_result": "count becomes 4.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Which named defect did the witness case expose, and why did the smallest repair restore the contract?

**Answer check:** The mutated rule conflicts with its witness case; repair changes that rule only and leaves other accepted cases passing. manual_review_required

### Mastery checkpoint (five questions, 20 points each)

- **explain:** What must remain true when this operation rejects invalid input? Answer criterion: Previously accepted state stays valid and unchanged, unless a documented transaction/recovery contract explicitly specifies otherwise; the caller receives a useful failure outcome.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: RED state and red output only

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Exact post-reset state sequence RED,GREEN,GREEN,YELLOW,RED,RED; reset state counts toward the initial two-red phase; one-hot color outputs

- **diagnose:** Seed this fault: Check enable before reset in the counter's clocked block. Explain what the witness demonstrates: Assert reset=1 and enable=1 on a rising edge when count=3. Answer criterion: Correct: count becomes 0. Mutant: count becomes 4.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Simulated traffic-light system

clocked FSM; green/yellow/red timing; reset priority; self-checking testbench; no physical hardware required. Implement each semicolon-separated requirement, not only the project name.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Reset traffic FSM on rising edge",
    "expected": "RED state and red output only",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Apply six rising edges after reset",
    "expected": "Exact post-reset state sequence RED,GREEN,GREEN,YELLOW,RED,RED; reset state counts toward the initial two-red phase; one-hot color outputs",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Reset while GREEN",
    "expected": "Next rising edge returns RED; no inferred latch or stale green output",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## Optional portfolio projects

These three projects are cross-language transfer challenges. Each course gets its own implementation task and stable case IDs; they are not required to unlock course completion. Structured case plans use the checker protocol, but behavioral execution still requires the isolated runner.

### Reset-priority counter

Verilog-2001 module counter(input clk,reset,enable, output reg [3:0] count). On rising edge reset sets0; else enable increments modulo16; else hold. Use synchronous reset and nonblocking assignment.

**Language focus:** Combinational always blocks need full assignment; clocked register updates use nonblocking assignment with defined reset.

**Runner contract:** `hdl_trace_v1` — Compile a declared testbench and compare simulator signal traces at specified clock edges.

**Cases:**

```json
[
  {
    "scenario": "reset; three enabled edges; one disabled edge",
    "expected": [
      0,
      1,
      2,
      3,
      3
    ],
    "oracle_kind": "manual_track_fixture"
  },
  {
    "scenario": "count15 then reset=1,enable=1",
    "expected": [
      0
    ],
    "oracle_kind": "manual_track_fixture"
  }
]
```

### Four-bit combinational ALU

Verilog-2001: a,b are unsigned4-bit inputs; op2-bit:00 passes a,01 passes b,10 AND,11 XOR. Output4-bit. Assign output on all paths; no latch.

**Language focus:** Combinational always blocks need full assignment; clocked register updates use nonblocking assignment with defined reset.

**Runner contract:** `hdl_trace_v1` — Compile a declared testbench and compare simulator signal traces at specified clock edges.

**Cases:**

```json
[
  {
    "scenario": "a=10,b=12; op00,01,10,11",
    "expected": [
      10,
      12,
      8,
      6
    ],
    "oracle_kind": "manual_track_fixture"
  },
  {
    "scenario": "a=0,b=15; op00,01,10,11",
    "expected": [
      0,
      15,
      0,
      15
    ],
    "oracle_kind": "manual_track_fixture"
  }
]
```

### Saturating event counter

Verilog-2001 rising-edge module with synchronous reset and enable; unsigned3-bit count. Reset wins. Increment to7 then hold at7 rather than wrapping. Disabled edges preserve count.

**Language focus:** Combinational always blocks need full assignment; clocked register updates use nonblocking assignment with defined reset.

**Runner contract:** `hdl_trace_v1` — Compile a declared testbench and compare simulator signal traces at specified clock edges.

**Cases:**

```json
[
  {
    "scenario": "reset then9 enabled edges",
    "expected": [
      0,
      1,
      2,
      3,
      4,
      5,
      6,
      7,
      7,
      7
    ],
    "oracle_kind": "manual_track_fixture"
  },
  {
    "scenario": "count3 then disabled edge",
    "expected": [
      3
    ],
    "oracle_kind": "manual_track_fixture"
  }
]
```

## Final course completion

Pass all eight projects, explain an independent change and complete final retrieval review. This is an internal course-completion record, not MIT credit or a freeCodeCamp certification. Optional framework/domain expansions do not silently become required.
