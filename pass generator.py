import string
import secrets

def password_generator(length=12):
    characters = string.ascii_letters + string.digits + string.punctuation
    while True:
        password = ''.join(secrets.choice(characters) for _ in range(length))
        if (any(c.islower() for c in password)
                and any(c.isupper() for c in password)
                and any(c.isdigit() for c in password)
                and any(c in string.punctuation for c in password)):
            break
    return password

def main():
    print("Password Generator")
    length = int(input("Enter password length (default=12): ") or 12)
    password = password_generator(length)
    print(f"Generated Password: {password}")

if __name__ == "__main__":
    main()

