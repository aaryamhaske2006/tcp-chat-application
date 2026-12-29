import socket
import threading

HOST = "127.0.0.1"
PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)

print("Server is waiting for connection...")

conn, addr = server.accept()

print(f"Connected to {addr}")


def receive():
    while True:
        try:
            message = conn.recv(1024).decode()
            if not message:
                break
            print(f"\nClient: {message}")
        except:
            break


def send():
    while True:
        try:
            message = input("You: ")
            conn.send(message.encode())
        except:
            break


threading.Thread(target=receive, daemon=True).start()
threading.Thread(target=send).start()