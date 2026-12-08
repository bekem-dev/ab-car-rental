#!/usr/bin/env python3
"""Build the site with the admin password from the .env file.

The password itself is never written into the page. This script reads
ADMIN_PASSWORD from .env, turns it into a salted PBKDF2-SHA256 check value
(600,000 rounds) and writes dist/index.html. Publish dist/, not index.html.
"""
import hashlib, os, re, secrets, shutil, sys
from pathlib import Path

root = Path(__file__).resolve().parent

def read_env(path):
    out = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        out[k.strip()] = v.strip().strip('"').strip("'")
    return out

env_file = root / ".env"
pw = os.environ.get("ADMIN_PASSWORD") or (read_env(env_file).get("ADMIN_PASSWORD") if env_file.exists() else None)
if not pw:
    sys.exit("ADMIN_PASSWORD is missing. Copy .env.example to .env and set it.")
if len(pw) < 12:
    sys.exit("Use an admin password of at least 12 characters.")

salt = secrets.token_hex(16)
digest = hashlib.pbkdf2_hmac("sha256", pw.encode("utf-8"), bytes.fromhex(salt), 600000, 32).hex()

html = (root / "index.html").read_text(encoding="utf-8")
html = html.replace("__ADMIN_SALT__", salt).replace("__ADMIN_HASH__", digest)
if re.search(r"__ADMIN_(SALT|HASH)__", html):
    sys.exit("Placeholders were not replaced.")

dist = root / "dist"
dist.mkdir(exist_ok=True)
(dist / "index.html").write_text(html, encoding="utf-8")
img = dist / "img"
if img.exists():
    shutil.rmtree(img)
shutil.copytree(root / "img", img)
print("Built dist/index.html")
