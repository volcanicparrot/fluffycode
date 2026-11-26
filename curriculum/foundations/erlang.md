# Erlang: original written foundations

**Original FluffyCode teaching**, accompanying the [Erlang course](<../courses/erlang.md>). The [linked Erlang/ETS overview](https://www.freecodecamp.org/news/an-overview-of-erlang-with-examples/) is supplemental, not a complete foundation or an MIT course. Its Erlang recursion examples and its separately labeled Elixir/IEx ETS examples must not be confused. No source lesson bodies or solutions are copied, and no videos are assigned.

**Target:** Erlang/OTP26+. No `erl`/`erlc` executable was confirmed in this workspace, so examples are syntax/semantic-reviewed but **runtime-unverified**. Nothing was installed. With an existing toolchain, compile an `.erl` file using `erlc`, load it in `erl`, and call `module:function(arguments)`. Keep the filename/module name aligned and export shell-facing functions. Consolidate teaching fragments into one module with each function defined once; clauses of the same name/arity belong together.

Processes below are unlinked, monitored and owned by finite local learning sessions. No distributed Erlang, network listeners, production durability claim or deliberately crashing linked shell process is required.

## Milestone 1
### Terms, single-assignment variables and arithmetic

Erlang values are terms: integers, floats, atoms, tuples, lists, maps and binaries are useful examples. Integers are arbitrary precision subject to memory limits; floats are approximate. Uppercase names are variables; lowercase names such as`pending` are atoms. `true` and `false` are atoms used as Boolean values. Erlang has no general “zero/empty string means false” rule.

```erlang
-module(beam_lessons).
-export([main/0]).
main() ->
    PriceCents = 750,
    Quantity = 3,
    Subtotal = PriceCents * Quantity,
    io:format("subtotal=~p total=~p~n", [Subtotal, Subtotal + 100]).
%% subtotal=2250 total=2350
```

A variable is single-assignment within its scope. `Quantity = Quantity + 1` is not a mutable increment; it attempts a match against an already-bound value and fails here. Use `NextQuantity = Quantity + 1`. The anonymous `_` discards a value without binding; `_Name` is still a real variable. `=` performs matching, `==` compares numerically (`1 == 1.0`), and `=:=` compares exactly (`1 =:= 1.0` isfalse).

Strings such as`"A"` are character lists; `<<"A">>` is a binary. Use binaries for external IDs in this course. Never convert arbitrary external text into new atoms: atoms have a finite VM-wide table and are not a disposable per-record storage type. Fixed literal atoms are appropriate for known result alternatives.

**Exercise:** implement the receipt with literal nonnegative quantities: `(750,3)` gives2250/2350, `(750,0)` gives0/100, `(1000,3)` gives3000/3100. Predict quantity4. Explain why exact integer cents are preferable to repeatedly rounded floating-point money.

**Debugging:** misspell an uppercase variable and inspect the unbound-variable error. Omitting the final period or putting a semicolon where a function ends is a syntax error, different from a wrong but compilable formula.

## Milestone 2
### Guards, clauses and terminating recursion

A function can have several clauses. Pattern/guard matching chooses a clause; semicolons separate clauses and a period ends the function. Guard expressions admit only a restricted set of operations. Use `andalso`/`orelse` for short-circuit Boolean logic, not truthiness assumptions.

```erlang
fare(Age) when is_integer(Age), Age >= 0, Age =< 120 ->
    if
        Age < 12 -> {ok, 200};
        Age < 65 -> {ok, 500};
        true -> {ok, 300}
    end;
fare(_) -> {error, invalid_age}.

fares([]) -> {ok, []};
fares([Age | Rest]) ->
    case fare(Age) of
        {ok, Amount} ->
            case fares(Rest) of
                {ok, Amounts} -> {ok, [Amount | Amounts]};
                Error -> Error
            end;
        Error -> Error
    end.
```

The empty-list case returns a successful empty list. Every recursive call receives a shorter finite input, so this computation terminates. `{ok,Value}` and `{error,Reason}` make failure an explicit result. The first invalid traveler returns an error instead of constructing a partial successful total.

**Exercise:** return fares and total: `[11,12,65]` gives`{ok,{[200,500,300],1000}}`; `[]` gives`{ok,{[],0}}`; `[11,-1]` and `[121]` give`{error,invalid_age}`. Check0,11,12,64,65,120 and a binary`<<"12">>` independently. A textual number is not automatically an integer.

**Misconceptions:** `=<` is Erlang's less-than-or-equal spelling. A recursive list function without `[]` is partial. A receive loop also needs a stop condition and finite timeout; recursion alone does not ensure a process will eventually stop.

## Milestone 3
### Modules, arity and returned values

`fare/1` and `fare/2` have different arities and can be different functions. `-export([fare/1])` permits an external module/shell call; unexported helpers remain internal. Public APIs should declare valid inputs and explicit failure behavior. Keep mathematical functions pure and output separate.

```erlang
c_to_f(C) when is_number(C) -> C * 9 / 5 + 32.
f_to_c(F) when is_number(F) -> (F - 32) * 5 / 9.
close(Expected, Actual) -> abs(Actual - Expected) =< 0.000001.

double_values(Values) -> lists:map(fun(N) -> N * 2 end, Values).
```

`/` returns floating-point division; `div` performs integer division. Parentheses protect the inverse formula. The guards above restrict these teaching helpers to finite numeric fixtures; add a fallback tagged-error clause if an exposed caller may provide invalid terms. Printing with`io:format` returns an output-operation result, not the numeric conversion itself.

Anonymous `fun` values allow functions to be passed to `lists:map`. Variables captured by the fun are values from its environment, not mutable global state. Calling a function twice with the same valid arguments should return the same result when it is pure.

**Exercise:** check0C→32F,100C→212F,-40C→-40F and a17.5C roundtrip within absolute tolerance0.000001. Add20C→68F. Write a separate display function and explain how it differs from the conversion contract.

**Debugging:** replacing `/` with`div` or removing `(F - 32)` grouping must cause a known test to fail. Changing expected values to match a wrong implementation is not debugging. For numeric assertions distinguish approximate comparison from exact term equality.

## Milestone 4
### Immutable lists, maps and binary data

Lists are linked structures; `[Head | Tail]` decomposes them, prepending is inexpensive, and repeated append can be costly. Maps associate keys with values. Updating a map returns a new term; another variable holding the old map still sees its old value.

```erlang
frequencies(Tokens) ->
    Counts = lists:foldl(fun(Token, Acc) ->
        maps:update_with(Token, fun(N) -> N + 1 end, 1, Acc)
    end, #{}, Tokens),
    lists:sort(maps:to_list(Counts)).

%% frequencies([<<"code">>, <<"learn">>, <<"code">>])
%% => [{<<"code">>,2},{<<"learn">>,1}]
```

`foldl` starts with an explicit accumulator. `maps:update_with/4` handles existing and absent keys. Sorting the unique key/count tuples makes the report order explicit; a map's current iteration order is not a sorted-output promise. `maps:find(Key,Map)` returns`{ok,Value}` or`error`, distinguishing absence from a valid stored value.

```erlang
binary_demo() ->
    Id = <<"A">>,
    {byte_size(Id), binary_to_list(Id), maps:find(Id, #{Id => pending})}.
%% {1,"A",{ok,pending}}
```

`binary_to_list` produces byte values here, not new atoms. A binary's byte count is not automatically a count of human-visible Unicode characters. The project limits tokens/IDs to a declared ASCII grammar, avoiding an unstated Unicode tokenizer requirement.

**Exercise:** for lowercase ASCII binary tokens return sorted counts,total,unique. `[code,learn,code]` givescode2/learn1,total3,unique2; `[]` givesempty counts,0,0. Preserve input. Check a repeated-key case and an absent lookup.

**Debugging:** plain map construction can overwrite a duplicate instead of count it. A charlist`"code"` and binary`<<"code">>` are different keys. Do not “fix” this by creating atoms from every incoming word.

## Milestone 5
### Message-based registry ownership

A process owns a map and accepts messages; callers cannot directly mutate its heap. Monitor the caller/owner and the registry rather than linking a deliberate failure to the shell. References correlate requests and replies; a timed-out mutation has an unknown outcome until reconciled, not permission for an unbounded blind retry.

```erlang
start_registry() ->
    Owner = self(),
    spawn_monitor(fun() ->
        OwnerRef = erlang:monitor(process, Owner),
        registry_loop(#{}, Owner, OwnerRef, 100)
    end).

registry_loop(_State, _Owner, _OwnerRef, 0) -> ok;
registry_loop(State, Owner, OwnerRef, Remaining) ->
    receive
        {request, Owner, Token, {add, Id}} when is_reference(Token) ->
            {Reply, Next} = case is_binary(Id) andalso byte_size(Id) > 0
                                      andalso byte_size(Id) =< 32 of
                false -> {{error, invalid_id}, State};
                true -> case maps:is_key(Id, State) of
                    true -> {{error, duplicate}, State};
                    false -> {{ok, Id}, maps:put(Id, pending, State)}
                end
            end,
            Owner ! {Token, self(), Reply},
            registry_loop(Next, Owner, OwnerRef, Remaining - 1);
        {request, Owner, Token, {get, Id}} when is_reference(Token) ->
            Owner ! {Token, self(), maps:find(Id, State)},
            registry_loop(State, Owner, OwnerRef, Remaining - 1);
        {request, Owner, Token, stop} when is_reference(Token) ->
            Owner ! {Token, self(), stopped}, ok;
        {'DOWN', OwnerRef, process, Owner, _Reason} -> ok;
        _Unknown -> registry_loop(State, Owner, OwnerRef, Remaining - 1)
    after 30000 -> ok
    end.
```

`Owner` and`OwnerRef` are already bound in these patterns and must match. This is a finite session:100 messages or30 seconds idle. Initial IDs are nonempty binaries of at most32 bytes; chapter six refines this into the persisted ASCII grammar with `valid_id/1`. A request can be sent using a new `Token=make_ref()` and matched as`{Token,Pid,Reply}` with a1000ms timeout. Also handle the registry monitor's DOWN. Do not reuse a token or accidentally consume another request's response.

**Exercise:** start one registry; addA, getA→`{ok,pending}`, reject duplicateA, get absentB→`error`. Add a validated pending→complete command and reject repeated completion with state unchanged. Send stop and observe its monitor DOWN within1000ms. If still running, send unlinked `exit(Pid,kill)` and wait with another finite deadline; retain handles/report cleanup-pending if termination is still unobserved. Never declare shutdown complete just because stop was sent.

**Debugging:** `spawn_link` can propagate a controlled crash to its caller. Missing owner monitoring or stop/idle bounds can leak a registry. Unknown messages must not become accepted state updates.

## Milestone 6
### Monitored attempts, cancellation and local persistence

A monitor produces a DOWN message when the worker terminates. Sending a result and terminating are different events. Retry only after the old attempt's termination is observed; use a fresh reference and maximum one retry. Tiny workers below have no external side effects.

```erlang
worker_attempt(Id, Number) ->
    Owner = self(), Token = make_ref(),
    {Pid, Monitor} = spawn_monitor(fun() ->
        case {Id, Number} of
            {<<"B">>, 0} -> exit(simulated_failure);
            _ -> Owner ! {Token, self(), {ok, Id}}
        end
    end),
    Outcome = receive
        {Token, Pid, Result} -> {reply, Result};
        {'DOWN', Monitor, process, Pid, Reason} -> {down, Reason}
    after 200 -> timeout
    end,
    finish_attempt(Outcome, Pid, Monitor, Token).

finish_attempt({down, Reason}, _Pid, _Monitor, _Token) -> {error, Reason};
finish_attempt(Outcome, Pid, Monitor, Token) ->
    exit(Pid, kill),
    receive
        {'DOWN', Monitor, process, Pid, _Reason} ->
            receive {Token, Pid, _Late} -> ok after 0 -> ok end,
            case Outcome of
                {reply, Result} -> Result;
                timeout -> {error, timeout}
            end
    after 1000 -> {cleanup_pending, Pid, Monitor, Token}
    end.

run_job(Id) ->
    case worker_attempt(Id, 0) of
        {error, simulated_failure} -> worker_attempt(Id, 1);
        {error, timeout} -> worker_attempt(Id, 1);
        Other -> Other
    end.
```

A consumed DOWN must not be awaited twice. Happy/timeout paths observe DOWN and drain the single possible late reply before returning. Cleanup-pending is **not retryable**: the owner retains handles, observes termination and aborts if cleanup remains unresolved. For a two-worker queue, keep a slot occupied until DOWN; a retry must not create a third unowned attempt. Cancellation first marks the job canceled, kills its owned active worker, observes DOWN and suppresses retry/stale completion. This is at-most-once recorded completion, not proof of exactly-once external effects.

Persist stable records with grammar`ID|STATUS`, ASCII IDs1–32 letters/digits/hyphens, fixed statuses`pending`, `complete`, `failed`, `cancelled`. Validate before atom/status construction:

```erlang
valid_id(Id) when is_binary(Id), byte_size(Id) >= 1, byte_size(Id) =< 32 ->
    lists:all(fun(C) ->
        (C >= $A andalso C =< $Z) orelse
        (C >= $a andalso C =< $z) orelse
        (C >= $0 andalso C =< $9) orelse C =:= $-
    end, binary_to_list(Id));
valid_id(_) -> false.

status(<<"pending">>) -> {ok, pending};
status(<<"complete">>) -> {ok, complete};
status(<<"failed">>) -> {ok, failed};
status(<<"cancelled">>) -> {ok, cancelled};
status(_) -> {error, unknown_status}.

read_fixture(Path) ->
    case file:open(Path, [read, binary]) of
        {ok, Handle} ->
            try
                case file:read(Handle, 65537) of
                    {ok, Data} when byte_size(Data) =< 65536 -> {ok, Data};
                    {ok, _TooLarge} -> {error, too_large};
                    eof -> {ok, <<>>};
                    {error, ReadReason} -> {error, {read_failed, ReadReason}}
                end
            after file:close(Handle)
            end;
        {error, OpenReason} -> {error, {open_failed, OpenReason}}
    end.
```

Use unchanged regular fixture files; this is not an atomic live snapshot. The handle is closed even if the read body raises; a fuller operational wrapper should also report close failures. Export only to a new predeclared fixture path with`file:write_file(Path,Data,[exclusive])` and inspect its result. Existing files must not be truncated. Failed output may leave an incomplete new file, never a successful saved registry. Decode every row and reject duplicates before adopting a replacement map; empty file iszero records, blank record isinvalid.

**Exercise:** A/B/C each have one final success; B attempts0 and1 only. Cancel pendingD and a gated active worker without relaunching them. Import`A|pending`, rejectunknown status/duplicateA/blank row and distinguish missing-file error from empty success. Check actual export/reload.

**Debugging:** do not use `binary_to_atom`, `list_to_atom`, unrestricted term evaluation or unlimited receive/restart loops on external data. A stale reply must not complete a new attempt merely because the job ID matches.

## Milestone 7
### Assertions about outcomes and lifecycle

Tests compare independent expectations with observations. A process launch or a printed success label is not proof that all owned workers stopped. Match job IDs and required happens-before relationships; concurrent completion order can vary.

```erlang
expect(Label, Expected, Actual) ->
    case Actual =:= Expected of
        true -> io:format("~p: PASS~n", [Label]);
        false -> erlang:error({check_failed, Label, Expected, Actual})
    end.

checks() ->
    expect(fare_boundary, {ok, 500}, fare(12)),
    expect(invalid_age, {error, invalid_age}, fares([11, -1])),
    expect(one_retry, {ok, <<"B">>}, run_job(<<"B">>)).
```

Run these checks in an owned short-lived test session, not a linked process deliberately crashing the shell. Record cleanup-pending separately. State comparison before/after rejection, finite receive bounds, attempt counts and monitor evidence should accompany numerical checks.

**Exercise:** test registryA/duplicateA/missingB/stop, B's controlled retry and cancellation. Deliberately permit attempt2 or reuse a token; the attempt/correlation check must fail. Verify every active worker's DOWN before labeling the session clean. Add empty token-list and malformed persisted-status checks.

**Debugging:** sorting an event list can hide duplicate terminal events or an illegal replacement launch before old DOWN. Compare declared outcome counts and causal constraints, not just a superficially sorted log.

## Milestone 8
### Local queue-simulator capstone

Separate command validation, registry state, queue scheduling, attempt lifecycle and checked file storage. Admit unique binary IDs, bound active workers to two and retries to one. Record current PID/monitor/reference/attempt identity with each running job. Running is transient; do not restore serialized PIDs as live ownership after loading a snapshot.

```erlang
commit_terminal(Id, Token, Result, Jobs) ->
    case maps:find(Id, Jobs) of
        {ok, #{status := running, token := Token} = Job} ->
            NextJob = Job#{status => complete, result => Result},
            {ok, maps:put(Id, NextJob, Jobs)};
        {ok, _OtherStateOrToken} -> {error, invalid_or_stale_transition};
        error -> {error, unknown_job}
    end.
```

The bound token verifies current attempt identity. Also check the sending worker PID at the receive boundary. Add explicit failed/cancelled outcomes instead of calling every terminal result complete. The coordinator monitors its owner and workers, accepts stop/cancel commands and observes DOWN before freeing slots. For deterministic active-cancel testing, gate a worker behind a token-correlated continue message with a finite200ms deadline; cancel it before releasing the gate.

**Exercise — capstone:** enqueueA,B,C; B fails once then succeeds; record exactly one complete outcome per ID, attempts≤2 and active workers≤2. Reject duplicateA. Cancel pendingD and a gated running job; neither retries or produces a later accepted completion. Export/reload validated stable states and reject an invalid batch atomically, preserving the old map. Stop and observe all owned DOWN messages. Unresolved cleanup is pending/failure, not a pass.

**Debugging:** a result arriving after cancel or from an obsolete token must be rejected. Never claim exactly-once external effects, blindly restart unknown running work or infer durability from ETS process ownership. Submit original module source, fixture grammar, expected/outcome/attempt/lifecycle logs and the course rubric evidence. This is a local concurrency foundation—not a production distributed queue or provider certification.
