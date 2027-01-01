# Lab 80: Employee Profile Access Control

- **Module:** 10 — Web Application Security Testing
- **Difficulty:** Intermediate-Advanced
- **Mechanic:** `param_lookup`
- **Scope:** Localhost (`127.0.0.1`) / Offline only

## Setup & Execution on Kali Linux
1. **Terminal 1:** `cd lab80 && python3 server/start_lab.py`
2. **Terminal 2 / Browser:** Visit `http://127.0.0.1:9080` and test authorization on `/asset?code=`.

## Objective
Recover the unique challenge flag (`FLAG{...}`).

## Hint
See `hint.md` (1 hint included).

## Cleanup
Press `Ctrl+C` in Terminal 1, then `rm -rf lab80`.
