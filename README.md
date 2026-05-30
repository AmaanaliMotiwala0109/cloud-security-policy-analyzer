# Cloud Security Policy Analyzer

> A Python CLI tool that scans AWS IAM policy JSON files and detects security misconfigurations — over-privileged access, wildcard actions, IAM escalation risks, and missing condition blocks.

---

## Features

- Detects wildcard actions (`*`) granting unrestricted AWS access
- Flags IAM privilege escalation risks (CreateUser, AttachUserPolicy, etc.)
- Detects actions allowed on ALL resources (`*`)
- Checks for missing Condition blocks (IP, MFA restrictions)
- Color-coded severity output: `CRITICAL` / `HIGH` / `MEDIUM`
- Scans entire folders of policy files in one run

---

## Project Structure

```
cloud-security-policy-analyzer/
│
├── analyzer/
│   ├── __init__.py
│   ├── parser.py       # Reads & parses IAM policy JSON files
│   ├── rules.py        # Misconfiguration detection rules
│   └── report.py       # Color-coded terminal report generator
│
├── sample_policies/
│   ├── overprivileged.json   # Example of a bad policy
│   └── safe_policy.json      # Example of a good policy
│
├── main.py             # Entry point
├── requirements.txt
└── README.md
```

---

## How to Run

### 1. Clone the repository
```bash
git clone https://github.com/AmaanaliMotiwala0109/cloud-security-policy-analyzer.git
cd cloud-security-policy-analyzer
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the tool
```bash
python main.py
```

You will see an interactive menu:
```
============================================================
   AWS IAM POLICY SECURITY ANALYZER
============================================================

Choose an option:
  [1] Paste your own IAM policy JSON
  [2] Scan sample_policies/ folder
  [3] Scan a custom folder path

Enter choice (1/2/3):
```

**Option 1 — Paste your policy:**
- Choose `1`, paste your IAM policy JSON, type `END` on a new line, press Enter
- The tool will instantly analyze and report findings

**Option 2 — Scan sample policies:**
- Choose `2` to run against the included sample policies

**Option 3 — Scan a folder:**
- Choose `3` and enter a path to a folder containing `.json` policy files

### 4. Or pass a folder directly (skip the menu)
```bash
python main.py path/to/your/policies/
```

---

## Sample Output

```
============================================================
   AWS IAM POLICY SECURITY REPORT
============================================================
  Files scanned : 2
  Total findings: 4
============================================================

[FAIL] overprivileged.json
  [CRITICAL] Wildcard action (*) grants unrestricted access to all AWS services.
  [HIGH] IAM privilege escalation risk — dangerous actions detected: iam:CreateUser, iam:DeleteUser
  [HIGH] Actions [...] allowed on ALL resources (*). Scope down to specific ARNs.
  [MEDIUM] No Condition block — consider restricting by IP, MFA, or time of access.

[PASS] safe_policy.json
  No issues found.

============================================================
  4 issue(s) found. Review and remediate above.
============================================================
```

---

## Tech Stack

- Python 3.x
- AWS IAM Policy JSON format
- colorama (terminal color output)

---

## Use Case

This tool is useful for:
- Security audits of AWS IAM policies
- Detecting over-privileged roles or users
- Learning about common IAM misconfigurations
- Automating policy reviews in CI/CD pipelines

---

## Author

**Amaanali Mazhar Motiwala**
- GitHub: [@AmaanaliMotiwala0109](https://github.com/AmaanaliMotiwala0109)
- LinkedIn: [linkedin.com/in/amaanali-motiwala](https://linkedin.com/in/amaanali-motiwala)

---

> Built for educational and cybersecurity portfolio purposes.
