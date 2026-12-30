// Runs a helper program (Claude CLI, Piper, Vosk) with input on stdin and a time limit.
import { spawn } from 'node:child_process';

/**
 * @param {string} command
 * @param {string[]} args
 * @param {object} [options]
 * @param {string | Buffer} [options.input] written to stdin
 * @param {NodeJS.ProcessEnv} [options.env]
 * @param {string} [options.cwd]
 * @param {number} [options.timeoutMs]
 * @param {string} [options.timeoutMessage]
 * @returns {Promise<{code: number | null, stdout: string, stderr: string}>} rejects only if the program
 *   cannot start or runs out of time; a non-zero exit code is returned for the caller to interpret
 */
export function run(command, args, { input = '', env = process.env, cwd, timeoutMs, timeoutMessage } = {}) {
  return new Promise((resolve, reject) => {
    const child = spawn(command, args, { env, cwd, stdio: ['pipe', 'pipe', 'pipe'] });
    let stdout = '';
    let stderr = '';
    const timer =
      timeoutMs &&
      setTimeout(() => {
        child.kill();
        reject(new Error(timeoutMessage || `${command} timed out`));
      }, timeoutMs);
    child.stdout.on('data', (d) => (stdout += d));
    child.stderr.on('data', (d) => (stderr += d));
    child.on('error', (e) => {
      clearTimeout(timer);
      reject(new Error(`could not run ${command}: ${e.message}`));
    });
    child.on('close', (code) => {
      clearTimeout(timer);
      resolve({ code, stdout, stderr });
    });
    // a child that exits early closes its stdin; without this listener the EPIPE would crash the server
    child.stdin.on('error', () => {});
    child.stdin.end(input);
  });
}
