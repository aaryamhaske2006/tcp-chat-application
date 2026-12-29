import socket
import threading

HOST = "127.0.0.1"
PORT = 5000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

print("Connected to Server")


def receive():
    while True:
        try:
            message = client.recv(1024).decode()
            if not message:
                break
            print(f"\nServer: {message}")
        except:
            break


def send():
    while True:
        try:
            message = input("You: ")
            client.send(message.encode())
        except:
            break


threading.Thread(target=receive, daemon=True).start()
threading.Thread(target=send).start()