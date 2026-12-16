/**
 * Added by mylo-2001 for the agent-design bundle (2026-12-16).
 *
 * Removes everything that could run from captured markup. The function is sent
 * to a browser page as source text, so it must not use anything outside itself.
 * It parses into an inert DOMParser document: nothing loads or runs there.
 *
 * The final output must be cleaned in a blank page of its own, never in the
 * captured page, whose scripts can replace built-in functions.
 */
export function sanitizeMarkup(html: string, fullDocument: boolean): string {
  const doc = new DOMParser().parseFromString(String(html), 'text/html');
  const clean = (root: Document | DocumentFragment) => {
    // noscript parses differently with scripting on and off, so it can hide markup.
    root.querySelectorAll('script, noscript, iframe, frame, object, embed, base, meta[http-equiv="refresh" i]')
      .forEach((el) => el.remove());
    root.querySelectorAll('*').forEach((el) => {
      const target = (el.getAttribute('attributeName') || '').trim().toLowerCase();
      if (/^(?:animate\w*|set)$/i.test(el.localName) && /^(?:xlink:)?href$|^on/.test(target)) {
        el.remove();
        return;
      }
      for (const attr of Array.from(el.attributes)) {
        const name = attr.name.toLowerCase();
        // eslint-disable-next-line no-control-regex
        const value = attr.value.replace(/[\u0000-\u0020]/g, '').toLowerCase();
        const isUrl = ['href', 'src', 'action', 'formaction', 'xlink:href', 'data'].includes(name);
        if (name.startsWith('on') || name === 'srcdoc' ||
            (isUrl && /^(?:javascript|vbscript|data:text\/html)/.test(value))) {
          el.removeAttribute(attr.name);
        }
      }
      if (el instanceof HTMLTemplateElement) clean(el.content);
    });
  };
  clean(doc);
  if (!fullDocument) return doc.head.innerHTML + doc.body.innerHTML;
  const csp = doc.createElement('meta');
  csp.httpEquiv = 'Content-Security-Policy';
  csp.content = "script-src 'none'; object-src 'none'; frame-src 'none'; base-uri 'none'";
  doc.head.prepend(csp);
  return '<!DOCTYPE html>\n' + doc.documentElement.outerHTML;
}

/** Source text of sanitizeMarkup; __name is a helper that tsx adds to functions. */
export const SANITIZE_SOURCE = `((__name) => (${sanitizeMarkup.toString()}))((fn) => fn)`;
