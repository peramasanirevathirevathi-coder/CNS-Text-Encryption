from cryptography.fernet import Fernet

def encrypt_text():
    with open("secret.key", "rb") as file:
        key = file.read()

    message = input("Enter your message: ")

    fernet = Fernet(key)

    encrypted = fernet.encrypt(message.encode())

    print("Encrypted message:", encrypted.decode())


if __name__ == "__main__":
    encrypt_text()