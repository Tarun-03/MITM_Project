import socket
import random
from Crypto.PublicKey import RSA
from Crypto.Signature import pkcs1_15
from Crypto.Hash import SHA256
from utils import *

HOST = '127.0.0.1'
PORT = 6003   # Connect to attacker

def start_client():

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((HOST, PORT))
    print("[CLIENT] Connected to server (via attacker)")

    # Receive server's DH public key + signature
    data = client.recv(4096)
    server_public_bytes, signature = data.split(b'||', 1)
    server_public = int(server_public_bytes.decode())

    print("[CLIENT] Received DH public key:", server_public)

    # For demo: assume client already knows server's RSA public key
    # In real world, this would be certificate-based
    with open("server_public.pem", "rb") as f:
        server_rsa_key = RSA.import_key(f.read())

    # Verify RSA signature
    hash_obj = SHA256.new(server_public_bytes)

    try:
        pkcs1_15.new(server_rsa_key).verify(hash_obj, signature)
        print("[CLIENT] RSA Signature Verified ✔")
    except:
        print("[CLIENT] Authentication Failed ❌")
        client.close()
        return

    # Diffie-Hellman
    p = 23
    g = 5
    client_private = random.randint(1, 10)
    client_public = pow(g, client_private, p)

    client.send(str(client_public).encode())

    shared_secret = pow(server_public, client_private, p)
    aes_key = generate_aes_key(str(shared_secret).encode())

    print("[CLIENT] Shared key established 🔑")

    # Send encrypted message
    message = "Transfer Rs 100"

    nonce, ciphertext, tag = encrypt_message(aes_key, message)
    message_hmac = create_hmac(aes_key, message.encode())

    payload = nonce + b'||' + ciphertext + b'||' + tag + b'||' + message_hmac

    client.send(payload)

    print("[CLIENT] Encrypted message sent 🔒")

    client.close()

if __name__ == "__main__":
    start_client()
