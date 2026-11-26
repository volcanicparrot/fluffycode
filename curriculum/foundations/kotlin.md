# Kotlin: original written foundations

**Status:** original teaching text for Kotlin/JVM 1.9+; no provider lesson text copied. The linked freeCodeCamp Kotlin article is a supplemental starting resource, not the source of every feature explained here. Examples are written for this course and have not been run through a Kotlin compiler on this machine. No Android emulator, paid service or video is needed.

Use this text alongside the [ordered Kotlin course](<../courses/kotlin.md>) and [project fixture contract](<../PROJECT-FIXTURES.md>). Each section supplies the explanation behind one milestone; the course guide contains the project rubric and advancement gate. Read the explanation, predict the code, implement the exercise from a blank file, then debug a deliberately changed version.

## Milestone 1

### Run a program and distinguish a value from a name

A Kotlin/JVM source file normally ends in `.kt`. The top-level `main` function is an entry point. If a compatible compiler is already installed, a small console program can be compiled with `kotlinc Main.kt -include-runtime -d lesson.jar` and run with `java -jar lesson.jar`. These are learner instructions, not tools installed by this pack. Check the compiler/JDK versions in the learner environment first.

```kotlin
fun main() {
    val priceCents: Long = 750L
    val quantity: Long = 3L
    val subtotal = priceCents * quantity
    val total = subtotal + 100L
    println("subtotal=$subtotal total=$total")
}
```

The expected line is `subtotal=2250 total=2350`. `val` prevents rebinding the name. `var` permits rebinding; neither keyword means that every object reachable through the name is deeply immutable. `Long` is a fixed-width integer, not an unlimited mathematical integer. The `L` suffix makes an integer literal a `Long`. Small examples stay safely inside its range; later input validation must enforce a supported range before multiplication.

A type describes permitted values and operations. `String` holds text, `Boolean` is `true` or `false`, `Int`/`Long` hold integers, and `Double` is floating point. Do not assume Kotlin automatically widens every numeric value: convert deliberately when necessary. For exact whole-cent arithmetic, keep quantities in integers rather than repeatedly round floating-point money.

**Exercise:** rebuild the receipt without copying the example. Check `(750,3) → (2250,2350)`, `(750,0) → (0,100)` and `(1000,3) → (3000,3100)`. Input parsing is not required yet. Change `val quantity` to `var quantity`, increment it once, and predict the new subtotal before running.

**Debug:** a misspelled name is not a new variable; it is an unresolved reference. A compiler error must be corrected before using runtime results. A running program with the wrong arithmetic is a different kind of defect.

## Milestone 2

### Expressions choose values; loops perform bounded work

`if` can produce a value, so a branch need not mutate a shared variable. Kotlin's `&&` and `||` combine Boolean expressions; `==` checks equality through the language's equality convention. For identity there is `===`, but identity is not needed in this fare exercise.

```kotlin
fun main() {
    val age = 65
    val fareCents: Int? = if (age !in 0..120) {
        null
    } else if (age < 12) {
        200
    } else if (age < 65) {
        500
    } else {
        300
    }
    println(fareCents ?: "invalid age")
}
```

`0..120` includes both ends. `Int?` means an integer **or null**; `Int` alone does not permit null. Here null is an explicit rejected result, not a valid zero fare. `?:` supplies an alternative when its left operand is null. Never use `!!` to make an invalid case look valid: it throws if the value is null.

A `for` loop walks a finite sequence. This is the small collection syntax needed for the milestone project; collection design is studied in detail in milestone 4.

```kotlin
val ages = listOf(11, 12, 65)
var total = 0
for (age in ages) {
    val fare = if (age < 12) 200 else if (age < 65) 500 else 300
    total += fare
}
println(total) // 1000; this example's literals are all valid
```

**Exercise:** add the 0–120 guard and collect one fare per traveler. `[11,12,65]` must produce `[200,500,300]` and total 1000; `[]` produces an empty fare list and total 0. Reject an entire list containing -1 or 121 instead of returning a misleading partial total. Test ages 11,12,64,65,120,121.

**Debug:** change `age < 65` to `age <= 65`; the age-65 check must now fail. The bug is the boundary comparison, not the expected result. With `while`, an unchanged condition can cause an infinite loop; write down the variable that progresses toward termination.

## Milestone 3

### Functions separate a contract from presentation

A function names a computation with parameters and a result. A parameter is the name in the definition; an argument is the actual value at a call. Local variables belong to the invocation. Returning a value makes it reusable; printing does not substitute for returning.

```kotlin
fun cToF(c: Double): Double = c * 9.0 / 5.0 + 32.0
fun fToC(f: Double): Double = (f - 32.0) * 5.0 / 9.0

fun main() {
    val freezingF = cToF(0.0)
    println(freezingF) // 32.0
    println(fToC(cToF(17.5))) // approximately 17.5
}
```

An expression body after `=` returns that expression. A block body with braces uses `return` to provide a result. `Double` constants prevent accidental integer division; `9 / 5` with integer operands is 1, not 1.8. A function with no meaningful result commonly has type `Unit`.

```kotlin
fun fare(age: Int): Int? {
    if (age !in 0..120) return null
    return when {
        age < 12 -> 200
        age < 65 -> 500
        else -> 300
    }
}
```

`when` is another value-producing branch. The early return prevents invalid ages from entering valid categories. Make each function's valid domain and rejected behavior explicit.

**Exercise:** implement both temperature conversions with no printing inside them. Check `0C→32F`, `100C→212F`, `-40C→-40F`, and a `17.5C` roundtrip within absolute error `0.000001`. Then write a presentation function for a list of readings. Use `kotlin.math.abs(actual - expected)` to compare numeric error.

**Debug:** replacing `9.0 / 5.0` with `9 / 5` introduces a type/precision defect even if the result is converted to `Double` later. Casting a wrong intermediate result does not recover lost information.

## Milestone 4

### Choose a collection by its operations

A `List<T>` exposes ordered access and iteration. `MutableList<T>` exposes mutation. A `Map<K,V>` maps keys to values; a `Set<T>` represents unique members. A read-only interface does not guarantee nobody else can mutate a shared backing collection. Prefer creating new values when an operation promises not to modify its input.

```kotlin
val words = listOf("code", "learn", "code")
val counts: Map<String, Int> = words.groupingBy { it }.eachCount()
val ordered = counts.toSortedMap()
for ((word, count) in ordered) println("$word=$count")
// code=2
// learn=1
```

`{ it }` is a one-argument lambda returning its argument. `groupingBy` chooses the group key and `eachCount` counts each group. `toSortedMap` makes report order explicit instead of assuming a particular hash-map order. Equivalent explicit loops are acceptable and useful when first learning the mechanics.

```kotlin
val readings = listOf(2, 4, 6)
val doubled = readings.map { it * 2 }
val large = doubled.filter { it >= 8 }
println(readings) // [2, 4, 6], unchanged
println(large)    // [8, 12]
```

`map` transforms each element; `filter` selects elements. Both here return new lists. Index zero selects the first element; requesting index equal to the list size is outside the valid range. Check emptiness before taking a first element, or use a nullable operation such as `firstOrNull`.

**Exercise:** return sorted word/count pairs, `totalTokens` and `uniqueTokens` for lowercase ASCII token lists. `["code","learn","code"]` gives `[(code,2),(learn,1)]`,3,2; empty input gives empty pairs,0,0. Preserve input. Add a test that introduces a second occurrence of `learn` and predicts the changed count.

**Debug:** mapping each word to count 1 is not counting duplicates. Verify a repeated-word case, not just a list of unique words. A `val` reference to a mutable list can still permit element changes.

## Milestone 5

### Model valid records and explicit alternatives

A data class is a concise value-like record with generated equality/copy behavior. A sealed result type restricts its alternatives so callers can handle every supported outcome. Do not store a rejected booking merely because it has the same fields as a valid booking.

```kotlin
data class Session(val id: String, val start: Int, val end: Int)

sealed interface SessionResult {
    data class Accepted(val session: Session) : SessionResult
    data class Rejected(val reason: String) : SessionResult
}

fun makeSession(id: String, start: Int, end: Int): SessionResult {
    if (id.isBlank()) return SessionResult.Rejected("ID_REQUIRED")
    if (start < 0 || end > 1440 || end <= start) {
        return SessionResult.Rejected("INVALID_INTERVAL")
    }
    return SessionResult.Accepted(Session(id, start, end))
}
```

These intervals are half-open: `[start,end)`. A session finishing at minute 600 does not occupy minute 600; another can start then. Keep ID uniqueness and schedule conflicts in the schedule operation, not in a constructor that cannot see the existing schedule.

```kotlin
fun describe(result: SessionResult): String = when (result) {
    is SessionResult.Accepted -> "accepted:${result.session.id}"
    is SessionResult.Rejected -> "rejected:${result.reason}"
}
```

The `when` has every known result alternative. If another alternative is later added, review every handler rather than using a catch-all branch that hides a new case. Immutability is a design choice: `copy` can still produce an invalid value if used carelessly, so restrict creation/updates through the validated API in the project.

**Exercise:** build the sealed booking model. A=`(540,600)` and B=`(600,660)` are valid adjacent sessions; blank ID, `(600,600)` and `(-1,10)` are rejected. Define a schedule operation that rejects duplicate IDs and overlapping C=`(570,630)` without changing accepted A/B.

**Debug:** a list of existing sessions should not be mutated before validating the new session. When a rejection occurs, compare the original and resulting list, not only the error string.

## Milestone 6

### Convert untrusted text into domain values

For this course use a small local CSV-like grammar: one record per line, `id,start,end`, with integer minutes and IDs containing no comma/newline. This is **not** a general CSV parser: quoted commas are rejected by the declared grammar. Separate text validation from file access.

```kotlin
fun parseSession(line: String): SessionResult {
    val fields = line.split(',')
    if (fields.size != 3) return SessionResult.Rejected("FIELD_COUNT")
    val start = fields[1].trim().toIntOrNull()
        ?: return SessionResult.Rejected("START_NOT_INTEGER")
    val end = fields[2].trim().toIntOrNull()
        ?: return SessionResult.Rejected("END_NOT_INTEGER")
    return makeSession(fields[0].trim(), start, end)
}
```

`toIntOrNull` rejects malformed or out-of-range integers without forcing a crash. Parsing an integer is not sufficient domain validation: the value may still be negative or produce an invalid interval. The `makeSession` check completes that boundary.

For small fixture files, `java.io.File(path).readLines(Charsets.UTF_8)` returns lines and closes its internal resource. If explicitly using a buffered reader, close it with `use`. Report an `IOException` as a file failure instead of mislabeling it as a bad session. Do not catch every programming defect and return an empty successful schedule.

**Exercise:** import `A,540,600` and `B,600,660`; both accepted in that order. Add `C,not-a-number,630`, a line missing a field and a nonexistent fixture path. Produce line-specific parsing errors and a distinct I/O error. State whether an invalid batch is atomic or retains valid rows with an explicit error report. Test the chosen policy.

**Debug:** `"bad".toInt()` throws; `toIntOrNull()` permits an explicit rejected result. A mutable import list must not be committed to the live schedule until the documented batch/conflict rules have been checked.

## Milestone 7

### Make an expected result independent of the implementation

A test states a contract and compares observed behavior against it. For these small lessons `check` is enough; a test framework is optional after this syntax is understood.

```kotlin
fun main() {
    check(fare(11) == 200)
    check(fare(12) == 500)
    check(fare(65) == 300)
    check(fare(121) == null)
    check(kotlin.math.abs(cToF(100.0) - 212.0) <= 0.000001)
    check(parseSession("A,540,600") is SessionResult.Accepted)
    check(parseSession("A,bad,600") is SessionResult.Rejected)
    println("checks passed")
}
```

A printed “checks passed” line is justified only after the checks run. Tests should name failures or keep each check small enough to identify the failing contract. They do not prove correctness for every possible input. Add boundary, malformed and state-preservation cases because those reveal defects normal examples miss.

**Exercise:** test your model and importer. Introduce an overlap comparison using `<=` where `<` is required, demonstrate the adjacent-session case fails, then repair it and preserve the regression check. For a rejected C, assert the accepted schedule still equals the A/B schedule. Record expected and observed output, compiler/JDK versions and run command.

**Debug:** deriving the expected value by calling the same function twice only tests repeatability. The expected 100C→212F value must come from the conversion contract, not the current implementation.

## Milestone 8

### Build the independent study-planner capstone

Use the components you understand, not a downloaded solution. Keep four boundaries: parsing text; validating a session; changing a schedule; reading/writing fixture files. A minimal console command interface can support `add`, `list`, `save`, `load` and `quit`. No Android UI or network is required.

Two sessions overlap exactly when:

```kotlin
fun overlaps(a: Session, b: Session): Boolean =
    a.start < b.end && b.start < a.end
```

Before adding, reject duplicate IDs, invalid intervals and any overlap. Return a new accepted schedule or a rejected result that leaves the old one unchanged. Save records in a documented deterministic order and revalidate persisted text on load; previously saved data is still an external boundary. Write only inside a fixture workspace. Atomic file replacement is an optional robustness extension, not an excuse to write outside that folder.

**Capstone exercise — required acceptance sequence:** add A=`[540,600)` then B=`[600,660)`; both succeed. Reject C=`[570,630)`, duplicate A and end≤start; A/B remain unchanged. Save, reload, list the same IDs/minutes and reject malformed persisted records with a useful error. Demonstrate at least one normal, boundary and rejected-operation regression check.

**Debugging:** change one overlap comparison to `<=`; the adjacent A/B case must detect the defect. Then test importing a valid new record followed by a conflicting one: if the batch policy is atomic, neither may partly replace the accepted schedule. Keep the old schedule until validation succeeds.

**Submit:** learner-written source, fixture data, expected-versus-observed check log, toolchain/run instructions and an explanation of `val`, nullable values, sealed results and half-open overlap. Pass the course checkpoint and 80/100 project rubric; every critical safety rule still applies. Kotlin experience here does not automatically complete an Android course or a freeCodeCamp certification.
