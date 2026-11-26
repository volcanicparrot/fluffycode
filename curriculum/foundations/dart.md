# Dart: original written foundations

**Status:** original teaching text for Dart 3, separate from freeCodeCamp's supplemental Dart CLI tutorial. No provider lesson bodies or solutions are copied. Examples have not been run through a Dart runtime on this machine. This course uses console programs and local fixtures, not Flutter, a phone emulator, paid accounts or videos.

Use this text with the [ordered Dart course](<../courses/dart.md>) and [project fixture contract](<../PROJECT-FIXTURES.md>). Read one section at a time, predict each example, code the exercise from a blank file and then check a deliberately broken variant. Project completion still requires the guide's mastery gate.

## Milestone 1

### Values, bindings and the program entry point

A Dart source file ends in `.dart`. `main` is the entry point. With a compatible existing Dart SDK, `dart run main.dart` runs a small console program; `dart analyze` checks the surrounding Dart project. These are learner instructions, not packages installed by this delivery. Record the SDK version and distinguish analyzer errors from runtime failures.

```dart
void main() {
  final int priceCents = 750;
  final int quantity = 3;
  final int subtotal = priceCents * quantity;
  final int total = subtotal + 100;
  print('subtotal=$subtotal total=$total');
}
```

Expected output is `subtotal=2250 total=2350`. `int`, `double`, `String` and `bool` are useful basic types. `final` prevents rebinding after initialization; it does not necessarily freeze a collection object. `const` describes a compile-time constant and can create constant values; it is not interchangeable with every runtime-initialized `final`.

```dart
var minutes = 20; // inferred int; rebinding allowed
minutes += 5;
final label = 'session'; // inferred String; no rebinding
print('$label: $minutes minutes'); // session: 25 minutes
```

An inferred `var` still has a type; it is not a promise that arbitrary future values are accepted. A `String` is not an `int` merely because its characters look numeric. Native Dart and JavaScript-compiled Dart have different integer representation limitations, so do not promise unlimited integer precision. The small fixture values stay inside the supported range; later input boundaries must define and validate limits.

**Exercise:** implement the receipt for `(750,3)`, `(750,0)` and `(1000,3)`. Subtotals are2250,0,3000 and totals2350,100,3100. Use literals before learning parsing. Print named fields so a reviewer can distinguish subtotal from total. Change one price and predict its new total.

**Debug:** deleting a semicolon is a syntax problem; accidentally adding the fee twice is a logic problem. A successful run does not prove the arithmetic contract is correct.

## Milestone 2

### Decisions, null and bounded repetition

Dart conditions must be Boolean expressions. `if`, `else if` and `else` select work, while `&&`/`||` combine conditions. Parentheses can make a compound rule easier to inspect. An `int?` permits an integer or null; plain `int` does not.

```dart
void main() {
  final age = 65;
  final int? fare;
  if (age < 0 || age > 120) {
    fare = null;
  } else if (age < 12) {
    fare = 200;
  } else if (age < 65) {
    fare = 500;
  } else {
    fare = 300;
  }
  print(fare ?? 'invalid age'); // 300
}
```

`??` uses its right operand when the left is null. This null is an explicit rejected fare, not a valid fare of zero. The `!` null assertion is not a validation mechanism: applying it to null throws.

For the project, a list can supply a finite fixture sequence. This small syntax bridge precedes the deeper collection lesson.

```dart
final ages = <int>[11, 12, 65];
var total = 0;
for (final age in ages) {
  // This miniature example has known-valid literal ages.
  total += age < 12 ? 200 : (age < 65 ? 500 : 300);
}
print(total); // 1000
```

A `for-in` loop visits each element; empty input executes zero iterations. A `while` repeats while its condition stays true. If nothing changes that condition, it may never terminate. Identify the bound or progressing state before running a loop.

**Exercise:** produce fares `[200,500,300]` and total1000 for `[11,12,65]`; empty input gives empty fares and total0. Reject any list containing an age outside integer0–120, without returning a partial total as a complete result. Check ages11,12,64,65,120,121.

**Debug:** using `<=65` for the middle category misclassifies65. Using a negative integer's “truthiness” is not valid Dart Boolean logic. Do not bypass the type rule with a cast.

## Milestone 3

### Function contracts and composable results

A function's signature names parameter types and a return type. Parameter names describe inputs; call arguments provide actual values. A function that prints can have `void` return type, but a conversion function should return a number so callers can reuse it.

```dart
double cToF(double c) => c * 9 / 5 + 32;
double fToC(double f) => (f - 32) * 5 / 9;

int? fareForAge(int age) {
  if (age < 0 || age > 120) return null;
  if (age < 12) return 200;
  if (age < 65) return 500;
  return 300;
}
```

An arrow body `=>` returns one expression. A block body uses explicit returns. `/` produces division suitable for these `double` results; `~/` is truncating division and would break the temperature conversion. Local names belong to the invocation; avoid hiding a required input in a mutable global.

```dart
void main() {
  final result = cToF(100);
  print(result); // 212.0
  final roundtrip = fToC(cToF(17.5));
  print((roundtrip - 17.5).abs() <= 0.000001); // true
}
```

Numeric comparisons need a tolerance because floating-point results may not equal their ideal decimal values exactly. The tolerance is part of the contract, not an arbitrary value increased until a wrong answer passes.

**Exercise:** implement both conversions without printing inside them. Required pairs are0↔32,100↔212,-40↔-40, plus17.5 roundtrip within0.000001. Write a separate function that presents a list of Celsius readings. Explain parameter versus argument and return versus output.

**Debug:** converting the result of a truncating operation to `double` does not undo truncation. Check intermediate operations, not only the final variable's declared type.

## Milestone 4

### Lists, sets and maps have different contracts

`List<T>` is ordered and supports zero-based indices. `Set<T>` represents unique elements. `Map<K,V>` associates keys and values. A `final` list can still be modified unless it is an immutable/constant form; distinguish name rebinding from element mutation.

```dart
final words = <String>['code', 'learn', 'code'];
final counts = <String, int>{};
for (final word in words) {
  counts.update(word, (old) => old + 1, ifAbsent: () => 1);
}
final keys = counts.keys.toList()..sort();
for (final key in keys) print('$key=${counts[key]}');
// code=2
// learn=1
```

`update` handles existing and absent keys explicitly. The `..` cascade performs an operation on the object while retaining that object as the expression result. Sorting a new list of keys makes the report order explicit; it does not mutate the original input words.

```dart
final readings = <int>[2, 4, 6];
final doubled = readings.map((n) => n * 2).toList();
final large = doubled.where((n) => n >= 8).toList();
print(large); // [8, 12]
print(readings); // [2, 4, 6]
```

`map` transforms values; `where` selects them. These calls return iterable views/computations; `toList` materializes results. If a source collection changes before a lazy iterable is evaluated, the result may reflect the changed source. Materialize when a stable snapshot is part of the contract.

**Exercise:** return sorted counts, totalTokens and uniqueTokens for lowercase ASCII token fixtures. `[code,learn,code]` gives code2/learn1,total3,unique2; empty input gives no counts,total0,unique0. Preserve input. Include a duplicate-key case and explain why a set alone cannot store counts.

**Debug:** reading `counts[key]!` assumes the key exists. Where absence is possible, handle it explicitly. Removing an element while iterating a mutable collection can invalidate the iteration; prefer a separate transformed result.

## Milestone 5

### Sealed alternatives express valid task states

A class groups data and behavior. A sealed base type has a controlled set of subtypes, allowing exhaustive pattern handling. For this study journal, use pending and complete as explicit states rather than strings scattered through unrelated code.

```dart
sealed class Task {
  const Task(this.id, this.title);
  final String id;
  final String title;
}

final class PendingTask extends Task {
  const PendingTask(super.id, super.title);
}

final class CompleteTask extends Task {
  const CompleteTask(super.id, super.title);
}

Task? completeTask(Task task) => switch (task) {
  PendingTask(:final id, :final title) => CompleteTask(id, title),
  CompleteTask() => null,
};
```

The object pattern reads the task fields. Completing a pending task produces a new complete task; attempting to complete an already complete task returns a rejected null result under this small API's documented contract. A richer result type can later carry a named failure reason. The old task is not modified.

A validated constructor operation must reject blank IDs/titles before creating a task. A journal operation must additionally reject duplicate IDs, because a constructor cannot know the journal's existing records. When a new state subtype is added, review every `switch`; a default branch can conceal an unhandled state.

**Exercise:** create pending A with title`Loops`, complete it and check the original A remains pending while the returned A is complete. Reject blank IDs/titles, duplicate A and repeat completion. Model journal updates as an accepted new collection or an explicit rejected result with unchanged prior state. Add tags/search in the project without making status freely mutable.

**Debug:** `final` fields protect those field bindings, but a field holding a mutable list may still permit changes. Copy or expose immutable views when the API promises a snapshot.

## Milestone 6

### Futures and untrusted file data

A `Future<T>` represents a result that arrives later; `await` obtains its successful value or propagates its error. `async` does not make failures disappear, and an unawaited save does not prove data was saved before the program exits.

```dart
import 'dart:convert';
import 'dart:io';

Future<Object?> readFixture(String path) async {
  final text = await File(path).readAsString();
  return jsonDecode(text);
}
```

This operation can fail with a filesystem error or a malformed-JSON error. The caller must distinguish them. After decoding, the value is still untrusted: valid JSON can contain the wrong schema. Check the root and every required property before constructing domain objects.

```dart
Task? decodeTask(Object? raw) {
  if (raw is! Map<String, dynamic>) return null;
  final id = raw['id'];
  final title = raw['title'];
  final status = raw['status'];
  if (id is! String || title is! String || status is! String) return null;
  if (id.trim().isEmpty || title.trim().isEmpty) return null;
  return switch (status) {
    'pending' => PendingTask(id, title),
    'complete' => CompleteTask(id, title),
    _ => null,
  };
}
```

A type assertion `as Task` is not runtime schema validation. It cannot transform arbitrary JSON into a valid task. For a journal import, require a list root, validate each record and reject duplicates. Choose an atomic-batch policy or an explicit partial-result/error-report policy; document and test it.

**Exercise:** import a local JSON array containing A pending and B complete. Reject a numeric title, unknown status, repeated A and a non-list root. Provide distinct diagnostics for a missing file and invalid JSON text. Await all file operations; no network is required. On a failed import, preserve the accepted journal under the selected policy.

**Debug:** catching an error and returning an empty list turns failure into misleading success. Keep file/parse/domain failures separate from a legitimately empty journal.

## Milestone 7

### Checks, regression and asynchronous completion

For reliable course checks, use an explicitly failing check rather than relying on assertions that may be disabled in some runtime modes.

```dart
void expect(bool condition, String name) {
  if (!condition) throw StateError('Check failed: $name');
}

void main() {
  expect(fareForAge(11) == 200, 'child boundary');
  expect(fareForAge(12) == 500, 'adult boundary');
  expect(fareForAge(65) == 300, 'senior boundary');
  expect(fareForAge(121) == null, 'invalid age');
  expect((cToF(100) - 212).abs() <= 0.000001, 'temperature');
  expect(decodeTask({'id': 'A', 'title': 'Loops', 'status': 'pending'})
      is PendingTask, 'valid record');
  expect(decodeTask({'id': 'A', 'title': 5, 'status': 'pending'})
      == null, 'invalid title');
  print('checks passed');
}
```

A framework such as the Dart test package can organize larger suites, but it is not necessary to understand expected versus observed results. Test pure operations directly; async file checks must await completion before declaring a pass. Keep disposable files inside the fixture workspace.

**Exercise:** create a regression log for task state, import validation and persistence. Deliberately skip awaiting a save or remove a schema guard in a controlled exercise, demonstrate a check catches the defect, then repair it. Validate normal, empty, duplicate and malformed cases. Confirm a rejected update leaves the original journal unchanged.

**Debug:** comparing the implementation with itself only checks consistency. Expected values must come from the published domain rule or a separately reasoned example. Do not increase tolerances or drop malformed cases just to obtain a pass.

## Milestone 8

### Build the independent Dart study journal

Plan the capstone before writing a large `main`. Separate command input, domain operations, JSON decoding/encoding and file storage. A minimal journal supports add, tag, search, complete, list, save and load. Use unique nonempty IDs/titles, declared tag rules and only pending→complete transitions. A console interface is sufficient; Flutter remains optional and outside this course.

For persistence, encode only ordinary JSON values, not class instances directly. A task becomes a record such as `{"id":"A","title":"Loops","status":"pending"}`; decode it through the guards from milestone6. Write/read local fixture data with awaited operations and give users useful errors. Do not discard the current valid journal because the next file is malformed.

```dart
Map<String, Object> encodeTask(Task task) => {
  'id': task.id,
  'title': task.title,
  'status': switch (task) {
    PendingTask() => 'pending',
    CompleteTask() => 'complete',
  },
};
```

This excerpt handles the state fields; add validated tags and preserve them during import/export for the capstone. Combine examples with the earlier definitions, and place imports at the top of the Dart file before declarations.

**Capstone exercise — required acceptance sequence:** add A=`Loops` pending and B=`Functions` pending; tag A`basics`; searching that tag returns A only. Complete A, reject duplicate A and prohibited repeat completion. Save/reload preserves both IDs, titles, tags and states. Reject malformed JSON, wrong types and unknown states without silently accepting them. Empty search yields no records rather than an error. Reports use a documented deterministic order.

**Debugging:** remove one persisted-status guard or deliberately omit awaiting a save in a disposable fixture. The unknown-state or actual-reload check must detect the defect; a success message alone cannot prove persistence. Repair the boundary and verify the prior valid journal is still unchanged after a rejected import.

**Submit:** learner-written Dart source, fixture files, expected-versus-observed log, SDK/run instructions and an explanation of null safety, lazy iterable materialization, sealed states and awaited persistence. Pass all required cases plus the course's checkpoint/project threshold. This earns internal completion only, not a Flutter qualification or a provider certification.
