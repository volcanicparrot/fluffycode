# Haskell: original written foundations

**Original FluffyCode authoring.** This is a self-contained written companion to the [Haskell course guide](<../courses/haskell.md>), not copied freeCodeCamp material and not an MIT course. The linked [freeCodeCamp introduction](https://www.freecodecamp.org/news/haskell-programming-language-introduction/) is supplemental; you do not need it to understand these chapters. There are no video assignments.

**Target:** GHC 9.x, using ordinary Haskell and the `base` library; chapter four additionally uses `containers`, normally supplied with GHC. Examples have been reviewed for syntax and semantics but **not compiled in this workspace**: no Haskell compiler was found on PATH. Nothing has been installed. Each code block is a teaching fragment; keep definitions once in a single module, with imports above definitions. Use one `main` per executable. With an existing toolchain, `ghci` evaluates expressions interactively, `runghc` runs a source module, and `ghc -Wall` compiles with useful warnings.

## Milestone 1
### First program and values

A Haskell program describes values and functions. A binding is an equation, not a mutable storage slot: after `quantity = 3`, you cannot assign `quantity = quantity + 1` to update it. Give the new value a different name or pass it into a new function call. Haskell is statically typed: inconsistent uses of a value are rejected before execution. `Integer` represents arbitrary-precision whole numbers; `Int` is a machine-sized bounded integer. `Double` approximates real numbers, and `Bool` contains `True` or `False`.

```haskell
subtotal :: Integer -> Integer -> Integer
subtotal priceCents quantity = priceCents * quantity

main :: IO ()
main = do
  let amount = subtotal 750 3
  putStrLn ("Subtotal cents: " ++ show amount)
  putStrLn ("Total cents: " ++ show (amount + 100))
```

An arrow separates an argument type from the next argument/result type. Application uses spaces: `subtotal 750 3`, not a mandatory parenthesized argument list. `show` converts a printable value into text; `++` joins lists, including strings. `main` is an `IO` action, and `do` sequences actions. Indentation groups its statements.

Haskell evaluates lazily: an expression is generally computed when its result is needed. This is not a promise that every computation terminates or uses little memory. Here, printing demands the amount.

**Exercise — receipt calculator:** implement the receipt with a fixed 100-cent fee and nonnegative literal quantities. `(750,3)` must give subtotal 2250/total 2350; `(750,0)` gives 0/100; `(1000,3)` gives 3000/3100. Do not add interactive parsing yet.

**Debugging:** misspell `priceCents` and read the scope error. Then replace `Integer` with `String` in the signature: multiplication cannot satisfy that contract. Numeric literals do not make quoted `"750"` a number. Never hide an error by removing every type signature.

## Milestone 2
### Decisions and repeated work

An `if` is an expression: it produces a value and therefore needs both `then` and `else` branches. Both branches must have compatible types. Guards make ordered alternatives readable. The first true guard wins, so reject invalid inputs before applying the ordinary categories.

```haskell
fare :: Int -> Maybe Integer
fare age
  | age < 0 || age > 120 = Nothing
  | age < 12 = Just 200
  | age < 65 = Just 500
  | otherwise = Just 300
```

`Maybe a` means either `Nothing` or `Just` a value of type `a`. This avoids inventing a fare such as -1 to mean failure. The caller must handle both alternatives. To repeat work, decompose a list with patterns. `[]` is empty; `(x:xs)` contains a first element and the remaining list.

```haskell
sumValues :: [Integer] -> Integer
sumValues [] = 0
sumValues (x:xs) = x + sumValues xs

fareList :: [Int] -> Maybe [Integer]
fareList [] = Just []
fareList (age:rest) = do
  amount <- fare age
  amounts <- fareList rest
  pure (amount : amounts)
```

This second `do` uses `Maybe`, **not IO**: it sequences potentially missing results. `Nothing` stops the successful construction, while `pure` wraps a successful list. Recursion terminates for finite input because each call receives a smaller list. This simple recursion is pedagogical; large numeric reductions often need a strict fold to avoid excessive deferred work.

**Exercise — fare desk:** return fares and their sum. `[11,12,65]` → `Just ([200,500,300],1000)`; `[]` → `Just ([],0)`; `[121]` and `[11,-1]` → `Nothing`, with no partial total. Independently check ages 0,11,12,64,65,120.

**Misconceptions:** `=` defines; `==` compares. Zero is not a false boolean. Omitting the empty-list equation makes a recursive function partial; testing one nonempty input will not reveal that defect.

## Milestone 3
### Functions and contracts

A pure function returns a value without secretly reading files or changing external state. This makes its contract easy to test: same valid arguments, same result. A parameter is the name in a definition; an argument is the supplied value in a call. Local definitions introduced by `where` are visible to that function, not to unrelated definitions.

```haskell
cToF :: Double -> Double
cToF c = c * 9 / 5 + 32

fToC :: Double -> Double
fToC f = (f - 32) * 5 / 9

closeEnough :: Double -> Double -> Bool
closeEnough expected actual = abs (actual - expected) <= tolerance
  where tolerance = 0.000001
```

`/` requires a fractional numeric type; `div` performs integral division. Keeping Celsius and Fahrenheit explicitly `Double` prevents accidentally choosing a whole-number calculation. Parentheses state grouping; missing them in the inverse conversion changes the formula. Functions are values too: `map cToF [0,100,-40]` applies the conversion to each element. `map` constructs a result without changing its input.

Printing is different: `print (cToF 0)` has type `IO ()`, whereas `cToF 0` is a numeric value. A conversion function that only prints cannot directly participate in a numerical roundtrip. Haskell's `return` is not an early exit; it wraps a value into a context, much like `pure`.

**Exercise — temperature toolkit:** implement both conversions and a separate display action. Celsius `[0,100,-40]` → Fahrenheit `[32,212,-40]`; Fahrenheit 32 → Celsius 0. For Celsius 17.5, the conversion roundtrip must differ by at most 0.000001. Add Celsius 20 → 68 as a fresh case.

**Debugging:** change `(f - 32) * 5 / 9` to `f - 32 * 5 / 9`; show the failing 32-degree case before repairing it. Avoid comparing approximate numbers by exact equality when the contract specifies a tolerance.

## Milestone 4
### Collections and data transformation

A list `[a]` contains elements of one type. Lists are immutable linked structures: prepending with `:` is cheap, while repeated appending with `++` can become costly. A tuple may combine types, as in `("code",2)`. Pattern matching or safe lookup is preferable to `head` and `!!`, both of which fail for certain inputs.

For keyed counts, `Data.Map.Strict` provides an ordered map. Its strict variant evaluates stored values to weak head normal form, which is useful for repeatedly updated counters; it does not make every nested computation fully eager.

```haskell
import qualified Data.Map.Strict as Map

frequencies :: [String] -> [(String, Integer)]
frequencies tokens = Map.toAscList counts
  where
    counts = Map.fromListWith (+) [(token, 1) | token <- tokens]

firstToken :: [String] -> Maybe String
firstToken [] = Nothing
firstToken (token:_) = Just token
```

The comprehension generates one `(token,1)` pair per input. `fromListWith (+)` combines repeated keys by addition; plain `fromList` would discard previous counts. `toAscList` expresses the requested lexicographic output order. There is no mutation of the original tokens.

**Exercise — token frequency report:** accept already-tokenized lowercase ASCII words, not arbitrary prose. `["code","learn","code"]` → `[("code",2),("learn",1)]`, total 3, unique 2; `[]` → empty counts/total 0/unique 0; `["a","a","b"]` → `[("a",2),("b",1)]`, total 3, unique 2. Derive totals without modifying the input. If `containers` is unavailable, sort tokens using `Data.List.sort`, group with `group`, and pattern-match each nonempty group; no package installation is necessary for that alternative.

**Debugging:** replacing `fromListWith` with `fromList` loses duplicates. Sorting the input once is different from assuming every collection preserves presentation order. A string is a character list, so `["a","b"]` and `"ab"` have different types.

## Milestone 5
### Language-specific abstraction

A product type groups fields that coexist. A sum type describes alternatives. Model these explicitly instead of using arbitrary strings whose spelling the compiler cannot check.

```haskell
data Status = Pending | Complete deriving (Eq, Show)
data Task = Task
  { taskId :: String
  , taskTitle :: String
  , taskStatus :: Status
  } deriving (Eq, Show)

completeTask :: Task -> Either String Task
completeTask task = case taskStatus task of
  Pending -> Right (task { taskStatus = Complete })
  Complete -> Left "already complete"
```

`deriving` generates selected standard instances such as equality and printable representation. A record update constructs a new value; the original task remains pending. `Either error result` keeps a reason in `Left`, unlike `Maybe`, which only communicates presence or absence. Neither `Left` nor `Nothing` is an exception that must be caught: both are ordinary values to inspect.

Handle every constructor when matching. Adding a new status later requires reviewing every state-dependent operation. Types do not enforce every invariant automatically: a `String` ID can still be empty, so a validating constructor must reject invalid IDs/titles before admitting records into the model. Consider hiding the raw constructor in a module once that boundary matters.

**Exercise — algebraic workflow:** write a validated task constructor plus `findTask :: String -> [Task] -> Maybe Task`. A new A/“Loops” starts pending; first completion gives `Right` complete; second completion gives `Left "already complete"`; the original pending value remains unchanged. An empty ID/title is rejected, lookup of an absent B gives `Nothing`, and insertion of duplicate A fails without returning an altered accepted list.

**Misconceptions:** a record is not a mutable object. `Maybe` and `Either` improve the model only if callers actually handle failure. `error`, `undefined`, and incomplete patterns undermine an otherwise carefully typed boundary.

## Milestone 6
### Inputs, outputs and boundaries

Keep parsing pure and file access in IO. For the planner, use one record per line: `ID START END`, with exactly three whitespace-separated fields. Minutes are whole numbers within 0–1440 and start must precede end. IDs are nonempty single tokens. A blank line is invalid rather than silently ignored.

```haskell
import Text.Read (readMaybe)

data Session = Session
  { sessionId :: String
  , startMinute :: Int
  , endMinute :: Int
  } deriving (Eq, Show)

parseMinute :: String -> Either String Int
parseMinute token = case (readMaybe token :: Maybe Integer) of
  Just n | n >= 0 && n <= 1440 -> Right (fromInteger n)
  _ -> Left "minute must be an integer from 0 to 1440"

parseSession :: String -> Either String Session
parseSession line = case words line of
  [ident, startText, endText] -> do
    start <- parseMinute startText
    end <- parseMinute endText
    if start < end
      then Right (Session ident start end)
      else Left "start must precede end"
  _ -> Left "expected ID START END"
```

Parse into unbounded `Integer`, check the range, **then** convert to `Int`; directly reading a bounded integer can obscure overflow issues. `readMaybe` expresses failure instead of the partial `read`. Add line numbers by pairing `lines text` with `[1..]` and prefixing parser errors; `traverse` can collect a wholly successful batch or return its first explicit failure. It must not silently drop rejected records.

For a controlled, quiescent fixture file, force lazy text while its handle is open so read/decoding failures occur inside the IO error boundary:

```haskell
import Control.Exception (evaluate)
import System.IO (IOMode(ReadMode), withFile, hFileSize,
                  hSetEncoding, utf8, hGetContents)
import System.IO.Error (tryIOError)

readFixture :: FilePath -> IO (Either String String)
readFixture path = do
  outcome <- tryIOError $ withFile path ReadMode $ \handle -> do
    size <- hFileSize handle
    if size > 65536
      then pure (Left "fixture exceeds 64 KiB")
      else do
        hSetEncoding handle utf8
        contents <- hGetContents handle
        _ <- evaluate (length contents)
        pure (Right contents)
  pure (either (Left . show) id outcome)
```

The size check is not an atomic snapshot of a concurrently changing file; use an unchanged local fixture. `withFile` closes the handle even on exceptions. No external text is evaluated as Haskell code.

**Exercise — parser with IO wrapper:** `A 540 600` → `Right (Session "A" 540 600)`; `B 600 660` likewise. `A nope 600`, `A 600 540`, `A 0 1441`, a huge integer and an extra fourth field → `Left`. A malformed third line must identify line 3. A missing file returns a failed IO result, not an empty successful plan. An empty file represents zero records; a blank record line is invalid.

**Debugging:** returning lazy contents after closing their handle can defer a failure until the caller uses them. Do not catch a read error and substitute `[]`: absence of data is not the same as failed access.

## Milestone 7
### Testing, debugging and reliability

A useful test compares a declared expected result with an observed result; successfully launching GHC does not prove the program is correct. Start with normal, empty, boundary and rejected-input cases. Pure functions allow checks without filesystem setup.

```haskell
check :: (Eq a, Show a) => String -> a -> a -> IO ()
check label expected actual =
  if expected == actual
    then putStrLn (label ++ ": PASS")
    else ioError (userError
      (label ++ ": expected " ++ show expected ++ ", got " ++ show actual))
```

Use it inside a test `main`: `check "age 12" (Just 500) (fare 12)` and `check "bad number" True (case parseMinute "junk" of Left _ -> True; Right _ -> False)`. Keep approximate conversion checks separate with `closeEnough`. Equality instances make domain-value comparisons possible without comparing incidental formatting.

Laws complement examples. For valid temperatures, `fToC (cToF c)` should approximate `c`. A parser/encoder roundtrip should preserve accepted session IDs/times. Those laws need a domain: NaN, infinities, malformed text and invalid records are not automatically included. A handful of test cases is not a proof for all inputs.

**Exercise — regression and repair:** run fare cases at 11,12,64,65,120,121; parser cases from chapter six; pending/complete workflow cases. Deliberately change `age < 12` to `age <= 12`: the age-12 check must fail, then pass after repair. Add a fresh boundary case. Also demonstrate that a failed insertion returns no replacement list and leaves the previously held value equal to its original value.

**Debugging:** enable `-Wall` and address incomplete-pattern warnings. In GHCi, inspect `:type` to find a mistaken result type. Reduce failures to one input; do not “fix” the expected fare to 200 merely to make the mutated function pass.

## Milestone 8
### Independent study-planner capstone

Combine the pure model, parser, tests and checked IO. A plan concerns one learner/resource on one day. Intervals are **half-open**: `[540,600)` contains its starting minute but not minute 600. Adjacent sessions are therefore allowed. Two valid intervals overlap exactly when each begins before the other ends:

```haskell
import Data.Char (isSpace)

overlaps :: Session -> Session -> Bool
overlaps a b = startMinute a < endMinute b
            && startMinute b < endMinute a

addSession :: Session -> [Session] -> Either String [Session]
addSession candidate accepted
  | null (sessionId candidate) || any isSpace (sessionId candidate)
    = Left "invalid ID"
  | startMinute candidate < 0 || endMinute candidate > 1440
    || startMinute candidate >= endMinute candidate = Left "invalid interval"
  | any ((== sessionId candidate) . sessionId) accepted = Left "duplicate ID"
  | any (overlaps candidate) accepted = Left "overlap"
  | otherwise = Right (accepted ++ [candidate])

encodeSession :: Session -> String
encodeSession s = unwords
  [sessionId s, show (startMinute s), show (endMinute s)]
```

`.` composes functions: the duplicate-ID predicate extracts an ID then compares it. Validate the incoming batch by repeatedly calling `addSession`, starting from an empty list or a known-valid plan. Reject malformed and conflicting imports as a whole; only adopt a returned successful new plan. For IDs created outside the parser, also require a single non-whitespace token so encoding roundtrips correctly.

Separate commands from effects: a “list” command sorts a **new** list by start minute; an “add” command returns a new plan or an error; “export” receives only accepted records. Use `unlines (map encodeSession plan)` for the text representation. Export to a new uniquely created file in the designated fixture directory with `openTempFile`, `hPutStr`, `hFlush` and exception-safe handle closing. Do not overwrite the imported fixture or personal files. A failed export may leave an incomplete new file; report failure and do not adopt it as a valid saved plan. Test reloading the exact successful export through the parser and scheduling checks, not through unrestricted `read`.

**Exercise — deliver the planner:** add A `[540,600)` and B `[600,660)`; both succeed and total scheduled duration is 120 minutes. Add C `[570,630)`: return `Left "overlap"`, keeping A/B. Duplicate A → duplicate error; `[600,600)` and `[0,1441)` → interval error. Empty-plan duration is 0. Export/reload A/B must preserve IDs and times; adding duplicate A afterward still fails. A batch containing valid D plus overlapping C must not partly replace the accepted plan.

**Debugging:** changing either overlap comparison from `<` to `<=` wrongly rejects adjacent A/B. Folding an imported batch while ignoring `Left` can silently adopt only some rows; test the valid-D/conflicting-C batch to expose that defect. Keep the old plan until the whole computation succeeds.

Submit source, a declared record grammar, fixture input/output, test results and an explanation of immutable rejection, error propagation and resource cleanup. Then implement a fresh “total minutes” query without adding global mutable state. Passing this capstone demonstrates the taught foundations, not production calendar security or timezone expertise.

## Review checklist

- Eight chapters map to the existing milestone sequence; examples are original, written-only and runtime-unverified.
- Explain `Integer` versus `Int`, equation versus assignment, laziness versus guaranteed termination, pure result versus IO action.
- Cover empty patterns; avoid partial `head`, `read`, `!!`, `error` and `undefined` at input boundaries.
- Distinguish `Maybe` absence from `Either` diagnostic failure; validate both constructed and parsed domain values.
- Force lazy file text inside the checked open-handle scope; keep fixtures unchanged and do not mislabel failed reads as empty data.
- Test strict half-open overlap, duplicate IDs, range limits, atomic adoption of imports and parse/encode roundtrips.
