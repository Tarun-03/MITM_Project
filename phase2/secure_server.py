import socket
from Crypto.PublicKey import RSA
from Crypto.Signature import pkcs1_15
from Crypto.Hash import SHA256
import random
from utils import *

HOST = '127.0.0.1'
PORT = 6002

# Generate RSA keys
key = RSA.generate(2048)
private_key = key
public_key = key.publickey()

# Save public key so client can verify
with open("server_public.pem", "wb") as f:
    f.write(public_key.export_key())

def start():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen(1)

    print("[SECURE SERVER] Listening...")

    conn, _ = server.accept()

    # Diffie-Hellman
    p = 23
    g = 5
    server_private = random.randint(1, 10)
    server_public = pow(g, server_private, p)

    # Sign DH public key
    hash_obj = SHA256.new(str(server_public).encode())
    signature = pkcs1_15.new(private_key).sign(hash_obj)

    # Send public key + signature
    conn.send(str(server_public).encode() + b'||' + signature)

    client_public = int(conn.recv(1024).decode())

    shared_secret = pow(client_public, server_private, p)
    aes_key = generate_aes_key(str(shared_secret).encode())

    print("[SECURE SERVER] Shared key established.")

    # Receive encrypted message
    data = conn.recv(4096)
    nonce, ciphertext, tag, received_hmac = data.split(b'||')

    decrypted = decrypt_message(aes_key, nonce, ciphertext, tag)

    if verify_hmac(aes_key, decrypted, received_hmac):
        print("[SECURE SERVER] Message:", decrypted.decode())
    else:
        print("[SECURE SERVER] HMAC MISMATCH! ATTACK DETECTED.")

if __name__ == "__main__":
    start()
