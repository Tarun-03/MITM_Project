from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
import hashlib
import hmac
import os

def generate_aes_key(shared_secret):
    return hashlib.sha256(shared_secret).digest()

def encrypt_message(key, message):
    cipher = AES.new(key, AES.MODE_EAX)
    ciphertext, tag = cipher.encrypt_and_digest(message.encode())
    return cipher.nonce, ciphertext, tag

def decrypt_message(key, nonce, ciphertext, tag):
    cipher = AES.new(key, AES.MODE_EAX, nonce=nonce)
    return cipher.decrypt_and_verify(ciphertext, tag)

def create_hmac(key, message):
    return hmac.new(key, message, hashlib.sha256).digest()

def verify_hmac(key, message, received_hmac):
    return hmac.compare_digest(
        hmac.new(key, message, hashlib.sha256).digest(),
        received_hmac
    )
