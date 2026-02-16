import socket
import threading
import sqlite3

# Database Setup
db_conn = sqlite3.connect("chat.db", check_same_thread=False)
db_cursor = db_conn.cursor()
db_cursor.execute('''CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE NOT NULL,
                    password TEXT NOT NULL)''')
db_conn.commit()

def handle_client(client_socket, username):
    """Handles messages from a client and broadcasts to others."""
    while True:
        try:
            message = client_socket.recv(1024).decode()
            if not message:
                break
            broadcast(f"{username}: {message}", client_socket)
        except:
            break
    print(f"{username} disconnected.")
    clients.remove((client_socket, username))
    client_socket.close()

def broadcast(message, sender_socket):
    """Sends a message to all connected clients except sender."""
    for client, _ in clients:
        if client != sender_socket:
            try:
                client.send(message.encode())
            except:
                client.close()
                clients.remove((client, _))

def start_server():
    """Starts the chat server."""
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(("0.0.0.0", 5000))
    server.listen(5)
    print("Server is running on port 5000...")
    
    while True:
        client_socket, addr = server.accept()
        print(f"New connection from {addr}")
        
        client_socket.send("Enter username: ".encode())
        username = client_socket.recv(1024).decode()
        
        client_socket.send("Enter password: ".encode())
        password = client_socket.recv(1024).decode()
        
        db_cursor.execute("SELECT * FROM users WHERE username = ? AND password = ?", (username, password))
        user = db_cursor.fetchone()
        
        if user:
            client_socket.send("Login successful! Welcome to the chat.\n".encode())
        else:
            db_cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
            db_conn.commit()
            client_socket.send("Account created! Welcome to the chat.\n".encode())
        
        clients.append((client_socket, username))
        threading.Thread(target=handle_client, args=(client_socket, username)).start()

def start_client():
    """Starts the chat client."""
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(("127.0.0.1", 5000))
    
    print(client.recv(1024).decode(), end="")
    client.send(input().encode())
    
    print(client.recv(1024).decode(), end="")
    client.send(input().encode())
    
    print(client.recv(1024).decode())
    
    def receive_messages():
        while True:
            try:
                message = client.recv(1024).decode()
                print(message)
            except:
                print("Disconnected from server.")
                client.close()
                break
    
    threading.Thread(target=receive_messages, daemon=True).start()
    
    while True:
        client.send(input().encode())

if __name__ == "__main__":
    choice = input("Run as (server/client): ").strip().lower()
    if choice == "server":
        clients = []
        start_server()
    elif choice == "client":
        start_client()

