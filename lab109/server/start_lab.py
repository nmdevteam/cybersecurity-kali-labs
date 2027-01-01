import base64
import socket
import threading

HOST = "127.0.0.1"
FLAG = base64.b64decode(b"RkxBR3tvMVgxWkJsY0hONlRhbX0=").decode("utf-8")

def serve(port, data):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((HOST, port))
    s.listen(5)
    while True:
        try:
            conn, _ = s.accept()
            conn.sendall(data)
            conn.close()
        except OSError:
            break

if __name__ == "__main__":
    services = [
        (11091, b"Echo-Health/1.0 READY (decoy)\r\n"),
        (11092, b"HTTP/1.1 200 OK\r\nContent-Type: text/plain\r\nServer: StaticProbe/2.0\r\n\r\nStatus: GREEN\r\n"),
        (11093, f"LabSync-109/0.9.4 DIAGNOSTIC\r\nRECOVERY_FLAG: {FLAG}\r\n".encode("utf-8")),
    ]
    for port, payload in services:
        threading.Thread(target=serve, args=(port, payload), daemon=True).start()
    print("Lab 109 running 3 TCP services on 127.0.0.1 (ports 11090-11099). Ctrl+C to stop.")
    try:
        threading.Event().wait()
    except KeyboardInterrupt:
        print("\nLab stopped.")
