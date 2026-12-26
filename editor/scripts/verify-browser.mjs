// Real browser checks, with Node built-ins and a separately owned Chrome profile.
// No browser, compiler or package is downloaded by this verifier.
import assert from 'node:assert/strict';
import { spawn } from 'node:child_process';
import { mkdtemp, readFile, writeFile, mkdir, access } from 'node:fs/promises';
import { existsSync } from 'node:fs';
import { tmpdir } from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { createServer } from 'node:net';
import { createHash } from 'node:crypto';

const root = fileURLToPath(new URL('../', import.meta.url));
const candidates = [process.env.CHROME_PATH, 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe', '/usr/bin/google-chrome', '/usr/bin/chromium'].filter(Boolean);
const chrome = candidates.find(candidate => existsSync(candidate));
if (!chrome) throw new Error('Install Chrome deliberately or set CHROME_PATH. No browser is downloaded automatically.');
await access(path.join(root, 'dist', 'index.html'));
const profile = await mkdtemp(path.join(tmpdir(), 'fluffycode-editor-browser-'));
const probe = createServer();
await new Promise(resolve => probe.listen(0, '127.0.0.1', resolve));
const port = probe.address().port;
await new Promise(resolve => probe.close(resolve));
const origin = `http://127.0.0.1:${port}`;
const delay = ms => new Promise(resolve => setTimeout(resolve, ms));
const pending = new Map();
const checks = [];
const uncaught = [];
let providerCancellations = 0;
let nextId = 1;
let socket;
let sessionId;
let browser;
let service;
let serviceLog = '';

function call(method, params = {}, target = sessionId) {
    const id = nextId++;
    return new Promise((resolve, reject) => {
        const timer = setTimeout(() => { pending.delete(id); reject(new Error(`CDP timeout: ${method}`)); }, 30000);
        pending.set(id, { resolve, reject, timer });
        socket.send(JSON.stringify({ id, method, params, ...(target ? { sessionId: target } : {}) }));
    });
}
async function evaluate(expression) {
    const value = await call('Runtime.evaluate', { expression, awaitPromise: true, returnByValue: true, timeout: 25000 });
    if (value.exceptionDetails) throw new Error(value.exceptionDetails.exception?.description ?? value.exceptionDetails.text);
    return value.result.value;
}
async function until(expression, label, milliseconds = 15000) {
    const deadline = Date.now() + milliseconds;
    while (Date.now() < deadline) {
        if (await evaluate(expression)) return;
        await delay(80);
    }
    throw new Error(`${label}: timed out.\n${await evaluate("document.getElementById('output')?.textContent")}\n${uncaught.join('\n')}`);
}
async function check(name, action) {
    await action();
    checks.push(name);
    console.log(`PASS ${name}`);
}
async function importWorkspace(language, source, stdin = '', extra = []) {
    const entry = language === 'typescript' ? 'main.ts' : language === 'html' ? 'index.html' : 'main.js';
    const workspace = { version: 1, language, entry, active: entry, stdin, files: [{ path: entry, content: source }, ...extra] };
    const filename = path.join(profile, 'workspace.json');
    await writeFile(filename, JSON.stringify(workspace));
    const document = await call('DOM.getDocument');
    const input = await call('DOM.querySelector', { nodeId: document.root.nodeId, selector: '#import-file' });
    await call('DOM.setFileInputFiles', { nodeId: input.nodeId, files: [filename] });
    await until("document.getElementById('confirm-dialog').open", 'Import confirmation');
    await evaluate("document.querySelector('#confirm-dialog [value=confirm]')?.click()");
    const storageKey = JSON.stringify(`fluffycode:workspace:v1:${language}`);
    await until(`!document.getElementById('confirm-dialog').open && document.getElementById('language').value === ${JSON.stringify(language)} && document.querySelectorAll('#files li').length === ${workspace.files.length} && JSON.parse(localStorage.getItem(${storageKey}) || 'null')?.files[0]?.content === ${JSON.stringify(source)}`, 'Workspace import');
}
async function run(expected = 'SUCCESS') {
    await until("Boolean(document.getElementById('run'))", 'Run button');
    await evaluate("document.getElementById('run')?.click()");
    await delay(300);
    if (await evaluate("document.getElementById('stop').disabled && !/^(SUCCESS|COMPILE ERROR|RUNTIME ERROR|TIMEOUT|CANCELLED|OUTPUT LIMIT|RESOURCE LIMIT|UNAVAILABLE)/.test(document.getElementById('output').textContent)")) {
        await evaluate("document.getElementById('run')?.click()");
    }
    await until("document.getElementById('stop').disabled && /^(SUCCESS|COMPILE ERROR|RUNTIME ERROR|TIMEOUT|CANCELLED|OUTPUT LIMIT|RESOURCE LIMIT|UNAVAILABLE)/.test(document.getElementById('output').textContent)", 'Run completion · status=' + await evaluate("document.getElementById('status')?.textContent") + ' · stop=' + await evaluate("document.getElementById('stop')?.disabled"), 20000);
    const output = await evaluate("document.getElementById('output').textContent");
    assert.ok(output.startsWith(expected), output);
    return output;
}
try {
    service = spawn(process.env.PYTHON || 'python', ['-B', '-u', '-m', 'editor.backend.server', '--port', String(port)], { cwd: path.dirname(root.slice(0, -1)), windowsHide: true, stdio: ['ignore', 'pipe', 'pipe'] });
    service.on('error', error => { serviceLog += error.message; });
    for (const stream of [service.stdout, service.stderr]) stream.on('data', chunk => { serviceLog = (serviceLog + chunk).slice(-8000); });
    let ready = false;
    for (let attempt = 0; attempt < 150; attempt++) {
        try { if ((await fetch(origin + '/api/session')).ok) { ready = true; break; } } catch {}
        if (service.exitCode !== null) break;
        await delay(100);
    }
    assert.ok(ready, 'Editor service did not start: ' + serviceLog);
    browser = spawn(chrome, ['--headless=new', '--disable-gpu', '--no-sandbox', '--no-first-run', '--no-default-browser-check', '--disable-background-networking', '--disable-component-update', '--disable-extensions', '--disable-sync', '--remote-debugging-port=0', '--user-data-dir=' + profile, 'about:blank'], { windowsHide: true, stdio: ['ignore', 'ignore', 'pipe'] });
    let launchError;
    let launchLog = '';
    browser.on('error', error => { launchError = error; });
    browser.stderr.on('data', chunk => { launchLog = (launchLog + chunk).slice(-4000); });
    let connection;
    for (let attempt = 0; attempt < 150; attempt++) {
        if (launchError) throw launchError;
        if (browser.exitCode !== null) throw new Error('Owned Chrome exited: ' + launchLog);
        try { connection = (await readFile(path.join(profile, 'DevToolsActivePort'), 'utf8')).trim().split('\n'); break; } catch { await delay(100); }
    }
    assert.ok(connection, 'Owned Chrome did not expose its debugging port: ' + launchLog);
    socket = new WebSocket(`ws://127.0.0.1:${connection[0]}${connection[1]}`);
    await new Promise((resolve, reject) => { socket.addEventListener('open', resolve, { once: true }); socket.addEventListener('error', reject, { once: true }); });
    socket.addEventListener('message', event => {
        const message = JSON.parse(event.data);
        if (message.method === 'Runtime.exceptionThrown' && message.sessionId === sessionId) {
            const description = message.params.exceptionDetails.exception?.description ?? message.params.exceptionDetails.text;
            // Monaco may cancel pending suggestion work when a workspace is replaced.
            // Count that exact control-flow notification; fail on every other exception.
            if (description.split('\n', 1)[0] === 'Canceled: Canceled') providerCancellations++;
            else uncaught.push(description);
        }
        if (!message.id) return;
        const item = pending.get(message.id);
        if (!item) return;
        pending.delete(message.id); clearTimeout(item.timer);
        message.error ? item.reject(new Error(JSON.stringify(message.error))) : item.resolve(message.result);
    });
    const target = await call('Target.createTarget', { url: 'about:blank' }, null);
    sessionId = (await call('Target.attachToTarget', { targetId: target.targetId, flatten: true }, null)).sessionId;
    await call('Page.enable'); await call('Runtime.enable');
    await call('Emulation.setDeviceMetricsOverride', { width: 1440, height: 1000, deviceScaleFactor: 1, mobile: false });
    await call('Page.navigate', { url: origin });
    await until("document.querySelector('#files .file-button') && document.querySelector('.monaco-editor')", 'Editor startup');
    await check('All 31 course languages are selectable', async () => assert.equal(await evaluate("document.getElementById('language').options.length"), 31));
    await check('JavaScript starter runs in the isolated worker', async () => assert.match(await run(), /Hello, FluffyCode!/));
    await check('TypeScript is checked, emitted and executed', async () => {
        await importWorkspace('typescript', 'const count: number = 42; console.log(count);');
        assert.match(await run(), /\n42(?:\n|$)/);
    });
    await check('TypeScript errors block execution and show Problems', async () => {
        await importWorkspace('typescript', 'const count: number = "wrong"; console.log("MUST_NOT_RUN");');
        assert.doesNotMatch(await run('COMPILE ERROR'), /Program ·/);
        await until("document.querySelectorAll('#problems li').length > 0", 'TypeScript diagnostics');
    });
    await check('JavaScript syntax errors are caught before execution', async () => {
        await importWorkspace('javascript', 'const broken = ; console.log("MUST_NOT_RUN");');
        await run('COMPILE ERROR');
    });
    await check('Runtime errors preserve their useful message', async () => {
        await importWorkspace('javascript', 'throw new Error("useful-error-message");');
        assert.match(await run('RUNTIME ERROR'), /useful-error-message/);
    });
    await check('Program input is consumed in order', async () => {
        await importWorkspace('javascript', 'console.log(input(), readline());', 'Nubi\n42');
        assert.match(await run(), /Nubi 42/);
    });
    await check('Saved source and stdin survive a reload', async () => {
        try { await call('Page.reload'); } catch (error) {
            if (!String(error).includes('Inspected target navigated')) throw error;
        }
        await until("document.querySelector('#files .file-button') && document.querySelector('.monaco-editor') && document.getElementById('provider').value === 'browser' && document.getElementById('stdin').value === 'Nubi\\n42'", 'Saved workspace restore');
        assert.match(await run(), /Nubi 42/);
    });
    await check('Browser learner code cannot fetch the app session or access a DOM', async () => {
        await importWorkspace('javascript', `let blocked = false; try { await fetch(${JSON.stringify(origin + '/api/session')}); } catch { blocked = true; } console.log(blocked, typeof document);`);
        assert.match(await run(), /true undefined/);
    });
    await check('Infinite loops time out without freezing the editor', async () => {
        await importWorkspace('javascript', 'while (true) {}'); await run('TIMEOUT');
    });
    await check('Excessive output is bounded', async () => {
        await importWorkspace('javascript', 'while (true) console.log("x".repeat(10000));'); await run('OUTPUT LIMIT');
        assert.ok((await evaluate("document.getElementById('output').textContent.length")) < 67000);
    });
    await check('Stop cancels execution and a subsequent run works', async () => {
        await importWorkspace('javascript', 'await new Promise(() => {});');
        await evaluate("document.getElementById('run').click()");
        await until("!document.getElementById('stop').disabled", 'Stop availability');
        await evaluate("document.getElementById('stop').click()");
        await until("document.getElementById('stop').disabled", 'Cancellation');
        await importWorkspace('javascript', 'console.log("recovered");'); assert.match(await run(), /recovered/);
    });
    await check('File creation and confirmed deletion update the workspace', async () => {
        await evaluate("document.getElementById('new-file').click(); document.getElementById('file-path').value='helpers.js'; document.getElementById('file-form').requestSubmit()");
        assert.equal(await evaluate("document.querySelectorAll('#files li').length"), 2);
        await evaluate("document.querySelector('#files li:last-child .delete-file').click()");
        await until("document.getElementById('confirm-dialog').open", 'Delete confirmation');
        await evaluate("document.querySelector('#confirm-dialog [value=confirm]').click()");
        await until("document.querySelectorAll('#files li').length === 1", 'File deletion');
    });
    await check('JavaScript semantic autocomplete supplies console methods', async () => {
        await importWorkspace('javascript', 'console.');
        await evaluate("(document.querySelector('.monaco-editor .native-edit-context') || document.querySelector('.monaco-editor textarea.inputarea')).focus()");
        await call('Input.dispatchKeyEvent', { type: 'keyDown', key: 'End', code: 'End', windowsVirtualKeyCode: 35, modifiers: 2 });
        await call('Input.dispatchKeyEvent', { type: 'keyUp', key: 'End', code: 'End', windowsVirtualKeyCode: 35, modifiers: 2 });
        await call('Input.dispatchKeyEvent', { type: 'keyDown', key: ' ', code: 'Space', windowsVirtualKeyCode: 32, modifiers: 2 });
        await call('Input.dispatchKeyEvent', { type: 'keyUp', key: ' ', code: 'Space', windowsVirtualKeyCode: 32, modifiers: 2 });
        await until("Boolean(document.querySelector('.suggest-widget.visible')?.textContent.includes('assert'))", 'Semantic console completion');
        await call('Input.dispatchKeyEvent', { type: 'keyDown', key: 'Escape', code: 'Escape', windowsVirtualKeyCode: 27 });
        await call('Input.dispatchKeyEvent', { type: 'keyUp', key: 'Escape', code: 'Escape', windowsVirtualKeyCode: 27 });
    });
    await check('HTML and CSS produce an isolated preview', async () => {
        await importWorkspace('html', '<h1>Hello preview</h1><script>throw new Error("MUST_NOT_RUN")</script>', '', [{ path: 'style.css', content: 'h1 { color: rgb(255, 0, 0); }' }]);
        await evaluate("document.getElementById('run').click()");
        await until("!document.getElementById('preview-panel').hidden", 'HTML preview');
        assert.equal(await evaluate("document.getElementById('preview').getAttribute('sandbox')"), '');
        assert.equal(await evaluate("document.getElementById('preview').srcdoc.includes('<script>')"), false);
    });
    await importWorkspace('javascript', 'console.log("Hello, FluffyCode!");'); await run();
    await mkdir(path.join(root, 'review'), { recursive: true });
    for (const [name, width, height] of [['desktop', 1440, 1000], ['mobile', 390, 844]]) {
        await check(`${name} viewport fits and keeps Run reachable`, async () => {
            await call('Emulation.setDeviceMetricsOverride', { width, height, deviceScaleFactor: 1, mobile: name === 'mobile' });
            await delay(250);
            assert.ok(await evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), 'Horizontal page overflow');
            assert.ok(await evaluate("document.getElementById('run').getBoundingClientRect().width > 20"));
            if (name === 'mobile') {
                assert.ok(await evaluate("document.getElementById('download').getBoundingClientRect().height > 0"), 'Mobile workspace export action is clipped');
                assert.ok(await evaluate("document.getElementById('import').getBoundingClientRect().height > 0"), 'Mobile workspace import action is clipped');
            }
            const image = await call('Page.captureScreenshot', { format: 'png', captureBeyondViewport: true });
            await writeFile(path.join(root, 'review', name + '.png'), Buffer.from(image.data, 'base64'));
        });
    }
    await call('Page.navigate', { url: origin + '/learn.html' });
    await until("document.querySelectorAll('#course-list .course-nav-item').length === 31 && document.querySelector('.hero h1')", 'Learning app startup');
    await check('Learning home lists all 31 curriculum courses', async () => {
        assert.equal(await evaluate("document.querySelectorAll('#course-list .course-nav-item').length"), 31);
        assert.ok(await evaluate("document.body.textContent.includes('24 lessons')"));
    });
    await evaluate("document.querySelector('#course-list a[href=\"#/course/python\"]')?.click()");
    await until("document.querySelectorAll('.milestone-card').length === 8", 'Python course guide');
    await check('Course guide shows all milestones and lessons', async () => {
        assert.equal(await evaluate("document.querySelectorAll('.milestone-card').length"), 8);
        assert.equal(await evaluate("document.querySelectorAll('.lesson-row').length"), 24);
    });
    await evaluate("document.querySelector('.lesson-row[href=\"#/lesson/python/python-m01-l01\"]')?.click()");
    await until("document.querySelector('.code-input') && document.querySelector('[data-action=\"run-code\"]')", 'Python lesson sandbox');
    await check('Python lesson code runs in the constrained mini sandbox', async () => {
        await evaluate("document.querySelector('[data-action=\"run-code\"]')?.click()");
        await until("document.querySelector('.sandbox-output')?.textContent.includes('2250')", 'Python sandbox output');
    });
    await check('Python mini sandbox rejects imports and division by zero', async () => {
        await evaluate(`(() => {
            const code = document.querySelector('.code-input');
            code.value = 'print(__import__("os"))';
            code.dispatchEvent(new Event('input', {bubbles:true}));
        })()`);
        await evaluate("document.querySelector('[data-action=\"run-code\"]')?.click()");
        await until("document.querySelector('.sandbox-output')?.textContent.includes('has no value yet')", 'Python unsupported call error');
        await evaluate(`(() => {
            const code = document.querySelector('.code-input');
            code.value = 'print(1 / 0)';
            code.dispatchEvent(new Event('input', {bubbles:true}));
            document.querySelector('[data-action="run-code"]')?.click();
        })()`);
        await until("document.querySelector('.sandbox-output')?.textContent.includes('divided by zero')", 'Python division error');
    });
    await evaluate("document.querySelector('[data-action=\"complete-lesson\"]')?.click()");
    await until("document.querySelector('[data-action=\"complete-lesson\"]')?.textContent.includes('Completed')", 'Lesson completion');
    await check('Lesson completion persists locally', async () => {
        assert.equal(await evaluate("JSON.parse(localStorage.getItem('fluffycode:learn:v1')).completedLessons.includes('python-m01-l01')"), true);
    });
    await evaluate("document.querySelector('.breadcrumb[href=\"#/course/python\"]')?.click()");
    await until("document.querySelectorAll('.milestone-card').length === 8", 'Return to Python course');
    await evaluate("document.querySelector('.milestone-actions a[href=\"#/checkpoint/python/python-m01\"]')?.click()");
    await until("document.querySelectorAll('.checkpoint-question').length === 5", 'Checkpoint questions');
    await evaluate("document.querySelector('.checkpoint-question [data-action=\"reveal\"]')?.click()");
    await until("document.querySelector('.checkpoint-question .answer-box')", 'Checkpoint answer reveal');
    await check('Checkpoint self-checks and suggested answers work', async () => {
        await evaluate("document.querySelector('[data-action=\"mark-checkpoint\"][data-mark=\"got-it\"]')?.click()");
        assert.equal(await evaluate("Object.values(JSON.parse(localStorage.getItem('fluffycode:learn:v1')).checkpointMarks).includes('got-it')"), true);
        assert.ok(await evaluate("document.querySelector('.checkpoint-question .answer-box')?.textContent.length > 0"));
        await evaluate("document.querySelector('[data-action=\"run-code\"]')?.click()");
        await until("document.querySelector('.sandbox-output')?.textContent.includes('2250')", 'Checkpoint sandbox output');
    });
    await evaluate("document.querySelector('.footer-actions a[href=\"#/project/python/python-m01\"]')?.click()");
    await until("document.querySelector('#project-notes') && document.querySelector('.rubric-list li')", 'Project guide');
    await evaluate("document.querySelector('#project-notes').value = 'Verified acceptance cases'; document.querySelector('#project-notes').dispatchEvent(new Event('input', {bubbles:true}))");
    await check('Project brief, rubric and local notes are available', async () => {
        await delay(220);
        assert.equal(await evaluate("JSON.parse(localStorage.getItem('fluffycode:learn:v1')).projectNotes['python-m01-project']"), 'Verified acceptance cases');
        assert.ok(await evaluate("document.querySelectorAll('.practice-cases li').length > 0"));
    });
    await evaluate("document.querySelector('.top-links a[href=\"#/progress\"]')?.click()");
    await until("document.querySelector('.course-header h1')?.textContent === 'Your progress'", 'Learner progress view');
    await check('Progress view reflects saved lesson and project data', async () => {
        assert.ok(await evaluate("document.querySelector('.course-header').textContent.includes('1 / 744 lessons')"));
        assert.ok(await evaluate("document.querySelector('.course-header').textContent.includes('0 projects marked complete')"));
    });
    await evaluate("document.querySelector('#course-list a[href=\"#/course/javascript\"]')?.click()");
    await until("document.querySelector('.lesson-row[href=\"#/lesson/javascript/javascript-m01-l01\"]')", 'JavaScript course');
    await evaluate("document.querySelector('.lesson-row[href=\"#/lesson/javascript/javascript-m01-l01\"]')?.click()");
    await until("document.querySelector('.program-input[data-stdin]') && document.querySelector('[data-action=\"run-code\"]')", 'JavaScript sandbox and program input');
    await evaluate(`(() => {
        const code = document.querySelector('.code-input');
        code.value = 'console.log(input(), readline());';
        code.dispatchEvent(new Event('input', {bubbles:true}));
        const input = document.querySelector('.program-input');
        input.value = 'Nubi\\n42';
        input.dispatchEvent(new Event('input', {bubbles:true}));
    })()`);
    await evaluate("document.querySelector('[data-action=\"run-code\"]')?.click()");
    await check('JavaScript worker runs learner code with local program input', async () => {
        await until("document.querySelector('.sandbox-output')?.textContent.includes('Nubi 42')", 'JavaScript sandbox output');
        await delay(220);
        assert.equal(await evaluate("JSON.parse(localStorage.getItem('fluffycode:learn:v1')).stdinDrafts['lesson:javascript-m01-l01']"), 'Nubi\n42');
    });
    await check('Mobile learning layout has no horizontal overflow and opens course navigation', async () => {
        await call('Emulation.setDeviceMetricsOverride', { width: 390, height: 844, deviceScaleFactor: 1, mobile: true });
        await delay(200);
        assert.ok(await evaluate('document.documentElement.scrollWidth <= innerWidth + 1'), 'Learning app overflows horizontally');
        await evaluate("document.querySelector('.mobile-menu')?.click()");
        assert.equal(await evaluate("document.querySelector('#course-sidebar').classList.contains('open')"), true);
        const image = await call('Page.captureScreenshot', { format: 'png', captureBeyondViewport: true });
        await writeFile(path.join(root, 'review', 'learn-mobile.png'), Buffer.from(image.data, 'base64'));
    });
    await call('Emulation.setDeviceMetricsOverride', { width: 1440, height: 1000, deviceScaleFactor: 1, mobile: false });
    await evaluate("document.querySelector('.mobile-menu')?.click()");
    const learningImage = await call('Page.captureScreenshot', { format: 'png', captureBeyondViewport: true });
    await writeFile(path.join(root, 'review', 'learn-desktop.png'), Buffer.from(learningImage.data, 'base64'));
    assert.deepEqual(uncaught, [], 'Uncaught application errors');
    const buildSha256 = createHash('sha256')
        .update(await readFile(path.join(root, 'dist', 'index.html')))
        .update(await readFile(path.join(root, 'dist', 'learn.html')))
        .digest('hex');
    await writeFile(path.join(root, 'review', 'browser-results.json'), JSON.stringify({ passed: checks.length, build_sha256: buildSha256, expected_provider_cancellations: providerCancellations, uncaught_errors: uncaught, checks }, null, 2) + '\n');
    console.log(`Passed ${checks.length} browser checks.`);
} finally {
    if (socket?.readyState === WebSocket.OPEN) {
        try { await call('Browser.close', {}, null); } catch {}
        socket.close();
    }
    for (const item of pending.values()) { clearTimeout(item.timer); item.reject(new Error('Verifier closed')); }
    if (browser?.exitCode === null) browser.kill();
    if (service?.exitCode === null) service.kill();
    // The separately owned profile is retained in the OS temp folder for diagnostics.
}
