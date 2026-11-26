import type { ProjectGradeRequest, ProjectGradeResult, RunResult, RuntimeCapability, RuntimeProvider, Submission } from './types';

export class SandboxProvider implements RuntimeProvider {
    private token: string | null = null;
    constructor(private readonly base = '/api') {}

    private async request<T>(path: string, options: RequestInit = {}): Promise<T> {
        const response = await fetch(this.base + path, { ...options, cache: 'no-store',
            headers: { 'Content-Type': 'application/json', ...(this.token ? { Authorization: `Bearer ${this.token}` } : {}), ...options.headers } });
        const body = await response.json().catch(() => ({ error: 'The compiler service returned an invalid response.' }));
        if (!response.ok) throw new Error(body.error ?? `Compiler service returned ${response.status}.`);
        return body as T;
    }

    async connect(): Promise<{ runtimes: RuntimeCapability[]; docker: boolean }> {
        const session = await this.request<{ token: string }>('/session', { signal: AbortSignal.timeout(4000) });
        this.token = session.token;
        return this.request('/capabilities', { signal: AbortSignal.timeout(8000) });
    }

    async execute(submission: Submission, signal: AbortSignal): Promise<RunResult> {
        signal.throwIfAborted();
        if (!this.token) await this.connect();
        let jobId: string | undefined;
        const cancel = (): void => {
            if (jobId) void this.request(`/jobs/${jobId}`, { method: 'DELETE', signal: AbortSignal.timeout(5000), keepalive: true }).catch(() => {});
        };
        signal.addEventListener('abort', cancel, { once: true });
        try {
            // Do not abort job creation: if the server has accepted it, obtain its ID so it can be cancelled.
            const accepted = await this.request<{ id: string }>('/jobs', { method: 'POST', body: JSON.stringify(submission), signal: AbortSignal.timeout(8000) });
            jobId = accepted.id;
            if (signal.aborted) { cancel(); signal.throwIfAborted(); }
            for (;;) {
                const job = await this.request<{ state: string; result?: RunResult }>(`/jobs/${jobId}`, { signal: AbortSignal.any([signal, AbortSignal.timeout(6000)]) });
                if (job.result) return job.result;
                await new Promise<void>((resolve, reject) => {
                    const onAbort = (): void => { clearTimeout(timer); reject(new DOMException('Cancelled', 'AbortError')); };
                    const timer = setTimeout(() => { signal.removeEventListener('abort', onAbort); resolve(); }, 180);
                    signal.addEventListener('abort', onAbort, { once: true });
                    if (signal.aborted) onAbort();
                });
            }
        } catch (error) {
            cancel();
            throw error;
        } finally {
            signal.removeEventListener('abort', cancel);
        }
    }

    async grade(request: ProjectGradeRequest, signal?: AbortSignal): Promise<ProjectGradeResult> {
        if (!this.token) await this.connect();
        return this.request<ProjectGradeResult>('/check', {
            method: 'POST', body: JSON.stringify(request), signal: signal ? AbortSignal.any([signal, AbortSignal.timeout(20000)]) : AbortSignal.timeout(20000),
        });
    }
}
