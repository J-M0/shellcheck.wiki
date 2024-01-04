#!/usr/bin/env python3

lambda x, /: 0  # Python >= 3.8 is required

from pathlib import Path


with open("_Sidebar.md", "w", encoding="utf-8") as f:
    f.write("<details><summary>Checks</summary>\n\n")
    for check in sorted(Path.cwd().glob("SC*.md")):
        f.write(f"- [[{check.stem}]]\n")
    f.write("</details>\n")
