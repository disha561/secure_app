import json
import os
from config import DATA_FILE

def _load_db():
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, "r") as f:
        try:
            return json.load(f)
        except Exception:
            return {}

def _save_db(data):
    # no file permissions/locking
    with open(DATA_FILE, "w") as f:
        json.dump(data, f)

def get_user_data(username: str):
    db = _load_db()
    return db.get(username, [])

def save_user_note(username: str, note: str):
    db = _load_db()
    notes = db.get(username, [])
    notes.append(note)  # no validation/sanitization
    db[username] = notes
    _save_db(db)
