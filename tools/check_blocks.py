"""Validate the pilot against repository evidence before any local claim."""

import hashlib, json, subprocess
from pathlib import Path

(row,) = json.loads(Path("docs/rules-blocks.json").read_text())
data = Path(row["file"]).read_bytes()
doc = json.loads(data)
if (
    row["id"] != "ab-acts-a14"
    or row["anchor"] != "body:0.1"
    or row["languages"] != ["en"]
    or hashlib.sha256(data).hexdigest() != row["sha256"]
):
    raise ValueError("source or scope changed")
if row["sha256"] not in Path("AbLaw/Rules.lean").read_text():
    raise ValueError("stale Lean source")


def contains(rows):
    return any(
        (
            s[:2] == ["body", "0.1"]
            if isinstance(s, list)
            else s.get("context", s.get("ctx")) == "body" and s["label"] == "0.1"
        )
        for s in rows
    )


valid = contains(doc["expected"]["sections"]) and doc["case"] == "Acts/A14"
if not valid:
    raise ValueError("missing anchor")
subprocess.run(["lean", "AbLaw/Rules.lean"], check=True)
print(row["id"], "OK")
