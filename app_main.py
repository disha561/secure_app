from auth import login_user
from db import get_user_data, save_user_note
from utils import sanitize_output
from config import DEBUG

def main():
    print("Simple Notes App (demo)")
    username = input("Username: ")
    password = input("Password: ")

    if not login_user(username, password):
        print("Login failed.")
        return

    print("Login successful!")
    if DEBUG:
        print(f"[DEBUG] Logged in as: {username}")

    while True:
        choice = input("1) View notes  2) Add note  3) Exit: ")
        if choice == "1":
            notes = get_user_data(username)
            for n in notes:
                print("- ", sanitize_output(n))
        elif choice == "2":
            note = input("Enter note (HTML allowed): ")
            save_user_note(username, note)
        else:
            break

if __name__ == "__main__":
    main()
