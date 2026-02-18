import socket

HOST = '127.0.0.1'
PORT = 6001  # Connect to attacker

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

message = "Transfer Rs 100"

print(f"[CLIENT] Sending: {message}")

client.send(message.encode())
client.close()
