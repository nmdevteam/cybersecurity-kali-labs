import base64
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

HOST = "127.0.0.1"
PORT = 8613
FLAG = base64.b64decode(b"RkxBR3tBdVlreUpuZThtQ0dken0=").decode("utf-8")

RECORDS = {
    "100": {"name": "System Auditor (Admin)", "role": "admin", "notes": f"Audit verification token: {FLAG}"},
    "102": {"name": "Standard Analyst", "role": "analyst", "notes": "Assigned to Tier-1 monitoring (ref vZr5sW1d)."},
    "105": {"name": "Dev Engineer", "role": "developer", "notes": "Working on local build scripts."},
    "106": {"name": "QA Reviewer", "role": "qa", "notes": "Validating local lab configs."},
}

INDEX_HTML = """<!doctype html>
<html><head><meta charset="utf-8"><title>Lab 113: Post-Mortem Root Cause Portal</title></head>
<body>
  <h1>Post-Mortem Root Cause Portal</h1>
  <p>Signed in as: <strong>Standard Analyst (ID: 102)</strong></p>
  <p><a href="/record?id=102">View My Record</a></p>
</body></html>
"""

class PortalHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/":
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(INDEX_HTML.encode("utf-8"))
        elif parsed.path == "/record":
            uid = parse_qs(parsed.query).get("id", [""])[0]
            rec = RECORDS.get(uid)
            if rec:
                body = (
                    f"<!doctype html><html><head><meta charset='utf-8'><title>Record {uid}</title></head>"
                    f"<body><h2>Record (ID: {uid})</h2>"
                    f"<p><strong>Name:</strong> {rec['name']}</p>"
                    f"<p><strong>Role:</strong> {rec['role']}</p>"
                    f"<p><strong>Notes:</strong> {rec['notes']}</p>"
                    f"<p><a href='/'>Back</a></p></body></html>"
                )
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.end_headers()
                self.wfile.write(body.encode("utf-8"))
            else:
                self.send_response(404)
                self.end_headers()
                self.wfile.write(b"Record not found.\n")
        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b"Not Found\n")
    def log_message(self, format, *args):
        return

if __name__ == "__main__":
    srv = HTTPServer((HOST, PORT), PortalHandler)
    print(f"Lab 113 listening on http://{HOST}:{PORT} — Ctrl+C to stop.")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\nLab stopped.")
