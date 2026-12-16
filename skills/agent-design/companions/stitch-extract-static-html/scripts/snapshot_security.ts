/**
 * Security helpers for snapshot.ts.
 *
 * Modified by mylo-2001 for the agent-design bundle (2026-12-15): the
 * --no-sandbox retry needs an explicit opt-in.
 *
 * - validateSnapshotUrl restricts --url to http:/https: so headless Chrome
 *   cannot be directed at file:// or other local/opaque schemes.
 * - launchBrowserWithSandboxFallback starts Chromium with its sandbox enabled
 *   and stops when the host cannot provide it. It retries with --no-sandbox only
 *   when the user passed --allow-no-sandbox (trusted pages only).
 */

export function validateSnapshotUrl(raw: string): URL {
  let parsed: URL;
  try {
    parsed = new URL(raw);
  } catch {
    throw new Error(
      `Invalid URL: "${raw}". Must be a valid http(s) URL (e.g., http://localhost:5173)`,
    );
  }
  if (parsed.protocol !== 'http:' && parsed.protocol !== 'https:') {
    throw new Error(
      `Refusing non-http(s) URL: "${raw}". Only http:// and https:// URLs are allowed.`,
    );
  }
  return parsed;
}

export function isSandboxLaunchError(err: unknown): boolean {
  const message = err instanceof Error ? err.message : String(err ?? '');
  return /no-sandbox|sandbox|zygote|namespace|running as root/i.test(message);
}

export async function launchBrowserWithSandboxFallback<T>(
  launch: (args: string[]) => Promise<T>,
  extraArgs: string[] = [],
  allowNoSandbox = false,
): Promise<T> {
  const baseArgs = ['--disable-dev-shm-usage', ...extraArgs];
  try {
    return await launch(baseArgs);
  } catch (err) {
    if (!isSandboxLaunchError(err)) throw err;
    if (!allowNoSandbox) {
      throw new Error(
        'Chromium could not start its sandbox. Fix the sandbox on this host, or pass ' +
          `--allow-no-sandbox for a page you trust. Cause: ${err instanceof Error ? err.message : String(err)}`,
      );
    }
    console.warn('WARNING: running Chromium without its sandbox. Use this on trusted pages only.');
    return launch(['--no-sandbox', '--disable-setuid-sandbox', ...baseArgs]);
  }
}
