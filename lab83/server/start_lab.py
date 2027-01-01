import base64, html
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

HOST = "127.0.0.1"
PORT = 8583
FLAG = base64.b64decode(b"RkxBR3swYWI1SEdwOENKdkhmc30=").decode("utf-8")

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        p = urlparse(self.path)
        q = parse_qs(p.query).get("q", [""])[0]
        if p.path == "/debug-trace":
            self.send_response(200); self.send_header("Content-Type", "text/plain"); self.end_headers()
            self.wfile.write(f"Diagnostic Trace Token: {FLAG}\n".encode("utf-8"))
        else:
            safe_q = html.escape(q)
            self.send_response(200); self.send_header("Content-Type", "text/html"); self.end_headers()
            extra = "<!-- debug trace active at /debug-trace -->" if q == "debug" else ""
            self.wfile.write(f"<h1>Reflected Input Inspection</h1><p>Echo: {safe_q}</p><p>Try <code>/search?q=debug</code></p>{extra}".encode("utf-8"))
    def log_message(self, format, *args): return

if __name__ == "__main__":
    print(f"Lab 83 listening on http://{HOST}:{PORT} — Ctrl+C to stop.")
    try: HTTPServer((HOST, PORT), Handler).serve_forever()
    except KeyboardInterrupt: print("\nLab stopped.")
