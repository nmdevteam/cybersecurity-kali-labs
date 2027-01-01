# Lab 55: Offline Advisory DB Triage

- **Module:** 07 — Operating System Security Essentials
- **Difficulty:** Intermediate
- **Mechanic:** `nmap_banners`
- **Scope:** Localhost (`127.0.0.1`) / Offline only

## Setup & Execution on Kali Linux
1. **Terminal 1:** `cd lab55 && python3 server/start_lab.py`
2. **Terminal 2:** Scan `127.0.0.1` ports `11550-11559` with Nmap and inspect the real service banner.

## Objective
Recover the unique challenge flag (`FLAG{...}`).

## Hint
See `hint.md` (1 hint included).

## Cleanup
Press `Ctrl+C` in Terminal 1, then `rm -rf lab55`.
