"""Trusted compiler commands. Learner text is never interpolated into shell commands."""

import json
import re
from dataclasses import dataclass
from pathlib import PurePosixPath


@dataclass(frozen=True)
class Runtime:
    image: str | None
    check: bool
    run: bool
    note: str
    memory: int = 512


def image(name):
    return f"fluffycode/{name}:1"


RUNTIMES = {
    "python": Runtime(image("python"), True, True, "Python 3.12. AST syntax checks, not name/type analysis."),
    "javascript": Runtime(image("node"), True, True, "Node.js 22. Syntax checks; standard library only."),
    "typescript": Runtime(image("node"), True, True, "Strict TypeScript 5.9; ES modules on Node.js 22. Use .js extensions in relative imports."),
    "c": Runtime(image("gcc"), True, True, "GCC: C17, warnings enabled; compile all .c files."),
    "cpp": Runtime(image("gcc"), True, True, "G++: C++20, warnings enabled; compile all .cpp files."),
    "java": Runtime(image("java"), True, True, "JDK 21. Public class must match its filename; packages are supported.", 1024),
    "csharp": Runtime(image("dotnet"), True, True, ".NET 8 console application. No NuGet restore from the network.", 1024),
    "go": Runtime(image("go"), True, True, "Go 1.22. Standard library; files in the entry directory form one package."),
    "rust": Runtime(image("rust"), True, True, "Rust 2021 edition, rustc entry crate. Cargo/external crates need a separate adapter."),
    "php": Runtime(image("php"), True, True, "PHP 8 CLI. Lint all PHP source files."),
    "ruby": Runtime(image("ruby"), True, True, "Ruby 3.3 CLI; ruby -c syntax checks."),
    "kotlin": Runtime(image("kotlin"), True, True, "Kotlin 1.9.25/JDK 21. Console main function, no Gradle dependency downloads.", 1024),
    "swift": Runtime(image("swift"), True, True, "Swift 5.10 CLI. Compile all .swift files.", 1024),
    "dart": Runtime(image("dart"), True, True, "Dart 3 CLI. Offline analysis; no pub dependency downloads."),
    "scala": Runtime(image("scala"), True, True, "Scala 3.3.5/JDK 21. Entry object must match the filename and export main(args).", 1024),
    "elixir": Runtime(image("elixir"), True, True, "Elixir 1.16/OTP 26. Parser checks; run the selected .exs script.", 768),
    "erlang": Runtime(image("erlang"), True, True, "Erlang/OTP 26. Entry module must export main/0.", 768),
    "solidity": Runtime(image("solidity"), True, False, "Solidity 0.8.30 compilation only. EVM execution is not implemented."),
    "bash": Runtime(image("native"), True, True, "Bash 5 inside the container. No host shell access."),
    "r": Runtime(image("r"), True, True, "R 4.4. Parse checks; Rscript execution."),
    "matlab": Runtime(None, False, False, "Licensed MATLAB runtime adapter required. GNU Octave is not substituted."),
    "julia": Runtime(image("julia"), False, True, "Julia 1.10 CLI. Separate syntax-only adapter is not implemented."),
    "fortran": Runtime(image("native"), True, True, "gfortran, Fortran 2008. Compile all .f90 files."),
    "scheme": Runtime(image("native"), False, True, "MIT/GNU Scheme. Separate static checking is not implemented."),
    "haskell": Runtime(image("haskell"), True, True, "GHC 9.6; entry module must export main. Standard packages only.", 768),
    "html": Runtime(None, False, False, "Use the isolated HTML/CSS browser preview."),
    "css": Runtime(None, False, False, "Use live CSS diagnostics and the HTML/CSS browser preview."),
    "sql": Runtime(image("postgres"), False, True, "PostgreSQL 16. Each run starts a disposable local database. No static SQL checker."),
    "beta-assembly": Runtime(None, False, False, "MIT BSim/UASM adapter required; generic assembly is not compatible."),
    "mathematica": Runtime(None, False, False, "Licensed Wolfram Language runtime adapter required."),
    "verilog": Runtime(image("native"), True, True, "Icarus Verilog, IEEE 1364-2001. Compile .v files; run simulation with vvp."),
}


ENTRY_SUFFIXES = {
    "python": (".py",), "javascript": (".js", ".mjs", ".cjs"), "typescript": (".ts",),
    "c": (".c",), "cpp": (".cpp",), "java": (".java",), "csharp": (".cs",),
    "go": (".go",), "rust": (".rs",), "php": (".php",), "ruby": (".rb",),
    "kotlin": (".kt",), "swift": (".swift",), "dart": (".dart",), "scala": (".scala",),
    "elixir": (".exs", ".ex"), "erlang": (".erl",), "solidity": (".sol",), "bash": (".sh",),
    "r": (".r",), "julia": (".jl",), "fortran": (".f90",), "scheme": (".scm",),
    "haskell": (".hs",), "sql": (".sql",), "verilog": (".v",),
}


def commands(submission):
    """Return argv-based stages. Only trusted literals, validated paths and identifiers are used."""
    language, entry = submission.language, submission.entry
    source = lambda suffix: [path for path in submission.files if path.endswith(suffix)]
    build = ".fluffycode/build"
    metadata = {}
    checks, run = [], None
    if language == "python":
        checks = [["python3", "-c", "import ast,sys,pathlib; [(ast.parse(pathlib.Path(p).read_text(encoding='utf-8'),filename=p)) for p in sys.argv[1:]]", *source(".py")]]
        run = ["python3", "-u", "-B", entry]
    elif language == "javascript":
        checks = [["node", "--check", path] for path in submission.files if path.endswith((".js", ".mjs", ".cjs"))]
        metadata["package.json"] = '{"type":"module"}\n' if "package.json" not in submission.files else submission.files["package.json"]
        run = ["node", "--unhandled-rejections=strict", entry]
    elif language == "typescript":
        metadata["package.json"] = '{"type":"module"}\n'
        metadata[".fluffycode/tsconfig.json"] = json.dumps({"compilerOptions": {
            "target": "ES2022", "module": "NodeNext", "moduleResolution": "NodeNext", "strict": True,
            "rootDir": "/workspace", "outDir": "/workspace/" + build, "noEmitOnError": True,
            "types": ["node"], "typeRoots": ["/opt/types/node_modules/@types"], "skipLibCheck": True,
        }, "files": ["/workspace/" + path for path in source(".ts")]})
        checks = [["tsc", "--project", ".fluffycode/tsconfig.json", "--pretty", "false"]]
        run = ["node", build + "/" + str(PurePosixPath(entry).with_suffix(".js"))]
    elif language in ("c", "cpp"):
        compiler, standard, suffix = ("gcc", "-std=c17", ".c") if language == "c" else ("g++", "-std=c++20", ".cpp")
        checks = [[compiler, standard, "-Wall", "-Wextra", "-pedantic", *source(suffix), "-o", build + "/program", "-lm"]]
        run = ["./" + build + "/program"]
    elif language == "java":
        checks = [["javac", "-J-Xmx384m", "-encoding", "UTF-8", "-Xlint:all", "-d", build, *source(".java")]]
        package = re.search(r"^\s*package\s+([A-Za-z_]\w*(?:\.[A-Za-z_]\w*)*)\s*;", submission.files[entry], re.M)
        class_name = PurePosixPath(entry).stem
        if package:
            class_name = package[1] + "." + class_name
        run = ["java", "-Xmx256m", "-XX:ActiveProcessorCount=1", "-cp", build, class_name]
    elif language == "csharp":
        metadata[".fluffycode/App.csproj"] = '<Project Sdk="Microsoft.NET.Sdk"><PropertyGroup><OutputType>Exe</OutputType><TargetFramework>net8.0</TargetFramework><EnableDefaultCompileItems>false</EnableDefaultCompileItems><ImplicitUsings>enable</ImplicitUsings><Nullable>enable</Nullable></PropertyGroup><ItemGroup><Compile Include="/workspace/**/*.cs" Exclude="/workspace/.fluffycode/**" /></ItemGroup></Project>'
        checks = [["dotnet", "build", ".fluffycode/App.csproj", "--nologo", "--verbosity", "quiet", "--configfile", "/opt/NuGet.Config", "-o", build]]
        run = ["dotnet", build + "/App.dll"]
    elif language == "go":
        directory = str(PurePosixPath(entry).parent)
        checks = [["go", "build", "-o", build + "/program", "./" + directory]]
        run = ["./" + build + "/program"]
    elif language == "rust":
        checks = [["rustc", "--edition=2021", "--error-format=short", entry, "-o", build + "/program"]]
        run = ["./" + build + "/program"]
    elif language == "php":
        checks = [["php", "-l", path] for path in source(".php")]
        run = ["php", entry]
    elif language == "ruby":
        checks = [["ruby", "-c", path] for path in source(".rb")]
        run = ["ruby", entry]
    elif language == "swift":
        checks = [["swiftc", *source(".swift"), "-o", build + "/program"]]
        run = ["./" + build + "/program"]
    elif language == "kotlin":
        checks = [["kotlinc", "-J-Xmx384m", *source(".kt"), "-include-runtime", "-d", build + "/program.jar"]]
        run = ["java", "-Xmx256m", "-XX:ActiveProcessorCount=1", "-jar", build + "/program.jar"]
    elif language == "scala":
        checks = [["scalac", "-J-Xmx384m", "-d", build, *source(".scala")]]
        package = re.search(r"^\s*package\s+([A-Za-z_]\w*(?:\.[A-Za-z_]\w*)*)", submission.files[entry], re.M)
        main = (package[1] + "." if package else "") + PurePosixPath(entry).stem
        run = ["java", "-Xmx256m", "-XX:ActiveProcessorCount=1", "-cp", build + ":/opt/scala/lib/*", main]
    elif language == "dart":
        checks = [["dart", "analyze", "--fatal-infos", "."]]
        run = ["dart", "run", entry]
    elif language == "elixir":
        checks = [["elixir", "--erl", "+S 1:1 +A 1", "-e", "Enum.each(System.argv(), fn p -> case Code.string_to_quoted(File.read!(p), file: p) do {:ok, _} -> :ok; {:error, e} -> IO.inspect(e); System.halt(1) end end)", "--", *[p for p in submission.files if p.endswith((".ex", ".exs"))]]]
        run = ["elixir", "--erl", "+S 1:1 +A 1", entry]
    elif language == "erlang":
        checks = [["erlc", "-o", build, *source(".erl")]]
        run = ["erl", "+S", "1:1", "+A", "1", "-noshell", "-pa", build, "-s", PurePosixPath(entry).stem, "main", "-s", "init", "stop"]
    elif language == "solidity":
        checks = [["solcjs", "--bin", "--abi", "-o", build, *source(".sol")]]
    elif language == "bash":
        checks = [["bash", "-n", path] for path in source(".sh")]
        run = ["bash", "--noprofile", "--norc", entry]
    elif language == "r":
        checks = [["Rscript", "--vanilla", "-e", "invisible(lapply(commandArgs(TRUE), function(p) parse(file=p)))", *[p for p in submission.files if p.lower().endswith(".r")]]]
        run = ["Rscript", "--vanilla", entry]
    elif language == "julia":
        run = ["julia", "--startup-file=no", "--history-file=no", entry]
    elif language == "fortran":
        checks = [["gfortran", "-std=f2008", "-Wall", "-Wextra", "-fcheck=all", *source(".f90"), "-o", build + "/program"]]
        run = ["./" + build + "/program"]
    elif language == "scheme":
        run = ["mit-scheme", "--quiet", "--batch-mode", "--load", entry]
    elif language == "haskell":
        checks = [["ghc", "-Wall", "-outputdir", build, entry, "-o", build + "/program"]]
        run = ["./" + build + "/program"]
    elif language == "sql":
        run = ["/opt/fluffycode/postgres-run.sh", entry]
    elif language == "verilog":
        checks = [["iverilog", "-g2001", "-Wall", "-o", build + "/simulation", *source(".v")]]
        run = ["vvp", build + "/simulation"]
    return checks, run, metadata
