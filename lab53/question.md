# Lab 53: Active Host Sweep Summary

- **Module:** 06 — Fundamentals of Scanning and Enumeration
- **Difficulty:** Intermediate
- **Mechanic:** `sitemap_xml`
- **Scope:** Localhost (`127.0.0.1`) / Offline only

## Setup & Execution on Kali Linux
1. **Terminal 1:** `cd lab53 && python3 server/start_lab.py`
2. **Terminal 2:** Enumerate XML site metadata on `http://127.0.0.1:8653` and visit any unlisted routes.

## Objective
Recover the unique challenge flag (`FLAG{...}`).

## Hint
See `hint.md` (1 hint included).

## Cleanup
Press `Ctrl+C` in Terminal 1, then `rm -rf lab53`.
