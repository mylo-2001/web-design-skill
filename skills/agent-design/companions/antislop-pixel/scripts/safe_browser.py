"""Open pages that may be untrusted: Chromium with its sandbox, and no access to network shares. Added by mylo-2001 (2026-12-17)."""
import os
import re
import urllib.parse

NETWORK_PATH_RE = re.compile(r"[\\/](?:[\\/]|\?\?[\\/])")


def is_network_path(value):
    """True for \\\\host\\share, //host/share and file://host/share. Touching one sends the user's login to that host."""
    text = urllib.parse.unquote(str(value)).strip()
    if re.match(r"file:", text, re.I):
        rest = text[5:].replace("\\", "/")
        return not re.match(r"/(?://)?(?!/)", rest)
    return bool(NETWORK_PATH_RE.match(text))


def launch(playwright, **options):
    if os.environ.get("ANTISLOP_PIXEL_NO_SANDBOX") == "1":
        return playwright.chromium.launch(**options)
    try:
        return playwright.chromium.launch(chromium_sandbox=True, **options)
    except Exception as error:
        if "sandbox" in str(error).lower():
            raise SystemExit("Chromium cannot start its sandbox on this system. For pages you trust, set ANTISLOP_PIXEL_NO_SANDBOX=1 and run again.")
        raise


def guard(context):
    """Refuse every request of the page that would leave this computer through a file address."""
    def check(route):
        if is_network_path(route.request.url):
            route.abort()
        else:
            route.continue_()
    context.route(re.compile(r"^file:", re.I), check)
