import base64, json
from http.server import BaseHTTPRequestHandler, HTTPServer
from http.cookies import SimpleCookie

HOST = "127.0.0.1"
PORT = 8590
FLAG = base64.b64decode(b"RkxBR3tsWGExcml2RXozVzEyan0=").decode("utf-8")
DEFAULT_COOKIE = base64.b64encode(b'{"user":"analyst","role":"read"}').decode("ascii")

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        c = SimpleCookie(self.headers.get("Cookie", ""))
        raw = c["session"].value if "session" in c else DEFAULT_COOKIE
        try:
            obj = json.loads(base64.b64decode(raw).decode("utf-8"))
        except Exception:
            obj = {"user": "analyst", "role": "read"}
        self.send_response(200); self.send_header("Content-Type", "text/html");
        if "session" not in c:
            self.send_header("Set-Cookie", f"session={DEFAULT_COOKIE}; Path=/")
        self.end_headers()
        if obj.get("role") == "admin":
            self.wfile.write(f"<h1>Weak Algorithm Inventory App</h1><p>Admin Inventory Token: <code>{FLAG}</code></p>".encode("utf-8"))
        else:
            self.wfile.write(f"<h1>Weak Algorithm Inventory App</h1><p>Signed in as {obj.get('user')} (role={obj.get('role')})</p><!-- unsigned base64 JSON session cookie -->".encode("utf-8"))
    def log_message(self, format, *args): return

if __name__ == "__main__":
    print(f"Lab 90 listening on http://{HOST}:{PORT} — Ctrl+C to stop.")
    try: HTTPServer((HOST, PORT), Handler).serve_forever()
    except KeyboardInterrupt: print("\nLab stopped.")
