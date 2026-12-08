import os
import random
import string
import sys

from .config import BASE_DIR, FLAG_RECORD, MAX_LEVEL
from .levels import setup_level
from .sandbox import clean_sandbox_dir
from .state import consume_flag_digest, get_level, save_flag_digest, save_level


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    current_level = get_level()

    if len(args) > 0 and args[0] == "reset":
        save_level(1)
        clean_sandbox_dir(BASE_DIR)

        if os.path.exists(FLAG_RECORD):
            os.chmod(FLAG_RECORD, 0o600)
            os.remove(FLAG_RECORD)
        print("\n[+] Sandbox reset to Level 1. Run 'python3 ctf' to start.\n")
        return 0

    if len(args) > 1 and args[0] == "check":
        user_flag = args[1].strip()
        ok, message = consume_flag_digest(current_level, user_flag)

        if ok:
            next_lvl = current_level + 1
            save_level(next_lvl)
            if next_lvl <= MAX_LEVEL:
                print(f"\n[+] Flag verified. Transitioning to Level {next_lvl}...")
                print("[i] Run 'python3 ctf' to initialize the next session.\n")
            else:
                print("\n[+] Final flag verified! All 15 levels completed.\n")
        else:
            print(f"\n{message}")
        return 0

    clean_sandbox_dir(BASE_DIR)

    if current_level > MAX_LEVEL:
        print("\n[+] Training Sandbox Completed: All operational checkpoints cleared.")
        print("[+] Status: 15/15 Security challenges successfully audited.")
        print("[i] Run 'python3 ctf reset' if you want to replay from Level 1.\n")
        return 0

    random_str = "".join(random.choices(string.ascii_letters + string.digits, k=10))
    flag = f"FLAG{{LVL{current_level}_{random_str}}}"
    save_flag_digest(current_level, flag)

    chapter_name, mission, instructions = setup_level(current_level, BASE_DIR, flag)

    print("\n==================================================")
    print("🎮 Welcome to LINUX CTF SANDBOX")
    print(f"⛳ Chapter: {chapter_name} | LEVEL {current_level}")
    print("==================================================\n")
    print(f"Mission: {mission}")
    print(f"Instructions: {instructions}")
    print()
    print(f"[i] Environment ready at: {BASE_DIR}")
    print(f'[i] When you find the flag, verify it via: python3 ctf check "<YOUR_FLAG>"')
    return 0