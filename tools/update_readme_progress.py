#!/usr/bin/env python3
"""Write the progress badges in README.md from the build's report.json.

Replaces the text between <!-- progress --> and <!-- /progress --> with
the URLs of shields.io badges for the matched and linked code percentages,
as link reference definitions for the ![Code matched] ![Code linked] line
under the title.
Run it after `ninja progress`; the pre-commit hook in tools/hooks does both.
"""

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BLOCK = re.compile(r"(<!-- progress -->\n).*?(<!-- /progress -->)", re.S)


def badge(label: str, percent: float, color: str) -> str:
    """A link reference definition, used by ![label] in the README's title."""
    url_label = label.replace("-", "--").replace(" ", "_")
    url_value = f"{percent:.1f}%25"
    return f"[{label}]: https://img.shields.io/badge/{url_label}-{url_value}-{color}"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--version", default="GWRE01")
    args = parser.parse_args()

    report = ROOT / "build" / args.version / "report.json"
    readme = ROOT / "README.md"
    measures = json.loads(report.read_text(encoding="utf-8"))["measures"]

    badges = "\n".join(
        [
            badge("Code matched", measures.get("matched_code_percent", 0.0), "blue"),
            badge("Code linked", measures.get("complete_code_percent", 0.0), "green"),
        ]
    )

    raw = readme.read_bytes().decode("utf-8")
    newline = "\r\n" if "\r\n" in raw else "\n"
    text = raw.replace("\r\n", "\n")
    if not BLOCK.search(text):
        print("README.md has no <!-- progress --> block", file=sys.stderr)
        return 1
    new = BLOCK.sub(lambda m: m.group(1) + badges + "\n" + m.group(2), text)
    if new != text:
        readme.write_bytes(new.replace("\n", newline).encode("utf-8"))
        print("README.md: progress badges updated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
