
from pathlib import Path
import bcrypt
USERS_FILE = Path("DATA") / "users.txt"
def generate_hash(password):
    byte_password = password.encode("utf-8")
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(byte_password, salt)

    return hashed.decode("utf-8")


def is_valid_hash(password, hashed):
    return bcrypt.checkpw(
        password.encode("utf-8"),
        hashed.encode("utf-8") )
def user_exists(username, path=USERS_FILE):
    if not path.exists():
        return False

    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            stored_name, _ = line.split(",", 1)

            if stored_name.lower() == username.strip().lower():
                return True

    return False

def register_user(username, password, path=USERS_FILE):
    username = username.strip()

    if username == "" or "," in username:
        return False, "Invalid username."

    if len(password) < 8:
        return False, "Password must be at least 8 characters."

    if user_exists(username, path):
        return False, "Username already exists."

    path.parent.mkdir(parents=True, exist_ok=True)

    hashed_password = generate_hash(password)

    with open(path, "a", encoding="utf-8") as file:
        file.write(f"{username},{hashed_password}\n")

    return True, "Registration successful!"


def login_user(username, password, path=USERS_FILE):
    if path.exists():

        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()

                if not line:
                    continue

                stored_name, stored_hash = line.split(",", 1)

                if stored_name.lower() == username.strip().lower():

                    if is_valid_hash(password, stored_hash):
                        return True, "Login successful!"

                    break

    return False, "Wrong username or password"
def main():
    while True:
        print("\n1. Register")
        print("2. Log in")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":

            username = input("Enter username: ")
            password = input("Enter password: ")
            success, message = register_user(username, password)
            print(message)
        elif choice == "2":

            username = input("Enter username: ")
            password = input("Enter password: ")

            success, message = login_user(username, password)

            print(message)

        elif choice == "3":

            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")
if __name__ == "__main__":
    main()
