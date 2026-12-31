// added by mylo-2001, 2026-12-31. Playwright is loaded from this skill's own node_modules only, and so is everything
// Playwright itself asks for. Node's own lookup also reads every node_modules above the starting folder and NODE_PATH;
// when the skill is installed inside a project, that is the project's code (ws, for one, asks for an optional 'bufferutil').
import Module, { createRequire } from 'node:module';
import { existsSync, realpathSync } from 'node:fs';
import { isAbsolute, join, relative, resolve, sep } from 'node:path';
import { fileURLToPath } from 'node:url';

export const SKILL = resolve(fileURLToPath(new URL('..', import.meta.url)));

function within(root, path) {
  try {
    const rel = relative(root, realpathSync(path));
    return rel !== '' && rel !== '..' && !rel.startsWith('..' + sep) && !isAbsolute(rel);
  } catch { return false; }
}

function keepLoadsInside(root) {
  const inside = path => within(root, path);
  const refuse = (what, code) => { throw Object.assign(new Error(`${what} is outside ${root}, so it was not loaded`), { code }); };
  if (Module.registerHooks) {
    const insideUrl = url => !!url?.startsWith('file:') && inside(fileURLToPath(url));
    Module.registerHooks({ resolve(specifier, context, next) {
      const found = next(specifier, context);
      if (insideUrl(context.parentURL) && found.url.startsWith('file:') && !insideUrl(found.url))
        refuse(specifier, [...(context.conditions ?? [])].includes('require') ? 'MODULE_NOT_FOUND' : 'ERR_MODULE_NOT_FOUND');
      return found;
    } });
  } else { // Node before 22.15: covers require(), which is how Playwright loads its parts
    const original = Module._resolveFilename;
    Module._resolveFilename = function (request, parent, ...rest) {
      const found = original.call(this, request, parent, ...rest);
      if (parent?.filename && inside(parent.filename) && isAbsolute(found) && !inside(found)) refuse(request, 'MODULE_NOT_FOUND');
      return found;
    };
  }
}

export async function loadChromium() {
  const folder = join(SKILL, 'node_modules');
  const need = createRequire(import.meta.url);
  for (const name of ['playwright-core', 'playwright']) {
    const dir = join(folder, name);
    if (!existsSync(join(dir, 'package.json'))) continue;
    const root = realpathSync(folder);
    const entry = need.resolve(dir);
    if (!within(root, entry)) throw new Error(`${dir} leads outside ${root}, so it was not loaded`);
    process.env.WS_NO_BUFFER_UTIL = '1'; process.env.WS_NO_UTF_8_VALIDATE = '1';
    keepLoadsInside(root);
    return need(entry).chromium;
  }
  throw new Error(`playwright-core not found. After asking the user, run: npm i --prefix "${SKILL}" playwright-core`);
}
