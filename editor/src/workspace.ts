import { createWorkspace, getLanguage } from './languages';
import type { Workspace } from './types';

export const MAX_FILES = 24;
export const MAX_FILE_BYTES = 128_000;
export const MAX_PROJECT_BYTES = 512_000;
const encoder = new TextEncoder();
export const byteLength = (value: string): number => encoder.encode(value).length;

export function validatePath(path: string): void {
    if (path.length > 120 || !/^[A-Za-z0-9_][A-Za-z0-9_./-]*$/.test(path)
        || path.split('/').some(part => !part || part === '.' || part === '..' || part.startsWith('.'))
        || path.includes('\\') || path.includes(':') || path.includes('//')
        || path.split('/').some(part => /^(con|prn|aux|nul|com[1-9]|lpt[1-9])(\.|$)/i.test(part) || part.endsWith('.'))) {
        throw new Error('Use a relative file path, for example main.py or src/helpers.py. Hidden paths and reserved system names are not allowed.');
    }
}

export function validateWorkspace(input: unknown): Workspace {
    if (!input || typeof input !== 'object') throw new Error('Not a FluffyCode workspace.');
    const value = input as Workspace;
    if (value.version !== 1 || typeof value.language !== 'string') throw new Error('Unsupported workspace version.');
    getLanguage(value.language);
    if (!Array.isArray(value.files) || !value.files.length || value.files.length > MAX_FILES) throw new Error(`A workspace needs 1–${MAX_FILES} files.`);
    const paths = new Set<string>();
    let total = 0;
    for (const file of value.files) {
        if (!file || typeof file.path !== 'string' || typeof file.content !== 'string') throw new Error('Each file needs a path and text content.');
        validatePath(file.path);
        const normalized = file.path.toLowerCase();
        if (paths.has(normalized)) throw new Error('File paths must be unique, including letter case.');
        for (const existing of paths) {
            if (existing.startsWith(normalized + '/') || normalized.startsWith(existing + '/')) throw new Error('A file cannot also be a directory.');
        }
        paths.add(normalized);
        if (byteLength(file.content) > MAX_FILE_BYTES) throw new Error(`${file.path} exceeds the 128 KB file limit.`);
        total += byteLength(file.content);
    }
    if (total > MAX_PROJECT_BYTES) throw new Error('The workspace exceeds the 512 KB source limit.');
    if (typeof value.stdin !== 'string' || byteLength(value.stdin) > 16_000) throw new Error('Program input exceeds the 16 KB limit.');
    if (!value.files.some(file => file.path === value.active) || !value.files.some(file => file.path === value.entry)) throw new Error('Active and entry files must exist.');
    return { version: 1, language: value.language, active: value.active, entry: value.entry,
        stdin: value.stdin, files: value.files.map(file => ({ path: file.path, content: file.content })) };
}

export class WorkspaceStore {
    private key(id: string): string { return `fluffycode:workspace:v1:${id}`; }
    load(id: string): Workspace {
        const stored = localStorage.getItem(this.key(id));
        return stored === null ? createWorkspace(id) : validateWorkspace(JSON.parse(stored));
    }
    save(value: Workspace): void {
        localStorage.setItem(this.key(value.language), JSON.stringify(validateWorkspace(value)));
    }
}
