#!/usr/bin/env python3
"""Inline media/*.webp into index.html as data URIs -> single self-contained HTML file."""
import base64
import pathlib
import re
import sys

root = pathlib.Path(__file__).parent
html = (root / "index.html").read_text(encoding="utf-8")


def inline(match: re.Match) -> str:
    path = root / match.group(0)
    data = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:image/webp;base64,{data}"


bundled = re.sub(r"media/[\w-]+\.webp", inline, html)
out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root / "leonida_field_guide.html"
out.write_text(bundled, encoding="utf-8")
print(f"Wrote {out} ({out.stat().st_size // 1024} KB)")
