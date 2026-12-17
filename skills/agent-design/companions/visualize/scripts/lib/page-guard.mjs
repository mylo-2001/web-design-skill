// Added by mylo-2001 (2026-12-17): a lesson may come from someone else, and its scripts run when a check opens it.
// A page from disk gets only the file that the check itself opened. It cannot read other files, reach the network or a
// network share (which would send the user's login there), or open a second window, which would not have this guard.
// A page opened from an http address keeps that address; sockets and shared workers are not stopped there.
import { readFileSync } from "node:fs";
import { extname } from "node:path";
import { fileURLToPath } from "node:url";

const TYPES = { ".svg": "image/svg+xml", ".css": "text/css", ".woff2": "font/woff2", ".woff": "font/woff", ".ttf": "font/ttf" };
// No allow-popups: the browser itself then refuses every way of opening a window. The rest covers what interception does not
// see: sockets and shared workers. WebRTC has no such rule that works, so a guarded page does not get it at all.
const CSP = "sandbox allow-scripts allow-same-origin allow-forms allow-modals allow-downloads allow-pointer-lock; connect-src data: blob:; worker-src blob:";
// Chrome writes the drive letter in capitals.
const bare = (address) => address.split("#")[0].replace(/^file:\/\/\/[a-z]:/, (m) => `file:///${m[8].toUpperCase()}:`);
/** The page's own charset when it names one; UTF-8 when the bytes are UTF-8; otherwise the browser decides. */
const pageType = (body) => {
  const head = body.subarray(0, 1024).toString("latin1");
  if (/<meta[^>]+charset/i.test(head) || /^(?:\xfe\xff|\xff\xfe|\xef\xbb\xbf)/.test(head)) return "text/html";
  try { new TextDecoder("utf-8", { fatal: true }).decode(body); return "text/html; charset=utf-8"; } catch { return "text/html"; }
};

/** `folder`: one more folder (file: address ending in /) the page may read. `onBlocked`: told each refused address. */
export async function guardPage(page, { folder = null, onBlocked = () => {} } = {}) {
  const opened = new Set();
  if (folder) folder = bare(folder);
  const goto = page.goto.bind(page);
  page.goto = (address, options) => { opened.add(bare(address)); return goto(address, options); };
  await page.evaluateOnNewDocument(() => { for (const name of ["RTCPeerConnection", "webkitRTCPeerConnection"]) delete window[name]; });
  await page.setRequestInterception(true);
  page.on("request", (request) => {
    const address = bare(request.url());
    const done = (p) => p.catch(() => {});
    if (/^(?:data|blob|about):/.test(address)) return done(request.continue());
    if (address.startsWith("file:")) {
      if (opened.has(address) || (folder && address.startsWith(folder))) {
        try {
          const file = fileURLToPath(address), body = readFileSync(file);
          return done(request.respond({ status: 200, contentType: /\.html?$/i.test(file) ? pageType(body) : TYPES[extname(file).toLowerCase()] ?? "application/octet-stream", headers: { "content-security-policy": CSP, "access-control-allow-origin": "*" }, body }));
        } catch { return done(request.abort()); }
      }
    } else if ([...opened].some((o) => /^https?:/.test(o) && new URL(o).origin === new URL(address).origin)) return done(request.continue());
    onBlocked(address);
    return done(request.abort());
  });
  return page;
}
