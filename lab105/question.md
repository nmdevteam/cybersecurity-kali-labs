# Lab 105: SOC Tier-1 Ticket Portal

- **Module:** 13 — Introduction to Security Operations Centers (SOCs)
- **Difficulty:** Advanced
- **Lab Style:** `webapp`
- **Scope:** Localhost (`127.0.0.1`) / Offline only

## Setup & Execution on Kali Linux
1. **Terminal 1:** `cd lab105 && python3 server/start_lab.py`
2. **Terminal 2:** Inspect the hidden form field at `http://127.0.0.1:8605` and submit a tampered `POST /escalate` request.
*(Skip reading `server/start_lab.py` until after solving.)*

## Challenge
Investigate this isolated **SOC Tier-1 Ticket Portal** lab and recover the unique challenge flag in the format `FLAG{...}`.

## Hint
Open `hint.md` if you get stuck (1 hint included).

## Cleanup
Press `Ctrl+C` in Terminal 1, then `rm -rf lab105`.
