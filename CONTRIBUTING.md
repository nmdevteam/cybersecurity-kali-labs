# Contributing

Thank you for your interest in improving **Cyber Security & Ethical Hacking Labs**! Contributions that improve clarity, accuracy, safety, and educational value are welcome.

## Ways to Contribute

- **Fix typos or broken instructions** in `question.md`, `hint.md`, `INDEX.md`, or root docs.
- **Improve lab reliability** (e.g., cross-platform Python 3 compatibility or clearer error messages).
- **Enhance documentation** (guides, defensive remediation notes, troubleshooting tips).
- **Suggest new labs or modules** via GitHub Issues before opening a large pull request.

## Contribution Rules

1. **Preserve Localhost Isolation:** Every runnable service must bind strictly to `127.0.0.1`. Pull requests introducing `0.0.0.0` bindings or external target URLs will be rejected.
2. **No Real Secrets or Targets:** Use only synthetic data and `FLAG{...}` placeholder flags.
3. **Python Standard Library Only:** Keep lab scripts dependency-free so learners can run them immediately on Kali Linux or any Python 3 environment.
4. **No Spoilers in Public Docs:** Do not commit full flag answers into `README.md`, `question.md`, or `INDEX.md`.
5. **Maintain the Lab Model:** Keep the consistent structure:
   - `lab<N>/question.md`
   - `lab<N>/hint.md`
   - Associated assets (`notes/`, `logs/`, `configs/`, `backups/`, `server/start_lab.py`, etc.)

## Pull Request Workflow

```bash
# 1. Fork the repo and clone your fork
git clone https://github.com/<your-username>/cybersecurity-kali-labs.git
cd cybersecurity-kali-labs

# 2. Create a descriptive branch
git checkout -b docs/improve-setup-guide

# 3. Make your changes and verify locally
python3 -m py_compile labXX/server/start_lab.py   # if modifying a Python lab

# 4. Commit with a clear message and open a PR
git commit -m "docs: clarify troubleshooting steps in SETUP.md"
git push origin docs/improve-setup-guide
```

## PR Checklist

- [ ] Changes stay strictly within educational, localhost-only scope.
- [ ] No unintended secrets, caches (`__pycache__/`), or OS files (`.DS_Store`, `Thumbs.db`) are committed.
- [ ] Markdown links are valid and formatting is clean.
- [ ] `INDEX.md` is updated if labs are added, renamed, or restructured.

Please review our [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) and [DISCLAIMER.md](DISCLAIMER.md) before contributing.
