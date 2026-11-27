#!/usr/bin/env python3
"""Syntax-check every inline <script> in index.html with Node.

    python scripts/check_syntax.py

Needs Node.js on PATH. Exits non-zero if any script fails to parse.
"""
import pathlib
import re
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
html = (ROOT / "index.html").read_text(encoding="utf-8")
scripts = re.findall(r"<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>", html, re.S)
if not scripts:
    sys.exit("No inline scripts found in index.html")

failed = False
for i, code in enumerate(scripts, 1):
    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as f:
        f.write(code)
        path = f.name
    result = subprocess.run(["node", "--check", path], capture_output=True, text=True)
    status = "ok" if result.returncode == 0 else "FAILED"
    print(f"inline script {i}: {len(code):,} chars - {status}")
    if result.returncode:
        failed = True
        print(result.stderr)
sys.exit(1 if failed else 0)
