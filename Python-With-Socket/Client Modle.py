import socket
import threading

SERVER = "127.0.0.1"  # أو استخدم IP السيرفر الحقيقي
PORT = 8080
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((SERVER, PORT))

def receive_messages():
    while True:
        try:
            message = client.recv(1024).decode()
            print(message)
        except:
            print("[!] Connection closed.")
            break

threading.Thread(target=receive_messages, daemon=True).start()

while True:
    msg = input()
    if msg.lower() == "exit":
        break
    client.send(msg.encode())

client.close()
