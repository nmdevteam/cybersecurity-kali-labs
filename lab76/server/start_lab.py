import base64
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

HOST = "127.0.0.1"
PORT = 8576
FLAG = base64.b64decode(b"RkxBR3tVN1cwalY2eDdoRDFKSn0=").decode("utf-8")

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        p = urlparse(self.path)
        scope = parse_qs(p.query).get("scope", ["public"])[0]
        if p.path == "/export":
            self.send_response(200); self.send_header("Content-Type", "text/csv"); self.end_headers()
            if scope == "all":
                self.wfile.write(f"metric,value,token\nphish_sim,92%,{FLAG}\n".encode("utf-8"))
            else:
                self.wfile.write(b"metric,value\nphish_sim,92%\n")
        else:
            self.send_response(200); self.send_header("Content-Type", "text/html"); self.end_headers()
            self.wfile.write(f"<h1>Awareness Metrics Dashboard</h1><p><a href='/export?format=csv&scope=public'>Download Public CSV</a></p><!-- scope=all includes internal columns -->".encode("utf-8"))
    def log_message(self, format, *args): return

if __name__ == "__main__":
    print(f"Lab 76 listening on http://{HOST}:{PORT} — Ctrl+C to stop.")
    try: HTTPServer((HOST, PORT), Handler).serve_forever()
    except KeyboardInterrupt: print("\nLab stopped.")
