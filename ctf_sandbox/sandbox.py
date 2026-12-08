import os
import random
import shutil
import string


def clean_sandbox_dir(target_root: str) -> None:
    if not os.path.exists(target_root):
        os.makedirs(target_root, exist_ok=True)
        return

    for item in os.listdir(target_root):
        item_path = os.path.join(target_root, item)
        if os.path.isdir(item_path):
            for root, dirs, files in os.walk(item_path):
                os.chmod(root, 0o700)
                for d in dirs:
                    os.chmod(os.path.join(root, d), 0o700)
                for fn in files:
                    os.chmod(os.path.join(root, fn), 0o600)
            shutil.rmtree(item_path)
        else:
            os.chmod(item_path, 0o600)
            os.remove(item_path)


def generate_maze_tree(root_path: str, real_flag: str, mode: str = "hidden_key") -> None:
    vocab_dirs = [
        "sys", "core", "net", "var", "etc", "usr", "opt", "data",
        "cache", "tmp", "log", "bak", "run", "lib", "srv"
    ]

    chosen_d1 = random.choice(vocab_dirs)
    chosen_d2 = random.choice(vocab_dirs)
    target_dir = os.path.join(root_path, chosen_d1, f"sub_{chosen_d2}")
    os.makedirs(target_dir, exist_ok=True)

    rand_a = "".join(random.choices(string.ascii_lowercase, k=4))
    rand_b = "".join(random.choices(string.ascii_lowercase, k=4))

    if mode == "hidden_key":
        real_filename = f".{rand_a}_key_{rand_b}"
    elif mode == "conf_token":
        real_filename = f"{rand_a}_{rand_b}.conf"
    else:
        real_filename = f"node_{rand_a}_{rand_b}.diag"

    with open(os.path.join(target_dir, real_filename), "w", encoding="utf-8") as f:
        for line_idx in range(15):
            f.write(f"trace_line={line_idx} status=NOMINAL\n")
        f.write(f"SECRET_KEY={real_flag}\n")

    for d1 in vocab_dirs:
        d1_path = os.path.join(root_path, d1)
        for d2 in vocab_dirs:
            complex_path = os.path.join(d1_path, f"sub_{d2}")
            os.makedirs(complex_path, exist_ok=True)

            for _ in range(random.randint(6, 12)):
                fname = (
                    "".join(random.choices(string.ascii_lowercase, k=8))
                    + random.choice([".txt", ".log", ".conf", ".bak", ""])
                )
                fake_suffix = "".join(random.choices(string.ascii_lowercase + string.digits, k=6))
                fake_flag = f"FLAG{{fake_{fake_suffix}}}"
                with open(os.path.join(complex_path, fname), "w", encoding="utf-8") as f:
                    f.write(f"System daemon trace normal. Memory token: {fake_flag}\n")