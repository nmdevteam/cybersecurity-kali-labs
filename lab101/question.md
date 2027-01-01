# Lab 101: Egress Matrix Gap Check

- **Module:** 12 — Fundamentals of Evasion: IDS, IPS, Firewalls, and Honeypots
- **Difficulty:** Advanced
- **Mechanic:** `sitemap_xml`
- **Scope:** Localhost (`127.0.0.1`) / Offline only

## Setup & Execution on Kali Linux
1. **Terminal 1:** `cd lab101 && python3 server/start_lab.py`
2. **Terminal 2:** Enumerate XML site metadata on `http://127.0.0.1:8701` and visit any unlisted routes.

## Objective
Recover the unique challenge flag (`FLAG{...}`).

## Hint
See `hint.md` (1 hint included).

## Cleanup
Press `Ctrl+C` in Terminal 1, then `rm -rf lab101`.
