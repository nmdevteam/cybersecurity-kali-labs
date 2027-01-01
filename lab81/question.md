# Lab 81: Invoice Lookup Access Control

- **Module:** 10 — Web Application Security Testing
- **Difficulty:** Intermediate-Advanced
- **Lab Style:** `webapp`
- **Scope:** Localhost (`127.0.0.1`) / Offline only

## Setup & Execution on Kali Linux
1. **Terminal 1:** `cd lab81 && python3 server/start_lab.py`
2. **Terminal 2:** Inspect `http://127.0.0.1:8581/invoice?no=INV-1001` headers, then query `INV-1000` with `X-Tenant-Code`.
*(Skip reading `server/start_lab.py` until after solving.)*

## Challenge
Investigate this isolated **Invoice Lookup Access Control** lab and recover the unique challenge flag in the format `FLAG{...}`.

## Hint
Open `hint.md` if you get stuck (1 hint included).

## Cleanup
Press `Ctrl+C` in Terminal 1, then `rm -rf lab81`.
