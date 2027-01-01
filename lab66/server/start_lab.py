from http.server import BaseHTTPRequestHandler, HTTPServer
HOST, PORT = "127.0.0.1", 8866
COOKIE = "diag_cookie=RkxBR3s2R24yaEltUGlIWHFxVX0=; Path=/; SameSite=Lax"
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.send_header("Set-Cookie", COOKIE)
        self.end_headers()
        self.wfile.write(b"<h1>User-Agent Header Inspection</h1><p>Session initialized. Inspect your cookie attributes.</p>")
    def log_message(self, *a): return
if __name__ == "__main__":
    print(f"Lab 66 on http://{HOST}:{PORT} — Ctrl+C to stop.")
    try: HTTPServer((HOST, PORT), H).serve_forever()
    except KeyboardInterrupt: pass
