import hashlib
import hmac
import os

from .config import FLAG_RECORD, INTERNAL_DATA_DIR, MAX_LEVEL, STATE_FILE, STATE_SECRET


def ensure_internal_dir() -> None:
    os.makedirs(INTERNAL_DATA_DIR, exist_ok=True)
    os.chmod(INTERNAL_DATA_DIR, 0o700)


def hash_flag(flag_str: str) -> str:
    return hashlib.sha256(flag_str.strip().encode("utf-8")).hexdigest()


def sign_level(level: int) -> str:
    sig = hmac.new(STATE_SECRET, str(level).encode("utf-8"), hashlib.sha256).hexdigest()
    return f"{level}:{sig}"


def save_level(level: int) -> None:
    ensure_internal_dir()
    clamped = max(1, min(level, MAX_LEVEL + 1))
    if os.path.exists(STATE_FILE):
        os.chmod(STATE_FILE, 0o600)
    with open(STATE_FILE, "w", encoding="utf-8") as sf:
        sf.write(sign_level(clamped) + "\n")
    os.chmod(STATE_FILE, 0o600)


def get_level() -> int:
    ensure_internal_dir()
    if not os.path.exists(STATE_FILE):
        save_level(1)
        return 1

    os.chmod(STATE_FILE, 0o600)
    with open(STATE_FILE, "r", encoding="utf-8") as sf:
        raw = sf.read().strip()

    if ":" not in raw:
        save_level(1)
        return 1

    lvl_str, sig = raw.split(":", 1)
    try:
        lvl = int(lvl_str.strip())
    except ValueError:
        save_level(1)
        return 1

    if lvl < 1 or lvl > MAX_LEVEL + 1:
        save_level(1)
        return 1

    expected_sig = hmac.new(STATE_SECRET, str(lvl).encode("utf-8"), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(sig.strip(), expected_sig):
        print("[!] Warning: State signature mismatch detected. Resetting state to Level 1.")
        save_level(1)
        return 1

    return lvl


def ensure_token_writable() -> None:
    ensure_internal_dir()
    if os.path.exists(FLAG_RECORD):
        os.chmod(FLAG_RECORD, 0o600)


def save_flag_digest(level: int, flag_str: str) -> None:
    ensure_token_writable()
    digest = hash_flag(flag_str)
    with open(FLAG_RECORD, "w", encoding="utf-8") as f:
        f.write(f"{level}:{digest}\n")
    os.chmod(FLAG_RECORD, 0o600)


def consume_flag_digest(level: int, user_flag: str) -> tuple[bool, str]:
    if level > MAX_LEVEL:
        return False, "[+] All 15 levels have already been completed."

    if not os.path.exists(FLAG_RECORD):
        return False, "[-] Error: Sandbox environment not initialized. Run 'python3 ctf' first."

    ensure_token_writable()
    with open(FLAG_RECORD, "r", encoding="utf-8") as f:
        content = f.read().strip()

    if ":" not in content:
        return False, "[-] Error: Invalid token state. Run 'python3 ctf' to reinitialize the current level."

    recorded_lvl_str, stored_digest = content.split(":", 1)
    try:
        recorded_lvl = int(recorded_lvl_str.strip())
    except ValueError:
        return False, "[-] Error: Corrupted token state. Run 'python3 ctf' to reinitialize the current level."

    if recorded_lvl != level:
        return False, f"[-] Token does not match Level {level}. Run 'python3 ctf' to initialize Level {level}."

    if stored_digest.strip() == "USED":
        return False, "[-] This flag has already been used. Run 'python3 ctf' to initialize the next session."

    if not (user_flag.startswith("FLAG{") and user_flag.endswith("}")):
        return False, "[-] Invalid flag format. Expected FLAG{...}."

    user_digest = hash_flag(user_flag)
    if hmac.compare_digest(user_digest, stored_digest.strip()):
        with open(FLAG_RECORD, "w", encoding="utf-8") as f:
            f.write(f"{level}:USED\n")
        os.chmod(FLAG_RECORD, 0o600)
        return True, ""

    return False, "[-] Invalid flag. Access rejected."