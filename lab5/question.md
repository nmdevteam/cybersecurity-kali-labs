# Lab 5: Ethical Hacking Portal Access

- **Module:** 01 — Fundamentals of Ethical Hacking: Principles and Practices
- **Difficulty:** Beginner
- **Lab Style:** `webapp`
- **Scope:** Localhost (`127.0.0.1`) / Offline only

## Setup & Execution on Kali Linux
1. **Terminal 1:** `cd lab5 && python3 server/start_lab.py`
2. **Browser / Terminal 2:** Visit `http://127.0.0.1:8505`, inspect the `/record?id=` parameter, and recover `FLAG{...}`.
*(Skip reading `server/start_lab.py` until after solving.)*

## Challenge
Investigate this isolated **Ethical Hacking Portal Access** lab and recover the unique challenge flag in the format `FLAG{...}`.

## Hint
Open `hint.md` if you get stuck (1 hint included).

## Cleanup
Press `Ctrl+C` in Terminal 1, then `rm -rf lab5`.
