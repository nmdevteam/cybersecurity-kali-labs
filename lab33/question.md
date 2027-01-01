# Lab 33: Browser Fingerprint Audit App

- **Module:** 04 — Exploring DarkWeb
- **Difficulty:** Beginner
- **Lab Style:** `webapp`
- **Scope:** Localhost (`127.0.0.1`) / Offline only

## Setup & Execution on Kali Linux
1. **Terminal 1:** `cd lab33 && python3 server/start_lab.py`
2. **Terminal 2:** Check `http://127.0.0.1:8533/robots.txt` and spoof the authorized `User-Agent` header.
*(Skip reading `server/start_lab.py` until after solving.)*

## Challenge
Investigate this isolated **Browser Fingerprint Audit App** lab and recover the unique challenge flag in the format `FLAG{...}`.

## Hint
Open `hint.md` if you get stuck (1 hint included).

## Cleanup
Press `Ctrl+C` in Terminal 1, then `rm -rf lab33`.
