import base64
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

HOST = "127.0.0.1"
PORT = 8581
FLAG = base64.b64decode(b"RkxBR3tsWEhCWmNTaEIyczI1S30=").decode("utf-8")

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        p = urlparse(self.path)
        no = parse_qs(p.query).get("no", ["INV-1001"])[0]
        if p.path == "/invoice" and no == "INV-1000" and self.headers.get("X-Tenant-Code") == "FIN-EXEC":
            self.send_response(200); self.send_header("Content-Type", "text/html"); self.end_headers()
            self.wfile.write(f"<h2>Invoice INV-1000 (Executive)</h2><p>Audit Ref: <code>{FLAG}</code></p>".encode("utf-8"))
        else:
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.send_header("X-Hint-Tenant", "FIN-EXEC")
            self.end_headers()
            self.wfile.write(f"<h1>Invoice Lookup Access Control</h1><p><a href='/invoice?no=INV-1001'>View Invoice INV-1001</a></p><!-- EXEC invoice: INV-1000 with X-Tenant-Code -->".encode("utf-8"))
    def log_message(self, format, *args): return

if __name__ == "__main__":
    print(f"Lab 81 listening on http://{HOST}:{PORT} — Ctrl+C to stop.")
    try: HTTPServer((HOST, PORT), Handler).serve_forever()
    except KeyboardInterrupt: print("\nLab stopped.")
