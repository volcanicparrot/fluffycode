import catalog from '../../curriculum/data/catalog.json';
import type { SourceFile, Workspace } from './types';

interface Profile {
    monaco: string;
    entry: string;
    source: string;
    intelligence: string;
    snippets?: Record<string, string>;
}

const basic = 'Highlighting, word suggestions and starter snippets. Use Check for compiler diagnostics; semantic completion needs a language-server adapter.';
const profiles: Record<string, Profile> = {
    python: { monaco: 'python', entry: 'main.py', source: 'name = "FluffyCode"\nprint(f"Hello, {name}!")\n', intelligence: 'Python snippets and word suggestions. Sandbox checks parse syntax; they do not resolve names or types.', snippets: { print: 'print(${1:"Hello, FluffyCode!"})', for: 'for ${1:item} in ${2:items}:\n\t${0:print(item)}', def: 'def ${1:greet}(${2:name}):\n\t${0:return f"Hello, {name}!"}', if: 'if ${1:condition}:\n\t${0:pass}', input: '${1:name} = input(${2:"Your name: "})', class: 'class ${1:Example}:\n\tdef __init__(self, ${2:value}):\n\t\tself.${2:value} = ${2:value}' } },
    javascript: { monaco: 'javascript', entry: 'main.js', source: 'const name = "FluffyCode";\nconsole.log(`Hello, ${name}!`);\n', intelligence: 'Live JavaScript syntax/type diagnostics, symbol completion, hover, signatures and quick fixes. Browser runtime APIs; use Sandbox for Node.js.', snippets: { log: 'console.log(${1:value});', function: 'function ${1:greet}(${2:name}) {\n\treturn "Hello, " + ${2:name} + "!";\n\t${0}\n}', for: 'for (const ${1:item} of ${2:items}) {\n\t${0:console.log(item);}\n}' } },
    typescript: { monaco: 'typescript', entry: 'main.ts', source: 'const greet = (name: string): string => `Hello, ${name}!`;\nconsole.log(greet("FluffyCode"));\n', intelligence: 'Live strict TypeScript diagnostics, symbol completion, hover, signatures and quick fixes. Browser runtime APIs; use Sandbox for Node.js.', snippets: { log: 'console.log(${1:value});', interface: 'interface ${1:Example} {\n\t${2:name}: ${3:string};\n}', function: 'function ${1:greet}(${2:name}: ${3:string}): ${4:string} {\n\treturn "Hello, " + ${2:name} + "!";\n\t${0}\n}' } },
    c: { monaco: 'c', entry: 'main.c', source: '#include <stdio.h>\n\nint main(void) {\n    puts("Hello, FluffyCode!");\n    return 0;\n}\n', intelligence: basic },
    cpp: { monaco: 'cpp', entry: 'main.cpp', source: '#include <iostream>\n\nint main() {\n    std::cout << "Hello, FluffyCode!\\n";\n    return 0;\n}\n', intelligence: basic },
    java: { monaco: 'java', entry: 'Main.java', source: 'public class Main {\n    public static void main(String[] args) {\n        System.out.println("Hello, FluffyCode!");\n    }\n}\n', intelligence: basic },
    csharp: { monaco: 'csharp', entry: 'Program.cs', source: 'using System;\n\nConsole.WriteLine("Hello, FluffyCode!");\n', intelligence: basic },
    go: { monaco: 'go', entry: 'main.go', source: 'package main\n\nimport "fmt"\n\nfunc main() {\n    fmt.Println("Hello, FluffyCode!")\n}\n', intelligence: basic },
    rust: { monaco: 'rust', entry: 'main.rs', source: 'fn main() {\n    println!("Hello, FluffyCode!");\n}\n', intelligence: basic },
    php: { monaco: 'php', entry: 'main.php', source: '<?php\n$name = "FluffyCode";\necho "Hello, {$name}!\\n";\n', intelligence: basic },
    ruby: { monaco: 'ruby', entry: 'main.rb', source: 'name = "FluffyCode"\nputs "Hello, #{name}!"\n', intelligence: basic },
    kotlin: { monaco: 'kotlin', entry: 'Main.kt', source: 'fun main() {\n    println("Hello, FluffyCode!")\n}\n', intelligence: basic },
    swift: { monaco: 'swift', entry: 'main.swift', source: 'let name = "FluffyCode"\nprint("Hello, \\(name)!")\n', intelligence: basic },
    dart: { monaco: 'dart', entry: 'main.dart', source: 'void main() {\n  print("Hello, FluffyCode!");\n}\n', intelligence: basic },
    scala: { monaco: 'scala', entry: 'Main.scala', source: 'object Main {\n  def main(args: Array[String]): Unit = {\n    println("Hello, FluffyCode!")\n  }\n}\n', intelligence: basic },
    elixir: { monaco: 'elixir', entry: 'main.exs', source: 'name = "FluffyCode"\nIO.puts("Hello, #{name}!")\n', intelligence: basic },
    erlang: { monaco: 'erlang', entry: 'main.erl', source: '-module(main).\n-export([main/0]).\n\nmain() ->\n    io:format("Hello, FluffyCode!~n").\n', intelligence: basic },
    solidity: { monaco: 'sol', entry: 'Main.sol', source: '// SPDX-License-Identifier: MIT\npragma solidity ^0.8.20;\n\ncontract Greeting {\n    function greet() public pure returns (string memory) {\n        return "Hello, FluffyCode!";\n    }\n}\n', intelligence: 'Snippets and highlighting; sandbox compiles Solidity. An EVM execution adapter is still required.' },
    bash: { monaco: 'shell', entry: 'main.sh', source: '#!/usr/bin/env bash\nset -euo pipefail\nprintf "Hello, FluffyCode!\\n"\n', intelligence: basic },
    r: { monaco: 'r', entry: 'main.R', source: 'name <- "FluffyCode"\ncat(sprintf("Hello, %s!\\n", name))\n', intelligence: basic },
    matlab: { monaco: 'matlab', entry: 'main.m', source: 'name = "FluffyCode";\nfprintf("Hello, %s!\\n", name);\n', intelligence: 'Highlighting and snippets. A licensed MATLAB adapter is required; Octave is not silently substituted.' },
    julia: { monaco: 'julia', entry: 'main.jl', source: 'name = "FluffyCode"\nprintln("Hello, $name!")\n', intelligence: basic },
    fortran: { monaco: 'fortran', entry: 'main.f90', source: 'program greeting\n    implicit none\n    print *, "Hello, FluffyCode!"\nend program greeting\n', intelligence: basic },
    scheme: { monaco: 'scheme', entry: 'main.scm', source: '(display "Hello, FluffyCode!")\n(newline)\n', intelligence: basic },
    haskell: { monaco: 'haskell', entry: 'Main.hs', source: 'module Main where\n\nmain :: IO ()\nmain = putStrLn "Hello, FluffyCode!"\n', intelligence: basic },
    html: { monaco: 'html', entry: 'index.html', source: '<!doctype html>\n<html lang="en">\n<head>\n  <meta charset="utf-8">\n  <meta name="viewport" content="width=device-width, initial-scale=1">\n  <title>FluffyCode</title>\n  <link rel="stylesheet" href="style.css">\n</head>\n<body>\n  <h1>Hello, FluffyCode!</h1>\n  <p>Make something you are proud of.</p>\n</body>\n</html>\n', intelligence: 'HTML tags, attributes, completion and hover. Preview is sandboxed with scripts and external resources disabled; this is not an HTML validator.' },
    css: { monaco: 'css', entry: 'style.css', source: 'body {\n  font-family: system-ui, sans-serif;\n  padding: 2rem;\n  background: #f3f7f4;\n  color: #183d32;\n}\n\nh1 {\n  color: #24694e;\n}\n', intelligence: 'CSS completion, property/value validation and hover. Preview combines local styles with index.html.' },
    sql: { monaco: 'sql', entry: 'main.sql', source: "SELECT 'Hello, FluffyCode!' AS greeting;\n", intelligence: 'SQL highlighting and snippets. Sandbox runs PostgreSQL 16 in a disposable database; no SQLite substitution or static SQL validator.' },
    'beta-assembly': { monaco: 'beta-uasm', entry: 'main.uasm', source: '// MIT Beta / UASM source\n// Connect the MIT BSim adapter to assemble and simulate.\n.include "beta.uasm"\n\nCMOVE(42, R0)\nHALT()\n', intelligence: 'Beta/UASM highlighting and snippets. MIT BSim/UASM adapter required; this is not x86 assembly.' },
    mathematica: { monaco: 'wolfram', entry: 'main.wl', source: 'name = "FluffyCode";\nPrint["Hello, ", name, "!"];\n', intelligence: 'Wolfram highlighting and snippets. A licensed Wolfram runtime adapter is required.' },
    verilog: { monaco: 'verilog', entry: 'main.v', source: 'module main;\n  initial begin\n    $display("Hello, FluffyCode!");\n    $finish;\n  end\nendmodule\n', intelligence: basic },
};

export const languages = catalog.courses.map(course => {
    const profile = profiles[course.id];
    if (!profile) throw new Error(`Missing editor profile: ${course.id}`);
    return { id: course.id, title: course.title, target: course.toolchain_target, ...profile };
});
export type Language = typeof languages[number];

export function getLanguage(id: string): Language {
    const language = languages.find(value => value.id === id);
    if (!language) throw new Error(`Unknown course language: ${id}`);
    return language;
}

export function createWorkspace(id: string): Workspace {
    const language = getLanguage(id);
    const files: SourceFile[] = [{ path: language.entry, content: language.source }];
    if (id === 'html') files.push({ path: 'style.css', content: getLanguage('css').source });
    if (id === 'css') files.unshift({ path: 'index.html', content: getLanguage('html').source });
    return { version: 1, language: id, entry: language.entry, active: language.entry, files, stdin: '' };
}

export function fileLanguage(path: string, fallback: string): string {
    const extension = path.split('.').at(-1)?.toLowerCase();
    const extra: Record<string, string> = { json: 'json', md: 'markdown', txt: 'plaintext', h: 'c', hpp: 'cpp', mjs: 'javascript', cjs: 'javascript', ex: 'elixir', exs: 'elixir' };
    return extra[extension ?? ''] ?? languages.find(language => language.entry.split('.').at(-1)?.toLowerCase() === extension)?.monaco ?? getLanguage(fallback).monaco;
}
