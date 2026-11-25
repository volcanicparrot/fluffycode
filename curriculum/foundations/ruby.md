# Ruby: original written foundations

**Original FluffyCode teaching.** These chapters fill the Ruby fundamentals missing from the supplemental freeCodeCamp OOP article. They do not copy that article's externally embedded examples or contact its SMS service. Use this text with the [ordered Ruby course](<../courses/ruby.md>) and [original project contracts](<../PROJECT-FIXTURES.md>). No Rails, videos, paid accounts or network services are required.

**Target:** Ruby 3.x and its standard libraries. No Ruby runtime was found in this workspace, so examples are syntax/semantic reviewed but **runtime-unverified**. With an existing Ruby installation, `ruby lesson.rb` runs a saved source file and `irb` provides an interactive prompt. Combine examples deliberately: define methods/classes once and put any standard-library `require` calls before using them.

## Milestone 1

### Values, names and readable output

Ruby names refer to objects. A name can later refer to a different object; the language is dynamically typed rather than requiring an annotation for every binding. That flexibility does not eliminate type/domain checks at input boundaries.

```ruby
price_cents = 750
quantity = 3
subtotal = price_cents * quantity
total = subtotal + 100
puts "subtotal=#{subtotal} total=#{total}"
```

Expected output is `subtotal=2250 total=2350`. `Integer` represents whole numbers with arbitrary precision; `Float` approximates fractional values. `String` represents text, and `true`, `false` and `nil` have distinct meanings. A quoted `"750"` is not integer750, even though the characters look numeric.

String interpolation uses `#{...}` inside a double-quoted string. `puts` writes a line; `p` is useful when inspecting a value's representation. A method's result and its printed output are different: `puts` returns `nil`, not the string it printed.

```ruby
minutes = 20
minutes += 5
p minutes # 25
```

Using whole cents keeps the receipt's exact arithmetic simple. Changing a variable is rebinding; changing a mutable object's contents is a separate operation. Learn this distinction before sharing arrays or hashes across functions.

**Exercise — receipt:** implement a fixed100-cent fee. `(750,3)` → subtotal2250,total2350; `(750,0)` →0,100; `(1000,3)` →3000,3100. Use literals before input parsing. Change one quantity and explain which name now refers to a different number.

**Debugging:** a misspelled local name or an operation on the wrong object type is not fixed by silently converting everything to text. A correct-looking printed label can hide the wrong numerical value; check both.

## Milestone 2

### Ruby truth values and bounded repetition

Only `false` and `nil` are falsey in Ruby. Zero, an empty string and an empty array are truthy. Test a Boolean rule explicitly rather than importing another language's truth conventions.

```ruby
age = 65
fare = if age < 0 || age > 120
         nil
       elsif age < 12
         200
       elsif age < 65
         500
       else
         300
       end
p fare # 300
```

`if` is an expression and can supply a value. `elsif` chains exclusive branches; the first matching branch wins. `==` compares values, while `=` assigns. A rejected fare is `nil`, not a valid fare of zero.

```ruby
ages = [11, 12, 65]
total = 0
ages.each do |age|
  amount = age < 12 ? 200 : (age < 65 ? 500 : 300)
  total += amount
end
p total # 1000; these particular literal ages are known valid
```

The block between `do` and `end` receives each element. This minimal array syntax supplies the milestone's finite fixtures; arrays/hashes are studied more deeply in milestone4. A `while` condition must progress toward false; a truthy zero will not stop it by itself.

**Exercise — fare desk:** accept integer ages0–120, return fares and total only when every age is valid. `[11,12,65]` →`[200,500,300]`,1000; `[]` →empty fares,0; `[121]` and `[11,-1]` →an explicit rejected result, not a partial successful total. Test0,11,12,64,65,120.

**Debugging:** `if 0` enters its branch in Ruby. Changing `<65` to `<=65` misclassifies the senior boundary. Do not reinterpret these results as language inconsistency; compare with the actual contract.

## Milestone 3

### Methods, return values and blocks

A method groups a computation. Ruby normally returns its final evaluated expression; `return` can leave early. Parameters are the names in a definition, and arguments are the values passed at a call. Keep domain calculations separate from output and file effects.

```ruby
def c_to_f(c)
  c * 9.0 / 5.0 + 32.0
end

def f_to_c(f)
  (f - 32.0) * 5.0 / 9.0
end

def fare_for_age(age)
  return nil unless age.is_a?(Integer) && age.between?(0, 120)
  return 200 if age < 12
  return 500 if age < 65
  300
end
```

Integer-only division truncates: `9 / 5` is1, not1.8. Fractional literals make the conversion's operation clear. The type/domain guard stops a string age or out-of-range integer before ordinary price rules.

```ruby
readings = [0.0, 100.0, -40.0]
converted = readings.map { |c| c_to_f(c) }
p converted # [32.0, 212.0, -40.0]
```

A block can be passed to collection methods to describe a transformation. `map` collects the block's results; `each` visits elements but does not mean "return a list of transformed results." A local variable or argument can refer to a mutable object; rebinding a parameter does not rebind the caller's variable, but mutating the referenced array may affect the caller.

**Exercise — temperature toolkit:** implement both conversions with no `puts` inside them. Check0↔32,100↔212,-40↔-40 and17.5 roundtrip with absolute error≤0.000001. Add20C→68F. Put printing in a separate presentation method.

**Debugging:** leaving `puts result` as the final expression makes a method return `nil`. Casting a truncated integer result to float afterward cannot restore the lost fraction. Inspect intermediate results before changing the contract.

## Milestone 4

### Arrays, hashes and transformations

An array is ordered and zero-indexed. A hash maps unique keys to values. Both can be mutable; methods ending in `!` often modify the receiver, but naming conventions are not a universal proof of mutation or nonmutation. Read the operation's contract.

```ruby
def frequencies(tokens)
  counts = Hash.new(0)
  tokens.each { |token| counts[token] += 1 }
  counts.sort_by { |word, _count| word }
end

p frequencies(["code", "learn", "code"])
# [["code", 2], ["learn", 1]]
```

`Hash.new(0)` supplies a numeric default when a key is absent; the assignment stores the incremented count. Using one mutable array as a shared default for all keys is different and can create surprising aliases. `sort_by` explicitly states lexicographic report order instead of relying on incidental insertion order.

```ruby
readings = [2, 4, 6]
doubled = readings.map { |n| n * 2 }
large = doubled.select { |n| n >= 8 }
p large    # [8, 12]
p readings # [2, 4, 6], unchanged
```

`select` keeps matching members and `reduce` combines members with an accumulator. An initial accumulator defines empty-input behavior, for example `[].reduce(0, :+)` is0. A nil result from a lookup needs explicit handling before using it as a record.

**Exercise — token report:** accept already-tokenized lowercase ASCII words. `[code,learn,code]` gives sorted counts code2/learn1,total3,unique2; empty input gives empty counts,0,0; `[a,a,b]` gives a2/b1. Preserve the input. Add a test that saves a copy of the original array and compares it after the report.

**Debugging:** `map!` modifies the receiver. Repeatedly storing count1 overwrites previous occurrences. An empty-array case exposes a missing initial reduction value that a nonempty test may hide.

## Milestone 5

### Classes, validated records and inheritance

A class groups data and behavior. `new` constructs an instance and invokes `initialize`. Accessor methods determine what outsiders can read/change; avoid exposing unrestricted setters for fields whose invariants you promise to protect.

```ruby
class Entry
  attr_reader :id, :title, :rating

  def initialize(id:, title:, rating:)
    unless id.is_a?(String) && !id.strip.empty? &&
           title.is_a?(String) && !title.strip.empty?
      raise ArgumentError, "id and title are required strings"
    end
    unless rating.is_a?(Integer) && rating.between?(1, 5)
      raise ArgumentError, "rating must be an integer from 1 to 5"
    end
    @id = id.dup.freeze
    @title = title.dup.freeze
    @rating = rating
  end

  def highly_rated?
    rating >= 4
  end
end
```

Instance variables begin with `@`. Named arguments communicate each field's purpose. Defensive copies of the strings prevent a caller from later mutating a supplied string and silently changing the accepted entry. Freezing a collection is generally shallow: protect or copy nested mutable members when the API promises an independent snapshot.

Inheritance can share behavior, but it is not required for every collection of related records. Private methods may be inherited; the supplemental source's simplified privacy discussion is not a rule that private methods disappear from subclasses. Prefer a small well-defined public API and composition when a subclass would violate its parent's contract.

**Exercise — enumerable reading catalog:** create A/Loops/rating4 and B/Functions/rating2; a high-rated filter returns A only. Reject empty fields, rating0/6 and duplicate IDs. Use block-based search/grouping without changing existing accepted entries. Add validated tags using defensive copies or immutable strings.

**Debugging:** an `attr_accessor :rating` would permit bypassing constructor validation. Test changing the original input string after construction: the stored accepted title should remain unchanged. Types alone do not guarantee a rating is within1–5.

## Milestone 6

### Checked CSV/JSON boundaries and local IO

Ruby's standard library supplies CSV and JSON parsers; using them does not imply parsed data is domain-valid. Start with a declared CSV schema `id,title,rating`; tags can be introduced in the capstone's explicitly defined JSON format.

```ruby
require "csv"

def parse_entry(row)
  raise ArgumentError, "expected exactly three CSV fields" unless row.fields.length == 3
  text = row.fetch("rating")
  raise ArgumentError, "rating text is required" unless text.is_a?(String)
  rating = Integer(text, 10)
  Entry.new(id: row.fetch("id"), title: row.fetch("title"), rating: rating)
end
```

`Integer(text,10)` rejects malformed text rather than converting junk to zero like `to_i`. It permits a checked integer conversion; the constructor still enforces the rating range. Missing columns, malformed CSV and filesystem failures are different errors that need useful diagnostics.

```ruby
def read_entries(path)
  accepted = []
  errors = []
  CSV.open(path, "r:utf-8", headers: true) do |csv|
    row = csv.shift # triggers header parsing, even when there are no data rows
    required = %w[id title rating]
    unless csv.headers == required
      raise ArgumentError, "headers must be exactly id,title,rating"
    end
    record_number = 2 # header occupies the first record
    while row
      begin
        accepted << parse_entry(row)
      rescue ArgumentError, KeyError => error
        errors << { record: record_number, message: error.message }
      end
      row = csv.shift
      record_number += 1
    end
  end
  { entries: accepted, errors: errors }
end
```

This illustrative importer validates the exact header order `id,title,rating` before accepting even a zero-row file; duplicate, extra or reordered headers are rejected under this deliberately strict fixture schema. It retains valid data rows and an explicit error list rather than pretending the batch is complete when errors exist. The `CSV.open` block scopes and closes its file resource. Report read/encoding/malformed-CSV failures at the outer file boundary; do not rescue every programming exception and return an empty successful catalog. Diagnostics identify CSV records counting the header as record1, not physical lines, because a quoted multiline field can span lines.

**Exercise — CSV pipeline:** import A,Loops,4 and B,Functions,2. Reject C,Bad,`not-a-number`, a missing required field and a rating outside1–5 with record diagnostics. Reject duplicate A according to an explicit batch policy. A missing file is a read failure, while a header-only valid file has zero records. Never execute external Ruby text as configuration.

**Debugging:** `"junk".to_i` produces0 and hides the parsing failure. Valid JSON may still contain numeric titles or unknown keys; guard schema and construct validated records after parsing. Keep a line/record error distinct from an unreadable file.

## Milestone 7

### Independent checks and meaningful failures

Tests state what the domain requires, then compare actual behavior. An explicitly failing check can keep this course independent of a third-party framework.

```ruby
def expect(condition, name)
  raise "Check failed: #{name}" unless condition
end

expect(fare_for_age(12) == 500, "age 12 adult boundary")
expect(fare_for_age(65) == 300, "age 65 senior boundary")
expect(fare_for_age(121).nil?, "age 121 rejected")
expect((c_to_f(100.0) - 212.0).abs <= 0.000001, "temperature")
expect(frequencies([]) == [], "empty token report")
```

A framework can organize tests later, but a successful framework launch is not evidence every required case was checked. For expected rejected constructor input, catch only the expected `ArgumentError` in the test and fail if no error occurs; do not let an unrelated failure look like a successful rejection test.

**Exercise — regression lab:** mutate the age65 boundary and demonstrate a failed check before repair. Add normal/empty/duplicate/malformed record cases, title-copy behavior and rejected-update preservation. Record expected and observed values independently from the implementation and state the Ruby version/run command.

**Debugging:** comparing `frequencies(tokens)` with itself only proves repeatability. Broad rescue can hide the defect being tested. A `nil` result may indicate an unintended printing final expression or an absent lookup, not a valid empty record.

## Milestone 8

### Independent offline reading journal

Build add, tag, rate, search, list, save and load operations using your own code. Records use a unique nonempty ID/title, integer rating1–5 and validated tags. The journal checks ID uniqueness; an individual entry cannot know the whole catalog. Define deterministic listing order and preserve accepted data when a requested update is invalid.

```ruby
require "json"

def export_record(entry, tags)
  { "id" => entry.id, "title" => entry.title,
    "rating" => entry.rating, "tags" => tags.dup }
end
```

Serialize ordinary JSON-compatible hashes/arrays, not debug output or arbitrary class instances. Validate the JSON root, every field and duplicate IDs on reload, then reconstruct entries through the checked boundary. Tags must be nonempty strings; decide case/duplicate handling and test it. For a non-destructive export inside the fixture workspace, `File.open(path,"wx") { |file| file.write(json_text) }` refuses an existing destination rather than silently overwriting it. Report write failures; a failed export is not a valid snapshot. Never invoke an external SMS/API action from the supplemental source.

**Exercise — capstone acceptance:** create A/Loops/rating4 tagged`basics` and B/Functions/rating2 tagged`methods`. Searching`basics` returns A only; high-rated search returns A only. Reject duplicate A, empty title, rating6 and invalid tags without altering accepted data. Export/reload preserves IDs/titles/ratings/tags; header/JSON schema errors and malformed stored records have useful diagnostics. Empty search returns no records, and reports use the declared order.

**Debugging:** trusting a previously saved file can bypass validation. An export that silently drops tags may pass an ID-only test but fails the complete roundtrip. Do not adopt partially parsed saved state as the accepted journal when the documented load policy is atomic.

Submit learner-written source, local fixtures, expected/observed checks and explanations of Ruby truthiness, implicit returns, block-based transformations, validated objects and checked persistence. Pass the course's checkpoint/project gates. This is a language-foundations capstone, not a Rails course or provider certification.
