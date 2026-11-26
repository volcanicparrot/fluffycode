export interface SourceFile {
    path: string;
    content: string;
}

export interface Workspace {
    version: 1;
    language: string;
    entry: string;
    active: string;
    files: SourceFile[];
    stdin: string;
}

export interface Diagnostic {
    path: string;
    line: number;
    column: number;
    endLine?: number;
    endColumn?: number;
    severity: 'error' | 'warning' | 'info';
    message: string;
    source: string;
}

export type Action = 'check' | 'run';
export type RunStatus = 'success' | 'compile_error' | 'runtime_error' | 'timeout'
    | 'cancelled' | 'unavailable' | 'output_limit' | 'resource_limit';

export interface Phase {
    name: 'compile' | 'run';
    stdout: string;
    stderr: string;
    exitCode: number | null;
    durationMs: number;
}

export interface RunResult {
    status: RunStatus;
    message: string;
    diagnostics: Diagnostic[];
    phases: Phase[];
    durationMs: number;
}

export interface Submission {
    language: string;
    entry: string;
    files: SourceFile[];
    stdin: string;
    action: Action;
}

export interface RuntimeCapability {
    id: string;
    image: string | null;
    installed: boolean;
    check: boolean;
    run: boolean;
    note: string;
}

export interface RuntimeProvider {
    execute(submission: Submission, signal: AbortSignal): Promise<RunResult>;
}
