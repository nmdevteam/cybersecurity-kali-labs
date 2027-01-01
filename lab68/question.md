# Lab 68: Cleartext Session Exposure

- **Module:** 08 — Deep Packet Inspection Techniques
- **Difficulty:** Intermediate
- **Mechanic:** `param_lookup`
- **Scope:** Localhost (`127.0.0.1`) / Offline only

## Setup & Execution on Kali Linux
1. **Terminal 1:** `cd lab68 && python3 server/start_lab.py`
2. **Terminal 2 / Browser:** Visit `http://127.0.0.1:9068` and test authorization on `/ticket?ref=`.

## Objective
Recover the unique challenge flag (`FLAG{...}`).

## Hint
See `hint.md` (1 hint included).

## Cleanup
Press `Ctrl+C` in Terminal 1, then `rm -rf lab68`.
