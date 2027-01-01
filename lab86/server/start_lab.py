import base64
from http.server import BaseHTTPRequestHandler, HTTPServer
HOST, PORT = "127.0.0.1", 15118
FLAG = base64.b64decode(b"RkxBR3tlYTRGUHdvYTBWNlZxU30=").decode()
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(f"Service: Staging Debug Route Recon\nStatus: READY\nFlag: {FLAG}\n".encode())
    def log_message(self, *a): return
if __name__ == "__main__":
    print("Lab 86 listening on a local port (127.0.0.1). Press Ctrl+C to stop.")
    try: HTTPServer((HOST, PORT), H).serve_forever()
    except KeyboardInterrupt: pass
