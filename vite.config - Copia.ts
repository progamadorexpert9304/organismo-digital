import { defineConfig } from 'vite';
import glsl from 'vite-plugin-glsl';
import wasm from 'vite-plugin-wasm';
import topLevelAwait from 'vite-plugin-top-level-await';

export default defineConfig({
  plugins: [
    glsl({ include:['**/*.glsl', '**/*.vert', '**/*.frag'] }),
    wasm(),
    topLevelAwait()
  ],
  server: {
    headers: { // Necessário para Multithread WASM e SharedArrayBuffer
      "Cross-Origin-Opener-Policy": "same-origin",
      "Cross-Origin-Embedder-Policy": "require-corp",
    }
  }
});