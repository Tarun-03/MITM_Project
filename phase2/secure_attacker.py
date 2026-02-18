import socket

LISTEN_HOST = '127.0.0.1'
LISTEN_PORT = 6003   # Client connects here

SERVER_HOST = '127.0.0.1'
SERVER_PORT = 6002   # Real server

def start_attacker():

    attacker = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    attacker.bind((LISTEN_HOST, LISTEN_PORT))
    attacker.listen(1)

    print("[ATTACKER] Waiting for client...")

    client_conn, _ = attacker.accept()
    print("[ATTACKER] Client connected.")

    server_conn = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_conn.connect((SERVER_HOST, SERVER_PORT))
    print("[ATTACKER] Connected to real server.")

    # Forward server DH public key + signature
    server_data = server_conn.recv(4096)

    print("[ATTACKER] Intercepted DH public key (cannot modify signature).")

    # Try to modify DH key (this will break signature)
    # Uncomment below to simulate key replacement attack:
    # server_data = b"999||fake_signature"

    client_conn.send(server_data)

    # Receive client public key
    client_public = client_conn.recv(1024)
    server_conn.send(client_public)

    # Receive encrypted message
    encrypted_payload = client_conn.recv(4096)

    print("[ATTACKER] Intercepted encrypted message.")
    print("[ATTACKER] Trying to modify ciphertext...")

    # Try to modify ciphertext
    parts = encrypted_payload.split(b'||')
    nonce, ciphertext, tag, message_hmac = parts

    modified_ciphertext = ciphertext.replace(b"100", b"10000")

    modified_payload = nonce + b'||' + modified_ciphertext + b'||' + tag + b'||' + message_hmac

    server_conn.send(modified_payload)

    print("[ATTACKER] Modified encrypted message forwarded ❌")

    client_conn.close()
    server_conn.close()

if __name__ == "__main__":
    start_attacker()
