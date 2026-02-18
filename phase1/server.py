import socket
import threading

HOST = '127.0.0.1'
PORT = 6000

def handle_client(conn):
    print("[SERVER] Connected.")

    data = conn.recv(1024).decode()
    print(f"[SERVER] Received: {data}")

    conn.close()

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen(1)

    print("[SERVER] Listening on port 6000...")

    conn, addr = server.accept()
    handle_client(conn)

if __name__ == "__main__":
    start_server()
