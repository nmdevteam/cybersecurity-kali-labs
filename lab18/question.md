# Lab 18: VLAN Segment Portal Audit

- **Module:** 02 — Basics Of Network Security
- **Difficulty:** Beginner
- **Lab Style:** `webapp`
- **Scope:** Localhost (`127.0.0.1`) / Offline only

## Setup & Execution on Kali Linux
1. **Terminal 1:** `cd lab18 && python3 server/start_lab.py`
2. **Terminal 2:** Inspect `http://127.0.0.1:8518` source and resend the request with the required HTTP header.
*(Skip reading `server/start_lab.py` until after solving.)*

## Challenge
Investigate this isolated **VLAN Segment Portal Audit** lab and recover the unique challenge flag in the format `FLAG{...}`.

## Hint
Open `hint.md` if you get stuck (1 hint included).

## Cleanup
Press `Ctrl+C` in Terminal 1, then `rm -rf lab18`.
