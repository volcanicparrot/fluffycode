# Rust: original written foundations

**Original FluffyCode teaching.** This companion fills the fundamentals assumed by the linked freeCodeCamp Rust project handbook; it does not copy that handbook's code, financial data model or solution. Use it with the [ordered Rust course](<../courses/rust.md>) and [project contracts](<../PROJECT-FIXTURES.md>). No videos, unsafe code, external services or paid dependencies are required.

**Target:** stable Rust with the 2021 edition and Cargo. No Rust compiler was found in this workspace, so examples are syntax/semantic reviewed but **runtime-unverified**. With an existing toolchain, `cargo new lesson`, `cargo run` and `cargo test` create/run a local learner project. These are learner instructions, not installations performed by this pack. Combine fragments carefully: imports belong near the top, definitions occur once, and there is one executable `main`.

## Milestone 1

### Static types, values and bindings

A Rust program starts at `main`. A binding introduced by `let` is immutable unless it includes `mut`. Immutability of a binding and ownership of a value are different ideas: the first controls reassignment/mutation through that binding, while ownership controls responsibility for a value's lifetime.

```rust
fn main() {
    let price_cents: i64 = 750;
    let quantity: i64 = 3;
    let subtotal = price_cents * quantity;
    let total = subtotal + 100;
    println!("subtotal={subtotal} total={total}");
}
```

Expected output is `subtotal=2250 total=2350`. `println!` is a macro, indicated by `!`. A semicolon terminates a statement. The type annotation `: i64` chooses a signed 64-bit integer. `i32`, `u32`, `bool`, `char`, `f64` and `String` represent different domains; use the appropriate operations rather than pretending a string is a number.

Fixed-width integer arithmetic has finite limits. Debug and release overflow behavior can differ, so validation must not depend on an accidental panic or wraparound. These small literal fixtures are safely in range; later input operations can use checked arithmetic such as `checked_mul` and return an explicit error.

```rust
let mut minutes = 20;
minutes += 5;
println!("{minutes}"); // 25
```

Shadowing, `let minutes = ...`, introduces a new binding; it is not the same as making an existing binding mutable. Prefer clear names when shadowing would conceal a meaningful change in units or type.

**Exercise — receipt:** rebuild the receipt with fixed fee100. `(750,3)` → subtotal2250,total2350; `(750,0)` →0,100; `(1000,3)` →3000,3100. Keep inputs as nonnegative literals before parsing is taught. Change only the quantity and predict the new total.

**Debugging:** misspelling a name or mixing a `String` with multiplication produces a compile-time problem. Charging the fee twice can compile but is a behavioral defect. Do not remove types or use wrapping arithmetic merely to suppress a useful diagnostic.

## Milestone 2

### Branches, explicit absence and bounded repetition

`if` is an expression whose branches must produce compatible types. `match` selects a pattern, and every possible case must be handled. Range patterns below are inclusive. An invalid age produces `None`, not a misleading numerical fare.

```rust
fn fare(age: i32) -> Option<i64> {
    match age {
        0..=11 => Some(200),
        12..=64 => Some(500),
        65..=120 => Some(300),
        _ => None,
    }
}
```

`Option<T>` has `Some(value)` and `None`. Both are ordinary values, not automatically thrown exceptions. A caller must match them or use a documented combinator. The function signature is introduced here as a small syntax bridge; milestone3 studies contracts and parameters in detail.

```rust
fn main() {
    let mut total = 0;
    let mut valid = true;
    for age in [11, 12, 65] {
        match fare(age) {
            Some(amount) => total += amount,
            None => { valid = false; break; }
        }
    }
    if valid { println!("total={total}"); }
    else { println!("invalid age; no complete total"); }
}
```

The finite array supplies this loop's bound. A `while` or unconditional `loop` needs an explicit progressing condition or exit; type correctness does not guarantee termination. Boolean conditions use `true`/`false` and comparisons; zero is not implicitly a Boolean.

**Exercise — fare desk:** return one fare per traveler and a total only if every age is valid. `[11,12,65]` → `[200,500,300]`,1000; empty input → empty fares,0; `[11,-1]` and `[121]` → rejected result. A partial accumulated total must not be exposed as the whole-list result. Check ages0,11,12,64,65,120.

**Debugging:** changing the adult upper bound from64 to65 incorrectly admits65 at the adult price. Check both sides of every boundary. `unwrap` on an invalid `Option` does not fix the input; it panics.

## Milestone 3

### Return values, references and ownership boundaries

A signature states argument and return types. Rust's final expression can be the return value; adding a semicolon turns that expression into a statement and may accidentally make a function return `()` instead.

```rust
fn c_to_f(c: f64) -> f64 { c * 9.0 / 5.0 + 32.0 }
fn f_to_c(f: f64) -> f64 { (f - 32.0) * 5.0 / 9.0 }
fn close(expected: f64, actual: f64) -> bool {
    (actual - expected).abs() <= 0.000001
}
```

Integer division would truncate; choosing `f64` and fractional literals makes the intended operation clear. Returning a number permits roundtrip tests, while printing is a separate effect. For these finite fixtures the absolute tolerance is0.000001; NaN/infinity are outside the accepted domain.

A small integer is `Copy`: passing it by value copies that value. An owned `String` is different—passing it by value can move ownership to the callee. Borrow with a reference when an operation only needs read access.

```rust
fn character_count(text: &str) -> usize { text.chars().count() }

fn main() {
    let title = String::from("Loops");
    let count = character_count(&title);
    println!("{title}: {count}"); // Loops: 5; title is still available
}
```

`&str` is a borrowed text slice; it does not own the characters. A reference must not outlive its owner. `String::len` counts bytes, not generally user-perceived characters; this function counts Unicode scalar values, and our token projects deliberately use lowercase ASCII to avoid a hidden Unicode-tokenization assignment.

**Exercise — temperature toolkit:** implement both conversions and a separate display layer. Check0↔32,100↔212,-40↔-40 and a17.5 roundtrip within tolerance. Add a read-only borrowed title helper and demonstrate the caller still owns its string afterward.

**Debugging:** an unexpected `()` result often means a trailing semicolon on the intended return expression. Cloning everything to silence ownership errors obscures the real contract; decide whether the function should own, borrow or mutate its input.

## Milestone 4

### Owned collections and borrowed views

`Vec<T>` owns a growable sequence. A slice `&[T]` borrows a view without taking ownership. `HashMap<K,V>` provides keyed lookup but does not promise report order. Prefer an ordered map or sort output explicitly when deterministic output matters.

```rust
use std::collections::BTreeMap;

fn frequencies(tokens: &[&str]) -> Vec<(String, usize)> {
    let mut counts: BTreeMap<String, usize> = BTreeMap::new();
    for token in tokens {
        *counts.entry((*token).to_owned()).or_insert(0) += 1;
    }
    counts.into_iter().collect()
}
```

`entry` accesses an existing count or creates one. The leading `*` updates the value behind the returned mutable reference. The map owns its keys, while input tokens remain borrowed and unchanged. `BTreeMap` iterates keys in sorted order; converting its iterator into a vector preserves that chosen report order.

Rust permits multiple read-only references, or an exclusive mutable reference under its borrowing rules; it does not permit uncontrolled simultaneous aliases to mutable data. Scope a mutable borrow narrowly instead of trying to access the owner while that exclusive borrow is still needed.

**Exercise — token report:** `["code", "learn", "code"]` as string-slice tokens gives sorted `(code,2),(learn,1)`,total3,unique2; empty input gives empty counts,0,0; `[a,a,b]` gives a2/b1. Keep the caller's input unchanged. Use `get` for possibly absent elements or justify every indexing bound; index equal to length is invalid.

**Debugging:** inserting count1 for every token overwrites duplicates instead of counting. `vec[index]` panics when a bound is violated; returning `None` through `get` lets the caller handle absence explicitly.

## Milestone 5

### Structs, enums and fallible updates

A struct groups fields that coexist. An enum represents alternatives. The compiler helps distinguish pending from complete, but it does not automatically know whether a string ID is nonempty or unique.

```rust
#[derive(Clone, Debug, PartialEq, Eq)]
enum Status { Pending, Complete }

#[derive(Clone, Debug, PartialEq, Eq)]
struct Task { id: String, title: String, status: Status }

fn make_task(id: &str, title: &str) -> Result<Task, String> {
    if id.trim().is_empty() || title.trim().is_empty() {
        return Err("id and title are required".to_owned());
    }
    if id.chars().chain(title.chars()).any(|c| c == '\t' || c == '\r' || c == '\n') {
        return Err("fields must not contain tab or newline characters".to_owned());
    }
    Ok(Task { id: id.to_owned(), title: title.to_owned(), status: Status::Pending })
}

fn complete(task: &Task) -> Result<Task, String> {
    match &task.status {
        Status::Pending => Ok(Task { status: Status::Complete, ..task.clone() }),
        Status::Complete => Err("already complete".to_owned()),
    }
}
```

`Result<T,E>` contains `Ok(value)` or `Err(error)`. A rejected result is not a successfully updated task. The clone here is deliberate: the contract returns an independent updated value and preserves the borrowed original. An in-place API would need a mutable reference and a different state contract.

`derive` generates useful trait implementations, including equality for comparisons. Traits describe supported behavior; they do not imply every input is valid. Use a validating constructor/API and keep raw fields private once the abstraction boundary becomes important.

**Exercise — owned catalog:** create A/Loops pending, complete it once and reject a second completion of the returned complete A. Reject empty fields and duplicate A at catalog insertion. Lookups borrow existing tasks rather than moving them unexpectedly out of storage. The original pending task and accepted catalog remain unchanged after rejected requests.

**Debugging:** ignoring an `Err` still permits a program to continue; Rust's type system is not a proof that every failure was meaningfully handled. A field may be well typed yet violate a domain rule.

## Milestone 6

### Parse fixtures and propagate boundary errors

Use a small tab-separated grammar: `id<TAB>title<TAB>status`, one record per line. IDs/titles must be nonempty and contain no tabs, carriage returns or newlines; status is exactly `pending` or `complete`. This is an original local format, not a generic CSV or JSON implementation. Parsing and filesystem access have separate error paths.

```rust
fn parse_task(line: &str) -> Result<Task, String> {
    let fields: Vec<&str> = line.split('\t').collect();
    if fields.len() != 3 { return Err("expected three tab-separated fields".to_owned()); }
    let mut task = make_task(fields[0], fields[1])?;
    if fields[0].contains('\r') || fields[1].contains('\r') {
        return Err("carriage returns are not valid field content".to_owned());
    }
    task.status = match fields[2] {
        "pending" => Status::Pending,
        "complete" => Status::Complete,
        _ => return Err("unknown status".to_owned()),
    };
    Ok(task)
}
```

`?` returns early with an error if the preceding result is `Err`; otherwise it extracts the `Ok` value. It does not hide the error or turn it into an empty success. Add line numbers at the batch boundary. Reject duplicate IDs after individual records parse successfully.

```rust
use std::{fs::File, io::Read, path::Path};

fn read_tasks(path: &Path) -> Result<Vec<Task>, String> {
    let file = File::open(path).map_err(|e| format!("open failed: {e}"))?;
    let mut reader = file.take(65_537);
    let mut bytes = Vec::new();
    reader.read_to_end(&mut bytes).map_err(|e| format!("read failed: {e}"))?;
    if bytes.len() > 65_536 { return Err("fixture exceeds 64 KiB".to_owned()); }
    let text = String::from_utf8(bytes).map_err(|e| format!("invalid UTF-8: {e}"))?;
    text.lines().enumerate().map(|(index, line)| {
        parse_task(line).map_err(|e| format!("line {}: {e}", index + 1))
    }).collect()
}
```

Collecting into `Result<Vec<_>,_>` returns either the complete parsed vector or an explicit first error. `take(65_537)` bounds the bytes admitted by the reader; the extra byte detects a fixture exceeding64KiB before UTF-8 decoding. The owned reader/file closes on every return path. Open, read, encoding and record errors remain distinct. Use an unchanged local fixture; this is not an atomic snapshot of a concurrently modified file.

**Exercise — fallible importer:** A/Loops/pending and B/Functions/complete parse successfully. Reject a missing field, unknown status, empty ID, duplicate A and malformed third line with line3 in its diagnostic. A missing file is a read error, not an empty catalog. An empty file is a valid empty batch. Commit imported state only after the whole chosen validation policy succeeds.

**Debugging:** `unwrap` on filesystem or parsing results converts expected boundary failures into panics. A string cast or debug-format serialization does not create a trustworthy domain object. Do not load external Rust source as data.

## Milestone 7

### Tests make the contract executable in a learner environment

Rust has a standard test harness. These examples can be added to the same module and run with an existing `cargo test`; the material pack does not claim that command was run here.

```rust
#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn fare_boundaries() {
        assert_eq!(fare(11), Some(200));
        assert_eq!(fare(12), Some(500));
        assert_eq!(fare(65), Some(300));
        assert_eq!(fare(121), None);
    }
    #[test]
    fn parsing_rejects_unknown_state() {
        assert!(parse_task("A\tLoops\tother").is_err());
    }
    #[test]
    fn conversion_roundtrip() {
        assert!(close(17.5, f_to_c(c_to_f(17.5))));
    }
}
```

Tests assert independently reasoned outcomes. Add normal, empty, duplicate and malformed cases; a passing happy path is not enough. Panicking assertions are appropriate for a test failure, unlike panicking on an ordinary user's malformed input inside domain code.

**Exercise — regression lab:** introduce the age65 boundary defect, show a failing check, repair it and keep the test. Add a rejection-preserves-state check for catalog insertion and a file-read failure case using a disposable workspace. Record expected/observed behavior, compiler version, edition and command.

**Debugging:** a test that computes its expected result by calling the same faulty implementation twice cannot reveal that fault. Do not remove the assertion or use `unsafe` to defeat borrowing diagnostics; make the ownership/contract clear.

## Milestone 8

### Independent reliable local task store

Build a local task store with add, find, list, complete, save and load operations. Required states are pending and complete; IDs are unique and fields must satisfy the declared tab-separated format. Keep command parsing, domain operations and file storage separate. The linked financial-tracker article is optional applied enrichment—not a solution to copy.

```rust
fn encode_task(task: &Task) -> String {
    let status = match &task.status {
        Status::Pending => "pending",
        Status::Complete => "complete",
    };
    format!("{}\t{}\t{}", task.id, task.title, status)
}
```

Only encode validated fields; reject tab/newline characters in constructed records so serialization roundtrips. Define deterministic report order, such as lexicographic ID. A save should target only a disposable fixture path. For a non-destructive export, use `OpenOptions::new().write(true).create_new(true)` and report an existing-path error rather than silently truncating a file. Check every write and flush result. A failed export is not a successful snapshot, and a malformed import must not replace previously accepted state.

**Exercise — capstone acceptance:** add A/Loops and B/Functions, find both and list them in ID order. Complete A; reject duplicate A and prohibited repeat completion with no corrupt state. Export and reload exactly the same IDs/titles/statuses; reject unknown state, missing field, invalid ID and a batch that becomes invalid after earlier valid records. Empty list/search are handled explicitly. Demonstrate no external-input panic and no unsafe block.

**Debugging:** debug-printing a struct is not a stable persistence grammar. Adding a raw public field can bypass validation; review the constructor and import path together. Test reloading the actual export file, not only an in-memory string produced by the same encoder.

Submit learner-written source, fixture inputs/outputs, a reproducible check log and explanations of moves/borrows, owned/borrowed collections, `Option`/`Result` and error propagation. Pass the course's checkpoint/project gates. This is a programming-foundations capstone, not a claim of production storage durability or a provider certification.
