import base64
from http.server import BaseHTTPRequestHandler, HTTPServer

HOST = "127.0.0.1"
PORT = 8518
FLAG = base64.b64decode(b"RkxBR3tYaGlueG9zN3cyQklET30=").decode("utf-8")

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.headers.get("X-VLAN-ID", "") == "99":
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(f"<h1>VLAN Segment Portal Audit</h1><p>Trusted Header Verified.</p><p>Token: <code>{FLAG}</code></p>".encode("utf-8"))
        else:
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(f"<h1>VLAN Segment Portal Audit</h1><p>Restricted segment. Provide authorized header.</p><!-- Required header: X-VLAN-ID: 99 -->".encode("utf-8"))
    def log_message(self, format, *args): return

if __name__ == "__main__":
    print(f"Lab 18 listening on http://{HOST}:{PORT} — Ctrl+C to stop.")
    try: HTTPServer((HOST, PORT), Handler).serve_forever()
    except KeyboardInterrupt: print("\nLab stopped.")
