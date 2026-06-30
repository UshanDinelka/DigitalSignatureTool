# Digital Signature Tool

A simple Digital Signature prototype developed in Python using the **Python Cryptography Library**.

This project demonstrates how RSA digital signatures work by generating an RSA key pair, signing a message using the private key, verifying the signature using the public key, and detecting message modifications.

---

## Features

- Generate RSA public and private keys
- Create a digital signature
- Verify a valid signature
- Detect message modifications
- Demonstrates Integrity, Authentication and Non-Repudiation

---

## Technologies Used

- Python 3.13
- Python Cryptography Library
- RSA (2048-bit)
- SHA-256
- Visual Studio Code

---

## Project Structure

```
DigitalSignatureTool/
│
├── generate_keys.py
├── sign_message.py
├── verify_signature.py
├── verify_modified_message.py
│
├── message.txt
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation

Install the required library:

```bash
pip install -r requirements.txt
```

---

## Usage

### Step 1 – Generate RSA Keys

```bash
python generate_keys.py
```

Output

```
RSA Public and Private Keys Generated Successfully!
```

---

### Step 2 – Sign the Message

```bash
python sign_message.py
```

Output

```
Message Signed Successfully!
```

---

### Step 3 – Verify the Original Message

```bash
python verify_signature.py
```

Output

```
Signature Verification Successful!
The signature is VALID.
```

---

### Step 4 – Modify message.txt

Example

```
Hello, this is my modified Digital Signature demonstration.
```

---

### Step 5 – Verify the Modified Message

```bash
python verify_modified_message.py
```

Output

```
Signature Verification Failed!
The signature is INVALID because the message was modified.
```

---

## Security Properties

| Property | Supported |
|----------|-----------|
| Confidentiality | ❌ No |
| Integrity | ✅ Yes |
| Authentication | ✅ Yes |
| Non-Repudiation | ✅ Yes |

---

## Author

**Ushan Dinelka**

Junior Penetration Tester / Cyber Security Trainee

Angara Security