#!/usr/bin/env python3
"""Merge reports/junit-parts/*.xml into reports/junit.xml."""

from __future__ import annotations

import sys
import xml.etree.ElementTree as ET
from pathlib import Path

PARTS_DIR = Path("reports/junit-parts")
OUT_FILE = Path("reports/junit.xml")


def main() -> int:
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    parts = sorted(PARTS_DIR.glob("*.xml")) if PARTS_DIR.is_dir() else []
    root = ET.Element("testsuites")

    for path in parts:
        try:
            tree = ET.parse(path)
        except ET.ParseError as exc:
            print(f"Skipping invalid JUnit XML {path}: {exc}", file=sys.stderr)
            continue
        node = tree.getroot()
        if node.tag == "testsuites":
            root.extend(list(node))
        else:
            root.append(node)

    if not list(root):
        print("No JUnit parts found — writing empty reports/junit.xml")

    ET.ElementTree(root).write(
        OUT_FILE,
        encoding="UTF-8",
        xml_declaration=True,
    )
    print(f"Wrote {OUT_FILE} from {len(parts)} part(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
