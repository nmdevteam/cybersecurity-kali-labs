# Lab 116: Containment Isolation Plan

- **Module:** 14 — Incident Response and Risk Management Framework
- **Difficulty:** Advanced
- **Mechanic:** `param_lookup`
- **Scope:** Localhost (`127.0.0.1`) / Offline only

## Setup & Execution on Kali Linux
1. **Terminal 1:** `cd lab116 && python3 server/start_lab.py`
2. **Terminal 2 / Browser:** Visit `http://127.0.0.1:9116` and test authorization on `/invoice?num=`.

## Objective
Recover the unique challenge flag (`FLAG{...}`).

## Hint
See `hint.md` (1 hint included).

## Cleanup
Press `Ctrl+C` in Terminal 1, then `rm -rf lab116`.
