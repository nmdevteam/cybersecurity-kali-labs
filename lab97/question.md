# Lab 97: IDS Alert Telemetry Service

- **Module:** 12 — Fundamentals of Evasion: IDS, IPS, Firewalls, and Honeypots
- **Difficulty:** Advanced
- **Lab Style:** `port`
- **Scope:** Localhost (`127.0.0.1`) / Offline only

## Setup & Execution on Kali Linux
1. **Terminal 1:** `cd lab97 && python3 server/start_lab.py`
2. **Terminal 2:** Enumerate active TCP listeners on `127.0.0.1`, identify the daemon port, and query it (`curl -i` or `nc -nv`).
*(Skip reading `server/start_lab.py` until after solving.)*

## Challenge
Investigate this isolated **IDS Alert Telemetry Service** lab and recover the unique challenge flag in the format `FLAG{...}`.

## Hint
Open `hint.md` if you get stuck (1 hint included).

## Cleanup
Press `Ctrl+C` in Terminal 1, then `rm -rf lab97`.
