from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.exceptions import InvalidSignature

# Load Public Key
with open("public_key.pem", "rb") as key_file:
    public_key = serialization.load_pem_public_key(key_file.read())

# Read Original Message
with open("message.txt", "rb") as file:
    message = file.read()

# Read Digital Signature
with open("signature.sig", "rb") as file:
    signature = file.read()

# Verify Signature
try:
    public_key.verify(
        signature,
        message,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )

    print("Signature Verification Successful!")
    print("The signature is VALID.")

except InvalidSignature:
    print("Signature Verification Failed!")
    print("The signature is INVALID.")