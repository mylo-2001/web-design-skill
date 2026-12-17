# usage: python send.py file.py   (or -c "code")
import os, socket, sys, json
code = sys.argv[2] if sys.argv[1] == "-c" else open(sys.argv[1], encoding="utf-8").read()
# Changed by mylo-2001 (2026-12-17): the bridge only runs code that comes with the secret it wrote at start.
try:
    token = open(os.path.join(os.path.expanduser("~"), ".blender-live-bridge"), encoding="ascii").read().strip()
except OSError:
    sys.exit("No bridge secret found. Run tools/bridge.py in Blender first.")
s = socket.create_connection(("127.0.0.1", 9876), timeout=1800)
s.sendall(token.encode() + b"\n" + code.encode() + b"\0END\0")
buf = b""
while True:
    c = s.recv(65536)
    if not c: break
    buf += c
if not buf: sys.exit("The bridge refused the code. Run tools/bridge.py again in Blender, with the same user account.")
r = json.loads(buf)
print(r["out"], end="")
if not r["ok"]: print(r["err"]); sys.exit(1)
