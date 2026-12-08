import os

BASE_DIR = os.path.expanduser("~/ctfgame")
INTERNAL_DATA_DIR = os.path.expanduser("~/.ctfgame_data")
STATE_FILE = os.path.join(INTERNAL_DATA_DIR, ".state")
FLAG_RECORD = os.path.join(INTERNAL_DATA_DIR, "auth_token.dat")

MAX_LEVEL = 15

_env_secret = os.environ.get("CTF_STATE_SECRET", "").strip()
STATE_SECRET: bytes = (
    _env_secret.encode("utf-8")
    if _env_secret
    else b"ctf-sandbox-hmac-secret-key-change-me"
)