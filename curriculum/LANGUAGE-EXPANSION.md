# Recommended language additions

Prioritize the depth and executable feedback of the current courses before promoting more catalog entries. These are recommendations, not newly verified or runnable courses.

| Priority | Candidate | What it adds | Admission work |
|---|---|---|---|
| 1 | Lua | Small scripting language, tables, lexical closures and explicit module ownership; useful game-scripting foundation | Review Lua 5.4 written manual/tutorial coverage; define table/length pitfalls and sandbox adapter |
| 1 | OCaml | Algebraic data types, exhaustive patterns, type inference and module boundaries with explicit effects | Review current OCaml 5 written material and toolchain; add result-based parser/interpreter exercises |
| 2 | Luau | Gradual typing and Roblox-oriented scripting; related to Lua with distinct semantics and tooling | Create its own profile and checker; do not relabel Lua 5.4 or require Roblox accounts for foundations |
| 2 | PowerShell | Windows automation with object pipelines and structured error behavior | Teach cmdlet parameter binding, quoting and nonterminating errors; confine all filesystem tasks to fixtures |
| 3 | Zig | Explicit allocators, resource ownership, error unions and low-level data layout | Pin the language version; review current documentation and build a compiler/memory-checking adapter |
| 3 | RISC-V assembly | An additional concrete ISA with clear register/memory/control-flow reasoning | Specify ISA subset, simulator and ABI; do not reuse Beta/x86 answers as compatible |

Perl and x86-64 assembly are already source-unverified candidates in the inventory ledger and remain useful specialist choices. They should not displace work on beginner feedback and assessment coverage.

Every admission requires original syntax explanations, an explicit prerequisite bridge, current written sources with reuse metadata, normal/boundary/rejection projects, a tested compiler/simulator adapter, accepted alternative implementations, and known faulty implementations that the tests reject. A language name, installation command, or external link alone is insufficient.
