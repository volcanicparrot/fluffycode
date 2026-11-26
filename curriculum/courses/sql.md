# SQL

**Category:** query · **Sequence:** 8 milestones · **Level:** foundations to applied capstone

**Toolchain target:** PostgreSQL 16+; SQLite only for explicitly compatible exercises

**Preparation:** None

**Source coverage:** Substantive written course/handbook anchors verified. Modern extensions and exact lesson-to-reading mapping still need editorial review; this is not a provider-authored certification.

> PostgreSQL and SQLite differ in types, functions and transaction details; dialect is part of each exercise contract.

> Content status: 8 required milestone projects plus 3 optional portfolio projects. The checker provides source diagnostics, structured test plans and a CI-tested isolated Python/JavaScript runner. Other runtime adapters remain incomplete.

## Getting started

Choose this language independently. Work in milestone order. Complete three distinct lesson sessions and the required project before attempting the next milestone. Finish optional portfolio projects after the capstone for additional transfer practice. See [progression rules](<../DESIGN.md>) and [bridges](<../BRIDGES.md>).

## Written sources

**Checker coverage for this track:** source diagnostics: adapter_required; behavior: adapter_required. No track is fully automated yet.

- [Relational Databases: SQL](https://www.freecodecamp.org/learn/relational-databases-v9/) — freeCodeCamp. Official README identifies interactive lessons/workshops/labs/reviews/quizzes. Inspected source index and one Markdown instructional challenge; source-index validation, not a live runtime test or full challenge inventory.

## Original first example

```sql
SELECT 750 * 3 AS total_cents;
```

Predict the result before running. For arithmetic examples the computed numeric value is **2250**; whitespace/presentation may differ by runtime. Change the quantity to 0 and then 4; explain the new result. HTML/CSS examples are inspected in the browser rather than treated as numeric programs.

## Syntax reference

These fragments target the declared PostgreSQL schema. NULL requires IS NULL; rows have no guaranteed order without ORDER BY; joins can multiply rows.

These fragments need the language context stated above; they are a reference across milestones, not all prerequisites for the first lesson. Reconstruct each relevant construct from memory during its unit.

**Bindings / domain structure:**

```sql
SELECT id, minutes FROM sessions WHERE minutes >= 20 ORDER BY id;
```

**Control / procedure or composition:**

```sql
SELECT topic, COUNT(*) AS n FROM sessions GROUP BY topic;
```

**Collections / domain data:**

```sql
SELECT id FROM sessions WHERE minutes IS NULL;
```

## 1. Relations and selections

**Unit ID:** `sql-m01` · **Before this unit:** preparation bridge only

A table is a relation-like collection, not a preordered spreadsheet. Select only needed columns; use ORDER BY for presentation order and IS NULL for missing data.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Tables and rows — read-and-retrieve

Read the assigned text/code. Write a minimal SQL syntax example for tables and rows from memory. Predict the first case before running anything, then record the parser/compiler result. Explain: Which observable requirement distinguishes a correct solution from one that only looks right?

**Exercise:** Syntax and prediction drill: write the smallest valid SQL construct for tables and rows, predict the result for the first case, then use the local diagnostic adapter when available. A missing adapter is not a learner failure.

**Written/code reading:** [Relational Databases: SQL](https://www.freecodecamp.org/learn/relational-databases-v9/) — Written curriculum index: locate relations and selections; one inspected sample does not establish complete topic coverage.. Coverage: source_index_only; original note/project provide course contract. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Which observable requirement distinguishes a correct solution from one that only looks right?

**Answer check:** Selected ids are [1,3]; python total is 30; an absent topic returns no rows and COALESCE(SUM(minutes),0) gives 0.

### 2. SELECT and expressions — implement

Implement the stated behavior from a blank file in SQL. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Seed sessions(id,topic,minutes) with (1,python,20),(2,sql,30),(3,python,10). Query python sessions in id order and compute total minutes.

**Implementation cases:**

```json
[
  {
    "id": "sql-m01-l02-case-01",
    "scenario": "Inspect or execute the required exercise",
    "expected": "Selected ids are [1,3]; python total is 30; an absent topic returns no rows and COALESCE(SUM(minutes),0) gives 0.",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to select and expressions in SQL; the result must agree with the first implementation case.

### 3. Filtering and explicit ordering — debug-and-explain

Track regression exercise: In the study-session report, filter topic='sql' instead of topic='python'. Witness: Seed sessions(1,python,20),(2,sql,30),(3,python,10), then run the report. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: In the study-session report, filter topic='sql' instead of topic='python'. Witness: Seed sessions(1,python,20),(2,sql,30),(3,python,10), then run the report. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "topic-filter",
  "mutation": "In the study-session report, filter topic='sql' instead of topic='python'.",
  "witness": "Seed sessions(1,python,20),(2,sql,30),(3,python,10), then run the report.",
  "expected": "Selected IDs are1,3 and total minutes30.",
  "mutant_result": "Selected ID is2; the coincidentally equal total30 hides the wrong rows.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Why does the named topic-filter defect violate its contract?

**Answer check:** Expected: Selected IDs are1,3 and total minutes30. Seeded faulty behavior: Selected ID is2; the coincidentally equal total30 hides the wrong rows.

### Mastery checkpoint (five questions, 20 points each)

- **explain:** Which observable requirement distinguishes a correct solution from one that only looks right? Answer criterion: Selected ids are [1,3]; python total is 30; an absent topic returns no rows and COALESCE(SUM(minutes),0) gives 0.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: Selected ids are [1,3]; python total is 30; an absent topic returns no rows and COALESCE(SUM(minutes),0) gives 0.

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Use the documented project case and state the boundary or invariant it exercises.

- **diagnose:** Seed this fault: In the study-session report, filter topic='sql' instead of topic='python'. Explain what the witness demonstrates: Seed sessions(1,python,20),(2,sql,30),(3,python,10), then run the report. Answer criterion: Correct: Selected IDs are1,3 and total minutes30. Mutant: Selected ID is2; the coincidentally equal total30 hides the wrong rows.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Study-session report

Seed sessions(id,topic,minutes) with (1,python,20),(2,sql,30),(3,python,10). Query python sessions in id order and compute total minutes.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Check the full milestone deliverable",
    "expected": "Selected ids are [1,3]; python total is 30; an absent topic returns no rows and COALESCE(SUM(minutes),0) gives 0.",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 2. Aggregation and missing data

**Unit ID:** `sql-m02` · **Before this unit:** sql-m01

WHERE filters rows before grouping; HAVING filters groups. COUNT(*) counts rows while COUNT(column) skips NULL values. Specify what missing data means.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. GROUP BY — read-and-retrieve

Read the assigned text/code. Write a minimal SQL syntax example for group by from memory. Predict the first case before running anything, then record the parser/compiler result. Explain: Which observable requirement distinguishes a correct solution from one that only looks right?

**Exercise:** Syntax and prediction drill: write the smallest valid SQL construct for group by, predict the result for the first case, then use the local diagnostic adapter when available. A missing adapter is not a learner failure.

**Written/code reading:** [Relational Databases: SQL](https://www.freecodecamp.org/learn/relational-databases-v9/) — Written curriculum index: locate aggregation and missing data; one inspected sample does not establish complete topic coverage.. Coverage: source_index_only; original note/project provide course contract. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Which observable requirement distinguishes a correct solution from one that only looks right?

**Answer check:** python=(2,30,0); sql=(2,30,1); unknown minutes are not falsely reported as a known zero-length session.

### 2. Aggregates and HAVING — implement

Implement the stated behavior from a blank file in SQL. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Seed python20,python10,sql30 and sqlNULL. Report topic count, known_minutes and missing_count sorted by topic.

**Implementation cases:**

```json
[
  {
    "id": "sql-m02-l02-case-01",
    "scenario": "Inspect or execute the required exercise",
    "expected": "python=(2,30,0); sql=(2,30,1); unknown minutes are not falsely reported as a known zero-length session.",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to aggregates and having in SQL; the result must agree with the first implementation case.

### 3. NULL and duplicate handling — debug-and-explain

Track regression exercise: Use COUNT(minutes) as row_count instead of COUNT(*). Witness: Group rows [30,NULL] for sql. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: Use COUNT(minutes) as row_count instead of COUNT(*). Witness: Group rows [30,NULL] for sql. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "null-count",
  "mutation": "Use COUNT(minutes) as row_count instead of COUNT(*).",
  "witness": "Group rows [30,NULL] for sql.",
  "expected": "row_count is2; known-value count is1.",
  "mutant_result": "Reported row_count is1.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Why does the named null-count defect violate its contract?

**Answer check:** Expected: row_count is2; known-value count is1. Seeded faulty behavior: Reported row_count is1.

### Mastery checkpoint (five questions, 20 points each)

- **explain:** Which observable requirement distinguishes a correct solution from one that only looks right? Answer criterion: python=(2,30,0); sql=(2,30,1); unknown minutes are not falsely reported as a known zero-length session.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: python=(2,30,0); sql=(2,30,1); unknown minutes are not falsely reported as a known zero-length session.

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Use the documented project case and state the boundary or invariant it exercises.

- **diagnose:** Seed this fault: Use COUNT(minutes) as row_count instead of COUNT(*). Explain what the witness demonstrates: Group rows [30,NULL] for sql. Answer criterion: Correct: row_count is2; known-value count is1. Mutant: Reported row_count is1.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Topic summary

Seed python20,python10,sql30 and sqlNULL. Report topic count, known_minutes and missing_count sorted by topic.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Check the full milestone deliverable",
    "expected": "python=(2,30,0); sql=(2,30,1); unknown minutes are not falsely reported as a known zero-length session.",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 3. Joins and composition

**Unit ID:** `sql-m03` · **Before this unit:** sql-m02

An inner join drops unmatched rows; a left join retains left-side rows. Multiple matches multiply output rows, so totals must be checked against the intended cardinality.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Primary/foreign key relationships — read-and-retrieve

Read the assigned text/code. Write a minimal SQL syntax example for primary/foreign key relationships from memory. Predict the first case before running anything, then record the parser/compiler result. Explain: Which observable requirement distinguishes a correct solution from one that only looks right?

**Exercise:** Syntax and prediction drill: write the smallest valid SQL construct for primary/foreign key relationships, predict the result for the first case, then use the local diagnostic adapter when available. A missing adapter is not a learner failure.

**Written/code reading:** [Relational Databases: SQL](https://www.freecodecamp.org/learn/relational-databases-v9/) — Written curriculum index: locate joins and composition; one inspected sample does not establish complete topic coverage.. Coverage: source_index_only; original note/project provide course contract. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Which observable requirement distinguishes a correct solution from one that only looks right?

**Answer check:** Ada=30; Bo=0 through an explicit missing-total rule; exactly two output rows; adding a second session does not duplicate learner totals.

### 2. Inner versus left joins — implement

Implement the stated behavior from a blank file in SQL. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Seed learners(1,Ada),(2,Bo), sessions(1,1,20),(2,1,10). Include both learners and sum minutes per learner.

**Implementation cases:**

```json
[
  {
    "id": "sql-m03-l02-case-01",
    "scenario": "Inspect or execute the required exercise",
    "expected": "Ada=30; Bo=0 through an explicit missing-total rule; exactly two output rows; adding a second session does not duplicate learner totals.",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to inner versus left joins in SQL; the result must agree with the first implementation case.

### 3. Subqueries and CTEs — debug-and-explain

Track regression exercise: Replace LEFT JOIN with INNER JOIN in the all-learners report. Witness: Seed Ada with sessions and Bo with none. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: Replace LEFT JOIN with INNER JOIN in the all-learners report. Witness: Seed Ada with sessions and Bo with none. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "inner-join",
  "mutation": "Replace LEFT JOIN with INNER JOIN in the all-learners report.",
  "witness": "Seed Ada with sessions and Bo with none.",
  "expected": "Ada and Bo both appear; Bo has total0.",
  "mutant_result": "Bo disappears.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Why does the named inner-join defect violate its contract?

**Answer check:** Expected: Ada and Bo both appear; Bo has total0. Seeded faulty behavior: Bo disappears.

### Mastery checkpoint (five questions, 20 points each)

- **explain:** Which observable requirement distinguishes a correct solution from one that only looks right? Answer criterion: Ada=30; Bo=0 through an explicit missing-total rule; exactly two output rows; adding a second session does not duplicate learner totals.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: Ada=30; Bo=0 through an explicit missing-total rule; exactly two output rows; adding a second session does not duplicate learner totals.

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Use the documented project case and state the boundary or invariant it exercises.

- **diagnose:** Seed this fault: Replace LEFT JOIN with INNER JOIN in the all-learners report. Explain what the witness demonstrates: Seed Ada with sessions and Bo with none. Answer criterion: Correct: Ada and Bo both appear; Bo has total0. Mutant: Bo disappears.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Learner-progress query

Seed learners(1,Ada),(2,Bo), sessions(1,1,20),(2,1,10). Include both learners and sum minutes per learner.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Check the full milestone deliverable",
    "expected": "Ada=30; Bo=0 through an explicit missing-total rule; exactly two output rows; adding a second session does not duplicate learner totals.",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 4. Schema and safe updates

**Unit ID:** `sql-m04` · **Before this unit:** sql-m03

Keys identify rows; foreign keys constrain relationships. A transaction groups related changes so failed operations can roll back rather than persist half an update.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. CREATE TABLE and constraints — read-and-retrieve

Read the assigned text/code. Write a minimal SQL syntax example for create table and constraints from memory. Predict the first case before running anything, then record the parser/compiler result. Explain: Which observable requirement distinguishes a correct solution from one that only looks right?

**Exercise:** Syntax and prediction drill: write the smallest valid SQL construct for create table and constraints, predict the result for the first case, then use the local diagnostic adapter when available. A missing adapter is not a learner failure.

**Written/code reading:** [Relational Databases: SQL](https://www.freecodecamp.org/learn/relational-databases-v9/) — Written curriculum index: locate schema and safe updates; one inspected sample does not establish complete topic coverage.. Coverage: source_index_only; original note/project provide course contract. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Which observable requirement distinguishes a correct solution from one that only looks right?

**Answer check:** Duplicate key and invalid foreign key rejected; negative minutes rejected; after rollback all original rows and totals remain.

### 2. INSERT/UPDATE/DELETE — implement

Implement the stated behavior from a blank file in SQL. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Use primary keys, valid learner foreign keys and CHECK(minutes>0). Update one session in a transaction and demonstrate rollback on an invalid second step.

**Implementation cases:**

```json
[
  {
    "id": "sql-m04-l02-case-01",
    "scenario": "Inspect or execute the required exercise",
    "expected": "Duplicate key and invalid foreign key rejected; negative minutes rejected; after rollback all original rows and totals remain.",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?

**Answer check:** Use a construct appropriate to insert/update/delete in SQL; the result must agree with the first implementation case.

### 3. Transactions and rollback — debug-and-explain

Track regression exercise: Remove CHECK(minutes>0) from the session schema. Witness: Insert a row with minutes=-1. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: Remove CHECK(minutes>0) from the session schema. Witness: Insert a row with minutes=-1. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "missing-check",
  "mutation": "Remove CHECK(minutes>0) from the session schema.",
  "witness": "Insert a row with minutes=-1.",
  "expected": "The write is rejected; accepted rows are unchanged.",
  "mutant_result": "The invalid row is stored.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Why does the named missing-check defect violate its contract?

**Answer check:** Expected: The write is rejected; accepted rows are unchanged. Seeded faulty behavior: The invalid row is stored.

### Mastery checkpoint (five questions, 20 points each)

- **explain:** Which observable requirement distinguishes a correct solution from one that only looks right? Answer criterion: Duplicate key and invalid foreign key rejected; negative minutes rejected; after rollback all original rows and totals remain.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: Duplicate key and invalid foreign key rejected; negative minutes rejected; after rollback all original rows and totals remain.

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Use the documented project case and state the boundary or invariant it exercises.

- **diagnose:** Seed this fault: Remove CHECK(minutes>0) from the session schema. Explain what the witness demonstrates: Insert a row with minutes=-1. Answer criterion: Correct: The write is rejected; accepted rows are unchanged. Mutant: The invalid row is stored.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Constrained session store

Use primary keys, valid learner foreign keys and CHECK(minutes>0). Update one session in a transaction and demonstrate rollback on an invalid second step.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Check the full milestone deliverable",
    "expected": "Duplicate key and invalid foreign key rejected; negative minutes rejected; after rollback all original rows and totals remain.",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 5. Language-specific abstraction

**Unit ID:** `sql-m05` · **Before this unit:** sql-m04

Constraints and transactions protect invariants; a failed multi-step operation must not leave partial state.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Relational schema invariants — read-and-retrieve

Before coding Invariant-preserving schema, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant. Read the assigned explanation and connect each requirement to an observable check.

**Exercise:** Before coding Invariant-preserving schema, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant.

**Written/code reading:** [Relational Databases: SQL](https://www.freecodecamp.org/learn/relational-databases-v9/) — What Is Normalization in SQL?. Coverage: observed_navigation_topics; body/runtime completeness remains as source record states. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Which project invariant must hold before and after this operation, and which case demonstrates it?

**Answer check:** Name a requirement from this project brief, its preconditions, and the corresponding normal/rejected observation; do not invent a new rule.

### 2. Row cardinality and missing-value policy — implement

Implement the stated behavior from a blank file in SQL. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Implement the smallest valid operation for Invariant-preserving schema; then implement the rejected-input behavior before adding the remaining features. Required project contract: primary/foreign keys; unique/check constraints; deliberate NULL policy.

**Implementation cases:**

```json
[
  {
    "id": "sql-m05-l02-case-01",
    "scenario": "Insert duplicate primary key or invalid foreign key",
    "expected": "Rejected; existing rows unchanged",
    "method": "manual reproducible check"
  },
  {
    "id": "sql-m05-l02-case-02",
    "scenario": "Insert required invalid quantity",
    "expected": "CHECK rejects it",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which observable native-domain requirement is implemented here, and how does this track express it?

**Answer check:** Constraints and transactions protect invariants; a failed multi-step operation must not leave partial state.

### 3. Constraint and transaction evidence — debug-and-explain

Track regression exercise: Remove the unique constraint on the declared identifier. Witness: Insert the same identifier twice. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: Remove the unique constraint on the declared identifier. Witness: Insert the same identifier twice. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "missing-unique",
  "mutation": "Remove the unique constraint on the declared identifier.",
  "witness": "Insert the same identifier twice.",
  "expected": "The second write is rejected.",
  "mutant_result": "Two accepted rows share the supposedly unique identifier.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Why does the named missing-unique defect violate its contract?

**Answer check:** Expected: The second write is rejected. Seeded faulty behavior: Two accepted rows share the supposedly unique identifier.

### Mastery checkpoint (five questions, 20 points each)

- **explain:** Name a native-domain requirement from this project, the relevant language construct, and its witness. Answer criterion: Constraints and transactions protect invariants; a failed multi-step operation must not leave partial state.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: Rejected; existing rows unchanged

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: CHECK rejects it

- **diagnose:** Seed this fault: Remove the unique constraint on the declared identifier. Explain what the witness demonstrates: Insert the same identifier twice. Answer criterion: Correct: The second write is rejected. Mutant: Two accepted rows share the supposedly unique identifier.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Invariant-preserving schema

primary/foreign keys; unique/check constraints; deliberate NULL policy. Implement each semicolon-separated requirement, not only the project name.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Insert duplicate primary key or invalid foreign key",
    "expected": "Rejected; existing rows unchanged",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Insert required invalid quantity",
    "expected": "CHECK rejects it",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Query fresh schema with no records",
    "expected": "Empty relation; missing policy documented",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 6. Inputs, outputs and boundaries

**Unit ID:** `sql-m06` · **Before this unit:** sql-m05

Use only a disposable local database with supplied rows; do not modify production or personal data.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Relational schema invariants — read-and-retrieve

Before coding Transactional transfer database, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant. Read the assigned explanation and connect each requirement to an observable check.

**Exercise:** Before coding Transactional transfer database, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant.

**Written/code reading:** [Relational Databases: SQL](https://www.freecodecamp.org/learn/relational-databases-v9/) — Written curriculum index: locate inputs, outputs and boundaries; one inspected sample does not establish complete topic coverage.. Coverage: source_index_only; original note/project provide course contract. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Which project invariant must hold before and after this operation, and which case demonstrates it?

**Answer check:** Name a requirement from this project brief, its preconditions, and the corresponding normal/rejected observation; do not invent a new rule.

### 2. Row cardinality and missing-value policy — implement

Implement the stated behavior from a blank file in SQL. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Implement the smallest valid operation for Transactional transfer database; then implement the rejected-input behavior before adding the remaining features. Required project contract: begin/commit/rollback; accounts with CHECK(balance_cents>=0); transfer100 cents atomically; reject overdraft.

**Implementation cases:**

```json
[
  {
    "id": "sql-m06-l02-case-01",
    "scenario": "Accounts A=500,B=100 cents; atomically transfer100 A->B",
    "expected": "A=400,B=200; total600 conserved",
    "method": "manual reproducible check"
  },
  {
    "id": "sql-m06-l02-case-02",
    "scenario": "Try transferring1000 A->B and explicitly ROLLBACK on failure",
    "expected": "CHECK rejects overdraft; A=500,B=100 in fresh fixture; neither partial debit nor credit persists",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which observable native-domain requirement is implemented here, and how does this track express it?

**Answer check:** Use only a disposable local database with supplied rows; do not modify production or personal data.

### 3. Constraint and transaction evidence — debug-and-explain

Track regression exercise: Inside one transaction, debit A by100, then credit missing account C with an UPDATE that succeeds but affects zero rows. Ignore the affected-row count and COMMIT. No SQL statement raises an ERROR. Witness: Seed only A500,B100; attempt A-to-C transfer100 and inspect the credit UPDATE row count0. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: Inside one transaction, debit A by100, then credit missing account C with an UPDATE that succeeds but affects zero rows. Ignore the affected-row count and COMMIT. No SQL statement raises an ERROR. Witness: Seed only A500,B100; attempt A-to-C transfer100 and inspect the credit UPDATE row count0. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "missing-rollback",
  "mutation": "Inside one transaction, debit A by100, then credit missing account C with an UPDATE that succeeds but affects zero rows. Ignore the affected-row count and COMMIT. No SQL statement raises an ERROR.",
  "witness": "Seed only A500,B100; attempt A-to-C transfer100 and inspect the credit UPDATE row count0.",
  "expected": "Detect the zero-row credit and explicitly ROLLBACK; balances remain A500,B100. A PostgreSQL statement ERROR instead aborts the transaction, so COMMIT cannot preserve that debit.",
  "mutant_result": "The unchecked zero-row UPDATE leaves the transaction valid; COMMIT persists A400,B100, losing100 from the total.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Why does the named missing-rollback defect violate its contract?

**Answer check:** Expected: Detect the zero-row credit and explicitly ROLLBACK; balances remain A500,B100. A PostgreSQL statement ERROR instead aborts the transaction, so COMMIT cannot preserve that debit. Seeded faulty behavior: The unchecked zero-row UPDATE leaves the transaction valid; COMMIT persists A400,B100, losing100 from the total.

### Mastery checkpoint (five questions, 20 points each)

- **explain:** Name a native-domain requirement from this project, the relevant language construct, and its witness. Answer criterion: Use only a disposable local database with supplied rows; do not modify production or personal data.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: A=400,B=200; total600 conserved

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: CHECK rejects overdraft; A=500,B=100 in fresh fixture; neither partial debit nor credit persists

- **diagnose:** Seed this fault: Inside one transaction, debit A by100, then credit missing account C with an UPDATE that succeeds but affects zero rows. Ignore the affected-row count and COMMIT. No SQL statement raises an ERROR. Explain what the witness demonstrates: Seed only A500,B100; attempt A-to-C transfer100 and inspect the credit UPDATE row count0. Answer criterion: Correct: Detect the zero-row credit and explicitly ROLLBACK; balances remain A500,B100. A PostgreSQL statement ERROR instead aborts the transaction, so COMMIT cannot preserve that debit. Mutant: The unchecked zero-row UPDATE leaves the transaction valid; COMMIT persists A400,B100, losing100 from the total.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Transactional transfer database

begin/commit/rollback; accounts with CHECK(balance_cents>=0); transfer100 cents atomically; reject overdraft. Implement each semicolon-separated requirement, not only the project name.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Accounts A=500,B=100 cents; atomically transfer100 A->B",
    "expected": "A=400,B=200; total600 conserved",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Try transferring1000 A->B and explicitly ROLLBACK on failure",
    "expected": "CHECK rejects overdraft; A=500,B=100 in fresh fixture; neither partial debit nor credit persists",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Force credit step to fail after debit and ROLLBACK",
    "expected": "Both balances restored to their pre-transaction values",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## 7. Testing, debugging and reliability

**Unit ID:** `sql-m07` · **Before this unit:** sql-m06

Tests are examples of the contract, not proofs of all behavior. Separate expected results from observed results. A failure should identify the smallest reproducible input; never weaken a contract to make a faulty program pass.

**Reading coverage:** Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. Relational schema invariants — read-and-retrieve

Before coding Regression and repair lab, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant. Read the assigned explanation and connect each requirement to an observable check.

**Exercise:** Before coding Regression and repair lab, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant.

**Written/code reading:** [Relational Databases: SQL](https://www.freecodecamp.org/learn/relational-databases-v9/) — Written curriculum index: locate testing, debugging and reliability; one inspected sample does not establish complete topic coverage.. Coverage: source_index_only; original note/project provide course contract. Skip any video embed; source-specific limits remain in the source register.

**Retrieval:** Which project invariant must hold before and after this operation, and which case demonstrates it?

**Answer check:** Name a requirement from this project brief, its preconditions, and the corresponding normal/rejected observation; do not invent a new rule.

### 2. Row cardinality and missing-value policy — implement

Implement the stated behavior from a blank file in SQL. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Implement the smallest valid operation for Regression and repair lab; then implement the rejected-input behavior before adding the remaining features. Required project contract: Revisit Invariant-preserving schema and Transactional transfer database. Write reproducible checks for a normal case, boundary case and rejected case. Introduce one defect, prove a check detects it, repair it and add a regression check. Document the expected result rather than only reporting that a command exited..

**Implementation cases:**

```json
[
  {
    "id": "sql-m07-l02-case-01",
    "scenario": "Insert duplicate primary key or invalid foreign key",
    "expected": "Rejected; existing rows unchanged",
    "method": "manual reproducible check"
  },
  {
    "id": "sql-m07-l02-case-02",
    "scenario": "Insert required invalid quantity",
    "expected": "CHECK rejects it",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which observable native-domain requirement is implemented here, and how does this track express it?

**Answer check:** Tests are examples of the contract, not proofs of all behavior. Separate expected results from observed results. A failure should identify the smallest reproducible input; never weaken a contract to make a faulty program pass.

### 3. Constraint and transaction evidence — debug-and-explain

Track regression exercise: Change an expected rejected-write test to accept the invalid row. Witness: Run the known invalid-quantity fixture. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: Change an expected rejected-write test to accept the invalid row. Witness: Run the known invalid-quantity fixture. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "weakened-regression",
  "mutation": "Change an expected rejected-write test to accept the invalid row.",
  "witness": "Run the known invalid-quantity fixture.",
  "expected": "The regression still requires rejection and unchanged state.",
  "mutant_result": "The weakened test hides a bad write.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Why does the named weakened-regression defect violate its contract?

**Answer check:** Expected: The regression still requires rejection and unchanged state. Seeded faulty behavior: The weakened test hides a bad write.

### Mastery checkpoint (five questions, 20 points each)

- **explain:** Name a native-domain requirement from this project, the relevant language construct, and its witness. Answer criterion: Tests are examples of the contract, not proofs of all behavior. Separate expected results from observed results. A failure should identify the smallest reproducible input; never weaken a contract to make a faulty program pass.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: Rejected; existing rows unchanged

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: CHECK rejects it

- **diagnose:** Seed this fault: Change an expected rejected-write test to accept the invalid row. Explain what the witness demonstrates: Run the known invalid-quantity fixture. Answer criterion: Correct: The regression still requires rejection and unchanged state. Mutant: The weakened test hides a bad write.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Regression and repair lab

Revisit Invariant-preserving schema and Transactional transfer database. Write reproducible checks for a normal case, boundary case and rejected case. Introduce one defect, prove a check detects it, repair it and add a regression check. Document the expected result rather than only reporting that a command exited.. Implement each semicolon-separated requirement, not only the project name.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Insert duplicate primary key or invalid foreign key",
    "expected": "Rejected; existing rows unchanged",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Insert required invalid quantity",
    "expected": "CHECK rejects it",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Query fresh schema with no records",
    "expected": "Empty relation; missing policy documented",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Accounts A=500,B=100 cents; atomically transfer100 A->B",
    "expected": "A=400,B=200; total600 conserved",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Try transferring1000 A->B and explicitly ROLLBACK on failure",
    "expected": "CHECK rejects overdraft; A=500,B=100 in fresh fixture; neither partial debit nor credit persists",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Force credit step to fail after debit and ROLLBACK",
    "expected": "Both balances restored to their pre-transaction values",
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

**Unit ID:** `sql-m08` · **Before this unit:** sql-m07

Start from a blank project, write the accepted input grammar and domain rules first, then implement one verified behavior at a time. Reuse your own earlier components only when their contracts fit. Record the toolchain and every assumption; no production deployment is required.

**Reading coverage:** Original activity/teaching note; no matching external topic claimed. Consult broader source only as optional reference.. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.

### 1. State the domain contract — read-and-retrieve

Before coding Local lending database, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant. Read the assigned explanation and connect each requirement to an observable check.

**Exercise:** Before coding Local lending database, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant.

**Retrieval:** Which project invariant must hold before and after this operation, and which case demonstrates it?

**Answer check:** Name a requirement from this project brief, its preconditions, and the corresponding normal/rejected observation; do not invent a new rule.

### 2. Build an independent deliverable — implement

Implement the stated behavior from a blank file in SQL. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle.

**Exercise:** Implement the smallest valid operation for Local lending database; then implement the rejected-input behavior before adding the remaining features. Required project contract: schema and seed script; CRUD and joins; constraints; transaction rollback; deterministic reports.

**Implementation cases:**

```json
[
  {
    "id": "sql-m08-l02-case-01",
    "scenario": "Insert invalid or duplicate row",
    "expected": "Applicable constraints reject write",
    "method": "manual reproducible check"
  },
  {
    "id": "sql-m08-l02-case-02",
    "scenario": "Begin multi-step write, force failure, ROLLBACK",
    "expected": "Pre-transaction rows restored",
    "method": "manual reproducible check"
  }
]
```

**Retrieval:** Which observable native-domain requirement is implemented here, and how does this track express it?

**Answer check:** Start from a blank project, write the accepted input grammar and domain rules first, then implement one verified behavior at a time. Reuse your own earlier components only when their contracts fit. Record the toolchain and every assumption; no production deployment is required.

### 3. Explain and verify an unseen change — debug-and-explain

Track regression exercise: Use INNER JOIN where the final report must include available books with no borrower. Witness: Seed available bookA and borrowed bookB. Predict the wrong result, then repair the declared defect.

**Exercise:** Track regression exercise: Use INNER JOIN where the final report must include available books with no borrower. Witness: Seed available bookA and borrowed bookB. Predict the wrong result, then repair the declared defect.

**Named debugging witness:**

```json
{
  "kind": "report-join",
  "mutation": "Use INNER JOIN where the final report must include available books with no borrower.",
  "witness": "Seed available bookA and borrowed bookB.",
  "expected": "Both books appear in the report.",
  "mutant_result": "BookA is omitted.",
  "evaluation": "manual_track_exercise; requires appropriate fixture"
}
```

**Retrieval:** Why does the named report-join defect violate its contract?

**Answer check:** Expected: Both books appear in the report. Seeded faulty behavior: BookA is omitted.

### Mastery checkpoint (five questions, 20 points each)

- **explain:** Name a native-domain requirement from this project, the relevant language construct, and its witness. Answer criterion: Start from a blank project, write the accepted input grammar and domain rules first, then implement one verified behavior at a time. Reuse your own earlier components only when their contracts fit. Record the toolchain and every assumption; no production deployment is required.

- **predict:** Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule. Answer criterion: Applicable constraints reject write

- **boundary:** State the first project case that differs from the normal case and explain the boundary it tests. Answer criterion: Pre-transaction rows restored

- **diagnose:** Seed this fault: Use INNER JOIN where the final report must include available books with no borrower. Explain what the witness demonstrates: Seed available bookA and borrowed bookB. Answer criterion: Correct: Both books appear in the report. Mutant: BookA is omitted.

- **transfer:** Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule. Answer criterion: Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.

Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.

Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).

### Milestone project: Local lending database

schema and seed script; CRUD and joins; constraints; transaction rollback; deterministic reports. Implement each semicolon-separated requirement, not only the project name.

**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.

```json
[
  {
    "scenario": "Insert invalid or duplicate row",
    "expected": "Applicable constraints reject write",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Begin multi-step write, force failure, ROLLBACK",
    "expected": "Pre-transaction rows restored",
    "method": "manual reproducible check"
  },
  {
    "scenario": "Seed books A available,B borrowed and borrower P; produce status report",
    "expected": "Exactly A available and B borrowed in explicit order; invalid borrower reference rejected",
    "method": "manual reproducible check"
  }
]
```

**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.

**Critical constraints:** Use only fixtures and local disposable workspaces; no credentials or paid services. Do not copy upstream solutions; implement from the stated contract.

**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.

## Optional portfolio projects

These three projects are cross-language transfer challenges. Each course gets its own implementation task and stable case IDs; they are not required to unlock course completion. Structured case plans use the checker protocol, but behavioral execution still requires the isolated runner.

### Complete learner report

PostgreSQL: learners(id PRIMARY KEY,name), sessions(id PRIMARY KEY,learner_id REFERENCES learners,minutes integer CHECK(minutes>0)). Seed learners (1,Ada),(2,Bo), sessions (1,1,20),(2,1,10). Return learner id, name, total_minutes ordered by id, retaining learners with no sessions.

**Language focus:** Constraints and transactions protect invariants; a failed multi-step operation must not leave partial state.

**Runner contract:** `sql_fixture_v1` — Load a fresh disposable database per case, execute the learner query/transaction, and compare declared row/state results.

**Cases:**

```json
[
  {
    "scenario": "Run report on the seed data",
    "expected": [
      [
        1,
        "Ada",
        30
      ],
      [
        2,
        "Bo",
        0
      ]
    ],
    "oracle_kind": "manual_track_fixture"
  },
  {
    "scenario": "Delete all sessions in a disposable transaction, rerun",
    "expected": [
      [
        1,
        "Ada",
        0
      ],
      [
        2,
        "Bo",
        0
      ]
    ],
    "oracle_kind": "manual_track_fixture"
  }
]
```

### Atomic transfer ledger

PostgreSQL: accounts(id text PRIMARY KEY,balance_cents integer NOT NULL CHECK(balance_cents>=0)); seed A=500,B=100. Write a transaction transferring 100 A to B. Show rollback if the credit step fails or the transfer would overdraw.

**Language focus:** Constraints and transactions protect invariants; a failed multi-step operation must not leave partial state.

**Runner contract:** `sql_fixture_v1` — Load a fresh disposable database per case, execute the learner query/transaction, and compare declared row/state results.

**Cases:**

```json
[
  {
    "scenario": "Commit valid transfer100",
    "expected": [
      [
        "A",
        400
      ],
      [
        "B",
        200
      ]
    ],
    "oracle_kind": "manual_track_fixture"
  },
  {
    "scenario": "From fresh seed try transfer1000; roll back",
    "expected": [
      [
        "A",
        500
      ],
      [
        "B",
        100
      ]
    ],
    "oracle_kind": "manual_track_fixture"
  }
]
```

### Missing-data audit

PostgreSQL: readings(id PRIMARY KEY,topic text,minutes integer NULL); seed (1,python,20),(2,python,10),(3,sql,NULL). Query topic,row_count,known_minutes,missing_count ordered by topic. Known minutes use COALESCE; missing_count remains distinct.

**Language focus:** Constraints and transactions protect invariants; a failed multi-step operation must not leave partial state.

**Runner contract:** `sql_fixture_v1` — Load a fresh disposable database per case, execute the learner query/transaction, and compare declared row/state results.

**Cases:**

```json
[
  {
    "scenario": "Run summary on seed",
    "expected": [
      [
        "python",
        2,
        30,
        0
      ],
      [
        "sql",
        1,
        0,
        1
      ]
    ],
    "oracle_kind": "manual_track_fixture"
  },
  {
    "scenario": "Use empty relation",
    "expected": [],
    "oracle_kind": "manual_track_fixture"
  }
]
```

## Final course completion

Pass all eight projects, explain an independent change and complete final retrieval review. This is an internal course-completion record, not MIT credit or a freeCodeCamp certification. Optional framework/domain expansions do not silently become required.
