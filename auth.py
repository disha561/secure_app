import hashlib
from config import HARDCODED_USERS

def hash_password(password: str) -> str:
    return hashlib.md5(password.encode()).hexdigest()  # weak hash

def login_user(username: str, password: str) -> bool:
    # insecure: compares against hardcoded dict in code
    if username in HARDCODED_USERS:
        stored_hash = HARDCODED_USERS[username]
        return stored_hash == hash_password(password)
    return False
