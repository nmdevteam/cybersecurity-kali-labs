import base64
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

HOST = "127.0.0.1"
PORT = 8613
FLAG = base64.b64decode(b"RkxBR3tBdVlreUpuZThtQ0dken0=").decode("utf-8")

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        p = urlparse(self.path)
        v = parse_qs(p.query).get("name", ["summary"])[0]
        self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8"); self.end_headers()
        if p.path == "/report" and v == "rca-internal":
            self.wfile.write(f"<h1>Post-Mortem Root Cause Portal</h1><p>Internal View Enabled.</p><p>Token: <code>{FLAG}</code></p>".encode("utf-8"))
        else:
            self.wfile.write(f"<h1>Post-Mortem Root Cause Portal</h1><p><a href='/report?name=summary'>View Public Report</a></p><!-- internal mode: /report?name=rca-internal -->".encode("utf-8"))
    def log_message(self, format, *args): return

if __name__ == "__main__":
    print(f"Lab 113 listening on http://{HOST}:{PORT} — Ctrl+C to stop.")
    try: HTTPServer((HOST, PORT), Handler).serve_forever()
    except KeyboardInterrupt: print("\nLab stopped.")
