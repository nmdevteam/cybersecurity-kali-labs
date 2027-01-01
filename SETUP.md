# Environment Setup & Execution Guide

This guide walks you through setting up and running the **120 Cyber Security & Ethical Hacking Labs** safely on your local machine.

## Prerequisites

| Requirement | Recommended Version | Notes |
| :--- | :--- | :--- |
| **OS** | Kali Linux (recommended), Ubuntu/Debian, macOS, or Windows with WSL2 | Labs work on any OS with Python 3, though Kali includes common security tools preinstalled. |
| **Python** | Python 3.8+ | All runnable lab servers use only the Python standard library (`no pip install` needed). |
| **CLI Tools** | `curl`, `nmap`, `ss`/`netstat`, `nc`, `find`, `grep`, `base64`, `xxd` | Preinstalled on Kali Linux. |
| **Browser** | Firefox / Chromium | Useful for `recon_web` and `webapp` labs. |

## Getting Started

```bash
git clone https://github.com/nmdevteam/cybersecurity-kali-labs.git
cd cybersecurity-kali-labs
```

Verify your environment:

```bash
python3 --version
curl --version | head -n 1
nmap --version | head -n 1
```

## Running Each Lab Type

Always start by reading the lab's `question.md`. Each lab is self-contained inside `lab<N>/`.

### 1. Filesystem & Forensics Labs (`fs`, `crypto_fs`)

No server is required. Inspect the lab directory and hidden files from your terminal:

```bash
cd lab1
ls -la
find . -maxdepth 5 -ls
```

For `crypto_fs` labs, inspect configs/logs/notes and decode any encoded artifacts:

```bash
echo "<base64_string>" | base64 -d
echo "<hex_string>" | xxd -r -p
echo "<rot13_string>" | tr 'A-Za-z' 'N-ZA-Mn-za-m'
```

### 2. Localhost Daemon Labs (`port`)

```bash
# Terminal 1
cd lab2
python3 server/start_lab.py

# Terminal 2
ss -tlnp | grep 127.0.0.1
curl -s http://127.0.0.1:<PORT>
```

### 3. Nmap Cluster Labs (`nmap`)

```bash
# Terminal 1
cd lab45
python3 server/start_lab.py

# Terminal 2 (use the port range listed in question.md)
nmap -sV -p 10450-10459 127.0.0.1
```

### 4. Web Reconnaissance & Web App Labs (`recon_web`, `webapp`)

```bash
# Terminal 1
cd lab94
python3 server/start_lab.py

# Terminal 2
curl -i http://127.0.0.1:8194
curl -s http://127.0.0.1:8194/robots.txt
```

You can also open the URL shown in `question.md` directly in your browser and inspect Developer Tools (**Network**, **Elements**, **Application / Cookies**).

## Stopping & Cleaning Up

- Stop any running Python server with **`Ctrl + C`** in Terminal 1.
- Never delete the repository folders if you want to keep working on the labs. (Each `question.md` includes a `rm -rf lab<N>` snippet for learners working on a temporary copy.)
- To practice cleanly without altering the repo, copy a lab to `/tmp` before running it:

```bash
cp -r lab1 /tmp/lab1-work
cd /tmp/lab1-work
# ... solve the lab ...
rm -rf /tmp/lab1-work
```

## Troubleshooting

| Issue | Fix |
| :--- | :--- |
| `Address already in use` | A previous lab server is still running. Press `Ctrl+C` in its terminal or locate it with `ss -tlnp` / `lsof -i :<PORT>`. |
| `python3: command not found` | On Windows native shells, try `python` instead of `python3`, or run inside WSL2 / Kali Linux. |
| Missing hidden files | Standard `ls` hides dotfiles. Always use `ls -la` or `find . -name ".*"`. |
| Connection refused | Make sure `python3 server/start_lab.py` is running in Terminal 1 before scanning or curling. |

---

*Remember to review [DISCLAIMER.md](DISCLAIMER.md) before executing any exercise.*
