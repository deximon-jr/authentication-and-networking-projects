import sqlite3
import time

# Create database and users table if not exists
conn = sqlite3.connect("users.db")
cursor = conn.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE NOT NULL,
                    password TEXT NOT NULL)''')
conn.commit()

# Function to create a new account
def create_account():
    username = input("📝 Enter a new username: ").strip()

    # Check if username already exists
    cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
    if cursor.fetchone():
        print("⚠️ This username is already taken! Try another one.")
        return

    password = input("🔑 Enter your password: ").strip()
    cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
    conn.commit()
    print("✅ Account created successfully! You can now log in.")

# Function for user login
def login():
    username = input("👤 Enter your username: ").strip()
    attempts = 3  # Number of allowed attempts

    while attempts > 0:
        password = input("🔑 Enter your password: ").strip()
        cursor.execute("SELECT * FROM users WHERE username = ? AND password = ?", (username, password))
        user = cursor.fetchone()

        if user:
            print("🎉 Login successful! Welcome,", username)
            return True  # Successful login
        
        attempts -= 1
        if attempts > 0:
            print(f"❌ Incorrect password! {attempts} attempts left.")

    print("🚫 Too many failed attempts. Please try again later!")
    return False  # Login failed


# Main user interface
while True:
    choice = input("\n📌 Do you have an account? (Y/N): ").strip().lower()

    if choice == "y":
        if login():
            break  # Exit the loop when login is successful
    elif choice == "n":
        create_account()
    else:
        print("⚠️ Please enter 'Y' or 'N'.")

conn.close()

