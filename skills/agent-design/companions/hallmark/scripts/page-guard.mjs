// Added by mylo-2001 (2026-12-17): helpers for opening pages that may be untrusted.
import { realpathSync } from 'node:fs';
import { createRequire } from 'node:module';
import { dirname, isAbsolute, join, relative } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

// A page opened from disk must not reach a network share: that sends the user's login to the host.
// Windows and tabs opened by the page would not have this guard, so they are kept in the same tab.
export const LAUNCH = { ignoreDefaultArgs: ['--disable-popup-blocking'] };
export async function guardPage(page) {
  await page.evaluateOnNewDocument(() => {
    const same = (el) => { if (el && el.hasAttribute('target')) el.setAttribute('target', '_self'); };
    Object.defineProperty(window, 'open', { value: () => null, writable: false, configurable: false });
    window.addEventListener('click', (e) => { for (const el of e.composedPath()) if (el instanceof Element && el.hasAttribute('target')) same(el); }, true);
    window.addEventListener('submit', (e) => { same(e.target); if (e.submitter) e.submitter.removeAttribute('formtarget'); }, true);
    const submit = HTMLFormElement.prototype.submit;
    HTMLFormElement.prototype.submit = function () { Element.prototype.removeAttribute.call(this, 'target'); return submit.call(this); };
  });
  await page.setRequestInterception(true);
  page.on('request', (r) => {
    let share = false;
    try { const u = new URL(r.url()); share = u.protocol === 'file:' && (u.host !== '' || /^\/[\\/]/.test(u.pathname)); } catch {}
    (share ? r.abort() : r.continue()).catch(() => {});
  });
  return page;
}

// A page that lies on a network share cannot be opened under this guard; say so instead of showing an empty page.
export function assertLocal(path) {
  if (/^[\\/]{2}/.test(path)) throw new Error(`${path} is on a network share. Copy it to a local disk and run again.`);
  return path;
}

// Node also looks in the folders above. From the skill's own folder those may belong to an untrusted project, so only a
// copy inside the skill counts there. A folder the user names in HALLMARK_PUPPETEER, or the global one, is used as given.
const SKILL = join(dirname(fileURLToPath(import.meta.url)), '..');
export async function loadPuppeteer(root, own = false) {
  for (const name of ['puppeteer-core', 'puppeteer']) {
    try {
      const found = createRequire(join(root, 'noop.js')).resolve(name);
      const way = relative(realpathSync(SKILL), realpathSync(found));
      if (own && (/^\.\.(?:[\\/]|$)/.test(way) || isAbsolute(way))) continue;
      const mod = (await import(pathToFileURL(found).href)).default;
      if (mod) return mod;
    } catch {}
  }
  return null;
}
