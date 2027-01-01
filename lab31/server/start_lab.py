import base64
from http.server import BaseHTTPRequestHandler, HTTPServer

HOST = "127.0.0.1"
PORT = 18217
TOKEN = base64.b64decode(b"RkxBR3tvSG5VQnJKaFpHNkg1b30=").decode("utf-8")

class LabHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.end_headers()
        body = (
            "Internal Loopback Service — Relay Descriptor Local Service\n"
            "Status: OK\n"
            f"Diagnostic Token: {TOKEN}\n"
        )
        self.wfile.write(body.encode("utf-8"))
    def log_message(self, format, *args):
        return

if __name__ == "__main__":
    srv = HTTPServer((HOST, PORT), LabHandler)
    print(f"Lab 31 running on {HOST} (discover the listening port from Terminal 2). Ctrl+C to stop.")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\nLab stopped.")
