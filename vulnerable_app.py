import sys

def login():
    # Hardcoded credentials (vulnerability)
    username = "admin"
    password = "password123"
    
    print("--- Vulnerable Login System ---")
    user_input = input("Enter username: ")
    pass_input = input("Enter password: ")
    
    if user_input == username and pass_input == password:
        print("Login Successful! Access Granted.")
    else:
        print("Access Denied!")

if __name__ == "__main__":
    login()
