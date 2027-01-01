import base64
from http.server import BaseHTTPRequestHandler, HTTPServer
HOST, PORT = "127.0.0.1", 8665
FLAG = base64.b64decode(b"RkxBR3swcXhaQU5GeFA0d3ZNaX0=").decode()
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/sitemap.xml":
            self.send_response(200)
            self.send_header("Content-Type", "application/xml")
            self.end_headers()
            self.wfile.write(b"<?xml version='1.0'?><urlset><url><loc>http://127.0.0.1:8665/</loc></url><url><loc>http://127.0.0.1:8665/preview-65</loc></url></urlset>")
        elif self.path == "/preview-65":
            self.send_response(200)
            self.send_header("Content-Type", "text/plain")
            self.end_headers()
            self.wfile.write(f"Hidden Sitemap Route\nToken: {FLAG}\n".encode())
        else:
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.end_headers()
            self.wfile.write(b"<h1>TCP Stream Chunk Reassembly</h1><p>Check standard XML crawler metadata files.</p>")
    def log_message(self, *a): return
if __name__ == "__main__":
    print(f"Lab 65 on http://{HOST}:{PORT} — Ctrl+C to stop.")
    try: HTTPServer((HOST, PORT), H).serve_forever()
    except KeyboardInterrupt: pass
