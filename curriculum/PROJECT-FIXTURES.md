# Project fixtures and assessment contracts

These are **original exercise data**, not copied MIT/freeCodeCamp assignments. These original milestone contracts remain manual until a specific invocation adapter is authored. The separate [interactive task bank](<data/interactive-tasks.json>) has executable JSON contracts and independent reference oracles. Do not reinterpret prose as an exact output or silently change an original print-oriented project into a function task.

## Common first four programming milestones

### Receipt

Input pairs `(price_cents,quantity)`: `(750,3)`, `(750,0)`, `(1000,3)`. Subtotals: `2250`, `0`, `3000`. The project adds a fixed fee of 100 cents, even for a zero-item receipt: totals `2350`, `100`, `3100`. Use numeric literal fixtures before input parsing is taught. Negative-quantity validation is deferred rather than required before learning branches.

### Fare desk

Accepted age is an integer from 0 through 120. Price: ages below 12 → 200 cents; 12 through 64 → 500; 65 through 120 → 300. Required boundary ages: `0,11,12,64,65,120`; invalid: `-1,121`. For `[11,12,65]`, fares are `[200,500,300]`, total 1000. Empty input gives empty fares, total 0. A list containing an invalid age is rejected as a whole; do not report a partial valid total as the total for that list.

### Temperatures

`c_to_f(c)=c*9/5+32`; `f_to_c(f)=(f-32)*5/9`. Ensure the expression uses floating-point/rational arithmetic where integer division would otherwise lose precision. Required pairs: `0↔32`, `100↔212`, `-40↔-40`, roundtrip `17.5`. Absolute tolerance is `0.000001`. Functions return values; formatting/printing is separate.

**Solidity exception:** use the [required signed fixed-point toolkit](<courses/solidity.md#milestone-project-signed-fixed-point-temperature-toolkit>), not this floating-point contract. Values are `int256` hundredths: `cToF(c100)=(c100*9)/5+3200`, `fToC(f100)=((f100-3200)*5)/9`, with division truncating toward zero. Input domain is -1000000 through 1000000; assert exact integers. In particular, `cToF(-1)=3199`, `fToC(3199)=0`, and roundtripping `1751` yields `1750`. No floating tolerance applies.

### Tokens

Inputs are **already-tokenized lowercase ASCII words**, not unrestricted prose: `["code","learn","code"]`, `[]`, `["a","a","b"]`. First expected result: sorted records `[["code",2],["learn",1]]`, total 3, unique 2. Empty result: no records, total 0, unique 0. Do not mutate input. C may implement this small bounded fixture with fixed arrays and linear search; it need not use a hash table or dynamic allocation before those have been taught.

## Later project domain contracts

Some project briefs intentionally ask the learner to design representation/API names. The **observable domain rules** below are fixed; code structure is not. Before running a case, write the chosen JSON/CSV/text grammar and valid-state invariants. Reviewers assess that documented representation and the fixed behavior, not guessed method names.

### Inventory and reading catalogs

Suggested fixture records: `{id:"A",title:"Loops",quantity:3}`, `{id:"B",title:"Functions",quantity:1}`. IDs are nonempty and unique; quantities are positive integers where an inventory model uses quantities. Reject duplicate A, missing required ID/title and invalid quantity. For a status model, define allowed states before use and reject unsupported transitions. Pure operations must leave input unchanged; rejected stateful operations must leave previously accepted state unchanged.

A reading journal may instead use `{id:"A",title:"Loops",tags:["basics"],rating:4}` with rating an integer 1–5. State the schema in the submission. Search for tag `basics` must return A; duplicate IDs and out-of-range ratings are rejected.

### Lending library

Books A and B begin available. Borrow A: A becomes borrowed and B remains available. Borrow A again: reject, unchanged. Return A: available. Return already-available A: reject. Duplicate book ID, missing borrower reference and malformed stored status are invalid. Save/reload preserves accepted IDs/states. A report ordering must be explicit.

### Scheduling and reservations

Use integer minutes within a single day and **half-open** intervals `[start,end)`. Records A=`[540,600)`, B=`[600,660)` are adjacent and accepted. C=`[570,630)` conflicts and is rejected. Require `0≤start<end≤1440`, unique IDs and an explicit one-resource assumption. Rejected bookings leave accepted A/B unchanged. Save/reload preserves IDs/times. Multi-resource and cross-time-zone scheduling are optional, not hidden requirements.

A meal planner uses ingredient quantities and meal/day assignments instead of time-conflict booking; do not apply scheduling-overlap tests to it. Require positive ingredient quantities, unique record IDs, deterministic assignments and validated persistence.

### Expenses

Two valid rows: `{id:"A",category:"food",amount_cents:200}` and `{id:"B",category:"food",amount_cents:300}`. Category total `food=500`. Require unique nonempty IDs/categories and nonnegative integer cents. A string `"two hundred"`, a missing category and a repeated ID are rejected with record/line diagnostics. In an importer, specify whether an invalid batch is rejected entirely or valid rows are retained with an explicit error report; never silently lose a row or imply partial data is complete.

### Task state and async requests

Task records contain a unique ID, nonempty title and an explicit state. Minimal valid transition: pending → complete; repeat completion and unsupported transitions are rejected unless a documented idempotency rule says otherwise. A typed result may distinguish pending/complete/error, but a failed input is not automatically a successfully stored error-state task.

For an asynchronous fixture loader, requests `[A,B]` may complete B first, but its returned results remain in requested order A,B. A rejected C request needs an explicit failed outcome. An empty request list resolves with an empty result. No real network or public API is needed.

### Workers and cancellation

Use fixture jobs A,B,C; B fails once and succeeds on a single allowed retry. Worker count is bounded (two is sufficient), maximum retry count is one, and each job has exactly one terminal outcome. Cancellation records canceled pending jobs and releases owned workers; do not assume timestamps establish a deterministic concurrent order. Tests should compare declared job outcomes and required event ordering, not arbitrarily sort away duplicate completions.

### Numerical and scientific work

Base measurement fixture: `[2,4,6]`, units declared by learner; count 3, sum 12, mean 4. Empty input has an explicit no-data outcome. Wrong matrix shapes are rejected. Missing data must have a documented policy rather than coercion to zero.

For simulation capstones in MATLAB/Julia/Fortran, a suggested bounded benchmark is `dT/dt=-T`, `T(0)=1`, `0≤t≤1`. Exact reference at `t=1` is `exp(-1)≈0.3678794412`. Implement a declared method, refine its step and show an error/convergence table. Numerical method derivation is an original math extension; it is not assumed to be taught by every linked source. A data-only R report instead checks the supplied sample mean and a missing-data policy. Randomized extensions record seed, sample count and uncertainty limits.

For Mathematica, solve `x^2==4` exactly, verify roots -2 and 2 by substitution, and keep exact `1/3` distinct from `N[1/3]`. Clear/localize symbol state so reruns reproduce results.

### Restricted expression interpreters

Grammar: integer literal, identifier, or prefix expression `(+ e e)`, `(- e e)`, `(* e e)`, `(/ e e)`. Specify rational/numeric division and reject a zero denominator. `(+ 2 (* 3 4))` evaluates to 14. Undefined identifiers and malformed arity are explicit errors. Never call the host language's unrestricted `eval` on external text. Scheme rational abstraction precedes the interpreter: `1/2+1/3=5/6`, denominator zero rejected, clients use constructor/selectors.

### HTML/CSS

Use learner-authored semantic markup or a locally created fixture, no external embeds. Check main/headings/labels/alt text structurally; inspect all links and controls using keyboard. Responsive checks at 320px, 768px and 1280px plus 200% zoom must preserve content. CSS normal text contrast ≥4.5:1, large text ≥3:1; focus visible; reduced-motion preference honored where animation exists. These are manual browser checks, not screenshot-only similarity tests.

### SQL

Use a disposable PostgreSQL database and explicit seed rows. Sessions `(1,python,20),(2,sql,30),(3,python,10)` give python IDs 1,3 and sum30. For left joins, learners `(1,Ada),(2,Bo)` and sessions `(1,1,20),(2,1,10)` give Ada30 and Bo0 using an explicit `COALESCE` rule. `ORDER BY` is required when checking sequence rather than row set. Reject duplicate keys, invalid foreign keys and forbidden values; a `ROLLBACK` after a failed multi-step write restores pre-transaction rows. Do not claim a plain CHECK prevents arbitrary booking overlap; that requires a separately designed concurrency-safe mechanism.

### Verilog simulation

Four input pairs 00,01,10,11 yield AND=0,0,0,1 and XOR=0,1,1,0. For 4-bit a=15,b=1, the full 5-bit sum is 16 (`10000`). Four-operation decoder with a=`1010`,b=`1100` yields a,b,AND,XOR=`1010,1100,1000,0110`.

Counter: synchronous reset wins over enable at a rising edge; disabled edges hold count; a 4-bit counter wraps15→0. Traffic FSM: after synchronous reset output RED with timer0. Subsequent edges give RED,GREEN,GREEN,YELLOW,RED,RED, repeating two red/two green/one yellow ticks including the reset-start red state. Exactly one color output active; reset during GREEN returns RED at next edge. No physical labkit/FPGA is required; selected simulator must be checked before publishing runnable exercises.

### Beta/UASM

Use BSim and the educational Beta ISA, not Linux/x86 syscalls. Place words2,4,6 and an uncounted sentinel at consecutive aligned addresses; length3 yields sum12/count3 without reading sentinel, length0 yields zero/no loads. Record register and memory states and explicitly state the course's procedure convention. UASM pseudoinstructions/macros may expand to multiple instructions; compare expansion, not only source-line count. Simulator execution is not performed by this pack.

### Solidity

Only a local VM with test accounts. Require an explicit admin role, valid state transitions, rejected unauthorized calls with unchanged storage, and no duplicate settlement. Assert events and post-state. No wallet secrets, funds, paid RPC, testnet/mainnet deployment or production-security claims. Historical handbook errors are not copied into source examples.

## Evidence log template

For each case record: course/milestone ID; input fixture; expected output/state; observed output/state; toolchain/dialect; pass/fail; failure explanation; repaired behavior; remaining assumptions. A single “all tests pass” sentence without reproducible checks is insufficient.
