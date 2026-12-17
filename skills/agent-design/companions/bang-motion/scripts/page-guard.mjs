// Added by mylo-2001 (2026-12-17): helpers for opening pages that may be untrusted.
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';

export const LAUNCH = { ignoreDefaultArgs: ['--disable-popup-blocking'] };
// No allow-popups: a second window would not have this guard, so the browser itself refuses every way of opening one.
const CSP = "sandbox allow-scripts allow-same-origin allow-forms allow-modals allow-downloads allow-pointer-lock";

/** The page's own charset when it names one; UTF-8 when the bytes are UTF-8; otherwise the browser decides. */
const pageType = (body) => {
  const head = body.subarray(0, 1024).toString('latin1');
  if (/<meta[^>]+charset/i.test(head) || /^(?:\xfe\xff|\xff\xfe|\xef\xbb\xbf)/.test(head)) return 'text/html';
  try { new TextDecoder('utf-8', { fatal: true }).decode(body); return 'text/html; charset=utf-8'; } catch { return 'text/html'; }
};

// A page opened from disk must not reach a network share: that sends the user's login to the host.
export async function guardPage(page) {
  await page.setRequestInterception(true);
  page.on('request', (r) => {
    const done = (p) => p.catch(() => {});
    let u;
    try { u = new URL(r.url()); } catch { return done(r.abort()); }
    if (u.protocol !== 'file:') return done(r.continue());
    if (u.host !== '' || /^\/[\\/]/.test(u.pathname)) return done(r.abort());
    if (r.resourceType() !== 'document') return done(r.continue());
    try {
      const svg = /\.svg$/i.test(u.pathname);
      if (!svg && !/\.html?$/i.test(u.pathname)) return done(r.abort());
      const body = readFileSync(fileURLToPath(u));
      return done(r.respond({ status: 200, contentType: svg ? 'image/svg+xml' : pageType(body), headers: { 'content-security-policy': CSP }, body }));
    } catch { return done(r.abort()); }
  });
  return page;
}
