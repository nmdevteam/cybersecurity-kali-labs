import base64
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse
HOST, PORT = "127.0.0.1", 9104
FLAG = base64.b64decode(b"RkxBR3tGRUM1c09wdUVEQ3NyU30=").decode()
DATA = {
    "10": f"Admin Audit Record — Token: {FLAG}",
    "14": "Standard User Record (ref K9Te1Go5)",
}
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        u = urlparse(self.path)
        if u.path == "/report":
            k = parse_qs(u.query).get("doc", [""])[0]
            msg = DATA.get(k, "Record not found")
            self.send_response(200 if k in DATA else 404)
            self.send_header("Content-Type", "text/plain")
            self.end_headers()
            self.wfile.write((msg + "\n").encode())
        else:
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.end_headers()
            self.wfile.write(b"<h1>SIEM Alert Correlation</h1><a href='/report?doc=14'>View My Entry</a>")
    def log_message(self, *a): return
if __name__ == "__main__":
    print(f"Lab 104 on http://{HOST}:{PORT} — Ctrl+C to stop.")
    try: HTTPServer((HOST, PORT), H).serve_forever()
    except KeyboardInterrupt: pass
