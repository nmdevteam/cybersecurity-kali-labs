# Lab 90: Weak Algorithm Inventory App

- **Module:** 11 — Cryptography and Encryption for Security
- **Difficulty:** Intermediate-Advanced
- **Lab Style:** `webapp`
- **Scope:** Localhost (`127.0.0.1`) / Offline only

## Setup & Execution on Kali Linux
1. **Terminal 1:** `cd lab90 && python3 server/start_lab.py`
2. **Terminal 2:** Inspect the unsigned Base64 JSON `session` cookie at `http://127.0.0.1:8590` and set `role` to `admin`.
*(Skip reading `server/start_lab.py` until after solving.)*

## Challenge
Investigate this isolated **Weak Algorithm Inventory App** lab and recover the unique challenge flag in the format `FLAG{...}`.

## Hint
Open `hint.md` if you get stuck (1 hint included).

## Cleanup
Press `Ctrl+C` in Terminal 1, then `rm -rf lab90`.
