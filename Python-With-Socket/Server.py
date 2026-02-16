#TESTED!, Number of attempts = 3 | Days is 12/2/2025.

#Importing...
import socket

FORMAT = "UTF-8" #For Formating
PORT = 8080 #Port No.
SERVER = socket.gethostbyname(socket.gethostname()) #For get the Ip Automaticly | EX: 192.168.1.100
ADDR = (SERVER, PORT) # To become like this >> 192.168.1.100:8080
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server_socket.bind( ADDR )
server_socket.listen(1)

print("[*] Waiting for connection...")

client_socket, client_address = server_socket.accept()
print(f"[*] Connection received from {client_address}")

data = client_socket.recv(1024).decode(FORMAT) # If Server (1) Dedone(), (2) Encode()
# هيبعت هتتشفر التاني هيفك وبعدها يرد 


print(f"[*] Received: {data}")

msg = "Message received!"
client_socket.send(msg.encode())

client_socket.close()
server_socket.close()

