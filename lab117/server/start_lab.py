import base64
from http.server import BaseHTTPRequestHandler, HTTPServer

HOST = "127.0.0.1"
PORT = 18819
FLAG = base64.b64decode(b"RkxBR3tqV0ZVbjBFT29kcDRNan0=").decode("utf-8")

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("X-Service-Token", FLAG)
        self.end_headers()
        self.wfile.write(b"Status: OK - inspect response headers for diagnostic token.\n")
    def log_message(self, format, *args): return

if __name__ == "__main__":
    print(f"Lab 117 listening on {HOST} (discover port in Terminal 2). Ctrl+C to stop.")
    try: HTTPServer((HOST, PORT), Handler).serve_forever()
    except KeyboardInterrupt: print("\nLab stopped.")
