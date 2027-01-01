# Lab 113: Post-Mortem Root Cause

- **Module:** 14 — Incident Response and Risk Management Framework
- **Difficulty:** Advanced
- **Mechanic:** `sitemap_xml`
- **Scope:** Localhost (`127.0.0.1`) / Offline only

## Setup & Execution on Kali Linux
1. **Terminal 1:** `cd lab113 && python3 server/start_lab.py`
2. **Terminal 2:** Enumerate XML site metadata on `http://127.0.0.1:8713` and visit any unlisted routes.

## Objective
Recover the unique challenge flag (`FLAG{...}`).

## Hint
See `hint.md` (1 hint included).

## Cleanup
Press `Ctrl+C` in Terminal 1, then `rm -rf lab113`.
