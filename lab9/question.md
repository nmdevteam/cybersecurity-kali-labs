# Lab 9: Asset Criticality Web Portal

- **Module:** 01 — Fundamentals of Ethical Hacking: Principles and Practices
- **Difficulty:** Beginner
- **Lab Style:** `webapp`
- **Scope:** Localhost (`127.0.0.1`) / Offline only

## Setup & Execution on Kali Linux
1. **Terminal 1:** `cd lab9 && python3 server/start_lab.py`
2. **Terminal 2 / Browser:** Inspect the `role` cookie at `http://127.0.0.1:8509` and escalate from `viewer` to `admin`.
*(Skip reading `server/start_lab.py` until after solving.)*

## Challenge
Investigate this isolated **Asset Criticality Web Portal** lab and recover the unique challenge flag in the format `FLAG{...}`.

## Hint
Open `hint.md` if you get stuck (1 hint included).

## Cleanup
Press `Ctrl+C` in Terminal 1, then `rm -rf lab9`.
