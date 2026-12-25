import inertia from '@inertiajs/vite';
import tailwindcss from '@tailwindcss/vite';
import vue from '@vitejs/plugin-vue';
import laravel from 'laravel-vite-plugin';
import { defineConfig, lazyPlugins } from 'vite-plus';
import { loadEnv } from 'vite';

export default defineConfig(({ mode }) => {
    const env = loadEnv(mode, process.cwd(), '');
    const appUrl = new URL(env.APP_URL || 'http://localhost:8000');
    const allowedOrigins = [appUrl.origin];
    if (appUrl.hostname === 'localhost') {
        const alternate = new URL(appUrl);
        alternate.hostname = '127.0.0.1';
        allowedOrigins.push(alternate.origin);
    }

    return {
        lint: {
            ignorePatterns: ['public/**', 'bootstrap/ssr/**', 'storage/**'],
            options: { denyWarnings: true, typeAware: true, typeCheck: true },
        },
        fmt: {
            printWidth: 120,
            tabWidth: 4,
            singleQuote: true,
            ignorePatterns: ['**/*.md', 'resources/views/**'],
        },
        plugins: lazyPlugins(() => [
            laravel({
                input: ['resources/css/app.css', 'resources/js/app.ts'],
                refresh: false,
                detectTls: false,
            }),
            inertia(),
            vue(),
            tailwindcss(),
        ]),
        server: {
            host: '0.0.0.0',
            origin: env.VITE_DEV_ORIGIN || undefined,
            port: Number(env.VITE_PORT || 5173),
            strictPort: true,
            cors: { origin: allowedOrigins },
            hmr: { host: new URL(env.VITE_DEV_ORIGIN || 'http://localhost:5173').hostname },
            watch: { ignored: ['**/storage/**'] },
        },
    };
});
