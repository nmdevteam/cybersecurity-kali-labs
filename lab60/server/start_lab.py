import base64
from http.server import BaseHTTPRequestHandler, HTTPServer

HOST = "127.0.0.1"
PORT = 8560
FLAG = base64.b64decode(b"RkxBR3tNdW1HUU9mYnFQbXBxcH0=").decode("utf-8")

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200); self.send_header("Content-Type", "text/html"); self.end_headers()
        self.wfile.write(f"<h1>Patch Status Inventory Portal</h1><p>Check allowed HTTP methods on <code>/api/patch-audit</code>.</p>".encode("utf-8"))
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Allow", "GET, POST, OPTIONS")
        self.send_header("X-Required-Header", "X-Audit-Confirm: true")
        self.end_headers()
    def do_POST(self):
        if self.path == "/api/patch-audit" and self.headers.get("X-Audit-Confirm") == "true":
            self.send_response(200); self.send_header("Content-Type", "application/json"); self.end_headers()
            self.wfile.write(f'{"status":"ok","token":"{FLAG}"}'.encode("utf-8"))
        else:
            self.send_response(403); self.end_headers(); self.wfile.write(b"Missing X-Audit-Confirm: true\n")
    def log_message(self, format, *args): return

if __name__ == "__main__":
    print(f"Lab 60 listening on http://{HOST}:{PORT} — Ctrl+C to stop.")
    try: HTTPServer((HOST, PORT), Handler).serve_forever()
    except KeyboardInterrupt: print("\nLab stopped.")
