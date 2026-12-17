/**
 * Added by mylo-2001 for the agent-design bundle (2026-12-16).
 *
 * Removes everything that could run from captured markup. The function is sent
 * to a browser page as source text, so it must not use anything outside itself.
 * It parses into an inert DOMParser document: nothing loads or runs there.
 *
 * The final output must be cleaned in a blank page of its own, never in the
 * captured page, whose scripts can replace built-in functions.
 *
 * Markup such as <form><input name="attributes"> or <img name="head"> shadows
 * DOM properties, so untrusted nodes are only read through prototype accessors.
 */
export function sanitizeMarkup(html: string, fullDocument: boolean): string {
  const getter = (proto: object, name: string) => {
    const get = Object.getOwnPropertyDescriptor(proto, name)!.get!;
    return (node: unknown) => get.call(node);
  };
  const E = Element.prototype;
  const attributesOf = getter(E, 'attributes');
  const localNameOf = getter(E, 'localName');
  const namespaceOf = getter(E, 'namespaceURI');
  const innerOf = getter(E, 'innerHTML');
  const outerOf = getter(E, 'outerHTML');
  const textOf = getter(Node.prototype, 'textContent');
  const rootOf = getter(Document.prototype, 'documentElement');
  const headOf = getter(Document.prototype, 'head');
  const bodyOf = getter(Document.prototype, 'body');
  const contentOf = getter(HTMLTemplateElement.prototype, 'content');
  const setText = Object.getOwnPropertyDescriptor(Node.prototype, 'textContent')!.set!;

  const HTML_NS = 'http://www.w3.org/1999/xhtml';
  // math and the raw-text elements can parse differently the second time.
  const BANNED = new Set([
    'script', 'noscript', 'iframe', 'frame', 'frameset', 'object', 'embed', 'applet', 'base', 'portal',
    'math', 'annotation-xml', 'mglyph', 'malignmark', 'xmp', 'noembed', 'noframes', 'plaintext',
  ]);
  const RAW_IN_SVG = new Set(['style', 'title', 'textarea', 'desc']);

  const clean = (root: Element | DocumentFragment) => {
    const walker = Document.prototype.createTreeWalker.call(
      document, root, NodeFilter.SHOW_ELEMENT | NodeFilter.SHOW_COMMENT | NodeFilter.SHOW_PROCESSING_INSTRUCTION);
    const nodes: Node[] = [];
    if (root instanceof Element) nodes.push(root);
    while (walker.nextNode()) nodes.push(walker.currentNode);
    for (const node of nodes) {
      if (!(node instanceof Element)) {
        CharacterData.prototype.remove.call(node as CharacterData);
        continue;
      }
      const tag = String(localNameOf(node)).toLowerCase();
      const isHtml = namespaceOf(node) === HTML_NS;
      const inSvg = !isHtml || E.closest.call(node, 'svg') !== null;
      const attr = (name: string) => (E.getAttribute.call(node, name) || '').trim().toLowerCase();
      const animatesUrl = /^(?:animate\w*|set)$/.test(tag) &&
        /^(?:xlink:)?href$|^on/.test(attr('attributeName'));
      const refreshes = tag === 'meta' && attr('http-equiv') === 'refresh';
      if (BANNED.has(tag) || animatesUrl || refreshes) {
        E.remove.call(node);
        continue;
      }
      if (inSvg && RAW_IN_SVG.has(tag)) {
        const text = String(textOf(node));
        if (text.includes('<')) {
          E.remove.call(node);
          continue;
        }
        setText.call(node, text);
      }
      for (const a of Array.from(attributesOf(node) as NamedNodeMap)) {
        const name = a.name.toLowerCase();
        // eslint-disable-next-line no-control-regex
        const value = a.value.replace(/[\u0000-\u0020]/g, '').toLowerCase();
        const isUrl = /^(?:href|src|action|formaction|data|.*:href)$/.test(name);
        if (name.startsWith('on') || name === 'srcdoc' ||
            (isUrl && /^(?:javascript|vbscript|data:(?:text\/html|application\/xhtml))/.test(value))) {
          E.removeAttributeNode.call(node, a);
          continue;
        }
        // Added 2026-12-17: on Windows a saved page that names file://host or //host sends the user's login to that host.
        if (!/^(?:href|src|srcset|imagesrcset|action|formaction|data|poster|background|cite|ping|longdesc|manifest|lowsrc|dynsrc|.*:href)$/.test(name)) continue;
        // eslint-disable-next-line no-control-regex
        const address = a.value.replace(/[\u0000-\u0020]/g, '').replace(/\\/g, '/');
        if (/^file:/i.test(address) || (/srcset$/.test(name) && /(?:^|,)(?:file:|\/\/)/i.test(address))) {
          E.removeAttributeNode.call(node, a);
        } else if (address.startsWith('//')) {
          E.setAttributeNS.call(node, a.namespaceURI, a.name, 'https:' + address);
        }
      }
      if (node instanceof HTMLTemplateElement) clean(contentOf(node) as DocumentFragment);
    }
  };

  let openTag = '';
  const pass = (input: string): string => {
    const doc = new DOMParser().parseFromString(input, 'text/html');
    const root = rootOf(doc) as Element;
    clean(root);
    const head = innerOf(headOf(doc)) as string;
    const body = bodyOf(doc) as Element | null;
    if (!fullDocument) return head + (body ? innerOf(body) : '');
    openTag = String(outerOf(Node.prototype.cloneNode.call(root, false))).replace(/<\/html>$/, '');
    return `${openTag}<head>${head}</head>${body ? outerOf(body) : '<body></body>'}</html>`;
  };

  // Clean until a new parse changes nothing, so what was checked is what opens.
  let current = pass(String(html));
  let stable = false;
  for (let i = 0; i < 8 && !stable; i++) {
    const next = pass(current);
    stable = next === current;
    current = next;
  }
  if (!stable) throw new Error('Markup keeps changing when parsed again; refusing to use it.');
  if (!fullDocument) return current;

  // The policy is fixed text ahead of anything captured, not a node in its DOM.
  const csp = '<meta http-equiv="Content-Security-Policy" content="' +
    "script-src 'none'; object-src 'none'; frame-src 'none'; base-uri 'none'; connect-src 'none'; " +
    "img-src data: blob: https: http:; media-src data: blob: https: http:; font-src data: https: http:; " +
    "style-src 'unsafe-inline' data: https: http:" + '">';
  const at = openTag.length + '<head>'.length;
  return '<!DOCTYPE html>\n' + current.slice(0, at) + csp + current.slice(at);
}

/** Source text of sanitizeMarkup; __name is a helper that tsx adds to functions. */
export const SANITIZE_SOURCE = `((__name) => (${sanitizeMarkup.toString()}))((fn) => fn)`;
