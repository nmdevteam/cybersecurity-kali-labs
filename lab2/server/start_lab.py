import base64
from http.server import BaseHTTPRequestHandler, HTTPServer

HOST = "127.0.0.1"
PORT = 18014
TOKEN = base64.b64decode(b"RkxBR3tyV04xWk13S2hiZ0R4bH0=").decode("utf-8")

class LabHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.end_headers()
        body = (
            "Internal Loopback Service — Authorized Scope Service Check\n"
            "Status: OK\n"
            f"Diagnostic Token: {TOKEN}\n"
        )
        self.wfile.write(body.encode("utf-8"))
    def log_message(self, format, *args):
        return

if __name__ == "__main__":
    srv = HTTPServer((HOST, PORT), LabHandler)
    print(f"Lab 2 running on {HOST} (discover the listening port from Terminal 2). Ctrl+C to stop.")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\nLab stopped.")
