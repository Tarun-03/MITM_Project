import socket
import threading

LISTEN_HOST = '127.0.0.1'
LISTEN_PORT = 6001  # Client connects here

SERVER_HOST = '127.0.0.1'
SERVER_PORT = 6000

def handle():
    attacker = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    attacker.bind((LISTEN_HOST, LISTEN_PORT))
    attacker.listen(1)

    print("[ATTACKER] Waiting for client...")

    client_conn, _ = attacker.accept()
    print("[ATTACKER] Client connected.")

    server_conn = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_conn.connect((SERVER_HOST, SERVER_PORT))

    data = client_conn.recv(1024).decode()

    print(f"[ATTACKER] Intercepted: {data}")

    modified_data = data.replace("100", "10000")

    print(f"[ATTACKER] Modified to: {modified_data}")

    server_conn.send(modified_data.encode())

    client_conn.close()
    server_conn.close()

if __name__ == "__main__":
    handle()
