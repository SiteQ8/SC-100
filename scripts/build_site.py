#!/usr/bin/env python3
"""Put the course into src/index.template.html and write index.html.

The words come from data/objectives.py and data/agenda.py as they are now. The
links and the date of the last check come from data/course.json, which build.py
writes after fetching every link.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from build import OUT, assemble  # noqa: E402

checked = json.loads(OUT.read_text(encoding="utf-8"))
course = assemble(checked["resources"], checked["built"])
tpl = (ROOT / "src" / "index.template.html").read_text(encoding="utf-8")

# Everything a reader sees needs its Arabic, or the Arabic page has holes.
def missing(name, item, *keys):
    return [f"{name}: {k}" for k in keys if item.get(k) and not item.get(k + "Ar")]


faults = missing("source", course["source"], "prerequisite")
for d in course["domains"]:
    faults += missing(d["id"], d, "title", "framing")
    for t in d["topics"]:
        faults += missing(t["id"], t, "title", "trap")
        for c in t["changed"]:
            faults += missing(f'change {c["label"]}', c, "label", "why")
for c in course["cohorts"]:
    faults += missing(f'cohort {c["label"]}', c, "label")
for d in course["agenda"]:
    faults += missing(f'day {d["day"]}', d, "theme")
    for s in d["sessions"]:
        faults += missing(f'day {d["day"]} session {s["slot"]}', s, "title", "aim")
if faults:
    print("missing Arabic:", *faults, sep="\n  ", file=sys.stderr)
    sys.exit(1)

html = tpl.replace("/*__COURSE__*/null",
                   json.dumps(course, ensure_ascii=False, separators=(",", ":")))
if "__COURSE__" in html:
    print("payload placeholder not replaced", file=sys.stderr)
    sys.exit(1)

out = ROOT / "index.html"
out.write_text(html, encoding="utf-8")
c = course["counts"]
print(f"index.html {out.stat().st_size // 1024} KB, {c['topics']} topics, "
      f"{c['resources']} working links")
