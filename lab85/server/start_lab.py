import base64
from http.server import BaseHTTPRequestHandler, HTTPServer

HOST = "127.0.0.1"
PORT = 8585
FLAG = base64.b64decode(b"RkxBR3tEazJtTEFDakN4NHpETX0=").decode("utf-8")

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/api/token" and self.headers.get("X-Forwarded-For") == "127.0.0.10":
            self.send_response(200); self.send_header("Content-Type", "application/json"); self.end_headers()
            self.wfile.write(f'{"rate_limit":"bypassed","token":"{FLAG}"}'.encode("utf-8"))
        else:
            self.send_response(429); self.send_header("Content-Type", "application/json"); self.end_headers()
            self.wfile.write(b'{"error":"Too Many Requests","note":"trusted proxy IP 127.0.0.10 via X-Forwarded-For"}')
    def log_message(self, format, *args): return

if __name__ == "__main__":
    print(f"Lab 85 listening on http://{HOST}:{PORT} — Ctrl+C to stop.")
    try: HTTPServer((HOST, PORT), Handler).serve_forever()
    except KeyboardInterrupt: print("\nLab stopped.")
