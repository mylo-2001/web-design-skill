// Shared helpers: where the skill lives, and bundling a page's code (three.js included) into one file.
// Changed by mylo-2001: tool() and inside() added; see the notes there.
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {createRequire} from 'node:module';

export const SKILL = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const require = createRequire(path.join(SKILL, 'package.json'));
const esbuild = require('esbuild');

/** a program by its full path from PATH: on Windows a bare name is looked up in the current folder first */
export function tool(name) {
  const ends = process.platform === 'win32' ? ['.exe'] : [''];
  for (const d of (process.env.PATH ?? process.env.Path ?? '').split(path.delimiter))
    if (path.isAbsolute(d)) for (const e of ends) if (fs.existsSync(path.join(d, name + e))) return path.join(d, name + e);
  throw new Error(`${name} was not found on PATH`);
}

/** a path from outside (a model's own file list, a request) joined to a folder, or null when it would leave it */
export function inside(dir, rel) {
  const base = path.resolve(dir);
  const p = path.resolve(base, String(rel).replace(/^[\\/]+/, ''));
  if (!p.startsWith(base + path.sep) || p.slice(base.length).includes(':')) return null;
  try {
    return fs.realpathSync(p).startsWith(fs.realpathSync(base) + path.sep) ? p : null;
  } catch {
    return p;
  }
}

/** bundle an entry file into one ES module string; three is resolved from the skill's own copy */
export async function bundle(entry, {minify = false, outfile} = {}) {
  const r = await esbuild.build({
    entryPoints: [entry],
    bundle: true,
    format: 'esm',
    target: 'es2022',
    minify,
    write: !!outfile,
    outfile,
    nodePaths: [path.join(SKILL, 'node_modules')],
    logLevel: 'error',
  });
  return outfile ? outfile : r.outputFiles[0].text;
}
