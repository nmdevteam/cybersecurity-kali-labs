# Lab 65: TCP Stream Chunk Reassembly

- **Module:** 08 — Deep Packet Inspection Techniques
- **Difficulty:** Intermediate
- **Mechanic:** `sitemap_xml`
- **Scope:** Localhost (`127.0.0.1`) / Offline only

## Setup & Execution on Kali Linux
1. **Terminal 1:** `cd lab65 && python3 server/start_lab.py`
2. **Terminal 2:** Enumerate XML site metadata on `http://127.0.0.1:8665` and visit any unlisted routes.

## Objective
Recover the unique challenge flag (`FLAG{...}`).

## Hint
See `hint.md` (1 hint included).

## Cleanup
Press `Ctrl+C` in Terminal 1, then `rm -rf lab65`.
