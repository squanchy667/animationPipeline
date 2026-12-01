"""Print the exact prompt for one clip: the script's Prompt section plus the character's LOCK block.

Usage:  python pipeline/script_prompt.py <character> <clip>
Reads   characters/<character>/scripts/[<nn>-]<clip>.md  and  characters/<character>/scripts/_LOCK.md
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def section(text, title):
    m = re.search(rf"^## {title}.*?\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    if not m:
        sys.exit(f"No '## {title}' section")
    lines = [l for l in m.group(1).splitlines() if not l.strip().startswith("_")]  # notes in _italics_ are not sent
    return " ".join(" ".join(lines).split())


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    scripts = ROOT / "characters" / sys.argv[1] / "scripts"
    found = [p for p in scripts.glob("*.md") if re.sub(r"^\d+-", "", p.stem) == sys.argv[2]]
    if len(found) != 1:
        sys.exit(f"Expected one script named <nn>-{sys.argv[2]}.md in {scripts}, found {len(found)}")
    prompt = section(found[0].read_text(encoding="utf-8"), "Prompt")
    lock = section((scripts / "_LOCK.md").read_text(encoding="utf-8"), "Lock")
    print(prompt + " " + lock)


if __name__ == "__main__":
    main()
