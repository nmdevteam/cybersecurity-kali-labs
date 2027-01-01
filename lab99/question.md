# Lab 99: Honeypot Decoy Telemetry

- **Module:** 12 — Fundamentals of Evasion: IDS, IPS, Firewalls, and Honeypots
- **Difficulty:** Advanced
- **Mechanic:** `http_header`
- **Scope:** Localhost (`127.0.0.1`) / Offline only

## Setup & Execution on Kali Linux
1. **Terminal 1:** `cd lab99 && python3 server/start_lab.py`
2. **Terminal 2:** Inspect `http://127.0.0.1:8299` including HTTP response headers.

## Objective
Recover the unique challenge flag (`FLAG{...}`).

## Hint
See `hint.md` (1 hint included).

## Cleanup
Press `Ctrl+C` in Terminal 1, then `rm -rf lab99`.
