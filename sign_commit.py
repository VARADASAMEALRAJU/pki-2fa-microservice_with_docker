import base64, subprocess
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding

# 1. Automatically grabs your latest commit hash
commit_hash = subprocess.getoutput("git log -1 --format=%H")

# 2. Loads your secret student private key
private_key = serialization.load_pem_private_key(
    open("student_private.pem", "rb").read(), password=None)

# 3. Signs the hash using RSA-PSS
signature = private_key.sign(
    commit_hash.encode(),
    padding.PSS(
        mgf=padding.MGF1(hashes.SHA256()),
        salt_length=padding.PSS.MAX_LENGTH
    ),
    hashes.SHA256()
)

# 4. Loads the instructor's public key (ensure this file is in your folder)
instructor_pub = serialization.load_pem_public_key(
    open("instructor_public.pem", "rb").read()
)

# 5. Encrypts your signature for the instructor using RSA/OAEP
encrypted = instructor_pub.encrypt(
    signature,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

print("\n--- YOUR ENCRYPTED SIGNATURE ---")
print(base64.b64encode(encrypted).decode())
print("--------------------------------")