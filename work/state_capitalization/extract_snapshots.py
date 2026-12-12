#!/usr/bin/env python3
"""Extract a snapshot JSON block from the newest opencode tool-output log.

The Code Mode runtime cannot write files, so each batch prints
<<<SNAP>>>[...]<<<END>>> into its log; this script pulls that block out and
writes one JSON file per English row into snapshots/.
"""

import json
import sys
from pathlib import Path

LOG_DIR = Path.home() / ".local/share/opencode/tool-output"
SNAP_DIR = Path(__file__).resolve().parent / "snapshots"
SNAP_DIR.mkdir(parents=True, exist_ok=True)


MARKER = "<<<SNAP>>>"


def newest_log(needle=None) -> Path:
    logs = sorted(LOG_DIR.glob("*"), key=lambda p: p.stat().st_mtime)
    if not logs:
        raise SystemExit("no tool-output logs found")
    if needle:
        matches = [p for p in logs if needle in p.read_text(encoding="utf-8", errors="replace")]
        if not matches:
            raise SystemExit(f"no log contains {needle!r}")
        return matches[-1]
    snaps = [p for p in logs if MARKER in p.read_text(encoding="utf-8", errors="replace")]
    return snaps[-1] if snaps else logs[-1]


def main() -> None:
    needle = sys.argv[1] if len(sys.argv) > 1 else None
    log = newest_log(needle)
    text = log.read_text(encoding="utf-8", errors="replace")
    start = text.rfind("<<<SNAP>>>")
    end = text.rfind("<<<END>>>")
    if start == -1 or end == -1:
        raise SystemExit(f"no snapshot block in {log}")
    payload = text[start + len("<<<SNAP>>>") : end]
    rows = json.loads(payload)
    written = []
    for row in rows:
        slug = "".join(c if c.isalnum() else "-" for c in row["section"]).strip("-")
        slug = "-".join(p for p in slug.split("-") if p)[:80]
        path = SNAP_DIR / f"{slug}__{row['enId']}.json"
        path.write_text(json.dumps(row, indent=2, ensure_ascii=False), encoding="utf-8")
        written.append(path.name)
    print(f"log: {log}")
    print(f"wrote {len(written)} snapshot(s) to {SNAP_DIR}")
    for name in written:
        print(" ", name)


if __name__ == "__main__":
    main()
