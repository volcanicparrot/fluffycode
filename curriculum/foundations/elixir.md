# Elixir: original written foundations

**Original FluffyCode teaching**, accompanying the [Elixir course](<../courses/elixir.md>). The linked [Erlang/ETS article](https://www.freecodecamp.org/news/an-overview-of-erlang-with-examples/) is only a supplement: its Erlang modules are not Elixir syntax, while its IEx examples are Elixir interoperability examples. No provider lesson bodies or solutions are copied here, and no video is assigned.

**Target:** Elixir 1.16+ with compatible Erlang/OTP. No executable Elixir toolchain was confirmed in this workspace; examples are syntax/semantic-reviewed but **runtime-unverified**. Nothing was installed. With an existing toolchain, `elixir lesson.exs` runs a script and IEx provides an interactive shell. PowerShell's `iex` alias is not proof that the Elixir IEx executable is installed. Combine fragments with one definition of each module; these are learning examples, not a production queue service.

All concurrent examples are local, finite learning sessions. Do not start distributed nodes or network listeners. Use unlinked monitored processes so a controlled worker failure cannot propagate through a link and kill the learner shell.

## Milestone 1
### Values, matching and rebinding

Elixir runs on the BEAM virtual machine, but its syntax differs from Erlang. Integers are arbitrary precision subject to available memory; floats approximate real numbers. Strings are UTF-8 binaries, while single-quoted charlists are lists of character code points. Atoms name known alternatives; `true`, `false` and `nil` are atoms with special language conventions.

```elixir
price_cents = 750
quantity = 3
subtotal = price_cents * quantity
IO.puts("subtotal=#{subtotal} total=#{subtotal + 100}")
# subtotal=2250 total=2350

old = [1, 2]
new = [0 | old]
IO.inspect({old, new}) # {[1, 2], [0, 1, 2]}
```

Values are immutable. `=` matches a pattern and may bind/rebind names; rebinding a name does not modify a previous list held elsewhere. `quantity = quantity + 1` creates a new binding whose value is4. The pin operator `^quantity` instead requires the already-bound value to match. `==` compares numeric values permissively (`1 == 1.0`), while `===` distinguishes those types.

Only `false` and `nil` are falsey. Zero, an empty string and an empty list are truthy. `and`, `or` and `not` expect Boolean operands in their Boolean positions; `&&`, `||` and `!` use truthiness. A numeric zero is therefore not a substitute for an explicit failure result.

**Exercise:** rebuild the receipt with nonnegative literal quantities: `(750,3)` gives2250/2350, `(750,0)` gives0/100, `(1000,3)` gives3000/3100. Change quantity to4 and predict the output. Explain why the old list above is unchanged.

**Debugging:** pin a value to the wrong literal and inspect the resulting match error. Do not remove every match merely to hide it. Keep whole cents as integers rather than copying a floating-point finance model from an unrelated tutorial.

## Milestone 2
### Branches and bounded recursion

A `case` selects the first matching clause. Guards refine permitted matches without executing arbitrary side effects. An `if` produces a value; it is not a requirement to mutate a variable before returning it. Reject invalid ages before selecting a fare category.

```elixir
defmodule Fares do
  def fare(age) when is_integer(age) and age >= 0 and age <= 120 do
    cond do
      age < 12 -> {:ok, 200}
      age < 65 -> {:ok, 500}
      true -> {:ok, 300}
    end
  end
  def fare(_), do: {:error, :invalid_age}

  def many([]), do: {:ok, []}
  def many([age | rest]) do
    with {:ok, amount} <- fare(age),
         {:ok, amounts} <- many(rest) do
      {:ok, [amount | amounts]}
    end
  end
end
```

`with` continues only when each tagged match succeeds; an unmatched error value is returned rather than silently discarded. The recursion ends for finite input because `rest` is shorter. The empty-list clause is mandatory. For long reductions use an accumulator or an appropriate `Enum` operation instead of building unnecessary deferred/repeated work.

**Exercise:** return fares and total. `[11,12,65]` gives`{:ok, {[200,500,300],1000}}`; `[]` gives`{:ok, {[],0}}`; `[11,-1]` and `[121]` give an explicit error, never a partial successful total. Check0,11,12,64,65,120 and a string`"12"` separately.

**Debugging:** replacing `<65` with `<=65` misclassifies the senior boundary. A function clause that only accepts `[head | tail]` does not handle an empty list. A receive loop introduced later also needs a finite timeout and a stopping policy, not merely recursive syntax.

## Milestone 3
### Functions, arity and pure contracts

Functions live in modules. `Module.function(arguments)` names a call; arity counts arguments, so `fare/1` and `fare/2` are distinct functions. Public `def` exposes an API; `defp` hides helpers. Keep calculations pure and output at the edge.

```elixir
defmodule Temperature do
  def c_to_f(c) when is_number(c), do: c * 9 / 5 + 32
  def f_to_c(f) when is_number(f), do: (f - 32) * 5 / 9
  def close?(expected, actual), do: abs(actual - expected) <= 0.000001
end

IO.inspect(Temperature.c_to_f(100)) # 212.0
IO.inspect(Temperature.close?(17.5,
  Temperature.f_to_c(Temperature.c_to_f(17.5)))) # true
```

`/` performs floating-point division; `div/2` performs integer division. Converting a truncated result to a float later does not restore lost precision. Parentheses matter in the inverse formula. The guard is a domain restriction, not a complete public error API: add a fallback tagged error if callers may provide invalid input. NaN/infinity handling is outside this finite-number fixture contract.

Anonymous functions are values: `double = fn n -> n * 2 end`, called with `double.(3)`. A pipeline `value |> function()` passes the value as the first argument; it does not make the operation concurrent or handle every failure automatically.

**Exercise:** implement conversions and a separate presentation function. Check0↔32,100↔212,-40↔-40 and17.5 roundtrip within0.000001. Add20C→68F. Explain parameter versus argument and why a returned number composes more easily than a printed line.

**Debugging:** test `f_to_c(32)` after deliberately removing the inverse formula's parentheses. Restore the formula, not the expected result.

## Milestone 4
### Immutable lists, maps and binaries

Lists are linked structures; prepending is cheap and repeated appending can be costly. Maps provide keyed lookup/update, but report ordering should be explicit. Binaries hold string/byte data; byte length and displayed-character length are not universally interchangeable.

```elixir
words = ["code", "learn", "code"]
counts = Enum.reduce(words, %{}, fn word, acc ->
  Map.update(acc, word, 1, &(&1 + 1))
end)
ordered = Enum.sort_by(counts, fn {word, _count} -> word end)
IO.inspect(ordered) # [{"code", 2}, {"learn", 1}]
IO.inspect(words)   # unchanged

IO.inspect(Map.fetch(counts, "missing")) # :error
IO.inspect(byte_size("code")) # 4
```

`Enum.reduce` carries an explicit accumulator. `Map.update` returns a new map; it does not mutate `acc`. `Map.fetch` distinguishes absence from a valid stored value, while `Map.get` may use a default. Do not use a missing value without checking its contract. Atom keys and string keys are different; an external string must not be converted to a new atom just to simplify lookup.

**Exercise:** count already-tokenized lowercase ASCII words and return sorted pairs, total and unique count. `[code,learn,code]` givescode2/learn1,total3,unique2; empty input givesempty pairs,0,0. Use strings for external IDs/tags. Add a duplicate-word case and verify the input remains unchanged.

**Misconceptions:** `%{"a" => value}` and `%{a: value}` use different key types. A map's current iteration order is not a promised sorted report. ETS can store data outside a process heap, but the supplemental article is not evidence of durable storage or of an Erlang syntax lesson.

## Milestone 5
### A process-owned task registry

A process owns its state and receives messages; another process cannot directly mutate its map. Each request needs a fresh reference and a sender identity so replies cannot be mistaken for another operation. Monitor the owner as well as the registry: if the owner disappears, the registry should stop instead of becoming an orphan.

```elixir
defmodule LessonRegistry do
  def start do
    owner = self()
    spawn_monitor(fn ->
      owner_monitor = Process.monitor(owner)
      loop(%{}, owner, owner_monitor, 100)
    end)
  end

  defp loop(_state, _owner, _monitor, 0), do: :ok
  defp loop(state, owner, monitor, remaining) do
    receive do
      {:request, ^owner, token, {:add, id}} when is_reference(token) ->
        {reply, next} = cond do
          not is_binary(id) or byte_size(id) == 0 or byte_size(id) > 32 ->
            {{:error, :invalid_id}, state}
          Map.has_key?(state, id) -> {{:error, :duplicate}, state}
          true -> {{:ok, id}, Map.put(state, id, :pending)}
        end
        send(owner, {token, self(), reply})
        loop(next, owner, monitor, remaining - 1)
      {:request, ^owner, token, {:get, id}} when is_reference(token) ->
        send(owner, {token, self(), Map.fetch(state, id)})
        loop(state, owner, monitor, remaining - 1)
      {:request, ^owner, token, :stop} when is_reference(token) ->
        send(owner, {token, self(), :stopped})
        :ok
      {:DOWN, ^monitor, :process, ^owner, _reason} -> :ok
      _unknown -> loop(state, owner, monitor, remaining - 1)
    after
      30_000 -> :ok
    end
  end
end
```

This is a bounded learning session:100 messages or30 seconds idle, not an unattended daemon. The registry accepts only owner requests, keeps rejected state unchanged and uses finite receive deadlines. Extend validation to the persistence ID grammar before using arbitrary IDs. Start with `{pid, monitor} = LessonRegistry.start()`, send `{:request, self(), token, command}`, and receive `{^token, ^pid, reply}` with a1000ms timeout. Fresh references prevent accepting an old response; timed-out requests have an unknown outcome until reconciled, not automatic permission to retry a mutation.

**Exercise:** addA, getA→`{:ok,:pending}`, reject duplicateA, get missingB→`:error`. Add an explicit pending→complete operation and reject repeated completion. Send stop, await the matching monitor DOWN for at most1000ms; if still running, send unlinked `Process.exit(pid,:kill)` and await DOWN again with a finite deadline. Retain PID/monitor and report cleanup-pending if it is still unobserved—never silently declare shutdown complete.

**Debugging:** using only a command name to match replies can confuse two requests. Dropping the owner monitor or stopping timeout can leak a process. Do not use `spawn_link` for deliberately crashing examples in IEx.

## Milestone 6
### Monitored work, one retry and checked local files

Supervision is lifecycle ownership and an explicit restart policy, not unlimited restarting. The following pure worker runs one bounded attempt. It uses no links or external effects. B intentionally crashes on attempt0; a successful worker sends one token-correlated result. The owner observes termination before retrying.

```elixir
defmodule Worker do
  def attempt(id, number) do
    owner = self()
    token = make_ref()
    {pid, monitor} = spawn_monitor(fn ->
      if id == "B" and number == 0, do: exit(:simulated_failure)
      send(owner, {token, self(), {:ok, id}})
    end)
    outcome = receive do
      {^token, ^pid, result} -> {:reply, result}
      {:DOWN, ^monitor, :process, ^pid, reason} -> {:down, reason}
    after
      200 -> :timeout
    end
    case outcome do
      {:down, reason} -> {:error, reason}
      other ->
        Process.exit(pid, :kill)
        receive do
          {:DOWN, ^monitor, :process, ^pid, _} ->
            receive do
              {^token, ^pid, _late} -> :ok
            after
              0 -> :ok
            end
            case other do
              {:reply, result} -> result
              :timeout -> {:error, :timeout}
            end
        after
          1000 -> {:cleanup_pending, pid, monitor, token}
        end
    end
  end

  def run(id) do
    case attempt(id, 0) do
      {:error, reason} when reason in [:simulated_failure, :timeout] ->
        attempt(id, 1)
      other -> other
    end
  end
end
```

A result and a DOWN are different evidence. Cleanup-pending is **not** retryable; the owner retains those handles, drains/observes termination and aborts the batch if cleanup cannot be established. This helper is for these tiny pure jobs; it is not a guarantee of exactly-once real-world side effects. A new retry gets a new token. The queue coordinator must record only one terminal outcome per ID and reject duplicates/stale tokens. With two simultaneous workers, retry a failed job only after its previous attempt has terminated; never launch a third unowned replacement.

For persistence use a local text grammar `ID|STATUS`, one ASCII record per line, with IDs1–32 letters/digits/hyphens and fixed status strings`pending`, `complete`, `failed`, `cancelled`. Map those strings through literal clauses, never `String.to_atom` on external input.

```elixir
defmodule SnapshotFormat do
  # Batch validation also checks the declared ID grammar and duplicate IDs.
  def decode_status("pending"), do: {:ok, :pending}
  def decode_status("complete"), do: {:ok, :complete}
  def decode_status("failed"), do: {:ok, :failed}
  def decode_status("cancelled"), do: {:ok, :cancelled}
  def decode_status(_), do: {:error, :unknown_status}
end

# Use only a new predeclared path inside the disposable fixture directory.
result = File.write("fixtures/export-1.txt", "A|pending\n", [:exclusive])
IO.inspect(result) # :ok, or {:error, reason}; existing files are not overwritten
```

For a checked read, use a scoped handle and bound the requested bytes before decoding:

```elixir
defmodule SnapshotRead do
  def read_fixture(path) do
    case File.open(path, [:read, :binary], fn device ->
      case IO.binread(device, 65_537) do
        bytes when is_binary(bytes) and byte_size(bytes) <= 65_536 ->
          {:ok, bytes}
        bytes when is_binary(bytes) -> {:error, :too_large}
        :eof -> {:ok, ""}
        {:error, reason} -> {:error, {:read_failed, reason}}
      end
    end) do
      {:ok, result} -> result
      {:error, reason} -> {:error, {:open_failed, reason}}
    end
  end
end
```

The callback's handle is closed when the scoped operation finishes, including exceptions; use unchanged regular fixture files, not a live snapshot. Call the fixed status clauses through `SnapshotFormat`. Check File errors separately from malformed rows. A failed export may leave an incomplete new file; do not report it as a saved registry. Adopt an imported replacement map only after every row, status and duplicate check passes.

**Exercise:** A/B/C each finish exactly once; B has attempts0 and1 only. Cancel pending jobs, kill/observe owned active workers and mark canceled jobs without relaunching them. Import`A|pending`, rejectunknown status, duplicateA and blank record; an empty file meanszero records. A missing file is an I/O error, not empty success. Record actual export/reload results.

**Debugging:** retrying after a request timeout can duplicate a mutation if its outcome is unknown. Unlimited restarts turn deterministic failure into a busy loop. Never drop a cleanup-pending handle or treat ETS owner lifetime as file persistence.

## Milestone 7
### Test state, outcomes and lifecycle

Tests need independent expected results and exact job identities. Concurrent wall-clock completion order can vary; test the allowed outcome map and required ordering such as old-attempt DOWN before replacement launch. Do not sort away duplicate completion events.

```elixir
defmodule Checks do
  def expect(true, _name), do: :ok
  def expect(false, name), do: raise("check failed: #{name}")
end
Checks.expect(Fares.fare(12) == {:ok, 500}, "fare boundary")
Checks.expect(Fares.many([11, -1]) == {:error, :invalid_age}, "atomic fares")
Checks.expect(Worker.run("B") == {:ok, "B"}, "one controlled retry")
```

Run worker checks from a short-lived owned test session and preserve cleanup-pending diagnostics. Inject invalid commands, failed reads, canceled work and duplicate IDs. Test state before and after rejection, not only the returned error.

**Exercise:** build a regression log for registryA, duplicateA, missingB, stop, B's one retry and cancellation. Deliberately reuse a request token or allow a second retry; prove a correlation/attempt-count check detects it. Verify every owned worker's DOWN before reporting the test session clean.

**Debugging:** “all jobs returned” is weaker than “each admitted ID has one terminal record and all owned workers terminated.” Do not weaken that distinction when a timing-dependent failure appears.

## Milestone 8
### Local job-tracker capstone

Separate pure command/record validation, registry ownership, queue scheduling, worker attempts and file storage. Keep pending/running/terminal states explicit; running is transient and must not be blindly restored as an active PID after restart. Admit unique IDs, at most two active attempts, maximum one retry, fixed deadlines and no distributed networking.

```elixir
defmodule JobTransitions do
  # Pure transition: only the current running attempt may commit once.
  def commit_terminal(jobs, id, token, result) do
    case Map.fetch(jobs, id) do
      {:ok, %{status: :running, token: ^token} = job} ->
        {:ok, Map.put(jobs, id, Map.merge(job, %{status: :complete, result: result}))}
      {:ok, _other_state_or_token} -> {:error, :invalid_or_stale_transition}
      :error -> {:error, :unknown_job}
    end
  end
end
```

The helper verifies the current attempt token itself; also verify the sending worker PID at the receive boundary before calling it. Add failed/cancelled transitions rather than mapping every result to complete. The coordinator monitors its owner and workers, accepts cancellation explicitly and waits for DOWN before freeing a worker slot. A bounded session/message policy prevents abandoned registries living forever. A production OTP supervisor is optional enrichment; if used, give it a finite restart intensity and avoid linking controlled crashes to the learner shell.

**Exercise — capstone acceptance:** enqueueA,B,C; B fails once then succeeds, giving exactly one complete terminal record per ID and no more than two active workers. Reject duplicateA. Cancel a freshD while pending and a controlled active job while running; neither may complete twice or retry after cancellation. Export/reload accepted stable records, reject an invalid batch atomically and preserve the old map. Stop the coordinator and observe all owned DOWN messages; unresolved cleanup is a failed/pending check, not a pass.

**Debugging:** store current PID/reference/attempt identity with each running job; stale results must not complete a replacement attempt. Do not serialize PIDs as durable ownership, restart unknown running work automatically or claim exactly-once external effects. Submit original source, fixture grammar, outcome/attempt/lifecycle logs and the course rubric evidence. This teaches local concurrency foundations—not a production distributed queue or a provider certification.
