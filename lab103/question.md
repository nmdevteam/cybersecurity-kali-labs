# Lab 103: Canary Tripwire Alarm

- **Module:** 12 — Fundamentals of Evasion: IDS, IPS, Firewalls, and Honeypots
- **Difficulty:** Advanced
- **Mechanic:** `nmap_banners`
- **Scope:** Localhost (`127.0.0.1`) / Offline only

## Setup & Execution on Kali Linux
1. **Terminal 1:** `cd lab103 && python3 server/start_lab.py`
2. **Terminal 2:** Scan `127.0.0.1` ports `12030-12039` with Nmap and inspect the real service banner.

## Objective
Recover the unique challenge flag (`FLAG{...}`).

## Hint
See `hint.md` (1 hint included).

## Cleanup
Press `Ctrl+C` in Terminal 1, then `rm -rf lab103`.
