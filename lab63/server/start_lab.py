import base64
from http.server import BaseHTTPRequestHandler, HTTPServer
HOST, PORT = "127.0.0.1", 8263
HDR = base64.b64decode(b"fTFQRU1IYzVSYXlsZkhpe0dBTEY=").decode()
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.send_header("X-Staging-Key", HDR)
        self.send_header("X-Build-Mode", "internal")
        self.end_headers()
        self.wfile.write(b"<h1>TLS Handshake Metadata</h1><p>Nothing suspicious in the page body.</p>")
    def log_message(self, *a): return
if __name__ == "__main__":
    print(f"Lab 63 on http://{HOST}:{PORT} — Ctrl+C to stop.")
    try: HTTPServer((HOST, PORT), H).serve_forever()
    except KeyboardInterrupt: pass
