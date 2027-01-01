# Lab 6: Vulnerability vs Risk Notes

- **Module:** 01 — Fundamentals of Ethical Hacking: Principles and Practices
- **Difficulty:** Beginner
- **Mechanic:** `cookie_header`
- **Scope:** Localhost (`127.0.0.1`) / Offline only

## Setup & Execution on Kali Linux
1. **Terminal 1:** `cd lab6 && python3 server/start_lab.py`
2. **Terminal 2:** Inspect the `Set-Cookie` header returned by `http://127.0.0.1:8806`.

## Objective
Recover the unique challenge flag (`FLAG{...}`).

## Hint
See `hint.md` (1 hint included).

## Cleanup
Press `Ctrl+C` in Terminal 1, then `rm -rf lab6`.
