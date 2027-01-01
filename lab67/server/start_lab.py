import base64, socket, threading
HOST = "127.0.0.1"
FLAG = base64.b64decode(b"RkxBR3txQk9EWXZkTmYzS0hkMn0=").decode()
def srv(p, b):
    s = socket.socket(); s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((HOST, p)); s.listen(5)
    while True:
        try: c, _ = s.accept(); c.sendall(b); c.close()
        except OSError: break
if __name__ == "__main__":
    items = [
        (11673, b"HealthPing/1.0 OK (decoy)\r\n"),
        (11675, b"HTTP/1.1 200 OK\r\nServer: StaticWeb/1.2\r\n\r\nDecoy\r\n"),
        (11671, b"EchoNode/0.4 IDLE\r\n"),
        (11677, f"CustomSync-67/2.1\r\nFLAG: {FLAG}\r\n".encode()),
    ]
    for p, b in items: threading.Thread(target=srv, args=(p, b), daemon=True).start()
    print("Lab 67 serving 4 TCP ports on 127.0.0.1 (11670-11679). Ctrl+C to stop.")
    try: threading.Event().wait()
    except KeyboardInterrupt: pass
