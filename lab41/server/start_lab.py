import base64, json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

HOST = "127.0.0.1"
PORT = 8541
FLAG = base64.b64decode(b"RkxBR3ttV1ZiV0RPNm5KWUw1UH0=").decode("utf-8")

PROFILES = {
    "jdoe": {"name": "Jane Doe", "dept": "Support", "note": "Public directory entry."},
    "netops-lead": {"name": "Ops Lead", "dept": "NetOps", "note": f"Verification Token: {FLAG}"},
}

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        p = urlparse(self.path)
        if p.path == "/":
            self.send_response(200); self.send_header("Content-Type", "text/html"); self.end_headers()
            self.wfile.write(b"<h1>OSINT Profile Portal</h1><p>Directory API: <a href='/api/profiles'>/api/profiles</a></p>")
        elif p.path == "/api/profiles":
            self.send_response(200); self.send_header("Content-Type", "application/json"); self.end_headers()
            self.wfile.write(json.dumps({"users": list(PROFILES.keys()), "detail_endpoint": "/api/profile?user=<name>"}).encode("utf-8"))
        elif p.path == "/api/profile":
            u = parse_qs(p.query).get("user", [""])[0]
            data = PROFILES.get(u)
            if data:
                self.send_response(200); self.send_header("Content-Type", "application/json"); self.end_headers()
                self.wfile.write(json.dumps(data).encode("utf-8"))
            else:
                self.send_response(404); self.end_headers()
        else:
            self.send_response(404); self.end_headers()
    def log_message(self, format, *args): return

if __name__ == "__main__":
    print(f"Lab 41 listening on http://{HOST}:{PORT} — Ctrl+C to stop.")
    try: HTTPServer((HOST, PORT), Handler).serve_forever()
    except KeyboardInterrupt: print("\nLab stopped.")
