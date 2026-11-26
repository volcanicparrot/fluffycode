// Bundle workers serially with esbuild so the large TypeScript AST never enters
// the main Rollup graph. No downloads, package installation or user code execution.
import { build, version as esbuildVersion } from 'esbuild';
import { readFile, writeFile, mkdir, access, copyFile } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';
import path from 'node:path';

const root = fileURLToPath(new URL('../', import.meta.url));
const monaco = path.join(root, 'node_modules', 'monaco-editor');
const output = path.join(root, 'public', 'editor-workers');
const { version } = JSON.parse(await readFile(path.join(monaco, 'package.json'), 'utf8'));
const fingerprint = JSON.stringify({ schema: 1, monaco: version, esbuild: esbuildVersion });
const entries = {
    editor: 'editor/editor.worker.js',
    typescript: 'language/typescript/ts.worker.js',
    html: 'language/html/html.worker.js',
    css: 'language/css/css.worker.js',
    json: 'language/json/json.worker.js',
};
let cached = false;
try {
    cached = await readFile(path.join(output, 'version.json'), 'utf8') === fingerprint;
    for (const name of Object.keys(entries)) await access(path.join(output, name + '.js'));
} catch { cached = false; }
if (!cached) {
    await mkdir(output, { recursive: true });
    for (const [name, entry] of Object.entries(entries)) {
        console.log(`Bundling Monaco ${name} worker…`);
        await build({ entryPoints: [path.join(monaco, 'esm', 'vs', entry)],
            outfile: path.join(output, name + '.js'), bundle: true, format: 'esm',
            platform: 'browser', target: 'es2022', minify: true, legalComments: 'eof' });
    }
    await copyFile(path.join(monaco, 'LICENSE'), path.join(output, 'LICENSE.monaco.txt')).catch(async () => {
        await copyFile(path.join(monaco, 'LICENSE.txt'), path.join(output, 'LICENSE.monaco.txt'));
    });
    await writeFile(path.join(output, 'version.json'), fingerprint);
}
