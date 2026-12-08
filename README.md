# Linux CTF Sandbox 🎮

A hands-on, 15-level security training sandbox for the Linux command line (Ubuntu / Linux CLI).

It builds solid terminal skills through practical, interactive challenges—ranging from basic file filtering to nested archive extraction.

---

## 📚 What You'll Learn

- **Levels 1–5: Search & Filter Operations**
  - Locate hidden keys and specific file patterns using `find`.
  - Extract secret strings from large log files using `grep`.
- **Levels 6–10: Access Control & Permissions**
  - Fix broken file and directory permissions with `chmod`.
  - Execute locked scripts and inspect file attributes using `ls -l`.
- **Levels 11–15: Archives & Stream Compression**
  - Inspect and extract `.tar`, `.tar.gz`, and `.zip` files.
  - Work through multi-layered and nested archives using `tar` and `unzip`.

---

## 🛠️ Prerequisites

- **OS:** Linux (tested on Ubuntu 26.04 LTS).
- **Python:** Tested on Python 3.14.4.

---

## 🚀 Quick Start

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/adamafroukh/linux-ctf-sandbox.git](https://github.com/adamafroukh/linux-ctf-sandbox.git)
   cd linux-ctf-sandbox
   ```

2. **Make the entry script executable:**
   ```bash
   chmod +x ctf
   ```

3. **Start the sandbox:**
   ```bash
   python3 ctf
   ```
   *(Or run `./ctf` directly)*

---

## 🕹️ How to Play

Run the commands below from inside the `linux-ctf-sandbox` repository folder (unless you installed `ctf-sandbox` via `pip install -e .`).

- **Start / Initialize a level:**
  ```bash
  python3 ctf
  ```
  This sets up your current challenge inside `~/ctfgame` and prints the mission details on screen.

- **Check your flag:**
  Once you find a flag (formatted like `FLAG{LVL1_...}`), verify it:
  ```bash
  python3 ctf check "FLAG{LVL1_example_string}"
  ```
  If the flag is valid, your progress is saved and you move to the next level.

- **Reset the game:**
  To wipe your progress and start again from Level 1:
  ```bash
  python3 ctf reset
  ```

---

## ⚙️ Optional Installation

You can also install this project locally as a standard Python package:

```bash
pip install -e .
```

After installing, you can run the sandbox from anywhere in your terminal:

```bash
ctf-sandbox
```

---

## 📝 Notes & Security

- **Game Workspace & Auto-Cleanup:** Challenge files are generated inside `~/ctfgame` and wiped automatically whenever you initialize a level or run `reset`. Do not store personal files in `~/ctfgame`. Progress and token state are stored in `~/.ctfgame_data`.
- **Single-Use Flags & Hashing:** Flags are generated randomly per session, stored only as SHA-256 digests, and marked as used once verified. Re-initializing a level generates a new flag.
- **Permission Reset Behavior:** Because permission levels lock files or folders (such as `000` or `111`), cleanup routines reset permissions before deleting old challenge files.
- **No External Dependencies / Offline Ready:** Built strictly with Python's standard library with no network calls required. Standard Linux utilities (`find`, `grep`, `chmod`, `tar`, and `unzip`) are used during gameplay.
- **HMAC State Protection & Educational Scope:** Level state is signed with an internal HMAC key (`STATE_SECRET`) to prevent accidental or basic manual editing. Because this runs locally as an educational sandbox, inspecting the source code can reveal internal mechanics—which is natural in local tools, though the intended focus is practicing Linux CLI skills.

---

## 📄 License

This project is open-source and free to use for learning, teaching, and training.
