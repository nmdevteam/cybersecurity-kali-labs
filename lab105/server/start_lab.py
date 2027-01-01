import base64
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs

HOST = "127.0.0.1"
PORT = 8605
FLAG = base64.b64decode(b"RkxBR3t0Vk5SaVRrN1p6bndBWn0=").decode("utf-8")

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200); self.send_header("Content-Type", "text/html"); self.end_headers()
        self.wfile.write(f"<h1>SOC Tier-1 Ticket Portal</h1><form method='POST' action='/escalate'><input type='hidden' name='tier' value='normal'><button>Submit</button></form><!-- accepted override: tier=tier2 -->".encode("utf-8"))
    def do_POST(self):
        length = int(self.headers.get("Content-Length", "0"))
        body = self.rfile.read(length).decode("utf-8", errors="ignore")
        vals = parse_qs(body)
        if self.path == "/escalate" and vals.get("tier", [""])[0] == "tier2":
            self.send_response(200); self.send_header("Content-Type", "text/html"); self.end_headers()
            self.wfile.write(f"<h2>Escalated!</h2><p>Token: <code>{FLAG}</code></p>".encode("utf-8"))
        else:
            self.send_response(200); self.send_header("Content-Type", "text/html"); self.end_headers()
            self.wfile.write(b"<p>Request queued at standard priority.</p>")
    def log_message(self, format, *args): return

if __name__ == "__main__":
    print(f"Lab 105 listening on http://{HOST}:{PORT} — Ctrl+C to stop.")
    try: HTTPServer((HOST, PORT), Handler).serve_forever()
    except KeyboardInterrupt: print("\nLab stopped.")
