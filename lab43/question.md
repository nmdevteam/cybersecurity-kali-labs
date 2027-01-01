# Lab 43: Email Header Metadata Recon

- **Module:** 05 — In-Depth Footprinting and Reconnaissance
- **Difficulty:** Beginner-Intermediate
- **Mechanic:** `nmap_banners`
- **Scope:** Localhost (`127.0.0.1`) / Offline only

## Setup & Execution on Kali Linux
1. **Terminal 1:** `cd lab43 && python3 server/start_lab.py`
2. **Terminal 2:** Scan `127.0.0.1` ports `11430-11439` with Nmap and inspect the real service banner.

## Objective
Recover the unique challenge flag (`FLAG{...}`).

## Hint
See `hint.md` (1 hint included).

## Cleanup
Press `Ctrl+C` in Terminal 1, then `rm -rf lab43`.
