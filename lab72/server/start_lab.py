import base64
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs

HOST = "127.0.0.1"
PORT = 8572
FLAG = base64.b64decode(b"RkxBR3tSM1JLMWpiNUtkUVdGbH0=").decode("utf-8")

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200); self.send_header("Content-Type", "text/html"); self.end_headers()
        self.wfile.write(f"<h1>Helpdesk Pretext Ticket App</h1><form method='POST' action='/ticket'><input type='hidden' name='priority' value='normal'><button>Submit</button></form><!-- accepted override: priority=escalation -->".encode("utf-8"))
    def do_POST(self):
        length = int(self.headers.get("Content-Length", "0"))
        body = self.rfile.read(length).decode("utf-8", errors="ignore")
        vals = parse_qs(body)
        if self.path == "/ticket" and vals.get("priority", [""])[0] == "escalation":
            self.send_response(200); self.send_header("Content-Type", "text/html"); self.end_headers()
            self.wfile.write(f"<h2>Escalated!</h2><p>Token: <code>{FLAG}</code></p>".encode("utf-8"))
        else:
            self.send_response(200); self.send_header("Content-Type", "text/html"); self.end_headers()
            self.wfile.write(b"<p>Request queued at standard priority.</p>")
    def log_message(self, format, *args): return

if __name__ == "__main__":
    print(f"Lab 72 listening on http://{HOST}:{PORT} — Ctrl+C to stop.")
    try: HTTPServer((HOST, PORT), Handler).serve_forever()
    except KeyboardInterrupt: print("\nLab stopped.")
