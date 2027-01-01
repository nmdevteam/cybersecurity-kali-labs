import base64, json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

HOST = "127.0.0.1"
PORT = 8618
FLAG = base64.b64decode(b"RkxBR3tEd2h6NUljMElKWTZQTX0=").decode("utf-8")

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        p = urlparse(self.path)
        qs = parse_qs(p.query)
        if p.path == "/":
            self.send_response(200); self.send_header("Content-Type", "text/html"); self.end_headers()
            self.wfile.write(b"<h1>Action Items Tracker</h1><p>API: <a href='/api/items?status=open'>/api/items?status=open</a></p><!-- debug param: internal=1 -->")
        elif p.path == "/api/items":
            items = [{"id": 1, "task": "Rotate lab certs", "status": "open"}]
            if qs.get("internal", [""])[0] == "1":
                items.append({"id": 99, "task": "Executive sign-off", "status": "internal", "token": FLAG})
            self.send_response(200); self.send_header("Content-Type", "application/json"); self.end_headers()
            self.wfile.write(json.dumps({"items": items}).encode("utf-8"))
        else:
            self.send_response(404); self.end_headers()
    def log_message(self, format, *args): return

if __name__ == "__main__":
    print(f"Lab 118 listening on http://{HOST}:{PORT} — Ctrl+C to stop.")
    try: HTTPServer((HOST, PORT), Handler).serve_forever()
    except KeyboardInterrupt: print("\nLab stopped.")
