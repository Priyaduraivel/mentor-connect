import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import { resolve } from 'path'

export default defineConfig({
  plugins: [react()],
  build: {
    outDir: 'dist',
    sourcemap: false,
  },
  assetsInclude: ['**/*.xlsx'],
  resolve: {
    alias: {
      linkifyjs: resolve(__dirname, 'node_modules/linkifyjs/dist/linkify.mjs'),
      // Force @popperjs/core to use the CommonJS build (which is complete)
      '@popperjs/core': resolve(__dirname, 'node_modules/@popperjs/core/dist/cjs/popper.js'),
    },
    // Use main (CJS) first since we're aliasing to it
    mainFields: ['browser', 'main', 'module'],
  },
  optimizeDeps: {
    include: ['linkifyjs', '@popperjs/core'],
    exclude: [
      '@gradio/client',
      '@virtuoso.dev/urx',
      'chart.js',
    ],
    entries: ['index.html', 'src/main.jsx'],
  },
  server: {
    fs: {
      allow: ['.', '..'],
      deny: ['**/backend/**'],
    },
    watch: {
      ignored: ['**/backend/**'],
    },
  },
  publicDir: 'public',
})