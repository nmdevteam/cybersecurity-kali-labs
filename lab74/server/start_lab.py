import base64
from http.server import BaseHTTPRequestHandler, HTTPServer
HOST, PORT = "127.0.0.1", 14962
FLAG = base64.b64decode(b"RkxBR3tXUVB5SEhNelQ4YlMwVn0=").decode()
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(f"Service: SPF & DKIM Verification\nStatus: READY\nFlag: {FLAG}\n".encode())
    def log_message(self, *a): return
if __name__ == "__main__":
    print("Lab 74 listening on a local port (127.0.0.1). Press Ctrl+C to stop.")
    try: HTTPServer((HOST, PORT), H).serve_forever()
    except KeyboardInterrupt: pass
