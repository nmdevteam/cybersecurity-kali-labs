import base64
from http.server import BaseHTTPRequestHandler, HTTPServer

HOST = "127.0.0.1"
PORT = 8114
FLAG = base64.b64decode(b"RkxBR3tnV3d3Qk5ReVFyVjM4QX0=").decode("utf-8")

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/internal-diag-014":
            self.send_response(200); self.send_header("Content-Type", "text/html"); self.end_headers()
            self.wfile.write(f"<h2>Diagnostics</h2><p>Verification Token: <code>{FLAG}</code></p>".encode("utf-8"))
        else:
            self.send_response(200); self.send_header("Content-Type", "text/html"); self.end_headers()
            self.wfile.write(f"<h1>OSI Layer Diagnostic Web</h1><p>Public landing page.</p><!-- TODO: disable hidden route /internal-diag-014 before release -->".encode("utf-8"))
    def log_message(self, format, *args): return

if __name__ == "__main__":
    print(f"Lab 14 listening on http://{HOST}:{PORT} — Ctrl+C to stop.")
    try: HTTPServer((HOST, PORT), Handler).serve_forever()
    except KeyboardInterrupt: print("\nLab stopped.")
