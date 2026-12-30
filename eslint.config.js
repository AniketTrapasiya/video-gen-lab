import js from '@eslint/js';
import globals from 'globals';

export default [
  // vendored code, dependencies, and scene modules written by the generator are not linted
  {
    ignores: ['node_modules/', '.pydeps/', 'src/vendor/', 'generated/', 'shots/', 'voices/', 'exports/', 'tts-cache/'],
  },
  js.configs.recommended,
  {
    rules: {
      eqeqeq: ['error', 'always'],
      'no-var': 'error',
      'prefer-const': 'error',
      'no-unused-vars': ['error', { argsIgnorePattern: '^_', caughtErrors: 'none' }],
      'no-empty': ['error', { allowEmptyCatch: true }],
    },
  },
  { files: ['src/**/*.js'], languageOptions: { globals: globals.browser } },
  { files: ['src/lib/export/worker.js'], languageOptions: { globals: globals.worker } },
  {
    files: ['server.js', 'server/**/*.js', 'tests/**/*.{js,mjs}', 'tools/**/*.mjs', 'eslint.config.js'],
    languageOptions: { globals: globals.node },
  },
];
