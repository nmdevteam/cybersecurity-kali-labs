import base64
from http.server import BaseHTTPRequestHandler, HTTPServer
HOST, PORT = "127.0.0.1", 8512
VAL = base64.b64decode(b"RkxBR3s0T2kxV255ak9zVnNmdX0=").decode()
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.end_headers()
        if self.path == "/changelog":
            self.wfile.write(f"<html><body><h2>Notes</h2><p>Public summary.</p><!-- artifact (plaintext): {VAL} --></body></html>".encode())
        else:
            self.wfile.write(b"<html><body><h1>IR Lifecycle Phase Check</h1><a href='/changelog'>Read Documentation</a></body></html>")
    def log_message(self, *a): return
if __name__ == "__main__":
    print(f"Lab 112 on http://{HOST}:{PORT} — Ctrl+C to stop.")
    try: HTTPServer((HOST, PORT), H).serve_forever()
    except KeyboardInterrupt: pass
