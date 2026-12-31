#!/usr/bin/env python3
"""Puts the pictures at the end of the program's own file, so Bloomoji is one file.

After the program: zeros up to a whole 4096 bytes, the pictures, then where the
pictures start (u64) and the word "Bloomoji"."""
import os, sys
program, pictures, out = sys.argv[1:4]
data = open(program, "rb").read()
data += bytes(-len(data) % 4096)
with open(out + ".new", "wb") as f:
    f.write(data + open(pictures, "rb").read() + len(data).to_bytes(8, "little") + b"Bloomoji")
os.chmod(out + ".new", 0o755)
os.replace(out + ".new", out)
