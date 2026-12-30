from cryptography.fernet import Fernet

def decrypt_text():
    with open("secret.key", "rb") as file:
        key = file.read()

    message = input("Enter encrypted message: ")

    fernet = Fernet(key)

    decrypted = fernet.decrypt(message.encode())

    print("Decrypted message:", decrypted.decode())


if __name__ == "__main__":
    decrypt_text()