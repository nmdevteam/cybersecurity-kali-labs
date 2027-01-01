# Lab 38: HTML Comment Enumeration App

- **Module:** 05 — In-Depth Footprinting and Reconnaissance
- **Difficulty:** Beginner-Intermediate
- **Lab Style:** `recon_web`
- **Scope:** Localhost (`127.0.0.1`) / Offline only

## Setup & Execution on Kali Linux
1. **Terminal 1:** `cd lab38 && python3 server/start_lab.py`
2. **Terminal 2 / Browser:** Investigate `http://127.0.0.1:8138` (headers, source, metadata routes) to recover `FLAG{...}`.
*(Skip reading `server/start_lab.py` until after solving.)*

## Challenge
Investigate this isolated **HTML Comment Enumeration App** lab and recover the unique challenge flag in the format `FLAG{...}`.

## Hint
Open `hint.md` if you get stuck (1 hint included).

## Cleanup
Press `Ctrl+C` in Terminal 1, then `rm -rf lab38`.
