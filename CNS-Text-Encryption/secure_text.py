def main():
    print("Welcome to CNS Text Encryption")
    print("1. Encryption")
    print("2. Decryption")

    choice = input("Enter your choice: ")

    if choice == "1":
        import encryption

    elif choice == "2":
        import decryption

    else:
        print("Invalid choice!")


main()