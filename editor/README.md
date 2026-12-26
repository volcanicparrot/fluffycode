# FluffyCode learner app and editor

The learner app serves the curriculum at the site root, with the full editor available separately as the Code Studio. The app includes course guides, lesson readings and practice, self-reported checkpoints and projects, local progress, and a mobile-friendly code sandbox. The editor package remains framework independent.

## Start here

Requirements: Node.js 22.12+ and npm. The optional local compiler service needs Python 3.10+ and Docker running **Linux containers**. Python service code uses only the standard library. No service, build script, or submission downloads a compiler automatically.

From the repository root in PowerShell:

```powershell
Set-Location editor
npm ci --ignore-scripts
npm run dev
```

Open `http://127.0.0.1:5173/learn.html` for the course app or `http://127.0.0.1:5173/` for Code Studio. JavaScript and HTML/CSS work without Docker in Studio.

For local compilers, open another terminal at the repository root:

```powershell
python -B -m editor.backend.server
```

Choose **Connect compiler** in the editor. This connects the API; it does not install Docker or runtime images. To deliberately prepare one runtime, for example Python:

```powershell
docker build -f editor/runtimes/Dockerfile --target python -t fluffycode/python:1 editor/runtimes
```

Build the `node` target for sandbox JavaScript/TypeScript, `gcc` for C/C++, and `native` for Bash/Fortran/MIT Scheme/Verilog. Other targets match their image names in the table below. You only need to build the languages you intend to use. Image builds require downloads and can be large; learner submissions never pull images, install packages, or access the network.

For a production bundle served locally by Python:

```powershell
Set-Location editor
npm run build
Set-Location ..
python -B -m editor.backend.server
```

Then open `http://127.0.0.1:8787/studio.html`. The Vite development and preview servers proxy `/api` to that service. `npm run preview` is also available inside `editor/` on port 4173. Serve the page over HTTP; opening an HTML file as a local file does not load an ESM application.

## Learner app

Production builds include `learn.html` and the existing editor `index.html`; the Pages workflow publishes these as `/` and `/studio.html`. The earlier UI prototype remains under `/prototype/`.

The app loads all 31 courses from the curriculum source data. Every course has eight milestones, lesson instructions and linked readings, practice examples, five checkpoint questions and a project brief/rubric. Progress, self-checks, notes, code drafts and JavaScript program input are stored in browser local storage and do not sync between devices.

The small lesson sandbox deliberately has fewer features than Code Studio: JavaScript runs in the isolated browser worker, HTML/CSS renders in the restricted preview, and Python supports a limited subset (assignments, arithmetic, `print(...)` and simple f-strings). TypeScript and other languages have lessons and editable drafts but no public-site runtime. Course checks, checkpoints and project completion are self-reported; learner code is not automatically graded. Other toolchains require a local environment.

## Included behavior

- Monaco editor with locally bundled workers, syntax highlighting, indentation, bracket matching, find/replace, multi-cursor editing, command palette, undo/redo, snippets and completion suggestions.
- Live TypeScript/JavaScript syntax and semantic diagnostics, symbol completion, signatures and quick fixes. CSS/JSON use Monaco's validators. HTML has completion and hover; it is not an HTML validator.
- All **31 language choices come from `curriculum/data/catalog.json`**, with explicit editor profiles and starters in `src/languages.ts`. Unsupported Monaco grammars receive lightweight custom tokenizers rather than being mislabeled as another language. These tokenizers and snippets do not replace a semantic language server.
- Project files, tabs, explicit program entry, per-file cursor/view state, word wrap, resizable output panel, clickable Problems, input, compiler output, program output and HTML/CSS preview.
- Per-language browser persistence; JSON import/export; source download. Destructive reset/delete/import requires confirmation. A workspace is limited to 24 files, 128 KB per file, 512 KB source total and 16 KB input.
- Compiler jobs have an API boundary, two concurrent job slots, cancellation, stage-specific output, source snapshots, time limits, resource limits and explicit infrastructure failures. Older results never attach compiler markers to a changed workspace.

## Language support: honest boundaries

An image recipe and adapter are **implementation**, not evidence that the toolchain has been built and exercised. Check the running service for installed images. This machine did not have Docker available during authoring; the Docker adapters need real toolchain validation before a release.

All rows have editor highlighting and starter snippets. Full semantic autocomplete is currently bundled for JavaScript/TypeScript; other general-purpose languages have word suggestions/snippets until a language server is connected.

| Course | Pre-execution check | Execution | Docker image target |
|---|---|---|---|
| Python | AST syntax, no name/type analysis | Python 3.12 | `python` |
| JavaScript | Live browser diagnostics; Node syntax | Browser worker or Node 22 ES modules | `node` |
| TypeScript | Live strict browser diagnostics; strict tsc | Emitted JS in browser or Node 22 | `node` |
| C | GCC, C17 + warnings | Native executable | `gcc` |
| C++ | G++, C++20 + warnings | Native executable | `gcc` |
| Java | javac, JDK 21 | Class matching the entry filename; optional package | `java` |
| C# | .NET 8 build | Console application | `dotnet` |
| Go | go build | Entry directory's package | `go` |
| Rust | rustc, edition 2021 | Entry crate, standard library | `rust` |
| PHP | php -l on PHP files | CLI | `php` |
| Ruby | ruby -c on Ruby files | CLI | `ruby` |
| Kotlin | kotlinc, Kotlin 1.9.25/JDK 21 | JAR with main function | `kotlin` |
| Swift | swiftc, Swift 5.10 | Native executable | `swift` |
| Dart | Offline analyzer | Dart CLI | `dart` |
| Scala | scalac, Scala 3.3.5/JDK 21 | Object matching filename, main(args) | `scala` |
| Elixir | Code.string_to_quoted (parser only) | Selected script; OTP 26 | `elixir` |
| Erlang | erlc | Entry module's main/0 | `erlang` |
| Solidity | solc 0.8.30 compilation | **No EVM runner yet**; use Check | `solidity` |
| Bash | bash -n | Container shell | `native` |
| R | parse(file=...) | Rscript | `r` |
| MATLAB | **Adapter required** | Licensed MATLAB adapter required | — |
| Julia | **Separate static check not implemented** | Julia 1.10 | `julia` |
| Fortran | gfortran, Fortran 2008 | Native executable | `native` |
| Scheme | **Separate static check not implemented** | MIT/GNU Scheme | `native` |
| Haskell | GHC 9.6 | Native executable | `haskell` |
| HTML | Completion; **no validator** | Isolated HTML/CSS preview | — |
| CSS | Live property/value validation | Isolated HTML/CSS preview | — |
| SQL | **No static SQL checker** | Fresh PostgreSQL 16 database per run | `postgres` |
| MIT Beta/UASM | **BSim/UASM adapter required** | Not generic assembly | — |
| Wolfram Language | **Adapter required** | Licensed Wolfram adapter required | — |
| Verilog | Icarus Verilog, Verilog-2001 | vvp simulation | `native` |

MATLAB is not silently replaced by Octave, SQL is not replaced by SQLite, and Beta is not replaced by x86. Those substitutions would contradict the curriculum's toolchain contracts.

Browser JS/TS mode is a **single-file script** runtime. `console` output and `input()` / `readline()` / `prompt()` are available; input consumes the Program input lines. Await asynchronous work if it must complete before the run ends. Browser mode has no DOM or Node APIs. Use Sandbox for ES module imports, Node APIs or multi-file execution. The browser language service uses ES2022/WebWorker libraries; Node's standard-library typings are available to sandbox `tsc`, not to Monaco's live browser service. Therefore live diagnostics and sandbox diagnostics can differ.

Sandbox JavaScript is ESM by default; `.cjs` works for CommonJS. Sandbox TypeScript uses a service-owned ES module configuration and `package.json`, strict compilation and offline Node typings. Write relative imports using emitted `.js` paths (for example `import { greet } from './helper.js'`). External dependencies, custom build tools, Cargo/Gradle/Maven/NuGet/pub installs, terminals, package managers, language servers, debugging, git operations and lesson grading are outside this skeleton.

For HTML/CSS, all local CSS files are appended in file order, and the first HTML file is used. Scripts, links, base tags and meta HTTP directives are removed from the preview copy; CSP and an iframe with no sandbox permissions disable scripts, external resources, forms and popups. This preview is for self-contained markup/styles, not full web applications or asset resolution.

## Architecture and handoff

```text
src/editor.ts          Monaco controller; models, diagnostics, worker setup, extension API
src/languages.ts       Catalog-derived registry, file types, starter code, snippets
src/learn.ts           Curriculum learner app, routes, progress and lesson sandbox
src/learn.css          Mobile-first monochrome learner app skin
src/python-mini.ts     Constrained non-eval Python subset for lesson exercises
src/completions.ts     Offline keyword/builtin vocabulary and editable starter snippets
src/monaco-languages.ts  Curriculum-only grammar and language-service imports
src/workspace.ts       Versioned storage shape and file/import validation
src/types.ts           Editor/runtime contracts; RuntimeProvider extension boundary
src/browser-runner.ts  Opaque iframe + disposable JS worker; HTML/CSS preview
src/api.ts             Compiler session, submit/poll/cancel client
src/main.ts            Reference shell orchestration; replace when embedding
src/styles.css         Skin tokens and simple workbench layout
backend/contracts.py  Validated submissions, limits and source fingerprints
backend/runtimes.py    Language capabilities and trusted compiler/run argv
backend/runner.py      Docker isolation, time/output limits and diagnostic extraction
backend/server.py      Local API, jobs, authentication and built frontend serving
runtimes/              Explicit image recipes and trusted image helpers
scripts/build-workers.mjs  Serial worker bundling to keep the main build memory bounded
```

The skin team should start with `index.html` / `src/styles.css`. CSS custom properties prefixed `--fc-` cover the reference shell; Monaco's theme is configured independently via `monaco.editor.defineTheme` / `setTheme`. The controller also accepts `editorOptions`.

Both `npm run dev` and `npm run build` generate the workers into the ignored `public/editor-workers/` folder before starting Vite. This uses esbuild serially, avoids parsing the large TypeScript service in the main Rollup graph, and caches by tool/library version. Vite copies these local assets to `dist/editor-workers/`. When embedding in a different app, run that worker preparation step and serve `editor-workers/` below the app's base URL, or replace the worker factory with the host bundler's equivalent. Do not reference this package's `node_modules` from the browser.

To embed with another framework, retain `src/editor.ts`, `types.ts`, workers and runtime providers; mount the controller into a real element and dispose it on unmount. Importing the controller configures Monaco once for the whole application. It requires a Vite-compatible worker build, or equivalent worker wiring in your bundler.

```typescript
import { FluffyEditor, monaco } from './editor';
import { createWorkspace } from './languages';

const controller = new FluffyEditor(container, {
    onChange: () => saveDraft(controller.getFiles()),
    onProblemsChanged: diagnostics => updateProblems(diagnostics),
    editorOptions: { minimap: { enabled: false } },
});
controller.setWorkspace(createWorkspace('python'));
// On teardown: controller.dispose();
```

The callback functions above belong to the host app; the example is an integration outline. `controller.getModel(path)` exposes the exact versioned model for an LSP/diagnostic adapter. Match asynchronous responses to both the model URI and version before calling `setDiagnostics`; abort old work on edits/disposal. Use Monaco's native `registerCompletionItemProvider`, `registerHoverProvider`, `registerSignatureHelpProvider`, and code actions, or attach a compatible LSP client. Keep the LSP connection on a separate authenticated service; do not let a client choose arbitrary host processes.

`RuntimeProvider.execute(submission, signal)` is the provider contract for replacing Docker with a managed compilation worker. It must return the typed `RunResult`; an unavailable toolchain is never a fake success. The local `SandboxProvider` implements job polling and cancellation. A run uses the selected entry and a snapshot of all files/input, not whichever tab happens to be visible.

The existing `curriculum/checker` remains the authority for deterministic lesson checks and mastery gating. This editor service runs playground programs; a zero exit code must **not** unlock course progress. Integrate the authored task IDs/contracts with that checker through a server-side adapter when the app is ready. Do not expose the checker's credential to arbitrary learner code or use client-provided expected answers.

## Local API

The API is loopback-only and is intended for local development. It rejects unexpected Host/Origin values and cross-site requests, sends no CORS headers, and issues a random per-process bearer token to the same-origin app. The token is kept in client memory, not browser storage.

| Method | Route | Purpose |
|---|---|---|
| GET | `/api/session` | Get a local process session token |
| GET | `/api/capabilities` | Catalog capability map and currently installed images |
| POST | `/api/jobs` | Accept an immutable submission; return job ID/fingerprint |
| GET | `/api/jobs/{id}` | Poll running state or final result |
| DELETE | `/api/jobs/{id}` | Request cancellation |

All routes except session bootstrap require `Authorization: Bearer <token>`. A POST body:

```json
{
  "language": "python",
  "entry": "main.py",
  "files": [{ "path": "main.py", "content": "print('Hello, FluffyCode!')\n" }],
  "stdin": "",
  "action": "run"
}
```

`action` is `check` or `run`. Result statuses are `success`, `compile_error`, `runtime_error`, `unavailable`, `timeout`, `cancelled`, `output_limit`, and `resource_limit`. Compiler output and runtime output stay separate. Where a compiler's location format is recognized, results include clickable diagnostics; otherwise the full bounded compiler output remains visible. Successful parsing/compilation does not prove that a program is correct.

## Execution boundary

Learner programs never execute as host subprocesses. The service invokes only the Docker client with argv, stages a request-specific source copy, then compiles/runs in a non-root container with no network, read-only root filesystem, dropped capabilities, no-new-privileges, bounded CPU/memory/PIDs/files, and disposable writable tmpfs. The host bind mount is read-only and contains only that run's source. No Docker socket, host home directory or repository is mounted. Containers use `--pull=never` and `--rm`; cleanup releases the mount before deleting the host source copy.

Limits: two concurrent jobs, 60 seconds overall work, at most 30 seconds per compiler invocation, 5 seconds for program execution, 64 KB captured output per invocation, and 512–1024 MB memory depending on the toolchain. Cancellation kills the active Docker client and removes its container. A trusted lifetime process also ends containers after 90 seconds. The browser runner has a 5 second limit and a 64K character output limit; its worker is terminated by removing the owning opaque iframe. Its CSP blocks network connections and external scripts. These are local execution boundaries, not an internet-facing multi-tenant service.

Before public use, provision dedicated compilation workers with stronger tenant isolation, reviewed image digests/download checksums, an image lifecycle, server-side authentication/authorization, per-user quotas, an orphan-container reaper, and runtime-specific validation. Add a separate LSP provider for languages requiring semantic completion. Do not publish this loopback Python server or give a public web process direct Docker access.

## Build status and upstream references

`npm run build` performs TypeScript checking and emits the frontend. The lockfile pins the installed dependency graph; workers and editor assets are bundled locally rather than loaded from a CDN.

Run the HTTP, submission and process-limit regressions from the repository root:

```powershell
python -B -m unittest discover -s editor/backend/tests -v
```

After building, run `npm run verify:browser` inside `editor/`. It uses Node's built-in Chrome DevTools client against an installed Chrome browser, starts its own local compiler service, and checks actual execution, pre-execution errors, input, persistence, Stop, timeout/output limits, HTML/CSS preview and desktop/mobile layout. Set `CHROME_PATH` if Chrome is installed elsewhere. It downloads nothing, uses a separate temporary browser profile, and never attaches to your normal browser. Generated screenshots and `review/browser-results.json` record the checked build; temporary profiles are retained in the OS temp folder for diagnosis.

`.github/workflows/editor.yml` runs those checks on GitHub and separately builds the `python`, `node`, `gcc` and `native` images for real Docker regressions across Python, JavaScript, TypeScript, C, C++, Bash, Fortran, MIT Scheme and Verilog. To run that compiler subset locally after deliberately building those images:

```powershell
$env:FLUFFYCODE_EDITOR_DOCKER_TESTS = '1'
python -B -m unittest discover -s editor/backend/tests -p test_sandbox.py -v
```

Other runtime recipes still need their own execution validation. A passing editor build or browser check does not certify every compiler adapter.

- [Monaco ESM/Vite worker integration](https://github.com/microsoft/monaco-editor/blob/main/docs/integrate-esm.md)
- [Monaco API](https://microsoft.github.io/monaco-editor/docs.html)
- [Vite worker support](https://vite.dev/guide/features.html#web-workers)
- [Docker run options and isolation controls](https://docs.docker.com/reference/cli/docker/container/run/)
- [Curriculum checker boundary](../curriculum/checker/ARCHITECTURE.md)

## License

The original editor source and documentation are licensed under **CC BY-NC 4.0**. Commercial use requires separate written permission. Third-party dependencies remain under their own licenses. See the repository [LICENSE](../LICENSE).
