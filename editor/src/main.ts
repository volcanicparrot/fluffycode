import './styles.css';
import { FluffyEditor, monaco } from './editor';
import { createWorkspace, getLanguage, languages } from './languages';
import { MAX_FILES, WorkspaceStore, validatePath, validateWorkspace } from './workspace';
import { SandboxProvider } from './api';
import { previewDocument, runBrowserScript } from './browser-runner';
import type { Action, Diagnostic, RunResult, RuntimeCapability, Workspace } from './types';

const element = <T extends HTMLElement>(id: string): T => {
    const found = document.getElementById(id);
    if (!found) throw new Error(`Missing shell element: ${id}`);
    return found as T;
};
const languageSelect = element<HTMLSelectElement>('language');
const providerSelect = element<HTMLSelectElement>('provider');
const projectSelect = element<HTMLSelectElement>('project');
const entrySelect = element<HTMLSelectElement>('entry');
const output = element<HTMLPreElement>('output');
const status = element('status');
const input = element<HTMLTextAreaElement>('stdin');
const store = new WorkspaceStore();
const sandbox = new SandboxProvider();
let capabilities: RuntimeCapability[] = [];
let workspace: Workspace;
let revision = 0;
let saved = true;
let saving: ReturnType<typeof setTimeout> | undefined;
let activeJob: AbortController | undefined;
let connected = false;
let storageWarning = false;
let projectExplanation = '';

function notify(message: string): void {
    element('notice-text').textContent = message;
    element('notice').hidden = false;
}
element('dismiss-notice').addEventListener('click', () => { element('notice').hidden = true; });

function load(id: string): Workspace {
    try { return store.load(id); }
    catch (error) {
        notify(`Could not restore this language’s saved workspace: ${error instanceof Error ? error.message : error}. A starter is open; local storage has not been overwritten.`);
        return createWorkspace(id);
    }
}

let initial = 'javascript';
try {
    const last = localStorage.getItem('fluffycode:last-language');
    if (last && languages.some(language => language.id === last)) initial = last;
} catch { /* Editing still works when browser storage is unavailable. */ }
workspace = load(initial);
let booting = true;
element('editor').replaceChildren();
const code = new FluffyEditor(element('editor'), {
    onChange: () => { if (!booting) changed(); },
    onProblemsChanged: diagnostics => renderProblems(diagnostics),
    onCursorChanged: (line, column) => { element('cursor').textContent = `Ln ${line}, Col ${column}`; },
});

function snapshot(): Workspace { return { ...workspace, files: code.getFiles(), stdin: input.value }; }

function persist(): boolean {
    clearTimeout(saving);
    try {
        workspace = snapshot();
        store.save(workspace);
        localStorage.setItem('fluffycode:last-language', workspace.language);
        saved = true;
        storageWarning = false;
        element('save-state').textContent = 'Saved in this browser';
        return true;
    } catch (error) {
        saved = false;
        element('save-state').textContent = 'Not saved · export a copy';
        if (!storageWarning) notify(`Could not save locally: ${error instanceof Error ? error.message : error}. Export your workspace to keep a copy.`);
        storageWarning = true;
        return false;
    }
}

function changed(): void {
    revision++;
    saved = false;
    code.setDiagnostics([]);
    element('save-state').textContent = 'Saving…';
    clearTimeout(saving);
    saving = setTimeout(persist, 400);
}

function openFile(path: string): void {
    workspace.active = path;
    code.open(path);
    element('active-path').textContent = path + (path === workspace.entry ? ' · entry' : '');
    renderFiles();
    if (!booting) { clearTimeout(saving); saving = setTimeout(persist, 400); }
}

function renderFiles(): void {
    const fileList = element('files');
    const tabs = element('tabs');
    fileList.replaceChildren();
    tabs.replaceChildren();
    entrySelect.replaceChildren();
    for (const file of code.getFiles()) {
        const item = document.createElement('li');
        const open = document.createElement('button');
        open.type = 'button'; open.className = 'file-button'; open.textContent = file.path;
        open.title = file.path;
        open.setAttribute('aria-current', String(file.path === workspace.active));
        open.addEventListener('click', () => openFile(file.path));
        const remove = document.createElement('button');
        remove.type = 'button'; remove.className = 'delete-file'; remove.textContent = 'Delete';
        remove.setAttribute('aria-label', `Delete ${file.path}`);
        remove.disabled = code.getFiles().length === 1;
        remove.addEventListener('click', () => { void removeFile(file.path); });
        item.append(open, remove); fileList.append(item);
        const tab = document.createElement('button');
        tab.type = 'button'; tab.textContent = file.path; tab.title = file.path;
        if (file.path === workspace.active) tab.setAttribute('aria-current', 'page');
        tab.addEventListener('click', () => openFile(file.path));
        tabs.append(tab);
        entrySelect.add(new Option(file.path, file.path));
    }
    entrySelect.value = workspace.entry;
}

function renderProblems(diagnostics: Diagnostic[]): void {
    element('problem-count').textContent = String(diagnostics.length);
    const list = element('problems');
    list.replaceChildren();
    element('problems-empty').hidden = diagnostics.length > 0;
    for (const diagnostic of diagnostics.slice(0, 200)) {
        const item = document.createElement('li');
        const button = document.createElement('button');
        button.type = 'button'; button.dataset.severity = diagnostic.severity;
        const location = document.createElement('span');
        location.className = 'problem-location';
        location.textContent = `${diagnostic.path}:${diagnostic.line}:${diagnostic.column} · ${diagnostic.source} · ${diagnostic.severity}`;
        const message = document.createElement('span');
        message.className = 'problem-message'; message.textContent = diagnostic.message;
        button.append(location, message);
        button.addEventListener('click', () => { openFile(diagnostic.path); code.reveal(diagnostic); });
        item.append(button); list.append(item);
    }
}

const panels = ['output', 'problems', 'input', 'preview'];
function showPanel(name: string, focus = false): void {
    for (const panel of panels) {
        const active = panel === name;
        element(`${panel}-panel`).hidden = !active;
        const tab = element(`tab-${panel}`);
        tab.setAttribute('aria-selected', String(active));
        tab.tabIndex = active ? 0 : -1;
        if (active && focus) tab.focus();
    }
}
panels.forEach((panel, index) => {
    const tab = element(`tab-${panel}`);
    tab.addEventListener('click', () => showPanel(panel));
    tab.addEventListener('keydown', event => {
        const next = event.key === 'ArrowRight' ? (index + 1) % panels.length : event.key === 'ArrowLeft' ? (index + panels.length - 1) % panels.length : event.key === 'Home' ? 0 : event.key === 'End' ? panels.length - 1 : -1;
        if (next >= 0) { event.preventDefault(); showPanel(panels[next], true); }
    });
});

function updateRuntime(): void {
    const id = workspace.language;
    const preview = id === 'html' || id === 'css';
    const browserScript = id === 'javascript' || id === 'typescript';
    const browserOption = providerSelect.options[0];
    browserOption.disabled = !preview && !browserScript;
    if (browserOption.disabled) providerSelect.value = 'sandbox';
    if (preview) { providerSelect.value = 'browser'; providerSelect.disabled = true; }
    else providerSelect.disabled = Boolean(activeJob);
    const runtime = capabilities.find(value => value.id === id);
    const isBrowser = providerSelect.value === 'browser';
    element('runtime-state').textContent = isBrowser ? preview ? 'HTML/CSS preview' : 'Isolated browser worker' : !connected ? 'Compiler service disconnected' : runtime?.installed ? 'Sandbox image ready' : runtime?.image ? 'Runtime image not built' : 'Runtime adapter required';
    element('runtime-state').title = runtime?.note ?? '';
    element('active-path').title = `${getLanguage(id).intelligence}\n${runtime?.note ?? ''}`;
    element<HTMLButtonElement>('run').textContent = preview ? 'Preview' : 'Run';
    element<HTMLButtonElement>('run').disabled = Boolean(activeJob) || (!isBrowser && Boolean(runtime) && !runtime?.run);
    element<HTMLButtonElement>('check').disabled = Boolean(activeJob) || preview || (!isBrowser && Boolean(runtime) && !runtime?.check);
    element<HTMLButtonElement>('grade').disabled = Boolean(activeJob) || !['python', 'javascript'].includes(id) || !projectSelect.value;
    element<HTMLButtonElement>('stop').disabled = !activeJob;
}

function updateProjectOptions(): void {
    const selected = projectSelect.value;
    projectSelect.replaceChildren(new Option('Playground', ''));
    if (['python', 'javascript'].includes(workspace.language)) {
        for (let order = 1; order <= 8; order++) projectSelect.add(new Option(`M${String(order).padStart(2, '0')} · required project`, `${workspace.language}-m${String(order).padStart(2, '0')}`));
    }
    projectSelect.value = Array.from(projectSelect.options).some(option => option.value === selected) ? selected : '';
}

function installWorkspace(next: Workspace): void {
    activeJob?.abort();
    activeJob = undefined;
    revision++;
    workspace = next;
    projectExplanation = '';
    input.value = workspace.stdin;
    languageSelect.value = workspace.language;
    code.setWorkspace(workspace);
    openFile(workspace.active);
    providerSelect.value = ['javascript', 'typescript', 'html', 'css'].includes(workspace.language) ? 'browser' : 'sandbox';
    updateProjectOptions();
    updateRuntime();
    status.textContent = `${getLanguage(workspace.language).title} · ${getLanguage(workspace.language).intelligence}`;
    status.title = status.textContent;
    showPanel('output');
    output.textContent = getLanguage(workspace.language).intelligence;
    element<HTMLIFrameElement>('preview').srcdoc = '';
}

function formatResult(result: RunResult, stale: boolean): string {
    const lines = [`${result.status.replaceAll('_', ' ').toUpperCase()} · ${result.durationMs} ms`, result.message];
    if (stale) lines.push('This result belongs to an older source snapshot. Run again to check your changes.');
    for (const phase of result.phases) {
        lines.push(`\n── ${phase.name === 'compile' ? 'Compiler' : 'Program'} · ${phase.durationMs} ms · exit ${phase.exitCode ?? 'interrupted'} ──`);
        if (phase.stdout) lines.push(phase.stdout.trimEnd());
        if (phase.stderr) lines.push('[stderr]\n' + phase.stderr.trimEnd());
        if (!phase.stdout && !phase.stderr) lines.push('(no output)');
    }
    return lines.join('\n');
}

async function execute(action: Action): Promise<void> {
    if (activeJob) return;
    const controller = new AbortController();
    activeJob = controller;
    const version = revision;
    const browser = providerSelect.value === 'browser';
    updateRuntime();
    try {
        const current = validateWorkspace(snapshot());
        const isPreview = ['html', 'css'].includes(current.language);
        status.textContent = action === 'check' ? 'Checking source…' : isPreview ? 'Updating preview…' : 'Running…';
        if (isPreview) {
            if (action === 'check') throw new Error('Use live CSS diagnostics or Preview. A separate HTML validator is not included.');
            const html = current.files.find(file => file.path.endsWith('.html'))?.content ?? '<h1>Hello, FluffyCode!</h1>';
            const css = current.files.filter(file => file.path.endsWith('.css')).map(file => file.content).join('\n');
            element<HTMLIFrameElement>('preview').srcdoc = previewDocument(html, css);
            showPanel('preview');
            status.textContent = 'Preview updated';
            return;
        }
        showPanel('output');
        output.textContent = browser ? 'Checking browser source…' : 'Connecting to the local compiler service…';
        let result: RunResult;
        if (browser) {
            if (!['javascript', 'typescript'].includes(current.language)) throw new Error('Select Sandbox for this language.');
            if (!(current.language === 'typescript' ? /\.ts$/i : /\.(m?js|cjs)$/i).test(current.entry)) throw new Error('Select a JavaScript or TypeScript source file as Program entry.');
            const started = performance.now();
            const diagnostics = await code.checkScriptFiles();
            controller.signal.throwIfAborted();
            if (version !== revision) throw new Error('The source changed while it was being checked. Run again.');
            const errors = diagnostics.filter(value => value.severity === 'error');
            if (action === 'check' || errors.some(value => current.language === 'typescript' || value.source.endsWith('-syntax'))) {
                result = { status: errors.length ? 'compile_error' : 'success', message: errors.length ? 'Source diagnostics reported errors. See Problems.' : 'Browser language-service checks completed. This does not prove program behavior.', diagnostics,
                    durationMs: Math.round(performance.now() - started), phases: [] };
            } else {
                const source = await code.emit(current.entry);
                controller.signal.throwIfAborted();
                output.textContent = 'Running in the isolated browser worker…';
                result = await runBrowserScript(source, current.stdin, controller.signal);
                if (result.status === 'runtime_error') result.message += ' Browser mode supports one script: choose Sandbox for ES module imports or Node.js APIs.';
            }
        } else {
            result = await sandbox.execute({ ...current, action }, controller.signal);
        }
        if (activeJob !== controller) return;
        const stale = version !== revision;
        if (!stale) {
            code.setDiagnostics(browser ? [] : result.diagnostics);
            if (browser && action === 'check') renderProblems(result.diagnostics);
        }
        output.textContent = formatResult(result, stale);
        status.textContent = stale ? 'Finished · source has changed' : result.message;
        if (result.status === 'compile_error' && (result.diagnostics.length || code.getDiagnostics().length)) showPanel('problems');
    } catch (error) {
        if (activeJob !== controller) return;
        if (controller.signal.aborted) {
            output.textContent = 'Execution stopped.';
            status.textContent = 'Stopped';
        } else {
            const message = error instanceof Error ? error.message : String(error);
            output.textContent = `Could not ${action === 'check' ? 'check' : 'run'} this project.\n${message}\n\nFor sandbox languages, start: python -B -m editor.backend.server (from the repository root). Build the required image as described in editor/README.md.`;
            status.textContent = 'Could not complete the request';
            showPanel('output');
        }
    } finally {
        if (activeJob === controller) activeJob = undefined;
        updateRuntime();
    }
}

function formatGrade(grade: import('./types').ProjectGradeResult): string {
    const lines = [
        `${grade.project_completion_status.replaceAll('_', ' ').toUpperCase()} · ${grade.execution_status}`,
        grade.handoff.reason,
        `Source ${grade.source_sha256} · contract ${grade.contract_sha256}`,
        `Deterministic syntax: ${grade.syntax.status} · ${grade.syntax.detail}`,
        ...grade.tests.map(test => `${test.status.toUpperCase()} · ${test.case_id} · ${test.detail}`),
    ];
    if (grade.manual_review_requirements.length) {
        lines.push('\nManual evidence still required:');
        lines.push(...grade.manual_review_requirements.map(requirement => `• ${requirement}`));
    }
    return lines.join('\n');
}

async function gradeProject(): Promise<void> {
    if (activeJob || !projectSelect.value) return;
    const controller = new AbortController();
    activeJob = controller;
    const version = revision;
    try {
        const current = validateWorkspace(snapshot());
        if (!['python', 'javascript'].includes(current.language)) throw new Error('Trusted project grading currently supports Python and JavaScript.');
        const source = current.files.find(file => file.path === current.entry)?.content ?? '';
        status.textContent = 'Grading project…';
        showPanel('output');
        output.textContent = 'Running trusted deterministic project checks…';
        const grade = await sandbox.grade({
            language: current.language, course_id: current.language, milestone_id: projectSelect.value,
            source, explanation: projectExplanation,
        }, controller.signal);
        if (activeJob !== controller) return;
        output.textContent = formatGrade(grade);
        status.textContent = grade.project_complete_after_behavior ? 'Behavior passed · review ready' : 'Behavior passed · manual evidence pending';
        if (grade.syntax.diagnostics?.length) renderProblems(grade.syntax.diagnostics);
        if (version !== revision) status.textContent = 'Finished · source has changed';
    } catch (error) {
        if (activeJob !== controller) return;
        output.textContent = controller.signal.aborted ? 'Project grading stopped.' : `Could not grade this project.\n${error instanceof Error ? error.message : String(error)}`;
        status.textContent = controller.signal.aborted ? 'Stopped' : 'Could not complete grading';
    } finally {
        if (activeJob === controller) activeJob = undefined;
        updateRuntime();
    }
}

async function connect(): Promise<void> {
    const button = element<HTMLButtonElement>('connect');
    button.disabled = true; button.textContent = 'Connecting…';
    try {
        const state = await sandbox.connect();
        connected = true; capabilities = state.runtimes;
        status.textContent = state.docker ? 'Compiler service connected. Runtime image availability is shown per language.' : 'Compiler service connected. Docker is unavailable; browser execution still works.';
    } catch {
        connected = false; capabilities = [];
        notify('Start the compiler service from the repository root: python -B -m editor.backend.server. Then choose Connect compiler. JavaScript, TypeScript and HTML/CSS browser mode work without it.');
    } finally {
        button.disabled = false; button.textContent = connected ? 'Refresh compilers' : 'Connect compiler';
        updateRuntime();
    }
}

function confirmChange(title: string, message: string): Promise<boolean> {
    const dialog = element<HTMLDialogElement>('confirm-dialog');
    element('confirm-title').textContent = title;
    element('confirm-message').textContent = message;
    dialog.returnValue = '';
    return new Promise(resolve => {
        dialog.addEventListener('close', () => resolve(dialog.returnValue === 'confirm'), { once: true });
        dialog.showModal();
    });
}

async function removeFile(path: string): Promise<void> {
    if (code.getFiles().length < 2) return;
    if (!await confirmChange('Delete file?', `Remove ${path} from this workspace? Export a copy first if you want to keep it.`)) return;
    const next = code.getFiles().find(file => file.path !== path)!;
    if (workspace.active === path) openFile(next.path);
    if (workspace.entry === path) workspace.entry = next.path;
    code.removeFile(path);
    changed(); renderFiles();
}

function download(filename: string, content: string, type: string): void {
    const url = URL.createObjectURL(new Blob([content], { type }));
    const link = document.createElement('a'); link.href = url; link.download = filename;
    link.click(); setTimeout(() => URL.revokeObjectURL(url), 1000);
}

languages.forEach(language => languageSelect.add(new Option(language.title, language.id)));
installWorkspace(workspace);
booting = false;
languageSelect.addEventListener('change', () => {
    const nextId = languageSelect.value;
    if (!persist()) { languageSelect.value = workspace.language; return; }
    installWorkspace(load(nextId));
});
providerSelect.addEventListener('change', updateRuntime);
entrySelect.addEventListener('change', () => { workspace.entry = entrySelect.value; changed(); openFile(workspace.active); });
input.addEventListener('input', changed);
element<HTMLTextAreaElement>('explanation').addEventListener('input', event => { projectExplanation = (event.target as HTMLTextAreaElement).value; });
element('run').addEventListener('click', () => { void execute('run'); });
element('check').addEventListener('click', () => { void execute('check'); });
element('grade').addEventListener('click', () => { void gradeProject(); });
element('stop').addEventListener('click', () => activeJob?.abort());
element('connect').addEventListener('click', () => { void connect(); });
element('clear').addEventListener('click', () => { output.textContent = 'Output cleared. Run your program to see new output.'; });
element('download').addEventListener('click', () => download(`fluffycode-${workspace.language}.json`, JSON.stringify(snapshot(), null, 2) + '\n', 'application/json'));
element('download-file').addEventListener('click', () => { const file = code.getFiles().find(value => value.path === workspace.active)!; download(file.path.split('/').at(-1)!, file.content, 'text/plain;charset=utf-8'); });
element('import').addEventListener('click', () => element<HTMLInputElement>('import-file').click());
element<HTMLInputElement>('import-file').addEventListener('change', async event => {
    const picker = event.target as HTMLInputElement;
    const file = picker.files?.[0];
    picker.value = '';
    if (!file) return;
    try {
        if (file.size > 3_300_000) throw new Error('Workspace import exceeds the 3.3 MB JSON limit.');
        const next = validateWorkspace(JSON.parse(await file.text()));
        if (!await confirmChange('Import workspace?', `Replace the ${getLanguage(next.language).title} workspace saved in this browser? Export the old workspace first if you need it.`)) return;
        if (!persist()) return;
        installWorkspace(next); persist();
    } catch (error) { notify(`Import failed: ${error instanceof Error ? error.message : error}`); }
});
element('reset').addEventListener('click', async () => {
    if (!await confirmChange('Reset this language?', `Replace this ${getLanguage(workspace.language).title} workspace with its starter? This clears its files and input in this browser.`)) return;
    installWorkspace(createWorkspace(workspace.language)); persist();
});

const fileDialog = element<HTMLDialogElement>('file-dialog');
element('new-file').addEventListener('click', () => {
    if (code.getFiles().length >= MAX_FILES) { notify(`The workspace supports at most ${MAX_FILES} files.`); return; }
    element<HTMLInputElement>('file-path').value = '';
    element('file-error').textContent = '';
    fileDialog.showModal();
    element('file-path').focus();
});
element('cancel-file').addEventListener('click', () => fileDialog.close());
element('file-form').addEventListener('submit', event => {
    event.preventDefault();
    const path = element<HTMLInputElement>('file-path').value.trim();
    try {
        validatePath(path);
        validateWorkspace({ ...snapshot(), files: [...code.getFiles(), { path, content: '' }] });
        code.addFile({ path, content: '' }, workspace.language);
        openFile(path); changed(); fileDialog.close();
    } catch (error) { element('file-error').textContent = error instanceof Error ? error.message : String(error); }
});

let wrap = false;
element('wrap').addEventListener('click', () => {
    wrap = !wrap;
    code.editor.updateOptions({ wordWrap: wrap ? 'on' : 'off' });
    element('wrap').textContent = `Word wrap: ${wrap ? 'on' : 'off'}`;
    element('wrap').setAttribute('aria-pressed', String(wrap));
});

code.editor.addAction({ id: 'fluffycode.run', label: 'FluffyCode: Run program', keybindings: [monaco.KeyMod.CtrlCmd | monaco.KeyCode.Enter], run: () => execute('run') });
code.editor.addAction({ id: 'fluffycode.check', label: 'FluffyCode: Check source', keybindings: [monaco.KeyMod.CtrlCmd | monaco.KeyMod.Shift | monaco.KeyCode.Enter], run: () => execute('check') });
window.addEventListener('keydown', event => {
    if ((event.ctrlKey || event.metaKey) && event.key === 'Enter' && !document.querySelector('dialog[open]')) {
        event.preventDefault(); void execute(event.shiftKey ? 'check' : 'run');
    }
    if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === 's') { event.preventDefault(); persist(); }
});
window.addEventListener('beforeunload', event => {
    activeJob?.abort();
    if (!saved && !persist()) { event.preventDefault(); event.returnValue = ''; }
});
document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'hidden' && !saved) persist(); });

const divider = element('panel-divider');
let panelHeight = 250;
function setPanelHeight(height: number): void {
    panelHeight = Math.max(140, Math.min(600, element('editor').parentElement!.clientHeight - 210, height));
    document.documentElement.style.setProperty('--fc-panel-height', `${panelHeight}px`);
    divider.setAttribute('aria-valuenow', String(panelHeight));
}
divider.addEventListener('keydown', event => {
    if (event.key === 'ArrowUp' || event.key === 'ArrowDown') { event.preventDefault(); setPanelHeight(panelHeight + (event.key === 'ArrowUp' ? 20 : -20)); }
});
divider.addEventListener('pointerdown', event => {
    const start = event.clientY;
    const height = panelHeight;
    const controller = new AbortController();
    divider.setPointerCapture(event.pointerId);
    divider.addEventListener('pointermove', event => setPanelHeight(height + start - event.clientY), { signal: controller.signal });
    const end = (): void => controller.abort();
    divider.addEventListener('pointerup', end, { once: true, signal: controller.signal });
    divider.addEventListener('pointercancel', end, { once: true, signal: controller.signal });
});
