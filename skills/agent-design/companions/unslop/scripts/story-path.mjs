import { existsSync, realpathSync, statSync } from "node:fs";
import { extname, isAbsolute, join, normalize, relative, sep } from "node:path";

// Decode a story-server request URL to its path, or null when the
// URL holds an escape that does not decode, like the `%of` in an
// unescaped `50%off.png`. decodeURIComponent throws on those, and a
// throw inside the request handler takes the whole render down.
export function decodeStoryPath(url) {
  try {
    return decodeURIComponent(new URL(url, "http://local").pathname);
  } catch {
    return null;
  }
}

// Resolve a story-server request path to a file inside root, or null
// when the path does not name a file under it. The request path has
// already had its query string stripped and its escapes decoded.
//
// A bare `target.startsWith(root)` is not enough: a sibling directory
// whose name starts with the root's (`/a/site` vs `/a/site-private`)
// passes it, and so does a symlink inside root that points outside.
// Both sides are resolved to their real paths first, and directories
// (the root included) are rejected too — they are not files to serve,
// and reading one would throw EISDIR inside the request handler.
export function resolveStoryFile(root, requestPath) {
  const target = normalize(join(root, requestPath.replace(/^\/__story\//, "/")));
  if (!existsSync(target)) return null;
  let realRoot;
  let realTarget;
  try {
    // The native call also turns a short Windows name such as ENV~1 back into .env (changed by mylo-2001, 2026-12-17).
    realRoot = realpathSync.native(root);
    realTarget = realpathSync.native(target);
  } catch {
    return null;
  }
  const rel = relative(realRoot, realTarget);
  if (rel === "" || rel === ".." || rel.startsWith(`..${sep}`) || isAbsolute(rel)) return null;
  if (rel.split(sep).some((part) => part.startsWith("."))) return null;
  if (!statSync(realTarget).isFile()) return null;
  return realTarget;
}

// Chrome refuses to run a module script, or import a JSON module, that
// comes back as application/octet-stream, so .mjs and .json need their
// real types. Images, fonts and video load whatever the type says.
const types = { ".html": "text/html", ".css": "text/css", ".js": "text/javascript", ".mjs": "text/javascript", ".json": "application/json", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp", ".avif": "image/avif", ".svg": "image/svg+xml", ".woff2": "font/woff2", ".woff": "font/woff", ".ttf": "font/ttf", ".otf": "font/otf", ".gif": "image/gif", ".ico": "image/x-icon", ".mp4": "video/mp4", ".webm": "video/webm" };

// Added by mylo-2001 (2026-12-17): the saved page may come from someone else, and it shares this server with the files next to
// it. It gets what a page shows: styles, pictures, fonts, video and scripts. Its scripts cannot read other pages, data or
// documents, and a page in a frame gets an origin of its own. Returns the headers, or null to refuse.
export function pageFileHeaders(file, dest) {
  const type = types[extname(file).toLowerCase()];
  if (!type || type === "application/json") return null;
  if (type === "text/html") return dest === "iframe" || dest === "frame" ? { "content-type": type, "content-security-policy": "sandbox allow-scripts" } : null;
  if (type === "text/javascript" && dest === "empty") return null;
  return { "content-type": type, "x-content-type-options": "nosniff" };
}

export function contentType(file) {
  return types[extname(file).toLowerCase()] ?? "application/octet-stream";
}
