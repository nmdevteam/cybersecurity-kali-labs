# Lab 113: Post-Mortem Root Cause Portal

- **Module:** 14 — Incident Response and Risk Management Framework
- **Difficulty:** Advanced
- **Lab Style:** `webapp`
- **Scope:** Localhost (`127.0.0.1`) / Offline only

## Setup & Execution on Kali Linux
1. **Terminal 1:** `cd lab113 && python3 server/start_lab.py`
2. **Terminal 2:** Inspect `http://127.0.0.1:8613` and switch the `name` query parameter to view the internal report.
*(Skip reading `server/start_lab.py` until after solving.)*

## Challenge
Investigate this isolated **Post-Mortem Root Cause Portal** lab and recover the unique challenge flag in the format `FLAG{...}`.

## Hint
Open `hint.md` if you get stuck (1 hint included).

## Cleanup
Press `Ctrl+C` in Terminal 1, then `rm -rf lab113`.
