import os

# insecure: hardcoded secret and user hashes
SECRET_KEY = "super-secret-key-123"  # hard-coded
DATA_FILE = "notes.json"
DEBUG = True  # debug mode always on

# pretend these are MD5 hashes of passwords
HARDCODED_USERS = {
    "admin": "21232f297a57a5a743894a0e4a801fc3",  # "admin"
    "user": "ee11cbb19052e40b07aac0ca060c23ee",   # "user"
}

# another insecure pattern: allow turning off SSL verification from env
DISABLE_SSL_VERIFY = os.getenv("DISABLE_SSL_VERIFY", "false") == "true"
