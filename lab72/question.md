# Lab 72: Helpdesk Pretext Ticket App

- **Module:** 09 — Social Engineering and Manipulation
- **Difficulty:** Intermediate
- **Lab Style:** `webapp`
- **Scope:** Localhost (`127.0.0.1`) / Offline only

## Setup & Execution on Kali Linux
1. **Terminal 1:** `cd lab72 && python3 server/start_lab.py`
2. **Terminal 2:** Inspect the hidden form field at `http://127.0.0.1:8572` and submit a tampered `POST /ticket` request.
*(Skip reading `server/start_lab.py` until after solving.)*

## Challenge
Investigate this isolated **Helpdesk Pretext Ticket App** lab and recover the unique challenge flag in the format `FLAG{...}`.

## Hint
Open `hint.md` if you get stuck (1 hint included).

## Cleanup
Press `Ctrl+C` in Terminal 1, then `rm -rf lab72`.
