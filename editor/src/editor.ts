import * as monaco from 'monaco-editor/esm/vs/editor/editor.api';
import 'monaco-editor/esm/vs/editor/edcore.main.js';
import './monaco-languages';
import { fileLanguage, languages } from './languages';
import { completionSnippets, completionWords } from './completions';
import type { Diagnostic, SourceFile, Workspace } from './types';

self.MonacoEnvironment = {
    getWorker(_moduleId, label) {
        const name = label === 'typescript' || label === 'javascript' ? 'typescript'
            : label === 'html' ? 'html' : ['css', 'scss', 'less'].includes(label) ? 'css'
            : label === 'json' ? 'json' : 'editor';
        const base = new URL(import.meta.env.BASE_URL, document.baseURI);
        return new Worker(new URL(`editor-workers/${name}.js`, base), { type: 'module', name: `fluffycode-${name}` });
    },
};

const options: monaco.languages.typescript.CompilerOptions = {
    target: monaco.languages.typescript.ScriptTarget.ESNext,
    module: monaco.languages.typescript.ModuleKind.ESNext,
    moduleResolution: monaco.languages.typescript.ModuleResolutionKind.NodeJs,
    allowJs: true, checkJs: true, strict: true, noEmitOnError: true,
    allowNonTsExtensions: true, allowImportingTsExtensions: false,
    lib: ['es2022', 'webworker'],
};
for (const defaults of [monaco.languages.typescript.javascriptDefaults, monaco.languages.typescript.typescriptDefaults]) {
    defaults.setCompilerOptions(options);
    defaults.setDiagnosticsOptions({ noSemanticValidation: false, noSyntaxValidation: false, noSuggestionDiagnostics: false });
    defaults.setEagerModelSync(true);
    defaults.addExtraLib('declare function input(message?: string): string;\ndeclare function readline(): string;\n', 'file:///fluffycode/runtime.d.ts');
}
monaco.languages.json.jsonDefaults.setDiagnosticsOptions({ validate: true, allowComments: false, enableSchemaRequest: false });
monaco.languages.css.cssDefaults.setOptions({ validate: true });

async function scriptWorker(language: string) {
    const accessor = language === 'typescript' ? monaco.languages.typescript.getTypeScriptWorker : monaco.languages.typescript.getJavaScriptWorker;
    const deadline = performance.now() + 5000;
    for (;;) {
        try { return await accessor(); }
        catch (error) {
            // Language services activate asynchronously after the first model is created.
            // A Run click must await that activation, rather than fail during the first load.
            if (!String(error).includes('not registered') || performance.now() >= deadline) throw error;
            await new Promise(resolve => setTimeout(resolve, 25));
        }
    }
}

const keywords: Record<string, string[]> = {
    'beta-uasm': ['ADD', 'ADDC', 'SUB', 'SUBC', 'MUL', 'DIV', 'CMOVE', 'MOVE', 'LD', 'ST', 'BEQ', 'BNE', 'BR', 'JMP', 'HALT', 'R0', 'R1', 'R2', 'R3', 'LP', 'SP', 'BP'],
    wolfram: ['Print', 'Table', 'Range', 'Map', 'Module', 'If', 'Which', 'Do', 'While', 'Function', 'List', 'Set', 'SetDelayed', 'Plot', 'True', 'False'],
    fortran: ['program', 'end', 'implicit', 'none', 'integer', 'real', 'character', 'logical', 'if', 'then', 'else', 'do', 'call', 'subroutine', 'function', 'print', 'read', 'write', 'allocate'],
    scheme: ['define', 'lambda', 'let', 'let*', 'letrec', 'if', 'cond', 'else', 'begin', 'quote', 'cons', 'car', 'cdr', 'list', 'map', 'display', 'newline', 'set!'],
    erlang: ['module', 'export', 'fun', 'end', 'case', 'of', 'when', 'receive', 'after', 'try', 'catch', 'if', 'andalso', 'orelse', 'true', 'false'],
    elixir: ['def', 'defp', 'defmodule', 'do', 'end', 'if', 'else', 'case', 'cond', 'fn', 'when', 'with', 'for', 'in', 'true', 'false', 'nil'],
    haskell: ['module', 'where', 'import', 'qualified', 'as', 'data', 'type', 'newtype', 'deriving', 'class', 'instance', 'let', 'in', 'do', 'if', 'then', 'else', 'case', 'of'],
    verilog: ['module', 'endmodule', 'input', 'output', 'wire', 'reg', 'assign', 'always', 'initial', 'begin', 'end', 'posedge', 'negedge', 'if', 'else', 'case', 'endcase', 'parameter'],
};

const registered = new Set(monaco.languages.getLanguages().map(value => value.id));
for (const language of languages) {
    if (!registered.has(language.monaco)) {
        registered.add(language.monaco);
        monaco.languages.register({ id: language.monaco });
        monaco.languages.setMonarchTokensProvider(language.monaco, {
            keywords: keywords[language.monaco] ?? completionWords[language.id] ?? [],
            tokenizer: { root: [
                [language.monaco === 'scheme' ? /;.*$/ : language.monaco === 'erlang' || language.monaco === 'matlab' ? /%.*$/ : language.monaco === 'fortran' ? /!.*$/ : language.monaco === 'haskell' ? /--.*$/ : /\/\/.*$/, 'comment'],
                [/\(\*/, { token: 'comment', next: '@comment' }],
                [/"([^"\\]|\\.)*"|'([^'\\]|\\.)*'/, 'string'],
                [/\b\d+(\.\d+)?\b/, 'number'],
                [/[A-Za-z_$][\w$!]*/, { cases: { '@keywords': 'keyword', '@default': 'identifier' } }],
                [/[{}()[\]]/, '@brackets'],
                [/[+*/=<>:|&.-]+/, 'operator'],
            ], comment: [[/\*\)/, { token: 'comment', next: '@pop' }], [/./, 'comment']] },
        });
        monaco.languages.setLanguageConfiguration(language.monaco, {
            brackets: [['{', '}'], ['[', ']'], ['(', ')']],
            autoClosingPairs: [{ open: '(', close: ')' }, { open: '[', close: ']' }, { open: '{', close: '}' }, { open: '"', close: '"' }],
        });
    }
    monaco.languages.registerCompletionItemProvider(language.monaco, {
        provideCompletionItems(model, position) {
            const word = model.getWordUntilPosition(position);
            const range = { startLineNumber: position.lineNumber, endLineNumber: position.lineNumber, startColumn: word.startColumn, endColumn: word.endColumn };
            const snippets = { ...(completionSnippets[language.id] ?? {}), ...(language.snippets ?? {}), 'fluffy-starter': language.source.replaceAll('$', '\\$') };
            return { suggestions: [
                ...Object.entries(snippets).map(([label, insertText]) => ({ label, insertText, range,
                    kind: monaco.languages.CompletionItemKind.Snippet,
                    insertTextRules: monaco.languages.CompletionItemInsertTextRule.InsertAsSnippet,
                    detail: `FluffyCode · ${language.title} snippet`, sortText: `0_${label}` })),
                ...(completionWords[language.id] ?? []).map(label => ({ label, insertText: label, range, kind: monaco.languages.CompletionItemKind.Keyword, detail: 'FluffyCode · offline vocabulary (not semantic inference)' })),
            ] };
        },
    });
}

export interface FluffyEditorOptions {
    onChange?: () => void;
    onProblemsChanged?: (diagnostics: Diagnostic[]) => void;
    onCursorChanged?: (line: number, column: number) => void;
    editorOptions?: monaco.editor.IStandaloneEditorConstructionOptions;
}

/** Framework independent controller. The reference shell is not required for embedding. */
export class FluffyEditor {
    readonly editor: monaco.editor.IStandaloneCodeEditor;
    private readonly models = new Map<string, monaco.editor.ITextModel>();
    private readonly views = new Map<string, monaco.editor.ICodeEditorViewState>();
    private readonly subscriptions: monaco.IDisposable[] = [];
    private prefix = `file:///fluffycode/${crypto.randomUUID()}/`;
    private readonly usedPaths = new Set<string>();
    private active = '';
    private replacing = false;

    constructor(container: HTMLElement, private readonly callbacks: FluffyEditorOptions = {}) {
        this.editor = monaco.editor.create(container, {
            theme: 'vs-dark', fontSize: 14, fontFamily: 'Consolas, "Cascadia Code", monospace',
            automaticLayout: true, minimap: { enabled: false }, scrollBeyondLastLine: false,
            padding: { top: 16, bottom: 16 }, tabSize: 4, insertSpaces: true,
            wordWrap: 'off', bracketPairColorization: { enabled: true },
            suggest: { showWords: true, showSnippets: true }, quickSuggestions: true,
            accessibilitySupport: 'auto', ariaLabel: 'FluffyCode source editor',
            ...callbacks.editorOptions,
        });
        this.subscriptions.push(this.editor.onDidChangeModelContent(() => {
            if (this.replacing) return;
            this.setDiagnostics([]);
            callbacks.onChange?.();
        }));
        this.subscriptions.push(this.editor.onDidChangeCursorPosition(event => callbacks.onCursorChanged?.(event.position.lineNumber, event.position.column)));
        this.subscriptions.push(monaco.editor.onDidChangeMarkers(() => callbacks.onProblemsChanged?.(this.getDiagnostics())));
    }

    setWorkspace(workspace: Workspace, preserveViews = false): void {
        const currentView = preserveViews ? this.editor.saveViewState() : null;
        if (currentView && this.active) this.views.set(this.active, currentView);
        const views = preserveViews ? new Map(this.views) : new Map<string, monaco.editor.ICodeEditorViewState>();
        this.replacing = true;
        this.editor.setModel(null);
        for (const model of this.models.values()) model.dispose();
        this.models.clear();
        // TypeScript caches documents by URI and model version. A recreated model
        // starts at version 1; reusing its old URI can otherwise execute stale output.
        this.prefix = `file:///fluffycode/${crypto.randomUUID()}/`;
        this.usedPaths.clear();
        this.views.clear();
        for (const [path, view] of views) this.views.set(path, view);
        this.active = '';
        for (const file of workspace.files) this.addFile(file, workspace.language);
        this.open(workspace.active);
        this.replacing = false;
        this.callbacks.onProblemsChanged?.(this.getDiagnostics());
    }

    addFile(file: SourceFile, language: string): void {
        if (this.models.has(file.path)) throw new Error('That file already exists.');
        if (this.usedPaths.has(file.path)) {
            const active = this.models.has(this.active) ? this.active : file.path;
            this.setWorkspace({ version: 1, language, active, entry: active, stdin: '', files: [...this.getFiles(), file] }, true);
            return;
        }
        const model = monaco.editor.createModel(file.content, fileLanguage(file.path, language), monaco.Uri.parse(this.prefix + file.path));
        this.models.set(file.path, model);
        this.usedPaths.add(file.path);
    }

    removeFile(path: string): void {
        this.models.get(path)?.dispose();
        this.models.delete(path);
        this.views.delete(path);
    }

    open(path: string): void {
        const model = this.models.get(path);
        if (!model) throw new Error(`Missing editor file: ${path}`);
        const previous = this.editor.saveViewState();
        if (previous && this.active) this.views.set(this.active, previous);
        this.editor.setModel(model);
        this.active = path;
        const view = this.views.get(path);
        if (view) this.editor.restoreViewState(view);
    }

    getFiles(): SourceFile[] { return Array.from(this.models, ([path, model]) => ({ path, content: model.getValue() })); }
    getModel(path: string): monaco.editor.ITextModel | undefined { return this.models.get(path); }

    setDiagnostics(diagnostics: Diagnostic[]): void {
        for (const [path, model] of this.models) {
            const markers = diagnostics.filter(value => value.path === path).map(value => {
                const line = Math.min(Math.max(1, value.line), model.getLineCount());
                const column = Math.min(Math.max(1, value.column), model.getLineMaxColumn(line));
                return { severity: value.severity === 'error' ? monaco.MarkerSeverity.Error : value.severity === 'warning' ? monaco.MarkerSeverity.Warning : monaco.MarkerSeverity.Info,
                    message: value.message, source: value.source, startLineNumber: line, startColumn: column,
                    endLineNumber: line, endColumn: Math.min(model.getLineMaxColumn(line), Math.max(column + 1, value.endColumn ?? column + 1)) };
            });
            monaco.editor.setModelMarkers(model, 'fluffycode-sandbox', markers);
        }
    }

    getDiagnostics(): Diagnostic[] {
        const found: Diagnostic[] = monaco.editor.getModelMarkers({}).filter(marker => marker.resource.toString().startsWith(this.prefix)).map(marker => ({
            path: decodeURIComponent(marker.resource.toString().slice(this.prefix.length)),
            line: marker.startLineNumber, column: marker.startColumn, endLine: marker.endLineNumber, endColumn: marker.endColumn,
            severity: marker.severity === monaco.MarkerSeverity.Error ? 'error' : marker.severity === monaco.MarkerSeverity.Warning ? 'warning' : 'info',
            message: marker.message, source: marker.source ?? marker.owner,
        }));
        return Array.from(new Map(found.map(value => [`${value.path}:${value.line}:${value.column}:${value.message}`, value])).values());
    }

    reveal(diagnostic: Diagnostic): void {
        this.open(diagnostic.path);
        this.editor.revealLineInCenter(diagnostic.line);
        this.editor.setPosition({ lineNumber: diagnostic.line, column: diagnostic.column });
        this.editor.focus();
    }

    async emit(path: string): Promise<string> {
        const model = this.models.get(path);
        if (!model) throw new Error('The selected file no longer exists.');
        if (model.getLanguageId() !== 'typescript') return model.getValue();
        const getWorker = await scriptWorker('typescript');
        const worker = await getWorker(model.uri);
        const [syntax, semantic, output] = await Promise.all([
            worker.getSyntacticDiagnostics(model.uri.toString()), worker.getSemanticDiagnostics(model.uri.toString()), worker.getEmitOutput(model.uri.toString()),
        ]);
        if ([...syntax, ...semantic].some(diagnostic => diagnostic.category === 1)) throw new Error('Fix the TypeScript errors in Problems before running.');
        const javascript = output.outputFiles.find(file => /\.js$/.test(file.name));
        if (output.emitSkipped || !javascript) throw new Error('TypeScript could not emit JavaScript. Check the Problems panel.');
        return javascript.text;
    }

    async checkScriptFiles(): Promise<Diagnostic[]> {
        const diagnostics: Diagnostic[] = [];
        for (const [path, model] of this.models) {
            const language = model.getLanguageId();
            if (!['javascript', 'typescript'].includes(language)) continue;
            const factory = await scriptWorker(language);
            const worker = await factory(model.uri);
            const syntax = await worker.getSyntacticDiagnostics(model.uri.toString());
            const semantic = await worker.getSemanticDiagnostics(model.uri.toString());
            const flatten = (message: string | monaco.languages.typescript.DiagnosticMessageChain): string => typeof message === 'string' ? message : [message.messageText, ...(message.next ?? []).map(flatten)].join('\n');
            for (const diagnostic of [...syntax, ...semantic]) {
                const position = model.getPositionAt(diagnostic.start ?? 0);
                diagnostics.push({ path, line: position.lineNumber, column: position.column,
                    severity: diagnostic.category === 1 ? 'error' : 'warning', message: flatten(diagnostic.messageText), source: syntax.includes(diagnostic) ? `${language}-syntax` : 'typescript' });
            }
        }
        return diagnostics;
    }

    dispose(): void {
        this.subscriptions.forEach(subscription => subscription.dispose());
        this.editor.dispose();
        for (const model of this.models.values()) model.dispose();
    }
}

// Consumers can register completion/hover/diagnostic providers or attach an LSP client.
export { monaco };
