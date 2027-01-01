import base64, socket

HOST = "127.0.0.1"
PORT = 18721
FLAG = base64.b64decode(b"RkxBR3tKZWV1eVBjOG1PQ2Jvc30=").decode("utf-8")

if __name__ == "__main__":
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((HOST, PORT))
    s.listen(5)
    print(f"Lab 103 raw TCP daemon on {HOST} (discover port in Terminal 2). Ctrl+C to stop.")
    try:
        while True:
            conn, _ = s.accept()
            conn.sendall(f"TCP-DAEMON OK\r\nTOKEN: {FLAG}\r\n".encode("utf-8"))
            conn.close()
    except KeyboardInterrupt:
        print("\nLab stopped.")
