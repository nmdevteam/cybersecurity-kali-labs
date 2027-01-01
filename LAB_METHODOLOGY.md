# Lab Solving Methodology & Cheat Sheet

A practical, structured approach for working through all 120 labs systematically—building real ethical hacking and defensive triage habits along the way.

## Standard 5-Step Workflow

1. **Read the Scope (`question.md`)**  
   Confirm the lab style, port range/URL (if applicable), and objective. Always respect localhost scope.
2. **Enumerate Broadly First**  
   List files (including dotfiles), check open ports, inspect HTTP headers, and view HTML source before jumping to conclusions.
3. **Correlate Clues**  
   Combine findings from `notes/`, `logs/`, `configs/`, response headers, cookies, or banners.
4. **Analyze & Decode**  
   Identify encodings (Base64, Hex, ROT13, URL-encoding), weak access control patterns (e.g., sequential IDs), or misconfigurations.
5. **Document & Reflect**  
   Record the command sequence that recovered `FLAG{...}` and note how the underlying security issue would be mitigated in a real system.

> Try to solve each lab **without** reading `server/start_lab.py` or `hint.md` first. Open `hint.md` only if you are genuinely stuck.

## Kali Linux Tool Cheat Sheet

### Filesystem & Log Triage (`fs`, `crypto_fs`)

```bash
# List all files including hidden dotfiles
ls -laR

# Find hidden files and directories
find . -name ".*" -ls

# Search recursively for flag or clue keywords
grep -rnE "FLAG|artifact|note|secret|token" .

# Inspect file types
file path/to/file
```

### Decoding & Forensics (`crypto_fs`)

```bash
# Base64 decode
echo "RkxBR3t...fQ==" | base64 -d

# Hex decode
echo "464c41477b..." | xxd -r -p

# ROT13 decode
echo "SYNT{...}" | tr 'A-Za-z' 'N-ZA-Mn-za-m'

# URL decode (Python 3)
python3 -c "import urllib.parse, sys; print(urllib.parse.unquote(sys.argv[1]))" "<encoded>"
```

### Port Discovery & Enumeration (`port`, `nmap`)

```bash
# Show local listening TCP sockets
ss -tlnp

# Service & version scan on localhost
nmap -sV -p <start>-<end> 127.0.0.1

# Aggressive script scan for banners (safe on localhost)
nmap -sV --script=banner -p <start>-<end> 127.0.0.1

# Raw TCP banner grab with Netcat
nc -nv 127.0.0.1 <port>
```

### Web Reconnaissance & Testing (`recon_web`, `webapp`)

```bash
# Dump HTTP response headers + body
curl -i http://127.0.0.1:<port>/

# Headers only
curl -sI http://127.0.0.1:<port>/

# Check common discovery endpoints
curl -s http://127.0.0.1:<port>/robots.txt
curl -s http://127.0.0.1:<port>/sitemap.xml

# Test sequential IDs for access control / IDOR labs
for id in $(seq 1 15); do
  echo "=== ID $id ==="
  curl -s "http://127.0.0.1:<port>/record?id=$id" | head -n 5
done
```

## Recommended Learning Tracks

- **Track A — Foundations (Modules 01–04 | Labs 1–35):** Ideal for beginners building Linux CLI, networking, and security fundamentals.
- **Track B — Recon, Scanning & OS Security (Modules 05–09 | Labs 36–77):** Core enumeration, packet inspection, and social engineering defense skills.
- **Track C — Web & Crypto (Modules 10–11 | Labs 78–95):** Practical OWASP concepts, HTTP security headers, IDOR testing, and encoding/cryptography audits.
- **Track D — Defense, SOC & IR (Modules 12–14 | Labs 96–120):** Firewall/IDS/IPS awareness, SOC alert triage, IOC extraction, and incident response frameworks.

See [INDEX.md](INDEX.md) to track your progress across all 120 labs.
