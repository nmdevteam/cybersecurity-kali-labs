<div align="center">

# Cyber Security & Ethical Hacking Labs

**120 Hands-On, Localhost-Isolated Kali Linux Labs Aligned with a 14-Module Syllabus**

[![Labs](https://img.shields.io/badge/Labs-120%20Hands--On-0A7EA4?style=for-the-badge)](INDEX.md)
[![Modules](https://img.shields.io/badge/Modules-14%20Tracks-1D4ED8?style=for-the-badge)](#-curriculum-overview)
[![Scope](https://img.shields.io/badge/Scope-Localhost%20127.0.0.1-15803D?style=for-the-badge)](SECURITY.md)
[![License](https://img.shields.io/badge/License-MIT-6D28D9?style=for-the-badge)](LICENSE)
[![Educational Use](https://img.shields.io/badge/Use-Educational%20Only-B91C1C?style=for-the-badge)](DISCLAIMER.md)
[![Live Site](https://img.shields.io/badge/GitHub%20Pages-Live%20Portal-10B981?style=for-the-badge)](https://nmdevteam.github.io/cybersecurity-kali-labs/)

*Built for practical cybersecurity education, ethical hacking training, and defensive security readiness.*

[Live Lab Portal & Flag Checker](https://nmdevteam.github.io/cybersecurity-kali-labs/) · [Browse All 120 Labs](INDEX.md) · [Setup Guide](SETUP.md) · [Lab Methodology](LAB_METHODOLOGY.md) · [Disclaimer](DISCLAIMER.md) · [Contributing](CONTRIBUTING.md)

</div>

---

> **Important Legal Notice:** Every lab in this repository is strictly for **educational and authorized training purposes** inside an isolated local environment (`127.0.0.1` / offline). Read the full [DISCLAIMER.md](DISCLAIMER.md) before running any exercise.

## Overview

**Cyber Security & Ethical Hacking Labs** is a structured collection of **120 self-contained practical challenges** covering the full spectrum of cybersecurity fundamentals—from CIA triad concepts and Linux filesystem forensics to Nmap scanning, web application security testing (IDOR, headers, cookies, CSRF), cryptography, IDS/IPS evasion concepts, SOC operations, and incident response.

Each lab preserves a consistent, clean directory model (`lab1/` through `lab120/`) containing:

- `question.md` — Module alignment, difficulty, lab style, setup commands, challenge objective, and cleanup instructions.
- `hint.md` — One targeted hint if you get stuck.
- Lab assets — Runnable standard-library Python services (`server/start_lab.py` bound strictly to `127.0.0.1`), logs, configuration files, notes, and/or nested hidden directories.

## Key Metrics

| Metric | Value |
| :--- | :--- |
| **Total Labs** | `120` (`lab1/` – `lab120/`) |
| **Syllabus Modules** | `14` |
| **Lab Styles** | `6` (`fs`, `crypto_fs`, `port`, `nmap`, `recon_web`, `webapp`) |
| **Difficulty Tiers** | Beginner (`35`), Beginner-Intermediate (`9`), Intermediate (`33`), Intermediate-Advanced (`18`), Advanced (`25`) |
| **External Dependencies** | None — Python 3 standard library only for runnable labs |
| **Network Exposure** | Strictly offline / loopback (`127.0.0.1`) |

## Lab Styles

| Style | Count | Description | Common Tools |
| :--- | :---: | :--- | :--- |
| `fs` | 24 | Filesystem investigation, log triage, and hidden directory/dotfile artifact discovery | `ls -la`, `find`, `grep`, `cat` |
| `recon_web` | 22 | Local HTTP reconnaissance portals with headers, HTML comments, `robots.txt`, and debug routes | `curl -i`, browser DevTools |
| `crypto_fs` | 20 | Offline decoding, encoding, hash inspection, and transcript/forensics analysis | `base64`, `xxd`, `tr`, `python3` |
| `webapp` | 19 | Local web application security audits (IDOR, access control, rate limits, tickets, portals) | Browser, `curl`, proxy tools |
| `nmap` | 18 | Multi-port localhost service clusters designed for enumeration and banner grabbing | `nmap`, `nc`, `curl` |
| `port` | 17 | Single-service loopback daemons requiring active port discovery and querying | `ss`, `netstat`, `nmap`, `curl` |

## Curriculum Overview

Curriculum aligned with the **Metailearn Cyber Security & Ethical Hacking** 14-module syllabus. See [INDEX.md](INDEX.md) for the complete 120-row lab catalog.

| Module | Topic | Lab Range | Count | Primary Difficulty |
| :---: | :--- | :---: | :---: | :--- |
| **01** | Fundamentals of Ethical Hacking: Principles and Practices | `lab1` – `lab9` | 9 | Beginner |
| **02** | Basics Of Network Security | `lab10` – `lab18` | 9 | Beginner |
| **03** | Intro To Windows And Linux | `lab19` – `lab27` | 9 | Beginner |
| **04** | Exploring DarkWeb | `lab28` – `lab35` | 8 | Beginner |
| **05** | In-Depth Footprinting and Reconnaissance | `lab36` – `lab44` | 9 | Beginner-Intermediate |
| **06** | Fundamentals of Scanning and Enumeration | `lab45` – `lab53` | 9 | Intermediate |
| **07** | Operating System Security Essentials | `lab54` – `lab61` | 8 | Intermediate |
| **08** | Deep Packet Inspection Techniques | `lab62` – `lab69` | 8 | Intermediate |
| **09** | Social Engineering and Manipulation | `lab70` – `lab77` | 8 | Intermediate |
| **10** | Web Application Security Testing | `lab78` – `lab86` | 9 | Intermediate-Advanced |
| **11** | Cryptography and Encryption for Security | `lab87` – `lab95` | 9 | Intermediate-Advanced |
| **12** | Fundamentals of Evasion: IDS, IPS, Firewalls, and Honeypots | `lab96` – `lab103` | 8 | Advanced |
| **13** | Introduction to Security Operations Centers (SOCs) | `lab104` – `lab111` | 8 | Advanced |
| **14** | Incident Response and Risk Management Framework | `lab112` – `lab120` | 9 | Advanced |

## Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/nmdevteam/cybersecurity-kali-labs.git
cd cybersecurity-kali-labs
```

### 2. Choose a Lab

Browse [INDEX.md](INDEX.md) and open the lab's `question.md` first:

```bash
cd lab1
cat question.md
```

### 3. Run the Lab

- **Filesystem / Forensics Labs (`fs`, `crypto_fs`)**
  ```bash
  cd lab1
  find . -maxdepth 4 -ls
  ```
- **Service / Network / Web Labs (`port`, `nmap`, `recon_web`, `webapp`)**
  ```bash
  # Terminal 1
  cd lab94
  python3 server/start_lab.py

  # Terminal 2 (follow instructions in question.md)
  curl -i http://127.0.0.1:8194
  ```

> **Tip:** Avoid reading `server/start_lab.py` until after you have recovered the `FLAG{...}`!

For full prerequisites, platform notes, and troubleshooting, see [SETUP.md](SETUP.md).

## Repository Structure

```text
cybersecurity-kali-labs/
├── README.md              # Project overview & quick start
├── INDEX.md               # Complete catalog of all 120 labs
├── DISCLAIMER.md          # Legal, ethical, and educational use disclaimer
├── SETUP.md               # Environment setup & troubleshooting guide
├── LAB_METHODOLOGY.md     # Solving methodology & Kali tool reference
├── SECURITY.md            # Security policy & localhost isolation model
├── CONTRIBUTING.md        # Contribution guidelines & PR standards
├── CODE_OF_CONDUCT.md     # Community code of conduct
├── CHANGELOG.md           # Release history
├── LICENSE                # MIT License
├── .gitignore             # Git ignore rules (preserves lab artifacts)
├── lab1/                  # Module 01 — CIA Triad Incident Directory
│   ├── question.md
│   ├── hint.md
│   ├── backups/
│   ├── logs/
│   ├── notes/
│   └── tmp/
├── lab2/                  # Module 01 — Authorized Scope Service Check
│   ├── question.md
│   ├── hint.md
│   └── server/
│       └── start_lab.py
├── ...
└── lab120/                # Module 14 — Compliance Evidence Pack
```

## Documentation Index

| Document | Purpose |
| :--- | :--- |
| [INDEX.md](INDEX.md) | Master table of all 120 labs with module, difficulty, type, and folder |
| [DISCLAIMER.md](DISCLAIMER.md) | Mandatory ethical hacking disclaimer and terms of educational use |
| [SETUP.md](SETUP.md) | Installation, Kali Linux setup, execution patterns, and cleanup |
| [LAB_METHODOLOGY.md](LAB_METHODOLOGY.md) | Step-by-step solving workflow and practical CLI cheat sheet |
| [SECURITY.md](SECURITY.md) | Localhost-only safety design and vulnerability reporting process |
| [CONTRIBUTING.md](CONTRIBUTING.md) | How to propose fixes, improve documentation, or contribute labs |
| [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) | Expected standards of behavior for contributors and learners |
| [CHANGELOG.md](CHANGELOG.md) | Version and curriculum release notes |
| [LICENSE](LICENSE) | MIT License terms |

## Responsible Use

This repository is intended solely for:
- Students, educators, and self-learners practicing cybersecurity concepts.
- Isolated, offline, or localhost (`127.0.0.1`) laboratory environments.
- Building defensive awareness and authorized penetration testing fundamentals.

Never apply scanning, enumeration, or exploitation techniques against systems, networks, or applications without **explicit written authorization** from the owner.

## License & Maintainer

Maintained by **nmdevteam**.  
Released under the [MIT License](LICENSE).
