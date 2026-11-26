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

export interface ProjectGradeRequest {
    language: string;
    course_id: string;
    milestone_id?: string;
    portfolio_id?: string;
    source: string;
    explanation: string;
}

export interface ProjectGradeResult {
    syntax: { status: string; detail: string; diagnostics: Diagnostic[] };
    tests: Array<{ case_id: string; status: string; expected?: unknown; actual?: unknown; detail: string }>;
    handoff: { state: string; reason: string; may_review_with_ai: boolean };
    source_sha256: string;
    contract_sha256: string;
    execution_status: string;
    project_completion_status: string;
    project_complete_after_behavior: boolean;
    manual_review_requirements: string[];
    learner_explanation_received: boolean;
    ai_review_packet: null;
}
