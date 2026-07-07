import sys
import hashlib

# Simulating a secure database hash for 'password123'
# In a real app, this would be fetched from a database securely
STORED_PASSWORD_HASH = "ef92b778bafe771e89245b89ecbc08a44a4e166c06659911881f383d4473e94f"

def login():
    username = "admin"
    
    print("--- Secure Login System ---")
    user_input = input("Enter username: ")
    pass_input = input("Enter password: ")
    
    # Hash the input to compare securely
    hashed_input = hashlib.sha256(pass_input.encode()).hexdigest()
    
    if user_input == username and hashed_input == STORED_PASSWORD_HASH:
        print("Login Successful! Access Granted.")
    else:
        print("Access Denied! Invalid credentials.")

if __name__ == "__main__":
    login()
