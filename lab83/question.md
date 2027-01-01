# Lab 83: Reflected Input Inspection

- **Module:** 10 — Web Application Security Testing
- **Difficulty:** Intermediate-Advanced
- **Lab Style:** `webapp`
- **Scope:** Localhost (`127.0.0.1`) / Offline only

## Setup & Execution on Kali Linux
1. **Terminal 1:** `cd lab83 && python3 server/start_lab.py`
2. **Terminal 2:** Test `http://127.0.0.1:8583/search?q=debug` and inspect the reflected HTML comment.
*(Skip reading `server/start_lab.py` until after solving.)*

## Challenge
Investigate this isolated **Reflected Input Inspection** lab and recover the unique challenge flag in the format `FLAG{...}`.

## Hint
Open `hint.md` if you get stuck (1 hint included).

## Cleanup
Press `Ctrl+C` in Terminal 1, then `rm -rf lab83`.
