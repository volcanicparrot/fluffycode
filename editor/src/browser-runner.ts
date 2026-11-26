import type { RunResult } from './types';

/** Single-file JS execution in a disposable worker inside an opaque sandbox frame. */
export function runBrowserScript(code: string, stdin: string, signal: AbortSignal): Promise<RunResult> {
    signal.throwIfAborted();
    return new Promise(resolve => {
        const started = performance.now();
        const nonce = crypto.randomUUID().replaceAll('-', '');
        const frame = document.createElement('iframe');
        frame.hidden = true;
        frame.title = 'Isolated JavaScript runtime';
        frame.sandbox.add('allow-scripts');
        let stdout = '';
        let stderr = '';
        let finished = false;
        const finish = (status: RunResult['status'], message: string): void => {
            if (finished) return;
            finished = true;
            clearTimeout(timer);
            signal.removeEventListener('abort', cancel);
            window.removeEventListener('message', receive);
            frame.remove();
            const durationMs = Math.round(performance.now() - started);
            resolve({ status, message, durationMs, diagnostics: [], phases: [{ name: 'run', stdout, stderr,
                exitCode: status === 'success' ? 0 : null, durationMs }] });
        };
        const cancel = (): void => finish('cancelled', 'Execution stopped.');
        const timer = setTimeout(() => finish('timeout', 'The browser program exceeded its 5 second limit.'), 5000);
        const receive = (event: MessageEvent): void => {
            if (event.source !== frame.contentWindow || event.data?.nonce !== nonce) return;
            const message = event.data;
            if (message.type === 'ready') frame.contentWindow?.postMessage({ nonce, code, stdin }, '*');
            if (message.type === 'stdout' && typeof message.value === 'string') stdout += message.value.slice(0, 65_536);
            if (message.type === 'stderr' && typeof message.value === 'string') stderr += message.value.slice(0, 65_536);
            if (stdout.length + stderr.length > 65_536) {
                stdout = stdout.slice(0, 32_768); stderr = stderr.slice(0, 32_768);
                finish('output_limit', 'Output stopped at the 64 KB character limit.');
                return;
            }
            if (message.type === 'done') finish('success', 'Browser execution completed.');
            if (message.type === 'failed') finish('runtime_error', 'The browser program reported an error.');
        };
        window.addEventListener('message', receive);
        signal.addEventListener('abort', cancel, { once: true });
        // Only trusted bootstrap code enters srcdoc. Learner text is sent as message data.
        const bootstrap = `
            const nonce = ${JSON.stringify(nonce)};
            addEventListener('message', event => {
                if (event.source !== parent || event.data?.nonce !== nonce) return;
                const source = ${JSON.stringify(workerSource)};
                const url = URL.createObjectURL(new Blob([source], {type: 'text/javascript'}));
                const worker = new Worker(url);
                URL.revokeObjectURL(url);
                worker.onmessage = event => parent.postMessage({...event.data, nonce}, '*');
                worker.onerror = event => {
                    parent.postMessage({nonce, type:'stderr', value: String(event.message) + '\\n'}, '*');
                    parent.postMessage({nonce, type:'failed'}, '*');
                };
                worker.postMessage({code: event.data.code, stdin: event.data.stdin});
            }, {once:true});
            parent.postMessage({nonce, type:'ready'}, '*');
        `;
        frame.srcdoc = `<!doctype html><meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'nonce-${nonce}' 'unsafe-eval' blob:; worker-src blob:; connect-src 'none';"><script nonce="${nonce}">${bootstrap}<\/script>`;
        document.body.append(frame);
        if (signal.aborted) cancel();
    });
}

const workerSource = `
    const send = self.postMessage.bind(self);
    const stringify = value => {
        if (typeof value === 'string') return value.slice(0, 65536);
        if (typeof value === 'undefined') return 'undefined';
        const seen = new WeakSet();
        try { return JSON.stringify(value, (_key, item) => {
            if (typeof item === 'bigint') return String(item) + 'n';
            if (typeof item === 'object' && item !== null) {
                if (seen.has(item)) return '[Circular]';
                seen.add(item);
            }
            return item;
        }, 2)?.slice(0,65536) ?? String(value); } catch { return String(value); }
    };
    for (const name of ['log', 'info', 'warn', 'error', 'debug', 'dir', 'table']) {
        console[name] = (...args) => send({type: name === 'error' || name === 'warn' ? 'stderr' : 'stdout', value: args.map(stringify).join(' ') + '\\n'});
    }
    addEventListener('unhandledrejection', event => {
        send({type:'stderr', value:String(event.reason?.stack ?? event.reason) + '\\n'});
        send({type:'failed'});
    });
    self.onmessage = async event => {
        const lines = event.data.stdin ? event.data.stdin.replace(/\\r\\n/g, '\\n').split('\\n') : [];
        let index = 0;
        self.input = self.readline = self.prompt = (message = '') => {
            if (message) console.log(message);
            if (index >= lines.length) throw new Error('No more input. Add one value per line in Program input.');
            return lines[index++];
        };
        try {
            const fn = new Function('"use strict"; return (async () => {\\n' + event.data.code + '\\n})();');
            await fn();
            send({type:'done'});
        } catch (error) {
            send({type:'stderr', value: String(error?.stack ?? error) + '\\n'});
            send({type:'failed'});
        }
    };
`;

/** Text-only HTML/CSS preview. CSP is prepended, and the frame has no sandbox permissions. */
export function previewDocument(html: string, css: string): string {
    const parsed = new DOMParser().parseFromString(html, 'text/html');
    parsed.querySelectorAll('script, base, meta[http-equiv], link').forEach(element => element.remove());
    // Keep clicks inside this preview; external navigation is not governed by default-src.
    parsed.querySelectorAll('*').forEach(element => {
        for (const attribute of Array.from(element.attributes)) {
            if (['href', 'xlink:href', 'action', 'formaction', 'target'].includes(attribute.name)
                && !attribute.value.startsWith('#')) element.removeAttribute(attribute.name);
        }
    });
    const policy = parsed.createElement('meta');
    policy.httpEquiv = 'Content-Security-Policy';
    policy.content = "default-src 'none'; style-src 'unsafe-inline'; img-src data:; font-src 'none'; form-action 'none'; base-uri 'none';";
    parsed.head.prepend(policy);
    const style = parsed.createElement('style');
    style.textContent = css.replace(/<\/style/gi, '<\\/style');
    parsed.head.append(style);
    return '<!doctype html>\n' + parsed.documentElement.outerHTML;
}
