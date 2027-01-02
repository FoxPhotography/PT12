import { defineConfig, type Plugin } from 'vite';
import react from '@vitejs/plugin-react';

const APP_BUILD_ID = `${Date.now().toString(36)}`;

function emitVersionManifest(): Plugin {
  const payload = JSON.stringify({ buildId: APP_BUILD_ID });
  return {
    name: 'emit-version-manifest',
    configureServer(server) {
      server.middlewares.use('/version.json', (_req, res) => {
        res.setHeader('Content-Type', 'application/json; charset=utf-8');
        res.setHeader('Cache-Control', 'no-cache, no-store, must-revalidate');
        res.end(payload);
      });
    },
    generateBundle() {
      this.emitFile({
        type: 'asset',
        fileName: 'version.json',
        source: payload,
      });
    },
  };
}

export default defineConfig({
  plugins: [react(), emitVersionManifest()],
  define: {
    __APP_BUILD_ID__: JSON.stringify(APP_BUILD_ID),
  },
  build: {
    outDir: 'dist',
    emptyOutDir: true,
    target: 'es2020',
  },
});
