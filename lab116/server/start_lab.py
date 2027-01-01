import base64
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse
HOST, PORT = "127.0.0.1", 9116
FLAG = base64.b64decode(b"RkxBR3tKNFF6ZXE4VUpwOHZMSn0=").decode()
DATA = {
    "100": f"Admin Audit Record — Token: {FLAG}",
    "104": "Standard User Record (ref OiZ2zxzE)",
}
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        u = urlparse(self.path)
        if u.path == "/invoice":
            k = parse_qs(u.query).get("num", [""])[0]
            msg = DATA.get(k, "Record not found")
            self.send_response(200 if k in DATA else 404)
            self.send_header("Content-Type", "text/plain")
            self.end_headers()
            self.wfile.write((msg + "\n").encode())
        else:
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.end_headers()
            self.wfile.write(b"<h1>Containment Isolation Plan</h1><a href='/invoice?num=104'>View My Entry</a>")
    def log_message(self, *a): return
if __name__ == "__main__":
    print(f"Lab 116 on http://{HOST}:{PORT} — Ctrl+C to stop.")
    try: HTTPServer((HOST, PORT), H).serve_forever()
    except KeyboardInterrupt: pass
