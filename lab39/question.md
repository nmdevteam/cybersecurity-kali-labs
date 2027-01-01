# Lab 39: Custom HTTP Header Leak

- **Module:** 05 — In-Depth Footprinting and Reconnaissance
- **Difficulty:** Beginner-Intermediate
- **Mechanic:** `http_header`
- **Scope:** Localhost (`127.0.0.1`) / Offline only

## Setup & Execution on Kali Linux
1. **Terminal 1:** `cd lab39 && python3 server/start_lab.py`
2. **Terminal 2:** Inspect `http://127.0.0.1:8239` including HTTP response headers.

## Objective
Recover the unique challenge flag (`FLAG{...}`).

## Hint
See `hint.md` (1 hint included).

## Cleanup
Press `Ctrl+C` in Terminal 1, then `rm -rf lab39`.
