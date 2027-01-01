# Lab 53: Active Host Discovery Cluster

- **Module:** 06 — Fundamentals of Scanning and Enumeration
- **Difficulty:** Intermediate
- **Lab Style:** `nmap`
- **Scope:** Localhost (`127.0.0.1`) / Offline only

## Setup & Execution on Kali Linux
1. **Terminal 1:** `cd lab53 && python3 server/start_lab.py`
2. **Terminal 2:** Scan `127.0.0.1` ports `10530-10539` using Nmap, inspect the custom banner, and retrieve `FLAG{...}`.
*(Skip reading `server/start_lab.py` until after solving.)*

## Challenge
Investigate this isolated **Active Host Discovery Cluster** lab and recover the unique challenge flag in the format `FLAG{...}`.

## Hint
Open `hint.md` if you get stuck (1 hint included).

## Cleanup
Press `Ctrl+C` in Terminal 1, then `rm -rf lab53`.
