# CNS Text Encryption and Decryption

##  Project Description

CNS Text Encryption and Decryption is a Python-based application developed as a Computer Network Security (CNS) mini project.

This application allows users to encrypt normal text into unreadable encrypted text and decrypt it back into the original message using Fernet encryption.

##  Features

- Password-protected login screen
- Text encryption
- Text decryption
- Fernet encryption using Python
- Secret key generation
- Graphical User Interface using Tkinter
- Clear and Exit buttons

## Technologies Used

- Python
- Tkinter
- Cryptography Library
- VS Code

## Project Structure

```text
CNS-Text-Encryption/
│
├── secure_text.py
├── encryption.py
├── decryption.py
├── key_generation.py
├── login.py
├── gui.py
├── README.md
└── .gitignore
```

##  Installation

1. Install Python on your computer.
2. Install the required library:

```bash
python -m pip install cryptography
```

3. Generate your encryption key:

```bash
python key_generation.py
```

4. Run the application:

```bash
python login.py
```

## How to Use

1. Open the application.
2. Enter your login password.
3. Enter a text message.
4. Click the Encrypt button.
5. Copy the encrypted message.
6. Paste it into the input box.
7. Click Decrypt to get the original message.

##  Security Note

This project is developed for educational purposes. Keep your encryption key private. The login implementation is a demonstration and should be improved before real-world use.

##  Developed By

**Revathi**

B.Tech – Computer Science and Engineering

##  Project

Computer Network Security (CNS) Mini Project