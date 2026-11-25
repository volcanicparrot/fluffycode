# Entry bridges and placement checks

These are short written/coding bridges, not compulsory enrollment in a second full course. Choose a language first; display the preparation warning and let the learner prove the prerequisite or complete the bridge. Passing placement must record the exact assessed competency and course version.

## B0 — Using a coding environment (all languages)

**Learn:** source versus output; saving a file; running/compiling; reading an error; a project folder versus the entire machine. Use the toolchain named by the chosen course. No paid account is required for ordinary console exercises, although MATLAB/Mathematica have separate proprietary-runtime limitations.

**Do:** recreate the course's first example from a blank file. Predict its output. Intentionally misspell a name/tag/column; read the first useful diagnostic and fix the source. Save the original and corrected output in a short log.

**Pass:** reproduce the correct example, explain the deliberate error, name the runtime/dialect and identify which local folder the project may write to. A link click or successful tool installation alone does not pass.

## B1 — General programming preparation

Useful before accelerated MIT C/Java material, Rust, Scala, functional programming and concurrency. This pack's original first four milestones can serve as the bridge; the whole MIT syllabus need not be taken.

**Learn:** a value is data, a variable names data, a branch chooses work, a repetition has a stopping rule, a function exposes inputs and results, and a collection groups values. A language's equality, scope and mutation semantics can differ from another language's.

**Do in the chosen language:** implement the fare rule: integer ages 0–11 cost 200 cents, 12–64 cost 500 cents, 65–120 cost 300 cents; reject others. Return `[200,500,300]` and total 1000 for `[11,12,65]`; return empty fares and total 0 for `[]`. Isolate the single-age rule from list processing.

**Pass:** normal and boundary cases 11/12/64/65/120/121, empty list and invalid negative age all correct; explain return versus printing and identify the stopping condition. Existing programming experience does not exempt language-specific syntax/semantic checks.

## B2 — HTML preparation for CSS

**Learn:** DOM tree, head versus body, main/section/headings, a link's destination, image alt text, labeled controls and logical reading order. CSS changes presentation; it does not fix absent meaning.

**Do:** write a local page with one main/h1, two h2 sections, a list of meaningful links and a name input with a matching label. No style or JavaScript needed.

**Pass:** inspect semantic structure, activate label to focus its input, navigate links with keyboard, and explain why heading level is not chosen only for font size. A CSS learner may pass this instead of completing the entire HTML course.

## B3 — JavaScript preparation for TypeScript

**Learn:** `let`/`const`, primitive values, `===`, functions/return, arrays, object records, `null`/`undefined`, modules and errors. Static typing later will not validate unknown data at runtime.

**Do:** implement `sumValidCents(values)` for arrays of nonnegative integers only. `[100,250,0]` → 350; `[]` → 0; `[100,"250"]`, `[100,-1]` and `[1.5]` must return an explicit rejected result. Do not coerce strings or mutate input.

**Pass:** every case; explain why string `"250"` is not number `250` under this contract. A learner may implement a guarded TypeScript version and demonstrate the same JavaScript runtime semantics to satisfy the bridge.

## B4 — Numerical preparation (R, MATLAB, Julia, Fortran, Mathematica)

**Learn:** units, vector lengths, matrix dimensions, elementwise versus matrix operations, missing values, floating-point tolerance and a reproducible input. Source university courses may require calculus/physics for later assignments; those advanced assignments are not silently prerequisites for this introductory course.

**Do:** for `[2,4,6]`, compute count 3, sum 12, mean 4. Describe why empty data has no mean. Multiply a 2×3 matrix by a 3×1 vector and state the result dimension 2×1. Explain why a 2×3 by 2×1 product is incompatible. Distinguish a measured zero from missing data.

**Pass:** dimensions and no-data cases correct; numerical answers within absolute tolerance 0.000001; every value labeled with units or explicitly dimensionless. Calculus and differential-equation courses remain optional extensions, not fabricated prerequisites.

## B5 — Functional preparation (Scheme, Haskell, OCaml)

**Learn:** a pure function returns a result without hidden state changes; recursion separates a base case from a smaller recursive case; immutable data is transformed rather than edited in place; an empty list must be handled explicitly.

**Do:** define list sum with empty-list sum 0 and a recursive sum case. `[2,4,6]` → 12; `[]` → 0; `[-2,2]` → 0. Draw the evaluation of the three-element case. Then transform each value by doubling without changing the original list.

**Pass:** cases correct, termination explained and original list unchanged. Scheme permits mutation; this bridge teaches the initial pure subset, not a false claim that all Scheme is immutable.

## B6 — File and shell safety (Bash and all file projects)

**Learn:** working directory, absolute versus relative paths, quoted arguments, status/error checks and fixture isolation. Never test against personal documents or a production database.

**Do:** create or use only a supplied fixture directory containing `notes.txt`, `two words.txt` and `-leading.txt`. Produce a non-destructive inventory preserving the names exactly. Refuse a requested output location outside the fixture root. Show a dry-run before any copy operation.

**Pass:** names survive as separate exact paths; errors are explicit; no writes outside fixture tree. No `sudo`, shell-download execution, recursive deletion or account changes are part of this course.

## B7 — Digital logic (Verilog)

**Learn:** one-bit signals, truth tables, combinational versus clocked logic, a register's next state, reset, and a finite-state machine. A hardware description is not a software loop run in source order.

**Do:** write the four rows of a two-input AND truth table and an XOR truth table. For a one-bit register reset to 0, trace a rising edge loading 1, an interval without an edge, and a rising edge loading 0: states 1,1,0. Explain why there is no state update between edges.

**Pass:** all truth-table rows, edge/reset traces and combinational/sequential distinction correct. No FPGA purchase or labkit is required for simulation alternatives; simulator availability must be checked separately.

## B8 — Architecture preparation (assembly)

**Learn:** bits, signed/unsigned interpretation, byte versus word, address versus stored value, array length, program counter, call/return and the chosen machine's convention. Beta educational assembly and x86-64 are separate languages/dialects.

**Do:** trace a bounded array sum of `[2,4,6]` and state which index is first invalid. Interpret binary `11111111` as unsigned 8-bit 255 and signed two's-complement 8-bit -1. Draw the required state for a procedure call.

**Pass:** exact bit interpretation, bounds and call state correct; name the architecture and assembler syntax. Never assign an x86 exercise solely because a MIT source teaches Beta.

## Placement and remediation

A placement attempt contains fresh values plus an explanation task, not multiple-choice recognition alone. Score retrieval at least 80% and pass every required observable case. Record only the checked skills. If a bridge fails, reveal a concept hint and a different worked example; return to a fresh variant. Do not charge lives or remove previously earned progress.
