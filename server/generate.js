// Text → scene: asks Claude to write a scene module. Uses the Claude API when ANTHROPIC_API_KEY is set,
// otherwise the logged-in Claude Code CLI (headless, all tools disabled, so it can only write text).
import { readFile } from 'node:fs/promises';
import path from 'node:path';
import Anthropic from '@anthropic-ai/sdk';
import { ROOT } from './config.js';
import { HttpError } from './http.js';
import { run } from './process.js';

const MODEL = process.env.SCENE_MODEL || 'claude-opus-5-5';
const CLI_TIMEOUT_MS = 15 * 60 * 1000;

// The prompt lives in scene-prompt.txt; {{EXAMPLE_SCENE}} is replaced with a real scene from this project.
const [promptTemplate, exampleScene] = await Promise.all([
  readFile(path.join(ROOT, 'server/scene-prompt.txt'), 'utf8'),
  readFile(path.join(ROOT, 'src/scenes/05-walk.js'), 'utf8'),
]);
const SYSTEM = promptTemplate.trimEnd().replace('{{EXAMPLE_SCENE}}', () => exampleScene);

let client;
const getClient = () => (client ||= new Anthropic()); // reads ANTHROPIC_API_KEY

/** The request sent to Claude: a new scene, a change to an existing one, or a repair after a browser error. */
export function userMessage({ prompt, code, error }) {
  if (code && error) {
    return `The scene module below threw an error in the browser:\n${error}\n\nOriginal request: ${prompt}\n\n\`\`\`js\n${code}\n\`\`\`\n\nFix it and return the complete corrected module.`;
  }
  if (code) {
    return `Here is the current scene module:\n\`\`\`js\n${code}\n\`\`\`\n\nChange it as follows: ${prompt}\n\nReturn the complete updated module.`;
  }
  return `Create a scene: ${prompt}`;
}

/** Pulls the scene module out of Claude's reply (a fenced js block, or bare code). */
export function extractModule(text) {
  const match = text.match(/```(?:js|javascript)?\s*\n([\s\S]*?)```/);
  const code = (match ? match[1] : text).trim();
  if (!/export\s+default/.test(code)) throw new Error('Claude did not return a scene module. Try again.');
  return code;
}

export const slug = (text) =>
  text
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-|-$/g, '')
    .slice(0, 40) || 'scene';

/** Reuses the file name when refining or repairing; otherwise derives a new one from the prompt. */
export function sceneFileName({ prompt, file }, now = Date.now()) {
  return /^[a-z0-9-]+\.js$/.test(file || '') ? file : `${slug(prompt)}-${now.toString(36)}.js`;
}

async function generateWithCli(body) {
  const args = ['-p', '--system-prompt', SYSTEM, '--tools', '', '--output-format', 'json', '--no-session-persistence'];
  args.push('--effort', process.env.SCENE_EFFORT || 'medium');
  if (process.env.SCENE_MODEL) args.push('--model', process.env.SCENE_MODEL);
  const { stdout, stderr } = await run('claude', args, {
    cwd: ROOT,
    input: userMessage(body),
    timeoutMs: CLI_TIMEOUT_MS,
    timeoutMessage: 'Claude CLI timed out after 15 minutes. Try a shorter prompt with fewer shots.',
  });
  let result;
  try {
    result = JSON.parse(stdout);
  } catch {
    throw new Error(`Claude CLI failed: ${(stderr || stdout).slice(0, 300)}`);
  }
  if (result.is_error) throw new Error(result.result || 'Claude CLI returned an error');
  return result.result;
}

async function generateWithApi(body) {
  const stream = getClient().beta.messages.stream({
    model: MODEL,
    max_tokens: 64000,
    output_config: { effort: 'medium' },
    betas: ['server-side-fallback-2026-07-01'],
    fallbacks: 'default',
    system: SYSTEM,
    messages: [{ role: 'user', content: userMessage(body) }],
  });
  const message = await stream.finalMessage();
  if (message.stop_reason === 'refusal') throw new Error('Claude declined this request. Try a different prompt.');
  if (message.stop_reason === 'max_tokens')
    throw new Error('The response was cut off (max_tokens). Try a simpler scene.');
  return message.content
    .filter((block) => block.type === 'text')
    .map((block) => block.text)
    .join('\n');
}

export const usesApi = () => Boolean(process.env.ANTHROPIC_API_KEY);

/** @returns {Promise<string>} the source of a scene module */
export async function generateScene(body) {
  try {
    return extractModule(await (usesApi() ? generateWithApi(body) : generateWithCli(body)));
  } catch (e) {
    if (e instanceof Anthropic.AuthenticationError || /API key|apiKey|authentication/i.test(e.message)) {
      throw new HttpError(503, 'No valid Anthropic API key. Restart the server with ANTHROPIC_API_KEY=... npm start');
    }
    if (e instanceof Anthropic.RateLimitError)
      throw new HttpError(429, 'Rate limited by the API, wait a bit and retry.');
    if (e instanceof Anthropic.APIError) throw new HttpError(502, `API error ${e.status}: ${e.message}`);
    throw e;
  }
}
