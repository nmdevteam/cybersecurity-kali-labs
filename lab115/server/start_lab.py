import base64, socket, threading
HOST = "127.0.0.1"
FLAG = base64.b64decode(b"RkxBR3t0UFc3RzVNUGJOU2JYaX0=").decode()
def srv(p, b):
    s = socket.socket(); s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((HOST, p)); s.listen(5)
    while True:
        try: c, _ = s.accept(); c.sendall(b); c.close()
        except OSError: break
if __name__ == "__main__":
    items = [
        (12151, b"HealthPing/1.0 OK (decoy)\r\n"),
        (12155, b"HTTP/1.1 200 OK\r\nServer: StaticWeb/1.2\r\n\r\nDecoy\r\n"),
        (12153, b"EchoNode/0.4 IDLE\r\n"),
        (12157, f"CustomSync-115/2.1\r\nFLAG: {FLAG}\r\n".encode()),
    ]
    for p, b in items: threading.Thread(target=srv, args=(p, b), daemon=True).start()
    print("Lab 115 serving 4 TCP ports on 127.0.0.1 (12150-12159). Ctrl+C to stop.")
    try: threading.Event().wait()
    except KeyboardInterrupt: pass
