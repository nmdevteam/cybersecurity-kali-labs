import base64
from http.server import BaseHTTPRequestHandler, HTTPServer

HOST = "127.0.0.1"
PORT = 8178
FLAG = base64.b64decode(b"RkxBR3tBVld1bEl5SFZSR1RFY30=").decode("utf-8")

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.send_header("X-Security-Audit", "deprecated-tls-mode")
        self.send_header("X-Diagnostic-Token", FLAG)
        self.end_headers()
        self.wfile.write(f"<h1>Clickjacking Header Audit Web</h1><p>Inspect HTTP response headers carefully.</p>".encode("utf-8"))
    def log_message(self, format, *args): return

if __name__ == "__main__":
    print(f"Lab 78 listening on http://{HOST}:{PORT} — Ctrl+C to stop.")
    try: HTTPServer((HOST, PORT), Handler).serve_forever()
    except KeyboardInterrupt: print("\nLab stopped.")
