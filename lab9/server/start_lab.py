import base64
from http.server import BaseHTTPRequestHandler, HTTPServer
from http.cookies import SimpleCookie

HOST = "127.0.0.1"
PORT = 8509
FLAG = base64.b64decode(b"RkxBR3tIQzRkbm9ac3pDdFFPQ30=").decode("utf-8")

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        cookie = SimpleCookie(self.headers.get("Cookie", ""))
        raw_role = cookie["role"].value if "role" in cookie else "dmlld2Vy"
        try:
            role = base64.b64decode(raw_role).decode("utf-8").strip()
        except Exception:
            role = "viewer"
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        if "role" not in cookie:
            self.send_header("Set-Cookie", "role=dmlld2Vy; Path=/")
        self.end_headers()
        if role == "admin":
            body = f"<h1>Asset Criticality Web Portal</h1><p>Access Level: <strong>admin</strong></p><p>Asset Token: <code>{FLAG}</code></p>"
        else:
            body = f"<h1>Asset Criticality Web Portal</h1><p>Access Level: <strong>{role}</strong> (read-only)</p><!-- role cookie is base64-encoded -->"
        self.wfile.write(body.encode("utf-8"))
    def log_message(self, format, *args): return

if __name__ == "__main__":
    print(f"Lab 9 listening on http://{HOST}:{PORT} — Ctrl+C to stop.")
    try: HTTPServer((HOST, PORT), Handler).serve_forever()
    except KeyboardInterrupt: print("\nLab stopped.")
