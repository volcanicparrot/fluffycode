# Assembly (MIT Beta / UASM)

**Category:** assembly · **Sequence:** 8 milestones · **Level:** foundations to applied capstone

**Toolchain target:** MIT BSim educational Beta ISA and UASM assembler

**Preparation:** Binary arithmetic and architecture bridge

**Source coverage:** Substantive written course/handbook anchors verified. Modern extensions and exact lesson-to-reading mapping still need editorial review; this is not a provider-authored certification.

> This is MIT Beta educational assembly, not x86/ARM/RISC-V. BSim/lab execution remains unverified.

> Content status: 8 required milestone projects plus 3 optional portfolio projects. The checker provides non-executing syntax adapters and structured test plans; an isolated behavior runner is not deployed.

## Getting started

Choose this language independently. Work in milestone order. Complete three distinct lesson sessions and the required project before attempting the next milestone. Finish optional portfolio projects after the capstone for additional transfer practice. See [progression rules](<../DESIGN.md>) and [bridges](<../BRIDGES.md>).

## Written sources

- [6.004 Computation Structures — Spring 2017 (MIT Beta/UASM assembly)](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/) — MIT OpenCourseWare. Substantive annotated-slide body independently fetched with Python urllib and lxml main-content extraction (HTTP 200). It explicitly states: We will learn the UASM assembly language, which is built into BSim, our simulator for the Beta ISA. Written sections explain R0–R31 registers, 32-bit instruction fields, ALU/load-store/branch classes, labels, two-pass symbol resolution, macros, branch offsets, LONG/WORD data, .align and dot layout, Beta instruction macro definitions in beta.uasm, convenience pseudoinstructions including PUSH/POP, and a factorial example. The text says beta.uasm is included in assembly lab assignments. This verifies an actual architecture-specific teaching dialect, not merely navigation metadata.

  - [Text/code material index](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c10/c10s1/)

## Syntax reference

Educational Beta/UASM only. R31 reads as zero. Addresses count bytes; 32-bit word strides are4 bytes. Declare initial state and a stopping condition.

These fragments need the language context stated above; they are a reference across milestones, not all prerequisites for the first lesson. Reconstruct each relevant construct from memory during its unit.

**Bindings / domain structure:**

```beta-assembly
CMOVE(2,R1)
CMOVE(3,R2)
ADD(R1,R2,R3)
```

**Control / procedure or composition:**

```beta-assembly
loop: ADD(R3,R1,R3)
SUBC(R1,1,R1)
BNE(R1,loop,R31)
```

**Collections / domain data:**

```beta-assembly
LD(R1,0,R2)
ADDC(R1,4,R1)
```

## 1. Machine words and registers

**Unit ID:** `beta-assembly-m01` · **Before this unit:** preparation bridge only

The Beta ISA names registers and encodes instructions in words. UASM assembles symbolic notation; BSim runs the resulting educational machine.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Instruction fields — read-and-retrieve

Read the assigned text/code. Write a minimal Assembly (MIT Beta / UASM) syntax example for instruction fields from memory. Predict the first case before running anything, then record the parser/compiler result. Explain: Which observable requirement distinguishes a correct solution from one that only looks right?

**Exercise:** Syntax and prediction drill: write the smallest valid Assembly (MIT Beta / UASM) construct for instruction fields, predict the result for the first case, then use the local diagnostic adapter when available. A missing adapter is not a learner failure.

**Written/code reading:** [6.004 Computation Structures — Spring 2017 (MIT Beta/UASM assembly)](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/) — 32-bit instructions and 32 registers; ALU/load-store/branch instructions; two-pass assembly; beta.uasm instruction macros. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Which observable requirement distinguishes a correct solution from one that only looks right?

**Answer check:** Final result10; zero register remains0; every register value and instruction step explained.

### 2. Registers and zero — implement

Implement the stated behavior from a blank file in Assembly (MIT Beta / UASM). Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Trace loading integers2 and3, adding to5 and doubling to10 using named registers. Record each machine state.

**Implementation cases:**

```json
[
  {
    "id": "beta-assembly-m01-l02-case-01",
    "scenario": "Inspect or execute the required exercise",
    "expected": "Final result10; zero register remains0; every register value and instruction step explained.",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to registers and zero in Assembly (MIT Beta / UASM); the result must agree with the first implementation case.

### 3. Tracing arithmetic — debug-and-explain

Track regression exercise: Store the desired arithmetic result in Beta R31. Witness: Read R31 after adding2 and3 into it. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: Store the desired arithmetic result in Beta R31. Witness: Read R31 after adding2 and3 into it. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "zero-register",
  "mutation": "Store the desired arithmetic result in Beta R31.",
  "witness": "Read R31 after adding2 and3 into it.",
  "expected": "R31 still reads0; put the wanted5 in a writable result register.",
  "mutant_result": "Expecting5 from R31 mistakes the zero register for storage.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Which named defect did the witness case expose, and why did the smallest repair restore the contract?

**Answer check:** The mutated rule conflicts with its witness case; repair changes that rule only and leaves other accepted cases passing. manual_review_required

### Mastery checkpoint (five questions, 20 points each)

- **explain:** Which observable requirement distinguishes a correct solution from one that only looks right? Answer criterion: Final result10; zero register remains0; every register value and instruction step explained.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: Final result10; zero register remains0; every register value and instruction step explained.

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Use the documented project case and state the boundary or invariant it exercises.

- **diagnose:** Seed this fault: Store the desired arithmetic result in Beta R31. Explain what the witness demonstrates: Read R31 after adding2 and3 into it. Answer criterion: Correct: R31 still reads0; put the wanted5 in a writable result register. Mutant: Expecting5 from R31 mistakes the zero register for storage.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Register arithmetic trace

Trace loading integers2 and3, adding to5 and doubling to10 using named registers. Record each machine state.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Check the full milestone deliverable",
    "expected": "Final result10; zero register remains0; every register value and instruction step explained.",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 2. Labels and bounded branches

**Unit ID:** `beta-assembly-m02` · **Before this unit:** beta-assembly-m01

Labels are assembly-time locations. A branch changes control flow, and a bounded loop must update its counter until its stopping condition is met.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Symbols and labels — read-and-retrieve

Read the assigned text/code. Write a minimal Assembly (MIT Beta / UASM) syntax example for symbols and labels from memory. Predict the first case before running anything, then record the parser/compiler result. Explain: Which observable requirement distinguishes a correct solution from one that only looks right?

**Exercise:** Syntax and prediction drill: write the smallest valid Assembly (MIT Beta / UASM) construct for symbols and labels, predict the result for the first case, then use the local diagnostic adapter when available. A missing adapter is not a learner failure.

**Written/code reading:** [6.004 Computation Structures — Spring 2017 (MIT Beta/UASM assembly)](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/) — ALU/load-store/branch instructions; UASM symbols and labels; branch offsets. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Which observable requirement distinguishes a correct solution from one that only looks right?

**Answer check:** Sum10 for four terms; sum0 for zero terms; loop terminates without executing an unintended extra body.

### 2. Branch offsets — implement

Implement the stated behavior from a blank file in Assembly (MIT Beta / UASM). Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Trace a loop summing integers1 through4, using a counter that reaches a stopping value. Include the zero-iteration case.

**Implementation cases:**

```json
[
  {
    "id": "beta-assembly-m02-l02-case-01",
    "scenario": "Inspect or execute the required exercise",
    "expected": "Sum10 for four terms; sum0 for zero terms; loop terminates without executing an unintended extra body.",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to branch offsets in Assembly (MIT Beta / UASM); the result must agree with the first implementation case.

### 3. Loop termination — debug-and-explain

Track regression exercise: Execute one extra loop body after summing1 through4. Witness: Trace the first counter value after the intended fourth term. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: Execute one extra loop body after summing1 through4. Witness: Trace the first counter value after the intended fourth term. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "loop-boundary",
  "mutation": "Execute one extra loop body after summing1 through4.",
  "witness": "Trace the first counter value after the intended fourth term.",
  "expected": "The loop terminates with sum10.",
  "mutant_result": "The extra term5 makes sum15.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Which named defect did the witness case expose, and why did the smallest repair restore the contract?

**Answer check:** The mutated rule conflicts with its witness case; repair changes that rule only and leaves other accepted cases passing. manual_review_required

### Mastery checkpoint (five questions, 20 points each)

- **explain:** Which observable requirement distinguishes a correct solution from one that only looks right? Answer criterion: Sum10 for four terms; sum0 for zero terms; loop terminates without executing an unintended extra body.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: Sum10 for four terms; sum0 for zero terms; loop terminates without executing an unintended extra body.

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Use the documented project case and state the boundary or invariant it exercises.

- **diagnose:** Seed this fault: Execute one extra loop body after summing1 through4. Explain what the witness demonstrates: Trace the first counter value after the intended fourth term. Answer criterion: Correct: The loop terminates with sum10. Mutant: The extra term5 makes sum15.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Counted sum loop

Trace a loop summing integers1 through4, using a counter that reaches a stopping value. Include the zero-iteration case.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Check the full milestone deliverable",
    "expected": "Sum10 for four terms; sum0 for zero terms; loop terminates without executing an unintended extra body.",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 3. Memory and data layout

**Unit ID:** `beta-assembly-m03` · **Before this unit:** beta-assembly-m02

A word contains data while an address selects its location. Byte address increments must match the Beta word width; lengths are separate from memory contents.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Word values versus addresses — read-and-retrieve

Read the assigned text/code. Write a minimal Assembly (MIT Beta / UASM) syntax example for word values versus addresses from memory. Predict the first case before running anything, then record the parser/compiler result. Explain: Which observable requirement distinguishes a correct solution from one that only looks right?

**Exercise:** Syntax and prediction drill: write the smallest valid Assembly (MIT Beta / UASM) construct for word values versus addresses, predict the result for the first case, then use the local diagnostic adapter when available. A missing adapter is not a learner failure.

**Written/code reading:** [6.004 Computation Structures — Spring 2017 (MIT Beta/UASM assembly)](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/) — ALU/load-store/branch instructions; raw data and layout. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Which observable requirement distinguishes a correct solution from one that only looks right?

**Answer check:** Sum12; three loads only; empty length performs no element load; sentinel unchanged.

### 2. Loads and stores — implement

Implement the stated behavior from a blank file in Assembly (MIT Beta / UASM). Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Place words2,4,6 at consecutive word-aligned addresses. Sum exactly3 words; do not load the sentinel word after them.

**Implementation cases:**

```json
[
  {
    "id": "beta-assembly-m03-l02-case-01",
    "scenario": "Inspect or execute the required exercise",
    "expected": "Sum12; three loads only; empty length performs no element load; sentinel unchanged.",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to loads and stores in Assembly (MIT Beta / UASM); the result must agree with the first implementation case.

### 3. Array bounds — debug-and-explain

Track regression exercise: Advance a 32-bit word-array pointer by one byte instead of four. Witness: Trace loads of the words [2,4,6] from word-aligned addresses. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: Advance a 32-bit word-array pointer by one byte instead of four. Witness: Trace loads of the words [2,4,6] from word-aligned addresses. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "word-stride",
  "mutation": "Advance a 32-bit word-array pointer by one byte instead of four.",
  "witness": "Trace loads of the words [2,4,6] from word-aligned addresses.",
  "expected": "Three word-aligned loads produce sum 12.",
  "mutant_result": "The second address is misaligned and violates the memory contract.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Which named defect did the witness case expose, and why did the smallest repair restore the contract?

**Answer check:** The mutated rule conflicts with its witness case; repair changes that rule only and leaves other accepted cases passing. manual_review_required

### Mastery checkpoint (five questions, 20 points each)

- **explain:** Which observable requirement distinguishes a correct solution from one that only looks right? Answer criterion: Sum12; three loads only; empty length performs no element load; sentinel unchanged.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: Sum12; three loads only; empty length performs no element load; sentinel unchanged.

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Use the documented project case and state the boundary or invariant it exercises.

- **diagnose:** Seed this fault: Advance a 32-bit word-array pointer by one byte instead of four. Explain what the witness demonstrates: Trace loads of the words [2,4,6] from word-aligned addresses. Answer criterion: Correct: Three word-aligned loads produce sum 12. Mutant: The second address is misaligned and violates the memory contract.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Bounded word-array sum

Place words2,4,6 at consecutive word-aligned addresses. Sum exactly3 words; do not load the sentinel word after them.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Check the full milestone deliverable",
    "expected": "Sum12; three loads only; empty length performs no element load; sentinel unchanged.",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 4. Procedures and stack state

**Unit ID:** `beta-assembly-m04` · **Before this unit:** beta-assembly-m03

A procedure convention describes where arguments/results go and what state is preserved. A correct arithmetic result does not excuse corrupting the caller state.

**Reading coverage:** Original activity/teaching note; no matching external topic claimed. Consult broader source only as optional reference.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Call and return — read-and-retrieve

Read the assigned text/code. Write a minimal Assembly (MIT Beta / UASM) syntax example for call and return from memory. Predict the first case before running anything, then record the parser/compiler result. Explain: Which observable requirement distinguishes a correct solution from one that only looks right?

**Exercise:** Syntax and prediction drill: write the smallest valid Assembly (MIT Beta / UASM) construct for call and return, predict the result for the first case, then use the local diagnostic adapter when available. A missing adapter is not a learner failure.

**Retrieval:** Which observable requirement distinguishes a correct solution from one that only looks right?

**Answer check:** Results12 and0 for three-element/empty inputs; return reaches caller correctly; preserved registers and stack state unchanged.

### 2. Return-address preservation — implement

Implement the stated behavior from a blank file in Assembly (MIT Beta / UASM). Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Call a sum procedure twice with separate arrays, preserving its documented caller state and balancing stack movement.

**Implementation cases:**

```json
[
  {
    "id": "beta-assembly-m04-l02-case-01",
    "scenario": "Inspect or execute the required exercise",
    "expected": "Results12 and0 for three-element/empty inputs; return reaches caller correctly; preserved registers and stack state unchanged.",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to return-address preservation in Assembly (MIT Beta / UASM); the result must agree with the first implementation case.

### 3. Explicit register/stack convention — debug-and-explain

Track regression exercise: Advance a 32-bit word-array pointer by one byte instead of four. Witness: Trace loads of the words [2,4,6] from word-aligned addresses. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: Advance a 32-bit word-array pointer by one byte instead of four. Witness: Trace loads of the words [2,4,6] from word-aligned addresses. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "word-stride",
  "mutation": "Advance a 32-bit word-array pointer by one byte instead of four.",
  "witness": "Trace loads of the words [2,4,6] from word-aligned addresses.",
  "expected": "Three word-aligned loads produce sum 12.",
  "mutant_result": "The second address is misaligned and violates the memory contract.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Which named defect did the witness case expose, and why did the smallest repair restore the contract?

**Answer check:** The mutated rule conflicts with its witness case; repair changes that rule only and leaves other accepted cases passing. manual_review_required

### Mastery checkpoint (five questions, 20 points each)

- **explain:** Which observable requirement distinguishes a correct solution from one that only looks right? Answer criterion: Results12 and0 for three-element/empty inputs; return reaches caller correctly; preserved registers and stack state unchanged.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: Results12 and0 for three-element/empty inputs; return reaches caller correctly; preserved registers and stack state unchanged.

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Use the documented project case and state the boundary or invariant it exercises.

- **diagnose:** Seed this fault: Advance a 32-bit word-array pointer by one byte instead of four. Explain what the witness demonstrates: Trace loads of the words [2,4,6] from word-aligned addresses. Answer criterion: Correct: Three word-aligned loads produce sum 12. Mutant: The second address is misaligned and violates the memory contract.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Two-call procedure trace

Call a sum procedure twice with separate arrays, preserving its documented caller state and balancing stack movement.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Check the full milestone deliverable",
    "expected": "Results12 and0 for three-element/empty inputs; return reaches caller correctly; preserved registers and stack state unchanged.",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 5. Language-specific abstraction

**Unit ID:** `beta-assembly-m05` · **Before this unit:** beta-assembly-m04

UASM macros expand assembly source; a pseudoinstruction may expand into several machine instructions.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Domain model — read-and-retrieve

Before coding UASM macro and bounded array routine, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant. Read the assigned explanation and connect each requirement to an observable check.

**Exercise:** Before coding UASM macro and bounded array routine, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant.

**Written/code reading:** [6.004 Computation Structures — Spring 2017 (MIT Beta/UASM assembly)](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/) — 32-bit instructions and 32 registers; macro expansion; beta.uasm instruction macros; raw data and layout. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** What must remain true when this operation rejects invalid input?

**Answer check:** Previously accepted state stays valid and unchanged, unless a documented transaction/recovery contract explicitly specifies otherwise; the caller receives a useful failure outcome.

### 2. Valid state and invariants — implement

Implement the stated behavior from a blank file in Assembly (MIT Beta / UASM). Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Implement the smallest valid operation for UASM macro and bounded array routine; then implement the rejected-input behavior before adding the remaining features. Required project contract: expand a macro manually; track registers and byte addresses; sum bounded words.

**Implementation cases:**

```json
[
  {
    "id": "beta-assembly-m05-l02-case-01",
    "scenario": "Trace bounded word array[2,4,6], length3",
    "expected": "sum12,count3; no sentinel load or write",
    "method": "manual reproducible check"
  },
  {
    "id": "beta-assembly-m05-l02-case-02",
    "scenario": "Trace length0",
    "expected": "sum0,count0; no element load",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to valid state and invariants in Assembly (MIT Beta / UASM); the result must agree with the first implementation case.

### 3. Representation and API boundaries — debug-and-explain

Track regression exercise: Advance a 32-bit word-array pointer by one byte instead of four. Witness: Trace loads of the words [2,4,6] from word-aligned addresses. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: Advance a 32-bit word-array pointer by one byte instead of four. Witness: Trace loads of the words [2,4,6] from word-aligned addresses. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "word-stride",
  "mutation": "Advance a 32-bit word-array pointer by one byte instead of four.",
  "witness": "Trace loads of the words [2,4,6] from word-aligned addresses.",
  "expected": "Three word-aligned loads produce sum 12.",
  "mutant_result": "The second address is misaligned and violates the memory contract.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Which named defect did the witness case expose, and why did the smallest repair restore the contract?

**Answer check:** The mutated rule conflicts with its witness case; repair changes that rule only and leaves other accepted cases passing. manual_review_required

### Mastery checkpoint (five questions, 20 points each)

- **explain:** What must remain true when this operation rejects invalid input? Answer criterion: Previously accepted state stays valid and unchanged, unless a documented transaction/recovery contract explicitly specifies otherwise; the caller receives a useful failure outcome.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: sum12,count3; no sentinel load or write

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: sum0,count0; no element load

- **diagnose:** Seed this fault: Advance a 32-bit word-array pointer by one byte instead of four. Explain what the witness demonstrates: Trace loads of the words [2,4,6] from word-aligned addresses. Answer criterion: Correct: Three word-aligned loads produce sum 12. Mutant: The second address is misaligned and violates the memory contract.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: UASM macro and bounded array routine

expand a macro manually; track registers and byte addresses; sum bounded words. Implement each semicolon-separated requirement, not only the project name.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Trace bounded word array[2,4,6], length3",
    "expected": "sum12,count3; no sentinel load or write",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Trace length0",
    "expected": "sum0,count0; no element load",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Call through declared Beta procedure convention",
    "expected": "Documented preserved registers/return address/stack restored; execution trace proves loop terminates",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 6. Inputs, outputs and boundaries

**Unit ID:** `beta-assembly-m06` · **Before this unit:** beta-assembly-m05

Use simulator traces and bounded local memory fixtures; no real operating-system syscall ABI is implied.

**Reading coverage:** Original activity/teaching note; no matching external topic claimed. Consult broader source only as optional reference.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Fixture parsing or domain inputs — read-and-retrieve

Before coding BSim procedure trace, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant. Read the assigned explanation and connect each requirement to an observable check.

**Exercise:** Before coding BSim procedure trace, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant.

**Retrieval:** What must remain true when this operation rejects invalid input?

**Answer check:** Previously accepted state stays valid and unchanged, unless a documented transaction/recovery contract explicitly specifies otherwise; the caller receives a useful failure outcome.

### 2. Validation and failure outcomes — implement

Implement the stated behavior from a blank file in Assembly (MIT Beta / UASM). Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Implement the smallest valid operation for BSim procedure trace; then implement the rejected-input behavior before adding the remaining features. Required project contract: explicit call/return convention; register/stack preservation; bounded memory and simulator trace.

**Implementation cases:**

```json
[
  {
    "id": "beta-assembly-m06-l02-case-01",
    "scenario": "Trace bounded word array[2,4,6], length3",
    "expected": "sum12,count3; no sentinel load or write",
    "method": "manual reproducible check"
  },
  {
    "id": "beta-assembly-m06-l02-case-02",
    "scenario": "Trace length0",
    "expected": "sum0,count0; no element load",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to validation and failure outcomes in Assembly (MIT Beta / UASM); the result must agree with the first implementation case.

### 3. Safe local I/O or domain integration — debug-and-explain

Track regression exercise: Advance a 32-bit word-array pointer by one byte instead of four. Witness: Trace loads of the words [2,4,6] from word-aligned addresses. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: Advance a 32-bit word-array pointer by one byte instead of four. Witness: Trace loads of the words [2,4,6] from word-aligned addresses. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "word-stride",
  "mutation": "Advance a 32-bit word-array pointer by one byte instead of four.",
  "witness": "Trace loads of the words [2,4,6] from word-aligned addresses.",
  "expected": "Three word-aligned loads produce sum 12.",
  "mutant_result": "The second address is misaligned and violates the memory contract.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Which named defect did the witness case expose, and why did the smallest repair restore the contract?

**Answer check:** The mutated rule conflicts with its witness case; repair changes that rule only and leaves other accepted cases passing. manual_review_required

### Mastery checkpoint (five questions, 20 points each)

- **explain:** What must remain true when this operation rejects invalid input? Answer criterion: Previously accepted state stays valid and unchanged, unless a documented transaction/recovery contract explicitly specifies otherwise; the caller receives a useful failure outcome.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: sum12,count3; no sentinel load or write

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: sum0,count0; no element load

- **diagnose:** Seed this fault: Advance a 32-bit word-array pointer by one byte instead of four. Explain what the witness demonstrates: Trace loads of the words [2,4,6] from word-aligned addresses. Answer criterion: Correct: Three word-aligned loads produce sum 12. Mutant: The second address is misaligned and violates the memory contract.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: BSim procedure trace

explicit call/return convention; register/stack preservation; bounded memory and simulator trace. Implement each semicolon-separated requirement, not only the project name.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Trace bounded word array[2,4,6], length3",
    "expected": "sum12,count3; no sentinel load or write",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Trace length0",
    "expected": "sum0,count0; no element load",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Call through declared Beta procedure convention",
    "expected": "Documented preserved registers/return address/stack restored; execution trace proves loop terminates",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 7. Testing, debugging and reliability

**Unit ID:** `beta-assembly-m07` · **Before this unit:** beta-assembly-m06

Tests are examples of the contract, not proofs of all behavior. Separate expected results from observed results. A failure should identify the smallest reproducible input; never weaken a contract to make a faulty program pass.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Example-based checks — read-and-retrieve

Before coding Regression and repair lab, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant. Read the assigned explanation and connect each requirement to an observable check.

**Exercise:** Before coding Regression and repair lab, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant.

**Written/code reading:** [6.004 Computation Structures — Spring 2017 (MIT Beta/UASM assembly)](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/) — two-pass assembly. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** What must remain true when this operation rejects invalid input?

**Answer check:** Previously accepted state stays valid and unchanged, unless a documented transaction/recovery contract explicitly specifies otherwise; the caller receives a useful failure outcome.

### 2. Boundary/failure regression — implement

Implement the stated behavior from a blank file in Assembly (MIT Beta / UASM). Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Implement the smallest valid operation for Regression and repair lab; then implement the rejected-input behavior before adding the remaining features. Required project contract: Revisit UASM macro and bounded array routine and BSim procedure trace. Write reproducible checks for a normal case, boundary case and rejected case. Introduce one defect, prove a check detects it, repair it and add a regression check. Document the expected result rather than only reporting that a command exited..

**Implementation cases:**

```json
[
  {
    "id": "beta-assembly-m07-l02-case-01",
    "scenario": "Trace bounded word array[2,4,6], length3",
    "expected": "sum12,count3; no sentinel load or write",
    "method": "manual reproducible check"
  },
  {
    "id": "beta-assembly-m07-l02-case-02",
    "scenario": "Trace length0",
    "expected": "sum0,count0; no element load",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to boundary/failure regression in Assembly (MIT Beta / UASM); the result must agree with the first implementation case.

### 3. Reproducibility and explanatory review — debug-and-explain

Track regression exercise: Advance a 32-bit word-array pointer by one byte instead of four. Witness: Trace loads of the words [2,4,6] from word-aligned addresses. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: Advance a 32-bit word-array pointer by one byte instead of four. Witness: Trace loads of the words [2,4,6] from word-aligned addresses. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "word-stride",
  "mutation": "Advance a 32-bit word-array pointer by one byte instead of four.",
  "witness": "Trace loads of the words [2,4,6] from word-aligned addresses.",
  "expected": "Three word-aligned loads produce sum 12.",
  "mutant_result": "The second address is misaligned and violates the memory contract.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Which named defect did the witness case expose, and why did the smallest repair restore the contract?

**Answer check:** The mutated rule conflicts with its witness case; repair changes that rule only and leaves other accepted cases passing. manual_review_required

### Mastery checkpoint (five questions, 20 points each)

- **explain:** What must remain true when this operation rejects invalid input? Answer criterion: Previously accepted state stays valid and unchanged, unless a documented transaction/recovery contract explicitly specifies otherwise; the caller receives a useful failure outcome.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: sum12,count3; no sentinel load or write

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: sum0,count0; no element load

- **diagnose:** Seed this fault: Advance a 32-bit word-array pointer by one byte instead of four. Explain what the witness demonstrates: Trace loads of the words [2,4,6] from word-aligned addresses. Answer criterion: Correct: Three word-aligned loads produce sum 12. Mutant: The second address is misaligned and violates the memory contract.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Regression and repair lab

Revisit UASM macro and bounded array routine and BSim procedure trace. Write reproducible checks for a normal case, boundary case and rejected case. Introduce one defect, prove a check detects it, repair it and add a regression check. Document the expected result rather than only reporting that a command exited.. Implement each semicolon-separated requirement, not only the project name.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Trace bounded word array[2,4,6], length3",
    "expected": "sum12,count3; no sentinel load or write",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Trace length0",
    "expected": "sum0,count0; no element load",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Call through declared Beta procedure convention",
    "expected": "Documented preserved registers/return address/stack restored; execution trace proves loop terminates",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Trace bounded word array[2,4,6], length3",
    "expected": "sum12,count3; no sentinel load or write",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Trace length0",
    "expected": "sum0,count0; no element load",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Call through declared Beta procedure convention",
    "expected": "Documented preserved registers/return address/stack restored; execution trace proves loop terminates",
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

**Unit ID:** `beta-assembly-m08` · **Before this unit:** beta-assembly-m07

Start from a blank project, write the accepted input grammar and domain rules first, then implement one verified behavior at a time. Reuse your own earlier components only when their contracts fit. Record the toolchain and every assumption; no production deployment is required.

**Reading coverage:** Original activity/teaching note; no matching external topic claimed. Consult broader source only as optional reference.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Plan and decompose — read-and-retrieve

Before coding Beta array summary program, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant. Read the assigned explanation and connect each requirement to an observable check.

**Exercise:** Before coding Beta array summary program, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant.

**Retrieval:** What must remain true when this operation rejects invalid input?

**Answer check:** Previously accepted state stays valid and unchanged, unless a documented transaction/recovery contract explicitly specifies otherwise; the caller receives a useful failure outcome.

### 2. Build and verify — implement

Implement the stated behavior from a blank file in Assembly (MIT Beta / UASM). Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Implement the smallest valid operation for Beta array summary program; then implement the rejected-input behavior before adding the remaining features. Required project contract: sum/count five fixture words; explicit loop termination; procedure convention; annotated simulator traces and no OS dependency.

**Implementation cases:**

```json
[
  {
    "id": "beta-assembly-m08-l02-case-01",
    "scenario": "Trace five words[2,4,6,8,10],length5 with following sentinel",
    "expected": "sum30,count5; sentinel not loaded or written",
    "method": "manual reproducible check"
  },
  {
    "id": "beta-assembly-m08-l02-case-02",
    "scenario": "Trace length0",
    "expected": "sum0,count0; no element load",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to build and verify in Assembly (MIT Beta / UASM); the result must agree with the first implementation case.

### 3. Explain and deliver — debug-and-explain

Track regression exercise: Advance a 32-bit word-array pointer by one byte instead of four. Witness: Trace loads of the words [2,4,6] from word-aligned addresses. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: Advance a 32-bit word-array pointer by one byte instead of four. Witness: Trace loads of the words [2,4,6] from word-aligned addresses. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "word-stride",
  "mutation": "Advance a 32-bit word-array pointer by one byte instead of four.",
  "witness": "Trace loads of the words [2,4,6] from word-aligned addresses.",
  "expected": "Three word-aligned loads produce sum 12.",
  "mutant_result": "The second address is misaligned and violates the memory contract.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Which named defect did the witness case expose, and why did the smallest repair restore the contract?

**Answer check:** The mutated rule conflicts with its witness case; repair changes that rule only and leaves other accepted cases passing. manual_review_required

### Mastery checkpoint (five questions, 20 points each)

- **explain:** What must remain true when this operation rejects invalid input? Answer criterion: Previously accepted state stays valid and unchanged, unless a documented transaction/recovery contract explicitly specifies otherwise; the caller receives a useful failure outcome.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: sum30,count5; sentinel not loaded or written

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: sum0,count0; no element load

- **diagnose:** Seed this fault: Advance a 32-bit word-array pointer by one byte instead of four. Explain what the witness demonstrates: Trace loads of the words [2,4,6] from word-aligned addresses. Answer criterion: Correct: Three word-aligned loads produce sum 12. Mutant: The second address is misaligned and violates the memory contract.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Beta array summary program

sum/count five fixture words; explicit loop termination; procedure convention; annotated simulator traces and no OS dependency. Implement each semicolon-separated requirement, not only the project name.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Trace five words[2,4,6,8,10],length5 with following sentinel",
    "expected": "sum30,count5; sentinel not loaded or written",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Trace length0",
    "expected": "sum0,count0; no element load",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Call through declared Beta procedure convention",
    "expected": "Preserved registers/return address/stack restored; loop terminates",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## Optional portfolio projects

These three projects are cross-language transfer challenges. Each course gets its own implementation task and stable case IDs; they are not required to unlock course completion. Structured case plans use the checker protocol, but behavioral execution still requires the isolated runner.

### Bounded word minimum

Use the course's named ISA and procedure convention. Read exactly length 32-bit signed words from a word-aligned base; return a has_value flag and minimum. Empty length must not load memory. Preserve callee-owned state; document byte addresses.

**Language focus:** UASM macros expand assembly source; a pseudoinstruction may expand into several machine instructions.

**Runner contract:** `beta_simulator_v1` — Assemble and run in the named educational Beta simulator; compare register/memory trace without host OS access.

**Cases:**

```json
[
  {
    "scenario": "words[7,-2,4], length3 followed by sentinel",
    "expected": {
      "has_value": true,
      "minimum": -2
    },
    "oracle_kind": "manual_track_fixture"
  },
  {
    "scenario": "length0",
    "expected": {
      "has_value": false
    },
    "oracle_kind": "manual_track_fixture"
  }
]
```

### Bounded positive count

Use aligned 32-bit signed words and explicit length. Count strictly positive values using a terminating bounded loop. Preserve sentinel, callee-saved registers, and stack state.

**Language focus:** UASM macros expand assembly source; a pseudoinstruction may expand into several machine instructions.

**Runner contract:** `beta_simulator_v1` — Assemble and run in the named educational Beta simulator; compare register/memory trace without host OS access.

**Cases:**

```json
[
  {
    "scenario": "words[-1,0,2,3],length4",
    "expected": 2,
    "oracle_kind": "manual_track_fixture"
  },
  {
    "scenario": "length0",
    "expected": 0,
    "oracle_kind": "manual_track_fixture"
  }
]
```

### Procedure isolation lab

Call the course's array-sum procedure twice on independent aligned word arrays. Record argument/result locations, return address, preserved registers, stack balance and exact load addresses.

**Language focus:** UASM macros expand assembly source; a pseudoinstruction may expand into several machine instructions.

**Runner contract:** `beta_simulator_v1` — Assemble and run in the named educational Beta simulator; compare register/memory trace without host OS access.

**Cases:**

```json
[
  {
    "scenario": "first[2,4,6], then[]",
    "expected": [
      12,
      0
    ],
    "oracle_kind": "manual_track_fixture"
  },
  {
    "scenario": "first[], then[5]",
    "expected": [
      0,
      5
    ],
    "oracle_kind": "manual_track_fixture"
  }
]
```

## Final course completion

Pass all eight projects, explain an independent change and complete final retrieval review. This is an internal course-completion record, not MIT credit or a freeCodeCamp certification. Optional framework/domain expansions do not silently become required.
