# Lab 32: Privacy Proxy Banner Check

- **Module:** 04 — Exploring DarkWeb
- **Difficulty:** Beginner
- **Lab Style:** `nmap`
- **Scope:** Localhost (`127.0.0.1`) / Offline only

## Setup & Execution on Kali Linux
1. **Terminal 1:** `cd lab32 && python3 server/start_lab.py`
2. **Terminal 2:** Scan `127.0.0.1` ports `10320-10329` using Nmap, inspect the custom banner, and retrieve `FLAG{...}`.
*(Skip reading `server/start_lab.py` until after solving.)*

## Challenge
Investigate this isolated **Privacy Proxy Banner Check** lab and recover the unique challenge flag in the format `FLAG{...}`.

## Hint
Open `hint.md` if you get stuck (1 hint included).

## Cleanup
Press `Ctrl+C` in Terminal 1, then `rm -rf lab32`.
