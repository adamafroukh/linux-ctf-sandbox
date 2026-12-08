import os
import random
import shutil
import string
import tarfile
import zipfile

from .sandbox import generate_maze_tree


def _get_chapter_name(level: int) -> str:
    if level <= 5:
        return "Search & Filter Operations"
    if level <= 10:
        return "Access Control & Permissions"
    if level <= 15:
        return "Archives & Stream Compression"
    return "Advanced Linux Cluster Masterclass"


def setup_level(level: int, base_dir: str, flag: str) -> tuple[str, str, str]:
    chapter = _get_chapter_name(level)

    if level == 1:
        generate_maze_tree(base_dir, flag, mode="hidden_key")
        return (
            chapter,
            "Locate a hidden key file (.*_key_*) inside a multi-branch directory tree.",
            "Use `find` with `-name` or `-hidden` filtering and `grep` to read the key.",
        )

    if level == 2:
        generate_maze_tree(base_dir, flag, mode="conf_token")
        return (
            chapter,
            "Isolate the real token hidden inside a `.conf` file among dense decoy files.",
            "Filter `.conf` files and search for `SECRET_KEY=` excluding `fake` entries.",
        )

    if level == 3:
        generate_maze_tree(base_dir, flag, mode="diag_regex")
        return (
            chapter,
            "Locate a `.diag` diagnostic file matching `node_<4 letters>_<4 letters>.diag`.",
            "Combine `find` (regex/glob) with `grep` to extract the authentic flag.",
        )

    if level == 4:
        target_file = os.path.join(base_dir, "cluster_daemon.log")
        with open(target_file, "w", encoding="utf-8") as f:
            for i in range(3000):
                if i % 29 == 0:
                    fake_f = "".join(random.choices(string.ascii_lowercase, k=5))
                    f.write(f"ERROR [0x{i}] Decoy telemetry signal: FLAG{{fake_decoy_{fake_f}_{i}}}\n")
                else:
                    f.write(f"Cluster thread-{i} execution running stable at address 0x00{i}\n")
            f.write(f"CRITICAL_AUTH_SUCCESS: {flag}\n")
            for i in range(1500):
                f.write(f"Background worker daemon ping {i} OK.\n")
        return (
            chapter,
            "Parse `cluster_daemon.log` saturated with decoy flags and noise.",
            "Filter specifically for `CRITICAL_AUTH_SUCCESS` using `grep`.",
        )

    if level == 5:
        maze_root = os.path.join(base_dir, "cluster_labyrinth")
        generate_maze_tree(maze_root, flag, mode="hidden_key")
        return (
            chapter,
            "Audit the nested `cluster_labyrinth` tree and extract the real `SECRET_KEY`.",
            "Combine `find` and `grep` across `cluster_labyrinth`.",
        )

    if level == 6:
        target_file = os.path.join(base_dir, ".key")
        with open(target_file, "w", encoding="utf-8") as f:
            f.write(f"SECRET_KEY={flag}\n")
        os.chmod(target_file, 0o000)
        return (
            chapter,
            "Remediate zero permissions (`000`) on `.key`.",
            "Grant read permission with `chmod u+r .key` and inspect its contents.",
        )

    if level == 7:
        target_folder = os.path.join(base_dir, "secure_vault")
        os.makedirs(target_folder, exist_ok=True)
        target_file = os.path.join(target_folder, "secret.txt")
        with open(target_file, "w", encoding="utf-8") as f:
            f.write(f"SECRET_KEY={flag}\n")
        os.chmod(target_folder, 0o000)
        return (
            chapter,
            "Restore traversal and read access to the locked `secure_vault` directory.",
            "Update directory permissions with `chmod` and read `secret.txt`.",
        )

    if level == 8:
        target_file = os.path.join(base_dir, "exec_check.sh")
        with open(target_file, "w", encoding="utf-8") as f:
            f.write(f"#!/bin/bash\necho 'Your cluster token is: {flag}'\n")
        os.chmod(target_file, 0o644)
        return (
            chapter,
            "Grant execute permission to `exec_check.sh` and run it.",
            "Run `chmod +x exec_check.sh` followed by `./exec_check.sh`.",
        )

    if level == 9:
        target_file = os.path.join(base_dir, "multi_perm.txt")
        with open(target_file, "w", encoding="utf-8") as f:
            f.write(f"SECRET_KEY={flag}\n")
        os.chmod(target_file, 0o311)
        return (
            chapter,
            "Fix unusual permissions (`0o311`) on `multi_perm.txt`.",
            "Inspect with `ls -l`, grant read permission (`chmod u+r multi_perm.txt`), and read it.",
        )

    if level == 10:
        sub_folder = os.path.join(base_dir, "recursive_zone")
        os.makedirs(sub_folder, exist_ok=True)
        target_file = os.path.join(sub_folder, "deep_key.txt")
        with open(target_file, "w", encoding="utf-8") as f:
            f.write(f"SECRET_KEY={flag}\n")
        os.chmod(sub_folder, 0o111)
        os.chmod(target_file, 0o000)
        return (
            chapter,
            "Fix layered permissions on `recursive_zone` (`0o111`) and `deep_key.txt` (`0o000`).",
            "Grant read/execute on the directory and read permission on `deep_key.txt`.",
        )

    if level == 11:
        temp_file = os.path.join(base_dir, "key.txt")
        with open(temp_file, "w", encoding="utf-8") as f:
            f.write(f"SECRET_KEY={flag}\n")
        archive_path = os.path.join(base_dir, "backup.tar.gz")
        with tarfile.open(archive_path, "w:gz") as tar:
            tar.add(temp_file, arcname=".key")
        os.remove(temp_file)
        return (
            chapter,
            "Inspect and extract `backup.tar.gz` to retrieve `.key`.",
            "List with `tar -ztvf backup.tar.gz` and extract with `tar -xvzf backup.tar.gz`.",
        )

    if level == 12:
        temp_file = os.path.join(base_dir, "secret.txt")
        with open(temp_file, "w", encoding="utf-8") as f:
            f.write(f"SECRET_KEY={flag}\n")
        archive_path = os.path.join(base_dir, "archive.tar")
        with tarfile.open(archive_path, "w") as tar:
            tar.add(temp_file, arcname="hidden_flag.txt")
        os.remove(temp_file)
        return (
            chapter,
            "Extract uncompressed `archive.tar` to find `hidden_flag.txt`.",
            "Extract using `tar -xvf archive.tar`.",
        )

    if level == 13:
        temp_file = os.path.join(base_dir, "data.txt")
        with open(temp_file, "w", encoding="utf-8") as f:
            f.write(f"SECRET_KEY={flag}\n")
        zip_path = os.path.join(base_dir, "package.zip")
        with zipfile.ZipFile(zip_path, "w") as zipf:
            zipf.write(temp_file, arcname="flag_box.txt")
        os.remove(temp_file)
        return (
            chapter,
            "Inspect and extract `package.zip` to access `flag_box.txt`.",
            "Use `unzip -l package.zip` or `unzip package.zip`.",
        )

    if level == 14:
        inner_file = os.path.join(base_dir, "inner.txt")
        with open(inner_file, "w", encoding="utf-8") as f:
            f.write(f"SECRET_KEY={flag}\n")
        mid_tar = os.path.join(base_dir, "mid.tar")
        with tarfile.open(mid_tar, "w") as tar:
            tar.add(inner_file, arcname="secret.txt")
        os.remove(inner_file)
        outer_tar = os.path.join(base_dir, "nested_backup.tar.gz")
        with tarfile.open(outer_tar, "w:gz") as tar:
            tar.add(mid_tar, arcname="mid.tar")
        os.remove(mid_tar)
        return (
            chapter,
            "Extract multi-layered `nested_backup.tar.gz` -> `mid.tar` -> `secret.txt`.",
            "Unpack the outer `.tar.gz` archive first, then extract `mid.tar`.",
        )

    final_sub = os.path.join(base_dir, "final_vault")
    os.makedirs(final_sub, exist_ok=True)
    final_file = os.path.join(final_sub, "ultimate_key.txt")
    with open(final_file, "w", encoding="utf-8") as f:
        f.write(f"FINAL_SECRET_KEY={flag}\n")
    os.chmod(final_sub, 0o700)
    os.chmod(final_file, 0o400)
    final_archive = os.path.join(base_dir, "master_quest.tar.gz")
    with tarfile.open(final_archive, "w:gz") as tar:
        tar.add(final_sub, arcname="final_vault")
    shutil.rmtree(final_sub)
    return (
        chapter,
        "Extract `master_quest.tar.gz` and read `final_vault/ultimate_key.txt`.",
        "Unpack the archive, verify permissions if needed, and read the final key.",
    )