# Scala 3: original written foundations

**Original FluffyCode authoring.** These self-contained chapters accompany the [Scala course guide](<../courses/scala.md>). They are not copied freeCodeCamp lessons and make no MIT course or certification claim. The linked [freeCodeCamp law-testing article](https://www.freecodecamp.org/news/an-introduction-to-law-testing-in-scala-4243d72272f9/) is supplemental, not a prerequisite textbook. No videos are assigned.

**Target:** Scala 3 on the JVM with JDK 21. Examples use Scala/JDK standard libraries, not an application framework. They have been syntax/semantic reviewed but **not compiled in this workspace**: no Scala compiler was found on PATH, and none was installed. Use one `@main` entry point when combining fragments into an executable, and put imports before definitions. An existing Scala 3 toolchain can compile/run them; the particular launcher command depends on that toolchain. Scala 2 tutorials may require different entry-point, enum and indentation syntax.

## Milestone 1
### First program and values

Scala has static types: the compiler checks how values are used before execution. A `val` cannot be rebound after initialization. A `var` can, although repeated mutation makes data flow harder to reason about. `val` does not automatically make a mutable object deeply immutable; our course deliberately chooses immutable collections and record fields.

```scala
@main def receipt(): Unit =
  val priceCents: Long = 750L
  val quantity: Long = 3L
  val subtotal = priceCents * quantity
  val total = subtotal + 100L
  println(s"Subtotal cents: $subtotal")
  println(s"Total cents: $total")
```

`@main` marks an entry point. `Unit` indicates that its useful effect is running the action, not returning a domain value. Indentation defines the body in this Scala 3 style. `s"..."` interpolates values into a string; longer expressions can use `${...}`. Type inference determines `subtotal` as `Long`, but explicit types at important boundaries improve readability.

`Int` is a signed 32-bit integer, `Long` a signed 64-bit integer, and `Double` an approximate floating-point number. Fixed-width integers can overflow; using `Long` does not eliminate that possibility. Our small nonnegative fixture amounts are within range. Whole cents avoid repeated floating-point money rounding. `"750"` is text, not the same value as `750L`.

**Exercise — receipt calculator:** keep the 100-cent fee fixed. Price/quantity `(750,3)` → subtotal 2250/total 2350; `(750,0)` → 0/100; `(1000,3)` → 3000/3100. Use literal inputs before interactive parsing is taught.

**Debugging:** try rebinding a `val` and read the compile error. Then accidentally interpolate `quantity` instead of `subtotal`: the code may compile while its output is wrong. Compilation and behavior checks answer different questions.

## Milestone 2
### Decisions and repeated work

Scala's `if` is an expression that can produce a result. A function returning a numeric value should have numeric branches; mixing a number with an error string weakens the result type. Use `Option` when a result might not exist: `Some(value)` carries a value and `None` represents absence.

```scala
def fare(age: Int): Option[Long] =
  if age < 0 || age > 120 then None
  else if age < 12 then Some(200L)
  else if age < 65 then Some(500L)
  else Some(300L)
```

Branches are exclusive and checked in order. `==` compares values, while `=` initializes or assigns. `&&` and `||` combine booleans and short-circuit; numeric zero is not a boolean. Check the edges where categories change, not just a typical age.

A `while` repeats until its condition becomes false. Mutation can be contained in a small implementation without exposing mutable state to callers:

```scala
def sumFirst(n: Int): Long =
  require(n >= 0 && n <= 10000, "n must be within 0..10000")
  var index = 1
  var total = 0L
  while index <= n do
    total += index
    index += 1
  total
```

The final expression is the returned result. `require` rejects values outside the admitted 0–10000 domain before the loop; it is a deliberate precondition guard. Within that bound the counter cannot overflow, so the loop stops because `index` increases; `n=0` runs no iterations. A `for index <- 0 until 3 do ...` traverses 0,1,2; `to` includes its end, whereas `until` excludes it.

**Exercise — fare desk:** process a list using explicit branching and bounded traversal. Return `Option[(List[Long],Long)]`: `[11,12,65]` → `Some((List(200,500,300),1000))`; empty input → `Some((Nil,0))`; `[121]` or `[11,-1]` → `None`, not a partial total. Check 0,11,12,64,65,120 separately. A local loop may track failure, but return no successful result when any traveler is invalid.

**Misconceptions:** changing `age < 12` to `age <= 12` charges a 12-year-old incorrectly. Forgetting a counter increment can make a perfectly type-correct loop never terminate.

## Milestone 3
### Functions and contracts

A function signature states its inputs and result. Parameters are names in the definition; arguments are values supplied in a call. Prefer a pure function for domain calculations, with printing/file access separated at the edges. A pure function's result depends on its arguments, not hidden mutable state.

```scala
def cToF(celsius: Double): Double =
  celsius * 9.0 / 5.0 + 32.0

def fToC(fahrenheit: Double): Double =
  (fahrenheit - 32.0) * 5.0 / 9.0

def closeEnough(expected: Double, actual: Double): Boolean =
  math.abs(actual - expected) <= 0.000001

val convert: Double => Double = cToF
val converted = List(0.0, 100.0, -40.0).map(convert)
```

Functions can be values, with type `Input => Output`, and can be passed to `map`. A lambda such as `(x: Double) => x * 2.0` creates a function without a separate name. Inside a block, its final expression is its result; unnecessary `return` statements often obscure this expression-oriented style.

`9 / 5` with integer operands gives 1, not 1.8. Writing `9.0 / 5.0` explicitly selects fractional arithmetic. Parentheses matter in the inverse formula. `println(cToF(0))` performs an effect and returns `Unit`; it is not a substitute for returning the numeric conversion itself.

**Exercise — temperature toolkit:** produce `[32,212,-40]` for Celsius `[0,100,-40]`; convert Fahrenheit 32 to Celsius 0. A Celsius 17.5 roundtrip must differ by no more than 0.000001. Add Celsius 20 → 68. Keep the conversions separate from a display function and test their returned values directly.

**Debugging:** replace the inverse formula with `fahrenheit - 32.0 * 5.0 / 9.0`; record the failed 32-degree case, then repair its grouping. Exact equality is appropriate for integer fixture totals but not universally for computed floating-point results; NaN/infinity are outside this finite-input exercise contract.

## Milestone 4
### Collections and data transformation

An immutable `List[A]` is a linked sequence of values of type `A`. `Nil` is its empty form, and `head :: tail` describes a nonempty list. Prepending is cheap; repeatedly appending to a list can be expensive. `Vector` supports indexed access more efficiently for many workloads. A tuple can hold different types, and a `Map[K,V]` associates unique keys with values.

`map` transforms each element; `filter` keeps matching elements; `foldLeft` accumulates a result from an explicit initial value. None of these operations edits an immutable input collection.

```scala
def frequencies(tokens: List[String]): List[(String, Int)] =
  val counts = tokens.foldLeft(Map.empty[String, Int]) { (acc, token) =>
    acc.updated(token, acc.getOrElse(token, 0) + 1)
  }
  counts.toList.sortBy(_._1)

val doubled = List(1, 2, 3).map(_ * 2)
val positive = List(-1, 0, 2).filter(_ > 0)
```

`updated` returns a new map; `getOrElse` supplies zero for a previously unseen token. `_._1` extracts the first component of each key/count pair. The sorted result makes report ordering explicit; do not rely on hash-map iteration order. Small exercises use `Int` counts within range, while a large-data contract would need a different bound/type policy.

**Exercise — token report:** `["code","learn","code"]` → `List(("code",2),("learn",1))`, total 3/unique 2; `Nil` → empty counts/0/0; `["a","a","b"]` → `List(("a",2),("b",1))`, total 3/unique 2. Inputs are already-tokenized lowercase ASCII words. Do not add an unrestricted Unicode parser or mutate the input.

**Debugging:** map construction from repeated `(key,value)` pairs can overwrite duplicates instead of counting them. Avoid unsafe `.head` and indexed access without a checked bound; `.headOption` or a complete pattern match represents empty-input behavior explicitly.

## Milestone 5
### Language-specific abstraction

A case class models fields that coexist and supplies useful equality, construction and copying. An enum models alternatives. Neither eliminates the need to validate real data.

```scala
enum Status:
  case Pending, Complete

case class Task(id: String, title: String, status: Status)

def completeTask(task: Task): Either[String, Task] =
  task.status match
    case Status.Pending => Right(task.copy(status = Status.Complete))
    case Status.Complete => Left("already complete")
```

`copy` creates a new record with selected changed fields. The original task stays pending. `Either[Error,Value]` distinguishes a failed result with an explanation (`Left`) from success (`Right`). Unlike `Option`, it retains a reason. Match all enum cases; adding a new case requires revisiting state transitions rather than hiding the change behind a catch-all branch.

A `case class Task` still allows an empty ID/title. A validating constructor or factory should check those invariants before adding values to the accepted model. Immutable updates simplify rejection: an operation can return `Left` without returning a replacement list. The caller must not replace its accepted state unless it receives `Right(newState)`.

**Exercise — immutable workflow:** implement task creation and lookup. A/“Loops” starts pending; first completion returns a complete copy; second completion returns `Left("already complete")`; the original pending task is unchanged. Empty ID/title is rejected, finding missing B returns `None`, and duplicate A insertion returns an error with no changed accepted list. Use `find` to obtain an `Option`, not `.get` on a potentially absent value.

**Misconceptions:** `val task` does not mean every arbitrary object reachable from it is immutable. This course's case-class fields and immutable collections provide the intended value model. `Option.get` and `Either` values ignored by callers merely move failure elsewhere.

## Milestone 6
### Inputs, outputs and boundaries

Use a pure parser with a declared record grammar: exactly `ID START END`, separated by whitespace, one record per line. IDs are single nonempty tokens; minutes are integer values within 0–1440; start precedes end. A blank line is invalid, while an entirely empty file has zero records.

```scala
case class Session(id: String, start: Int, end: Int)

def parseMinute(token: String): Either[String, Int] =
  token.toIntOption match
    case Some(n) if n >= 0 && n <= 1440 => Right(n)
    case _ => Left("minute must be an integer from 0 to 1440")

def parseSession(line: String): Either[String, Session] =
  line.trim.split("\\s+").toList match
    case List(id, startText, endText) if id.nonEmpty =>
      for
        start <- parseMinute(startText)
        end <- parseMinute(endText)
        session <-
          if start < end then Right(Session(id, start, end))
          else Left("start must precede end")
      yield session
    case _ => Left("expected ID START END")
```

`toIntOption` rejects invalid or out-of-range machine integers rather than throwing like `toInt`. The `for` expression sequences right-biased `Either` values: a `Left` skips the remaining successful computation and remains an error result. It is not necessarily a loop. Add line numbers by pairing lines with `zipWithIndex`, using index+1 in diagnostics. Preserve error rows as explicit errors; do not silently drop them.

File access is an effect and can fail separately from parsing. This bounded reader returns at most 65,537 characters while deciding whether a fixture exceeds the 65,536-character limit:

```scala
import scala.io.Source
import scala.util.Using
import java.nio.file.Path

def readFixture(path: Path): Either[String, String] =
  Using(Source.fromFile(path.toFile, "UTF-8")) { source =>
    val text = source.take(65537).mkString
    if text.length > 65536 then Left("fixture exceeds character limit")
    else Right(text)
  }.toEither.left.map(error => s"read failed: ${error.getMessage}")
    .flatMap(result => result)
```

`Using` closes the source after the body, including when reading fails. Its error wrapper handles nonfatal operational exceptions; it is not permission to hide programming defects by returning an empty collection. This limit concerns decoded characters, not bytes, and a local fixture should remain unchanged during the read.

**Exercise — typed importer:** `A 540 600` and `B 600 660` parse successfully. `A nope 600`, `A 600 540`, `A 0 1441`, a huge integer, a blank record and an extra field return `Left`. A malformed third line reports line 3. Reading a missing file returns a read error, while an empty file successfully yields zero records. For the importer, retain valid rows and an explicit line-error list; the capstone uses the stricter whole-batch rejection policy.

**Debugging:** `.get` can undo safe parsing. Returning a lazy line iterator after closing its source also defers reads beyond resource lifetime; materialize the bounded data inside `Using`.

## Milestone 7
### Testing, debugging and reliability

Test functions directly before involving files. A simple standard-library assertion is sufficient for these exercises:

```scala
@main def checks(): Unit =
  assert(fare(12) == Some(500L), "age 12 uses adult fare")
  assert(fare(121).isEmpty, "age 121 is invalid")
  assert(closeEnough(17.5, fToC(cToF(17.5))), "conversion roundtrip")
  assert(parseSession("A nope 600").isLeft, "invalid number rejected")
  println("All declared checks passed")
```

The message names the contract rather than merely saying “failed.” A failing assertion stops this small runner; a larger runner could collect all mismatches. Retain expected values independently of the implementation so a defect cannot automatically generate its own passing expectations.

Examples test specific cases; laws test relationships. A valid session should satisfy a parse/encode roundtrip. Numeric conversion roundtrips use tolerance. Laws require an explicit valid-input domain, and finite examples do not prove universal correctness. The supplemental law-testing article is useful enrichment here, but no external testing framework is necessary.

**Exercise — regression and repair:** check fares at 11,12,64,65,120,121; task transitions from chapter five; parser invalid/range/field-count cases; empty token counts. Deliberately change `age < 12` to `age <= 12`. The age-12 assertion must fail before repair and pass afterward. Preserve that regression check and add age 64/65 to expose the next threshold. Confirm rejected duplicate insertion leaves the original list equal to its earlier value.

**Debugging:** check the smallest failing input and inferred result type. A `Unit` result often indicates an unintended printing action or missing final expression. Do not broaden error catching, remove an assertion or change an expected result just to hide a demonstrated defect.

## Milestone 8
### Independent immutable study-planner capstone

The planner concerns one learner/resource on one day. Its intervals are **half-open**: `[540,600)` includes minute 540 but excludes minute 600. Adjacent sessions therefore do not conflict. Validate domain values even when constructed directly rather than imported.

```scala
def overlaps(a: Session, b: Session): Boolean =
  a.start < b.end && b.start < a.end

def addSession(candidate: Session, accepted: List[Session])
    : Either[String, List[Session]] =
  if candidate.id.isEmpty || candidate.id.exists(_.isWhitespace) then
    Left("invalid ID")
  else if candidate.start < 0 || candidate.end > 1440 ||
          candidate.start >= candidate.end then
    Left("invalid interval")
  else if accepted.exists(_.id == candidate.id) then
    Left("duplicate ID")
  else if accepted.exists(overlaps(candidate, _)) then
    Left("overlap")
  else Right(accepted :+ candidate)

def encodeSession(session: Session): String =
  s"${session.id} ${session.start} ${session.end}"
```

Validate imports with a fold whose accumulator is `Either[String,List[Session]]`; start with an empty or known-valid accepted plan and call `addSession` for each parsed record. Only a wholly successful `Right` is adopted. `Left` preserves the old accepted value even if earlier input lines were valid. Sort a new view with `sortBy(_.start)` for display; calculate total minutes by summing `end-start`.

Keep persistence separate. Form text with `plan.map(encodeSession).mkString("", "\n", "\n")`, but use an empty string for an empty plan so its export contains no blank invalid record. In a designated local fixture directory, `java.nio.file.Files.createTempFile` creates a fresh uniquely named export. Write UTF-8 text using `Files.writeString`; catch only appropriate nonfatal write failures and report them. Never overwrite the imported fixture or personal data. A failed new-file export may leave incomplete data; do not report/adopt it as a successful saved plan. Reload the actual successful export through both parsing and scheduling validation.

**Exercise — deliver the planner:** add A `[540,600)` then B `[600,660)`; both succeed, with total duration 120 minutes. C `[570,630)` gives `Left("overlap")`; original A/B remain. Duplicate A gives a duplicate error; `[600,600)` and `[0,1441)` give interval errors. Empty-plan duration is 0. Export/reload A/B preserves IDs/times; a duplicate A still fails after reload. Importing valid D together with conflicting C must reject the entire batch rather than partially replacing the plan.

**Debugging:** replacing `<` with `<=` in overlap detection incorrectly rejects adjacent A/B. Ignoring `Left` while folding imports can accidentally keep valid D and discard conflicting C; the whole-batch test must detect this. Do not convert that failure into a successful partial plan.

Submit the source, record grammar, fixture inputs/outputs, test log and an explanation of immutable state, error values and resource lifetime. Add a fresh total-minutes query without global mutable state. This is a local learning capstone, not a production calendar, account system or timezone service.

## Review checklist

- Eight chapters follow the existing milestones; examples are original, written-only and runtime-unverified.
- Distinguish static typing, `val` rebinding, deep immutability, `var` loops, expression results and `Unit` effects.
- Use immutable collections, explicit ordering, complete enum matching, `Option`/`Either` rather than unchecked `.get`/`.head`/`.toInt`.
- Keep bounded materialization inside `Using`; distinguish read failures, parse failures and empty data.
- Validate single-token IDs and minute bounds at both parsing and domain-construction boundaries.
- Test half-open adjacency/overlap, duplicates, whole-batch adoption, export/reload and rejected-state preservation.
