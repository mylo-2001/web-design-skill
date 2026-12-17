"""Freeze a live capture into clean HTML + external styles.css with automatic state deltas.

Usage:
  python scripts/freeze.py <workdir> [--out <deliver_dir>] [--html dom.html] [--dump dump.json]
                           [--states state2.json state3.json ...] [--no-inline-css] [--no-js]

Reads capture outputs from <workdir> and writes ONLY clean deliverables (`index.html`,
`styles.css`) into <--out> (defaults to <workdir>). Masks stay in <workdir>.
"""
import argparse
import difflib
import json
import pathlib
import re
import urllib.parse
from html.parser import HTMLParser

STATE_NAME_RE = re.compile(r"^[A-Za-z0-9_-]+$")


def safe_state_name(raw, fallback="state"):
    name = str(raw or fallback).strip()
    if not STATE_NAME_RE.fullmatch(name):
        raise ValueError(f"Invalid state name {raw!r}; only letters, digits, '_' and '-' are allowed.")
    return name


def safe_work_path(work, rel_name):
    base = work.resolve()
    target = (base / rel_name).resolve()
    if not target.is_relative_to(base):
        raise ValueError(f"Path escapes workdir: {rel_name!r}")
    return target

LOCK = [
    "display", "position", "top", "right", "bottom", "left",
    "width", "height", "minWidth", "maxWidth", "minHeight", "maxHeight",
    "marginTop", "marginRight", "marginBottom", "marginLeft",
    "paddingTop", "paddingRight", "paddingBottom", "paddingLeft",
    "borderTopWidth", "borderRightWidth", "borderBottomWidth", "borderLeftWidth",
    "borderTopColor", "borderRightColor", "borderBottomColor", "borderLeftColor",
    "borderTopStyle", "borderRightStyle", "borderBottomStyle", "borderLeftStyle",
    "borderRadius", "boxSizing",
    "backgroundColor", "backgroundImage", "backgroundSize", "backgroundPosition",
    "color", "fontFamily", "fontSize", "fontWeight", "fontStyle", "lineHeight",
    "letterSpacing", "fontVariationSettings",
    "textAlign", "textTransform", "textDecoration", "whiteSpace",
    "boxShadow", "opacity", "visibility", "transform", "translate", "rotate", "scale",
    "overflow", "zIndex",
    "flexDirection", "flexWrap", "justifyContent", "alignItems", "gap",
    "gridTemplateColumns", "gridTemplateRows",
]

BACKGROUND = {"backgroundColor", "backgroundImage", "backgroundSize", "backgroundPosition"}
PHOTO_AREA = 3600
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
MEDIA_PLACEHOLDER = '<div data-px="{id}" class="px-media"></div>'
LOGO_PLACEHOLDER = '<div data-px="{id}" class="px-logo">LOGO</div>'


def kebab(prop):
    return re.sub(r"(?<!^)(?=[A-Z])", "-", prop).lower()


def absolutize_css_urls(css_txt, css_origin_url):
    def sub_url(m):
        q = m.group(1) or ""
        val = m.group(2).strip()
        if not val or val.startswith(("data:", "http://", "https://", "#")):
            return m.group(0)
        return f"url({q}{urllib.parse.urljoin(css_origin_url, val)}{q})"
    return re.sub(r'url\(\s*(["\']?)([^)"\']+)\1\s*\)', sub_url, css_txt)


def replace_blocks(html, tag, fn):
    """Replace <tag ...>...</tag> up to the first closing tag, in one pass. Changed by mylo-2001 (2026-12-17): the regex was slow on purpose-made pages."""
    opening, closing = re.compile(rf"<{tag}\b[^>]*>", re.I), re.compile(rf"</{tag}>", re.I)
    first, out, pos, at = re.compile(rf"<{tag}\b", re.I), [], 0, 0
    while True:
        hint = first.search(html, at)
        start = hint and opening.match(html, hint.start())
        end = start and closing.search(html, start.end())
        if not end:
            return "".join(out) + html[pos:]
        out += [html[pos:start.start()], fn(html[start.start():end.end()], start.end() - start.start())]
        pos = at = end.end()


def extract_and_inline_css(head_html, base_url, cached_css=None, inline=True):
    chunks = []
    cache = cached_css or {}

    def sub_link(m):
        tag = m.group(0)
        href = re.search(r'href=["\']([^"\']+)', tag)
        if not href:
            return tag
        url = urllib.parse.urljoin(base_url, href.group(1))
        if urllib.parse.urlsplit(url).scheme.lower() not in ("http", "https"):
            return tag
        if inline and url in cache:
            css = cache[url]
            chunks.append(f"/* {url} */\n{absolutize_css_urls(css, url)}")
            return ""
        return re.sub(r'href=["\'][^"\']+["\']', f'href="{url}"', tag, count=1)

    head_html = re.sub(r'<link\b[^<>]*rel=["\']?stylesheet["\']?[^<>]*>', sub_link, head_html, flags=re.I)
    head_html = replace_blocks(
        head_html, "style",
        lambda whole, start: whole[:start] + absolutize_css_urls(whole[start:-8], base_url) + whole[-8:],
    )
    return head_html, chunks


def strip_noise(html):
    html = replace_blocks(html, "script", lambda whole, start: "")
    html = replace_blocks(html, "iframe", lambda whole, start: "")
    html = re.sub(r"\son\w+\s*=\s*(\"[^\"]*\"|'[^']*'|[^\s>]+)", "", html, flags=re.I)
    html = re.sub(r'<base\b[^<>]*>', "", html, flags=re.I)
    html = re.sub(r'<link\b[^<>]*\.js["\'][^<>]*>', "", html, flags=re.I)
    return html


# Added by mylo-2001 (2026-12-17): the captured page is untrusted. Everything written to index.html is parsed and
# written again from an allowlist, so leftovers of the regex clean-up above cannot run.
SAFE_TAGS = set("""html head body title meta link style a abbr address article aside audio b bdi bdo blockquote br button
caption center cite code col colgroup data dd del details dfn dialog div dl dt em fieldset figcaption figure font footer form
h1 h2 h3 h4 h5 h6 header hgroup hr i img input ins kbd label legend li main map area mark menu meter nav ol optgroup option
output p picture pre progress q rp rt ruby s samp search section select slot small source span strong sub summary sup table
tbody td textarea tfoot th thead time tr track tt u ul var video wbr svg g path rect circle ellipse line polyline polygon
text tspan textpath defs use symbol clippath mask pattern marker lineargradient radialgradient stop image view desc filter
feblend fecolormatrix fecomponenttransfer fecomposite feconvolvematrix fediffuselighting fedisplacementmap fedistantlight
fedropshadow feflood fefunca fefuncb fefuncg fefuncr fegaussianblur feimage femerge femergenode femorphology feoffset
fepointlight fespecularlighting fespotlight fetile feturbulence foreignobject""".split())
DROP_CONTENT = {"script", "iframe", "noscript", "template", "xmp", "noembed", "noframes", "plaintext"}
DROP_ATTRS = {"charset", "accept-charset", "srcdoc", "action", "formaction", "ping", "http-equiv", "manifest", "codebase", "archive", "srcset", "imagesrcset",
              "attributionsrc", "lowsrc", "dynsrc", "xml:base"}
URL_ATTRS = {"href", "src", "xlink:href", "poster", "background", "cite", "data", "longdesc", "usemap"}
CUSTOM_TAG_RE = re.compile(r"^[a-z][a-z0-9]*(?:-[a-z0-9]+)+$")
CSS_ATTRS = {"style", "fill", "stroke", "filter", "mask", "clip-path", "cursor", "marker", "marker-start", "marker-mid", "marker-end"}
ATTR_RE = re.compile(r"^[a-z_][a-z0-9_:.-]*$")


def safe_target(value, data=r"(?:image/|font/|application/(?:octet-stream|vnd\.ms-fontobject|(?:x-)?font))"):
    """Return the address to write, or None. A file opened from disk must never reach a network share or file:."""
    url = value.strip("".join(map(chr, range(33))))
    url = re.sub(r"[\x00-\x20\x7f-\x9f\u200b-\u200f\u2028\u2029\ufeff]", "", url) if re.match(r"[^/?#]*:", url) else re.sub(r"[\t\r\n]", "", url)
    if re.match(r"[\\/]{2}", url):
        host = url.replace("\\", "/").lstrip("/")
        return "https://" + host if host else None
    scheme = re.match(r"([^/?#:\\]*):", url)
    if not scheme:
        return value
    name = scheme.group(1).lower()
    if name in ("http", "https") or (name == "data" and data and re.match(data, url[5:], re.I)):
        return value
    return None


CSS_ESCAPE_RE = re.compile(r"\\(?:([0-9a-fA-F]{1,6})[ \t\n]?|([^\n]))")
CSS_IDENT = r"(?:[\w-]|[^\x00-\x7f]|\\[0-9a-fA-F]{1,6}[ \t\n]?|\\[^\n0-9a-fA-F])+"
CSS_TOKEN_RE = re.compile(
    r"(?P<comment>/\*[\s\S]*?(?:\*/|\Z))"
    r"|(?P<cdo><!--)"
    r"|(?P<string>\"(?:[^\"\\\n]|\\[\s\S]|\\\Z)*(?:\"|(?=\n)|\Z)|'(?:[^'\\\n]|\\[\s\S]|\\\Z)*(?:'|(?=\n)|\Z))"
    r"|(?P<word>[@#]?" + CSS_IDENT + r")(?P<call>\()?"
    r"|(?P<other>[\s\S])")
CSS_URL_REST_RE = re.compile(r"(?:[^)\\]|\\[\s\S]|\\\Z)*(?:\)|\Z)")


def css_decode(text):
    def sub(m):
        if not m.group(1):
            return m.group(2)
        n = int(m.group(1), 16)
        return chr(n) if 0 < n < 0x110000 and not 0xD800 <= n < 0xE000 else "\ufffd"
    return CSS_ESCAPE_RE.sub(sub, text.replace("\\\n", ""))


def css_quote(text):
    return '"' + re.sub(r'[\x00-\x1f\x7f"\\<&]', lambda m: f"\\{ord(m.group(0)):x} ", text) + '"'


def safe_css(css):
    """Copy CSS token by token and check every address, also inside strings (image-set, @import, custom properties)."""
    css = css.replace("\r\n", "\n").replace("\r", "\n").replace("\f", "\n").replace("\x00", "\ufffd")
    out, pos, importing, in_url = [], 0, False, False
    while pos < len(css):
        m = CSS_TOKEN_RE.match(css, pos)
        pos = m.end()
        raw = m.group(0)
        if m.group("string"):
            value = css_decode(raw[1:-1] if len(raw) > 1 and raw[-1] == raw[0] else raw[1:])
            lead = re.sub(r"[\t\r\n]", "", value.lstrip("".join(map(chr, range(33))))).lower()
            if importing or in_url or re.match(r"[\\/]{2}[^\s]|file:|data:text", lead):
                target = safe_target(value, None if importing else r"(?:image/|font/|application/(?:octet-stream|vnd\.ms-fontobject|(?:x-)?font))")
                raw = raw if target == value and len(raw) > 1 and raw[-1] == raw[0] else css_quote(target or "")
            elif len(raw) < 2 or raw[-1] != raw[0]:
                raw = css_quote(value)
            in_url = False
        elif m.group("word"):
            word = css_decode(m.group("word")).lower()
            in_url = False
            if word == "@import":
                importing = True
            if m.group("call") and word in ("url", "src"):
                rest = re.compile(r"[ \t\n]*").match(css, pos)
                if css[rest.end():rest.end() + 1] in ('"', "'") or word == "src":
                    in_url, pos, raw = True, rest.end(), word + "("
                else:
                    body = CSS_URL_REST_RE.match(css, rest.end())
                    pos = body.end()
                    text = body.group(0)
                    text = (text[:-1] if text.endswith(")") else text).strip(" \t\n")
                    target = None if re.search(r"[\s\"'(]", re.sub(CSS_ESCAPE_RE, "", text)) else safe_target(css_decode(text), None if importing else r"(?:image/|font/|application/(?:octet-stream|vnd\.ms-fontobject|(?:x-)?font))")
                    raw = f"url({css_quote(target)})" if target is not None else 'url("")'
        elif m.group("other"):
            if raw in ";{}":
                importing = False
            if raw not in " \t\n":
                in_url = False
        out.append(raw)
    return "".join(out)


def safe_url(tag, value):
    if tag in ("use", "feimage"):
        return value if value.strip().startswith("#") else None
    if re.match(r"\s*(?:mailto|tel):", value, re.I) and tag in ("a", "area"):
        return value
    return safe_target(value, r"image/(?:png|jpe?g|gif|webp|avif|svg\+xml|x-icon)[;,]" if tag in ("img", "image", "source", "video", "link") else None)


class SafeWriter(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.skip, self.depth, self.in_style, self.css = [], None, 0, False, []

    def handle_decl(self, decl):
        if decl.lower().startswith("doctype"):
            self.out.append("<!doctype html>")

    def handle_starttag(self, tag, attrs):
        if self.skip:
            self.depth += tag == self.skip
            return
        if tag in DROP_CONTENT:
            self.skip, self.depth = tag, 1
            return
        if tag not in SAFE_TAGS and not CUSTOM_TAG_RE.match(tag):
            return
        names = {k: (v or "") for k, v in attrs}
        # the output is always UTF-8; another charset would move the quotes the check relied on
        if tag == "meta" and ("http-equiv" in names or "charset" in names):
            return
        if tag == "link" and not set(names.get("rel", "").lower().split()) & {"stylesheet", "icon"}:
            return
        kept = []
        for k, v in names.items():
            if k.startswith("on") or k in DROP_ATTRS or not ATTR_RE.match(k):
                continue
            if k in URL_ATTRS:
                v = safe_url(tag, v)
                if v is None:
                    continue
            elif k in CSS_ATTRS:
                v = safe_css(v)
            v = v.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;").replace(">", "&gt;")
            kept.append(f' {k}="{v}"')
        self.out.append(f"<{tag}{''.join(kept)}>")
        self.in_style = tag == "style"

    def handle_startendtag(self, tag, attrs):
        if self.skip or tag in DROP_CONTENT:
            return
        size = len(self.out)
        self.handle_starttag(tag, attrs)
        if len(self.out) > size and tag not in VOID:
            self.out.append(f"</{tag}>")
        self.in_style = False

    def handle_endtag(self, tag):
        if self.skip:
            if tag == self.skip:
                self.depth -= 1
                if not self.depth:
                    self.skip = None
            return
        if tag == "style":
            self.end_style()
        if tag not in VOID and (tag in SAFE_TAGS or CUSTOM_TAG_RE.match(tag)):
            self.out.append(f"</{tag}>")

    def handle_data(self, data):
        if self.skip:
            return
        if self.in_style:
            self.css.append(data)
        else:
            self.out.append(data.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


    def end_style(self):
        # "<" is escaped before the check, so the text that is checked is the text that is written
        css = "".join(self.css).replace("\\<", "<").replace("<", "\\3c ")
        # inside <svg> the browser decodes &quot; and &#47; in a style, so "&" is escaped before the check too
        self.out.append(safe_css(re.sub(r"\\?&(?=[#\w])", r"\\26 ", css)))
        self.in_style, self.css = False, []


def sanitize_html(html):
    w = SafeWriter()
    w.feed(re.sub(r"[\x00-\x08\x0b\x0e-\x1f]", "", html))
    w.close()
    if w.in_style:
        w.end_style()
        w.out.append("</style>")
    return "".join(w.out)


def absolutize_html_attrs(html, base_url):
    origin = "{0.scheme}://{0.netloc}".format(urllib.parse.urlsplit(base_url))
    return re.sub(r'(\b(?:href|src)=["\'])/([^/"\'])', rf'\1{origin}/\2', html)


def replace_logos_and_media(html, by_id, logos, placeholders):
    # 1. Replace <svg ...> logos flagged by capture.py
    def sub_svg(tag, start):
        idm = re.search(r'data-px="(\d+)"', tag)
        if idm and int(idm.group(1)) in logos:
            return LOGO_PLACEHOLDER.format(id=idm.group(1))
        return tag

    html = replace_blocks(html, "svg", sub_svg)

    # 2. Replace <img> logos & large images
    def sub_img(m):
        tag = m.group(0)
        idm = re.search(r'data-px="(\d+)"', tag)
        if not idm:
            return ""
        idx = int(idm.group(1))
        if idx in logos:
            return LOGO_PLACEHOLDER.format(id=idx)
        rec = by_id.get(idx)
        if rec and rec["box"]["w"] * rec["box"]["h"] <= PHOTO_AREA:
            return tag
        return MEDIA_PLACEHOLDER.format(id=idx)

    html = re.sub(r"<img\b[^<>]*>", sub_img, html, flags=re.I)

    # 3. Replace <video> elements
    html = replace_blocks(
        html, "video",
        lambda whole, start: (lambda idm: MEDIA_PLACEHOLDER.format(id=idm.group(1)) if idm else "")(re.search(r'data-px="(\d+)"', whole)),
    )
    return html


def should_skip_prop(prop, val, st):
    if val in (None, ""):
        return True
    disp = st.get("display", "")
    pos = st.get("position", "")
    if prop in ("top", "right", "bottom", "left") and pos == "static":
        return True
    if prop in ("flexDirection", "flexWrap", "justifyContent", "alignItems", "gap") and "flex" not in disp and "grid" not in disp:
        return True
    if prop in ("gridTemplateColumns", "gridTemplateRows") and val == "none":
        return True
    if prop == "backgroundSize" and st.get("backgroundImage", "none") == "none":
        return True
    if prop == "backgroundPosition" and st.get("backgroundImage", "none") == "none":
        return True
    for side in ("Top", "Right", "Bottom", "Left"):
        if st.get(f"border{side}Style") == "none" and prop in (f"border{side}Width", f"border{side}Color"):
            return True
    defaults = {
        "transform": "none", "translate": "none", "rotate": "none", "scale": "none",
        "boxShadow": "none", "backgroundImage": "none", "fontStyle": "normal",
        "textTransform": "none", "textDecoration": "none", "letterSpacing": "normal",
        "fontVariationSettings": "normal", "whiteSpace": "normal",
        "opacity": "1", "visibility": "visible", "overflow": "visible",
        "zIndex": "auto", "minWidth": "auto", "maxWidth": "none",
        "minHeight": "auto", "maxHeight": "none",
    }
    if prop in defaults and val == defaults[prop]:
        return True
    return False


def format_rule(selector, st, skip_bg=False, force_props=None, overrides=None):
    parts = []
    for p in LOCK:
        if skip_bg and p in BACKGROUND:
            continue
        if overrides and p in overrides:
            v = overrides[p]
            parts.append(f"{kebab(p)}:{v} !important;")
            continue
        v = st.get(p)
        if not (force_props and p in force_props) and should_skip_prop(p, v, st):
            continue
        if v not in (None, ""):
            parts.append(f"{kebab(p)}:{v} !important;")
    if skip_bg:
        parts.append("background:#e5e5e5 !important;background-image:none !important;")
    return f"{selector}{{{''.join(parts)}}}" if parts else ""


def direct_children_map(html_text):
    """Map data-px element id -> direct DOM child data-px ids."""
    children = {}
    stack = []

    class Walker(HTMLParser):
        def __init__(self):
            super().__init__(convert_charrefs=False)

        def handle_starttag(self, tag, attrs):
            t = tag.lower()
            d = dict(attrs)
            px = int(d["data-px"]) if d.get("data-px", "").isdigit() else None
            if px is not None:
                for _, p_id in reversed(stack):
                    if p_id is not None:
                        children.setdefault(p_id, []).append(px)
                        break
            if t not in VOID:
                stack.append((t, px))

        def handle_startendtag(self, tag, attrs):
            d = dict(attrs)
            px = int(d["data-px"]) if d.get("data-px", "").isdigit() else None
            if px is not None:
                for _, p_id in reversed(stack):
                    if p_id is not None:
                        children.setdefault(p_id, []).append(px)
                        break

        def handle_endtag(self, tag):
            t = tag.lower()
            if t in VOID:
                return
            for i in range(len(stack) - 1, -1, -1):
                if stack[i][0] == t:
                    del stack[i:]
                    break

    Walker().feed(html_text)
    return children


def single_column_flex_wraps(elements, by_id, children_map):
    """Prevent false 2nd-column wraps on height-locked single-column flex-col-wrap boxes."""
    guarded = set()
    for el in elements:
        st = el.get("style") or {}
        if "flex" not in st.get("display", "") or st.get("flexDirection") != "column" or st.get("flexWrap") != "wrap":
            continue
        kids = [
            by_id[cid] for cid in children_map.get(el["id"], [])
            if cid in by_id and by_id[cid]["box"]["w"] > 0 and by_id[cid]["box"]["h"] > 0
            and (by_id[cid].get("style") or {}).get("position") not in ("absolute", "fixed")
        ]
        wrapped_cols = False
        for i in range(len(kids)):
            a = kids[i]["box"]
            for j in range(i + 1, len(kids)):
                b = kids[j]["box"]
                if min(a["y"] + a["h"], b["y"] + b["h"]) - max(a["y"], b["y"]) > 2:
                    wrapped_cols = True
                    break
            if wrapped_cols:
                break
        if not wrapped_cols:
            guarded.add(el["id"])
    return guarded


def rules_from_elements(elements, logos, placeholders, nowrap_ids=None):
    out = []
    for el in elements:
        st = el.get("style") or {}
        is_media = el["id"] in placeholders
        if el.get("isImage") and el["tag"] not in ("img", "svg") and el["box"]["w"] * el["box"]["h"] > PHOTO_AREA:
            is_media = True
        overrides = {"flexWrap": "nowrap"} if nowrap_ids and el["id"] in nowrap_ids else None
        rule = format_rule(f'[data-px="{el["id"]}"]', st, skip_bg=is_media, overrides=overrides)
        if rule:
            out.append(rule)
    return "\n".join(out)


def body_direct_children(html_text):
    spans = []
    line_offsets = [0]
    for line in html_text.splitlines(True):
        line_offsets.append(line_offsets[-1] + len(line))

    class P(HTMLParser):
        def __init__(self):
            super().__init__(convert_charrefs=False)
            self.in_body = False
            self.depth = 0
            self.cur_start = None

        def off(self):
            ln, col = self.getpos()
            return line_offsets[ln - 1] + col

        def handle_starttag(self, tag, attrs):
            t = tag.lower()
            if t == "body":
                self.in_body = True
                return
            if not self.in_body or t in VOID:
                return
            if self.depth == 0:
                self.cur_start = (t, dict(attrs), self.off())
            self.depth += 1

        def handle_endtag(self, tag):
            t = tag.lower()
            if t == "body":
                self.in_body = False
                return
            if self.in_body and t not in VOID:
                self.depth -= 1
                if self.depth == 0 and self.cur_start is not None:
                    tag0, attrs0, st0 = self.cur_start
                    end_pos = html_text.find(">", self.off()) + 1
                    spans.append((tag0, attrs0, st0, end_pos))
                    self.cur_start = None

    p = P()
    p.feed(html_text)
    return spans


def stamp_subtree(raw_frag, new_attr, state_els_slice_finder):
    """Assign unique data-px-sN indices to elements in a new portal fragment."""
    line_offsets = [0]
    for line in raw_frag.splitlines(True):
        line_offsets.append(line_offsets[-1] + len(line))
    tags_found = []

    class Walker(HTMLParser):
        def __init__(self):
            super().__init__(convert_charrefs=False)

        def off(self):
            ln, col = self.getpos()
            return line_offsets[ln - 1] + col

        def handle_starttag(self, tag, attrs):
            st = self.off()
            gt = raw_frag.find(">", st)
            d = dict(attrs)
            tags_found.append((st, gt + 1, tag.lower(), d))

        def handle_startendtag(self, tag, attrs):
            self.handle_starttag(tag, attrs)

    w = Walker()
    w.feed(raw_frag)
    matched = state_els_slice_finder(tags_found)
    parts = []
    last = 0
    for idx, (st, en, tag_name, _) in enumerate(tags_found):
        el_rec = matched[idx] if idx < len(matched) else None
        raw_tag = raw_frag[st:en]
        cleaned = re.sub(r'\sdata-px="[^"]*"', "", raw_tag)
        m_name = re.match(r"^<([^\s/>]+)", cleaned)
        if el_rec is not None:
            attr_str = f' {new_attr}="{el_rec["id"]}"'
            cleaned = cleaned[:m_name.end()] + attr_str + cleaned[m_name.end():]
        parts.append(raw_frag[last:st])
        parts.append(cleaned)
        last = en
    parts.append(raw_frag[last:])
    return "".join(parts), [m for m in matched if m is not None]


def match_base_to_state(base_els, st_els):
    """Map base element id -> state element record, tolerating portal/focus-guard insertions."""
    by_sig = {}
    b_sigs = [(e["tag"], (e.get("attrs") or {}).get("class", ""), e.get("text", "")) for e in base_els]
    s_sigs = [(e["tag"], (e.get("attrs") or {}).get("class", ""), e.get("text", "")) for e in st_els]
    sm = difflib.SequenceMatcher(None, b_sigs, s_sigs, autojunk=False)
    mapping = {}
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                mapping[base_els[i1 + k]["id"]] = st_els[j1 + k]
    return mapping


def compute_masks(elements, logos, placeholders, dsf):
    masks = []
    for el in elements:
        if el["id"] in logos or el["id"] in placeholders:
            b = el["box"]
            if b["w"] <= 0 or b["h"] <= 0 or b["x"] + b["w"] <= 0:
                continue
            masks.append({
                "name": f"{'logo' if el['id'] in logos else 'placeholder'}-{el['id']}",
                "x": round(b["x"] * dsf), "y": round(b["y"] * dsf),
                "w": round(b["w"] * dsf), "h": round(b["h"] * dsf),
            })
    return masks


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("workdir", help="capture folder (e.g. .antislop-pixel)")
    ap.add_argument("--out", help="clean deliverable folder (defaults to workdir)")
    ap.add_argument("--html", default="dom.html")
    ap.add_argument("--dump", default="dump.json")
    ap.add_argument("--states", nargs="*", help="state JSON files (e.g. state2.json state3.json)")
    ap.add_argument("--no-inline-css", action="store_true", help="keep external stylesheet links instead of inlining into styles.css")
    ap.add_argument("--no-js", action="store_true", help="omit the tiny state-wiring helper script")
    a = ap.parse_args()

    work = pathlib.Path(a.workdir)
    out = pathlib.Path(a.out) if a.out else work
    out.mkdir(parents=True, exist_ok=True)

    dump = json.loads(safe_work_path(work, a.dump).read_text(encoding="utf-8-sig"))
    dom_html = safe_work_path(work, a.html).read_text(encoding="utf-8")
    sheets_path = work / "stylesheets.json"
    cached_css = json.loads(sheets_path.read_text(encoding="utf-8-sig")) if sheets_path.exists() else {}
    dsf = float(dump.get("viewport", {}).get("dsf", 1.0))
    base_url = dump["url"]
    els = dump["elements"]
    by_id = {el["id"]: el for el in els}

    logos = {el["id"] for el in els if el.get("isLogo") and el["box"]["w"] > 0 and el["box"]["h"] > 0}
    placeholders = {el["id"] for el in els if el.get("isImage") and el["id"] not in logos and el["box"]["w"] * el["box"]["h"] > PHOTO_AREA}

    cleaned = strip_noise(dom_html)
    head_part, body_part = cleaned.split("</head>", 1)
    head_part, inlined_chunks = extract_and_inline_css(head_part, base_url, cached_css=cached_css, inline=not a.no_inline_css)
    head_part = absolutize_html_attrs(head_part, base_url)
    body_part = absolutize_html_attrs(body_part, base_url)
    body_part = replace_logos_and_media(body_part, by_id, logos, placeholders)

    nowrap_ids = single_column_flex_wraps(els, by_id, direct_children_map(dom_html))
    css_parts = []
    css_parts.extend(inlined_chunks)
    css_parts.append("html,body{scrollbar-width:none;}html::-webkit-scrollbar,body::-webkit-scrollbar{display:none;}*,*::before,*::after{content-visibility:visible!important;}")
    css_parts.append(".px-logo{display:inline-flex!important;align-items:center!important;justify-content:center!important;background:#e5e5e5!important;color:#555!important;font:600 12px/1 sans-serif!important;box-sizing:border-box!important;}")
    css_parts.append(".px-media{background:#e5e5e5!important;background-image:none!important;box-sizing:border-box!important;}")
    css_parts.append("/* === Base computed rules === */\n" + rules_from_elements(els, logos, placeholders, nowrap_ids=nowrap_ids))

    masks = compute_masks(els, logos, placeholders, dsf)
    (work / "masks.json").write_text(json.dumps(masks, indent=1), encoding="utf-8")

    # Process state deltas if --states provided
    portal_html_blocks = []
    state_triggers = []
    if a.states:
        css_parts.append(".px-portal{display:none!important;}")
        base_children = body_direct_children(dom_html)
        base_child_ids = {attrs.get("id") for _, attrs, _, _ in base_children if attrs.get("id")}
        for idx_s, st_arg in enumerate(a.states, start=2):
            st_cand = pathlib.Path(st_arg)
            st_path = st_cand.resolve() if st_cand.exists() else safe_work_path(work, st_arg)
            st_data = json.loads(st_path.read_text(encoding="utf-8-sig"))
            st_name = safe_state_name(st_data.get("state") or st_path.stem)
            cls_name = f"state-{idx_s}"
            state_triggers.append([st_data.get("selector", ""), st_data.get("action", "click"), cls_name])
            st_els = st_data["elements"]

            # 1. Diff existing base DOM styles & positional shifts
            mapping = match_base_to_state(els, st_els)
            st_css = [f"/* === State {idx_s}: {st_name} ({st_data.get('action')} {st_data.get('selector')}) === */"]
            for b_id, s_el in mapping.items():
                b_el = by_id[b_id]
                diffs = {p: s_el["style"].get(p) for p in LOCK if s_el["style"].get(p) != b_el["style"].get(p) and s_el["style"].get(p) not in (None, "")}
                if s_el["box"] != b_el["box"] and not diffs.get("translate") and s_el["style"].get("position") == b_el["style"].get("position"):
                    dx = s_el["box"]["x"] - b_el["box"]["x"]
                    dy = s_el["box"]["y"] - b_el["box"]["y"]
                    if (dx or dy) and max(abs(dx), abs(dy)) < 80 and abs(s_el["box"]["w"] - b_el["box"]["w"]) <= 1:
                        diffs["translate"] = "0px" if s_el["style"].get("translate") == "none" else s_el["style"].get("translate", "0px")
                if diffs:
                    rule = "".join(f"{kebab(p)}:{v} !important;" for p, v in diffs.items())
                    st_css.append(f'body.{cls_name} [data-px="{b_id}"]{{{rule}}}')

            # 2. Extract any newly added portal elements from <name>.html
            st_html_file = safe_work_path(work, f"{st_name}.html")
            if st_html_file.exists():
                st_html_raw = st_html_file.read_text(encoding="utf-8")
                st_children = body_direct_children(st_html_raw)
                st_by_id = {e["id"]: e for e in st_els}
                new_frags = []
                portal_els = []
                for c_tag, c_attrs, c_s, c_e in st_children:
                    if c_tag in ("script", "next-route-announcer"):
                        continue
                    c_id = c_attrs.get("id")
                    c_px = c_attrs.get("data-px")
                    is_new_portal = (
                        c_attrs.get("role") in ("dialog", "menu", "listbox", "alertdialog")
                        or any("portal" in k for k in c_attrs)
                        or (c_id and c_id not in base_child_ids)
                        or (not c_id and c_px and int(c_px) not in by_id)
                    )
                    if is_new_portal:
                        frag = st_html_raw[c_s:c_e]
                        frag = absolutize_html_attrs(strip_noise(frag), base_url)
                        s_attr = f"data-px-s{idx_s}"

                        def finder(tags_found):
                            res = []
                            for _, _, tname, dattrs in tags_found:
                                pxv = dattrs.get("data-px")
                                if pxv and int(pxv) in st_by_id:
                                    res.append(st_by_id[int(pxv)])
                                else:
                                    res.append(None)
                            return res

                        stamped, matched_els = stamp_subtree(frag, s_attr, finder)
                        new_frags.append(stamped)
                        portal_els.extend(matched_els)
                        st_css.append(f'body.{cls_name} .px-portal[data-portal="{cls_name}"]{{display:block!important;}}')
                        for pel in matched_els:
                            is_pm = pel.get("isImage") and pel["box"]["w"] * pel["box"]["h"] > PHOTO_AREA
                            r_css = format_rule(f'body.{cls_name} [{s_attr}="{pel["id"]}"]', pel["style"], skip_bg=is_pm)
                            if r_css:
                                st_css.append(r_css)
                if new_frags:
                    portal_html_blocks.append(f'<div class="px-portal" data-portal="{cls_name}">{"".join(new_frags)}</div>')
            css_parts.append("\n".join(st_css))
            safe_work_path(work, f"{st_name}-masks.json").write_text(json.dumps(masks, indent=1), encoding="utf-8")

    styles_path = out / "styles.css"
    styles_path.write_text(safe_css("\n\n".join(p for p in css_parts if p)), encoding="utf-8-sig")

    # Inject styles.css link + optional portals + ultra-thin (<15 line) interactive script
    head_part = re.sub(r"(<head\b[^>]*>|\Z)", r'\1<meta charset="utf-8">', sanitize_html(head_part), count=1) + '<link rel="stylesheet" href="styles.css">'
    body_part = sanitize_html(body_part)
    end_body = body_part.rfind("</body>")
    extras = sanitize_html("".join(portal_html_blocks))
    if state_triggers and not a.no_js:
        tr_json = json.dumps(state_triggers).replace("<", "\\u003c")
        extras += (
            '<script>(function(){'
            'var s=new URLSearchParams(location.search).get("state");'
            'if(s)document.body.classList.add("state-"+s);'
            f'var tr={tr_json};'
            'tr.forEach(function(t){var el=document.querySelector(t[0]);if(!el)return;'
            'var ev=t[1]==="hover"?"mouseenter":t[1]==="focus"?"focus":"click";'
            'el.addEventListener(ev,function(e){if(ev==="click")e.preventDefault();'
            'tr.forEach(function(o){if(o[2]!==t[2])document.body.classList.remove(o[2]);});'
            'document.body.classList.toggle(t[2]);});});'
            '})();</script>'
        )
    if end_body != -1:
        body_part = body_part[:end_body] + extras + body_part[end_body:]
    else:
        body_part += extras

    (out / "index.html").write_text(head_part + "</head>" + body_part, encoding="utf-8-sig")  # the mark at the start beats any other charset
    print(f"froze {len(els)} elements -> {out / 'index.html'} + styles.css ({styles_path.stat().st_size // 1024} KB) | masks {len(masks)} | states {len(a.states or [])}")


if __name__ == "__main__":
    main()
