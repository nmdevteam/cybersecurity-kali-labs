# Security Policy

## Localhost-Only Design Guarantee

This repository contains **intentionally simplified training exercises** (for example, mock IDOR portals, deprecated header demos, and simulated reconnaissance endpoints). To remain safe for learners:

- Every runnable Python server binds strictly to the loopback interface (`127.0.0.1`) rather than `0.0.0.0`.
- Labs use only synthetic data and mock `FLAG{...}` tokens—no real credentials, API keys, private keys, or external targets are included.
- No third-party runtime packages are required, minimizing supply-chain risk.

## Safe Usage Rules

- **Never** rebind `server/start_lab.py` to `0.0.0.0` or a public IP address.
- **Never** run these labs on production servers or expose their ports through port-forwarding, tunnels, or public reverse proxies.
- Stop each lab server (`Ctrl + C`) when you finish practicing.

## Reporting a Security Issue

If you discover an **unintended** security vulnerability in this repository—such as:

- A script binding to a non-loopback address (`0.0.0.0` or external host),
- Accidental inclusion of real credentials, tokens, or sensitive personal data,
- Unsafe command execution or path traversal outside the lab directory,
- Misleading or dangerous instructions in documentation,

please report it responsibly:

1. **Do not** disclose exploitable details publicly in an open issue before triage.
2. Open a **GitHub Security Advisory** (preferred) on the repository, or contact the **nmdevteam** maintainers privately via GitHub.
3. Include the affected lab folder (e.g., `labXX/`), file path, reproduction steps, and suggested remediation.

We aim to acknowledge reports within **72 hours** and address confirmed issues promptly.

## Related Documents

- [DISCLAIMER.md](DISCLAIMER.md) — Legal and ethical use requirements
- [CONTRIBUTING.md](CONTRIBUTING.md) — Pull request security checklist
