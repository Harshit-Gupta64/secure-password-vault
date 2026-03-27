import hashlib
import base64
import random
import string
from cryptography.fernet import Fernet

# ---------- Utility ----------

def hash_text(text):
    return hashlib.sha256(text.encode()).hexdigest()


def generate_key(password):
    hashed = hashlib.sha256(password.encode()).digest()
    return Fernet(base64.urlsafe_b64encode(hashed))


def generate_password():
    chars = string.ascii_letters + string.digits + "!@#$%"
    return ''.join(random.choice(chars) for _ in range(12))


def validate_password(p):
    if len(p) < 8:
        return False
    if not any(c.isdigit() for c in p):
        return False
    if not any(c in "!@#$%" for c in p):
        return False
    return True