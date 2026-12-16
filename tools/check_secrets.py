#!/usr/bin/env python3
"""Simple secret scanner for the memory repo. Usage: python3 tools/check_secrets.py"""
import re
import subprocess
import sys

PATTERNS = {
    "private_key": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "api_key_like": re.compile(r"\b(sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|gho_[A-Za-z0-9]{20,}|xox[baprs]-[A-Za-z0-9-]{10,})\b"),
    "bearer_token": re.compile(r"\bBearer\s+[A-Za-z0-9._\-]{20,}"),
    "password_assign": re.compile(r"(?i)\b(password|passwd|pwd|secret|token|api[_-]?key)\s*[:=]\s*['\"]?[^\s'\"]{6,}"),
}
SKIP = {"tools/check_secrets.py"}


def main() -> int:
    files = subprocess.run(
        ["git", "ls-files"], capture_output=True, text=True, check=True
    ).stdout.splitlines()
    hits = []
    for f in files:
        if f in SKIP:
            continue
        try:
            text = open(f, encoding="utf-8").read()
        except (UnicodeDecodeError, FileNotFoundError):
            continue
        for name, pat in PATTERNS.items():
            for m in pat.finditer(text):
                hits.append((f, name, m.group(0)[:80]))
    if hits:
        print("POTENTIAL SECRETS FOUND:")
        for f, name, s in hits:
            print(f"  {f}: [{name}] {s}")
        return 1
    print(f"OK: scanned {len(files)} tracked files, no obvious secrets.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
