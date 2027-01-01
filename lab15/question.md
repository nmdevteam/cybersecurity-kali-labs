# Lab 15: DNS Zone TXT Inspection

- **Module:** 02 — Basics Of Network Security
- **Difficulty:** Beginner
- **Mechanic:** `http_header`
- **Scope:** Localhost (`127.0.0.1`) / Offline only

## Setup & Execution on Kali Linux
1. **Terminal 1:** `cd lab15 && python3 server/start_lab.py`
2. **Terminal 2:** Inspect `http://127.0.0.1:8215` including HTTP response headers.

## Objective
Recover the unique challenge flag (`FLAG{...}`).

## Hint
See `hint.md` (1 hint included).

## Cleanup
Press `Ctrl+C` in Terminal 1, then `rm -rf lab15`.
