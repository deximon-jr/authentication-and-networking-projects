#TESTED!, Number of attempts = 3 | Days is 12/2/2025.

import socket

PORT = 8080
SERVER = socket.gethostbyname(socket.gethostname())
ADDR = (SERVER, PORT)

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(ADDR)

while True:
    msg = input("Enter Your Message [Write Exit for Exiting!]: ")
    if msg.lower() == "exit":
        print("Have A Nice Day...")
        break
    client_socket.send(msg.encode)
    
    response = client_socket.recv(1024).decode()
    print(f"The Server Response is '{response}'.")
    
client_socket.close()
