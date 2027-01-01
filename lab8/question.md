# Lab 8: Red vs Blue Handover Review

- **Module:** 01 — Fundamentals of Ethical Hacking: Principles and Practices
- **Difficulty:** Beginner
- **Mechanic:** `param_lookup`
- **Scope:** Localhost (`127.0.0.1`) / Offline only

## Setup & Execution on Kali Linux
1. **Terminal 1:** `cd lab8 && python3 server/start_lab.py`
2. **Terminal 2 / Browser:** Visit `http://127.0.0.1:9008` and test authorization on `/ticket?ref=`.

## Objective
Recover the unique challenge flag (`FLAG{...}`).

## Hint
See `hint.md` (1 hint included).

## Cleanup
Press `Ctrl+C` in Terminal 1, then `rm -rf lab8`.
