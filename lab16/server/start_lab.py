import base64
from http.server import BaseHTTPRequestHandler, HTTPServer

HOST = "127.0.0.1"
PORT = 8116
FLAG = base64.b64decode(b"RkxBR3t6VG1TUUFpdnJjeTJpVX0=").decode("utf-8")

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/sitemap.xml":
            self.send_response(200); self.send_header("Content-Type", "application/xml"); self.end_headers()
            self.wfile.write(f'<?xml version="1.0"?><urlset><url><loc>http://127.0.0.1:8116/internal-diag-016</loc></url></urlset>'.encode("utf-8"))
        elif self.path == "/internal-diag-016":
            self.send_response(200); self.send_header("Content-Type", "text/html"); self.end_headers()
            self.wfile.write(f"<h2>Sitemap Entry</h2><p>Verification Token: <code>{FLAG}</code></p>".encode("utf-8"))
        else:
            self.send_response(200); self.send_header("Content-Type", "text/html"); self.end_headers()
            self.wfile.write(f"<h1>DNS Zone Metadata Server</h1><p>Nothing linked here. Try checking /sitemap.xml.</p>".encode("utf-8"))
    def log_message(self, format, *args): return

if __name__ == "__main__":
    print(f"Lab 16 listening on http://{HOST}:{PORT} — Ctrl+C to stop.")
    try: HTTPServer((HOST, PORT), Handler).serve_forever()
    except KeyboardInterrupt: print("\nLab stopped.")
