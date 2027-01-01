import base64
from http.server import BaseHTTPRequestHandler, HTTPServer

HOST = "127.0.0.1"
PORT = 8166
FLAG = base64.b64decode(b"RkxBR3tqT1dHdXVucnozckl2Sn0=").decode("utf-8")

INDEX_HTML = """<!doctype html>
<html><head><meta charset="utf-8"><title>Lab 66: User-Agent Header Recon App</title></head>
<body>
  <h1>User-Agent Header Recon App</h1>
  <p>Staging portal active. No public links listed.</p>
  <!-- TODO: remove staging crawler rules before launch -->
</body></html>
"""

ROBOTS_TXT = """User-agent: *
Disallow: /status
Disallow: /staging-diag-066
"""

DIAG_HTML = f"""<!doctype html>
<html><head><meta charset="utf-8"><title>Diagnostics</title></head>
<body><h2>Diagnostics Console</h2><p>Verification Token: {FLAG}</p></body></html>
"""

class ReconHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("X-Lab-Env", "staging-debug-VyXKEkkp")
            self.end_headers()
            self.wfile.write(INDEX_HTML.encode("utf-8"))
        elif self.path == "/robots.txt":
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write(ROBOTS_TXT.encode("utf-8"))
        elif self.path == "/status":
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write(b"OK - check other disallowed paths\n")
        elif self.path == "/staging-diag-066":
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(DIAG_HTML.encode("utf-8"))
        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b"Not Found\n")
    def log_message(self, format, *args):
        return

if __name__ == "__main__":
    srv = HTTPServer((HOST, PORT), ReconHandler)
    print(f"Lab 66 listening on http://{HOST}:{PORT} — Ctrl+C to stop.")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\nLab stopped.")
