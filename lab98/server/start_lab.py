import base64
from http.server import BaseHTTPRequestHandler, HTTPServer

HOST = "127.0.0.1"
PORT = 8198
FLAG = base64.b64decode(b"RkxBR3tzZWpLREV5cFNQMkdOQX0=").decode("utf-8")

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/.well-known/security.txt":
            self.send_response(200); self.send_header("Content-Type", "text/plain"); self.end_headers()
            self.wfile.write(f"Contact: security@lab.local\nDiagnostics: http://127.0.0.1:8198/internal-diag-098\n".encode("utf-8"))
        elif self.path == "/internal-diag-098":
            self.send_response(200); self.send_header("Content-Type", "text/html"); self.end_headers()
            self.wfile.write(f"<h2>Security Endpoint</h2><p>Verification Token: <code>{FLAG}</code></p>".encode("utf-8"))
        else:
            self.send_response(200); self.send_header("Content-Type", "text/html"); self.end_headers()
            self.wfile.write(f"<h1>IPS Policy Config Web Server</h1><p>Check standard security metadata paths under <code>/.well-known/</code>.</p>".encode("utf-8"))
    def log_message(self, format, *args): return

if __name__ == "__main__":
    print(f"Lab 98 listening on http://{HOST}:{PORT} — Ctrl+C to stop.")
    try: HTTPServer((HOST, PORT), Handler).serve_forever()
    except KeyboardInterrupt: print("\nLab stopped.")
