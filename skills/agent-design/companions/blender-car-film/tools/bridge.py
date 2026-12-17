# Live bridge: Blender listens on 127.0.0.1:9876, runs Python sent to it on the main thread.
# Changed by mylo-2001 (2026-12-17): any web page can reach a local port, so code runs only when it starts with the secret
# that this script writes to ~/.blender-live-bridge for send.py. Every start makes a new one.
import bpy, socket, traceback, io, contextlib, json, hmac, os, secrets, sys, time
TOKEN = secrets.token_hex(32)
TOKEN_FILE = os.path.join(os.path.expanduser("~"), ".blender-live-bridge")
MAX_BYTES = 32 * 1024 * 1024
srv = socket.socket()
# On Windows SO_REUSEADDR would let another program take the same port.
srv.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE if sys.platform == "win32" else socket.SO_REUSEADDR, 1)
srv.bind(("127.0.0.1", 9876)); srv.listen(1); srv.setblocking(False)
if os.path.lexists(TOKEN_FILE): os.remove(TOKEN_FILE)
with os.fdopen(os.open(TOKEN_FILE, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "w") as f: f.write(TOKEN)
NS = {"bpy": bpy}
def receive(conn):
    """The code that was sent, or None when the secret is missing or wrong."""
    head, end, data = (TOKEN + "\n").encode(), time.monotonic() + 5, b""
    # A connection without the secret may hold Blender only for a moment.
    conn.settimeout(0.25)
    while not data.endswith(b"\0END\0"):
        if time.monotonic() > end or len(data) > MAX_BYTES: return None
        chunk = conn.recv(65536)
        if not chunk: return None
        data += chunk
        if len(data) >= len(head) and not hmac.compare_digest(data[:len(head)], head): return None
        if len(data) >= len(head): conn.settimeout(2)
    return data[len(head):-5].decode("utf-8") if hmac.compare_digest(data[:len(head)], head) else None
def tick():
    try:
        conn, _ = srv.accept()
    except BlockingIOError:
        return 0.2
    with conn:
        try:
            code = receive(conn)
        except (OSError, UnicodeDecodeError):
            code = None
        if code is None: return 0.2
        out = io.StringIO()
        try:
            with contextlib.redirect_stdout(out):
                exec(compile(code, "<live>", "exec"), NS)
            res = {"ok": True, "out": out.getvalue()}
        except Exception:
            res = {"ok": False, "out": out.getvalue(), "err": traceback.format_exc()[-3000:]}
        try:
            conn.settimeout(30); conn.sendall(json.dumps(res).encode())
        except OSError:
            pass
    return 0.05
bpy.app.timers.register(tick, persistent=True)
print("BRIDGE READY 9876")
