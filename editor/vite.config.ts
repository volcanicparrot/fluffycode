import { defineConfig } from 'vite';
import { resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const editorRoot = fileURLToPath(new URL('.', import.meta.url));

export default defineConfig({
    base: './',
    server: {
        port: 5173,
        strictPort: true,
        proxy: { '/api': { target: 'http://127.0.0.1:8787', changeOrigin: true } },
    },
    preview: {
        port: 4173,
        strictPort: true,
        proxy: { '/api': { target: 'http://127.0.0.1:8787', changeOrigin: true } },
    },
    worker: { format: 'es' },
    // scripts/build-workers.mjs bundles large workers before the main graph to bound peak memory.
    build: {
        chunkSizeWarningLimit: 4000,
        rollupOptions: {
            input: {
                studio: resolve(editorRoot, 'index.html'),
                learn: resolve(editorRoot, 'learn.html'),
            },
            maxParallelFileOps: 16,
        },
    },
});
