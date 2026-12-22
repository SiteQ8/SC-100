#!/usr/bin/env python3
"""Check the course data and write data/course.json.

Two things go wrong with course material. Links die, because Microsoft Learn
moves its pages, and the agenda drifts from the objectives, so a day is spent on
something the exam no longer weighs.

Both are checked here. Every link is fetched, every session must name topics
that exist, and every topic must be taught in some session.

assemble() puts the sources together without the network. build_site.py uses it
too, so a corrected sentence reaches the page without waiting for the links.
"""

import json
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "data"))
sys.path.insert(0, str(ROOT / "scripts"))
from objectives import DOMAINS, NEW_IN_2026, SOURCE  # noqa: E402
from agenda import AGENDA, COHORTS, COURSE, RHYTHM  # noqa: E402
from webcheck import check_all  # noqa: E402

OUT = ROOT / "data" / "course.json"
LINKS = ROOT / "data" / "links.txt"

# Microsoft revises SC-100 more than once a year, so a quarter is the longest the
# blueprint can go unread before the build stops.
STALE_WARN_DAYS = 45
STALE_AFTER_DAYS = 90


def read_links():
    """One link a line: topic id, address, and the name the reader sees."""
    rows = []
    for line in LINKS.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        tid, url, *name = (part.strip() for part in line.split("|", 2))
        rows.append((tid, url, name[0] if name else
                     url.rstrip("/").split("/")[-1].replace("-", " ")))
    return rows


def assemble(resources, built):
    """The course as the page reads it, from the sources and the checked links."""
    names = {(tid, url): name for tid, url, name in read_links()}
    resources = [dict(r, title=names.get((r["topic"], r["requested"]), r["title"]))
                 for r in resources]

    taught_in = {}
    for day in AGENDA:
        for s in day["sessions"]:
            for tid in s["topics"]:
                taught_in.setdefault(tid, []).append(
                    {"day": day["day"], "slot": s["slot"]})

    # The change sits on the objective it belongs to, so a student meets it there.
    changed = {}
    for label, labelAr, tid, why, whyAr in NEW_IN_2026:
        changed.setdefault(tid, []).append(
            {"label": label, "labelAr": labelAr, "why": why, "whyAr": whyAr})

    domains = [dict(d, topics=[dict(t, taught=taught_in.get(t["id"], []),
                                    changed=changed.get(t["id"], []))
                               for t in d["topics"]])
               for d in DOMAINS]

    # A room that left before the current blueprint date is marked, because those
    # students need to see what has changed since.
    cohorts = [dict(c, revised=c["to"] < SOURCE["skills_measured_as_of"])
               for c in COHORTS]

    return {
        "course": COURSE,
        "source": SOURCE,
        "built": built,
        "cohorts": cohorts,
        "rhythm": [{"from": a, "to": b, "label": c} for a, b, c in RHYTHM],
        "domains": domains,
        "new_in_2026": [{"label": l, "labelAr": la, "topic": t, "why": w, "whyAr": wa}
                        for l, la, t, w, wa in NEW_IN_2026],
        "agenda": AGENDA,
        "resources": resources,
        "counts": {
            "domains": len(domains),
            "topics": sum(len(d["topics"]) for d in domains),
            "sessions": sum(len(d["sessions"]) for d in AGENDA),
            "resources": len(resources),
            "new_items": len(NEW_IN_2026),
            "cohorts": len(cohorts),
        },
    }


def main():
    strict = "--strict" in sys.argv
    faults = []

    topics = {}
    for d in DOMAINS:
        for t in d["topics"]:
            if t["id"] in topics:
                faults.append(f"duplicate topic id {t['id']}")
            topics[t["id"]] = t

    # Every change must attach to a topic that exists, otherwise the note is
    # about something the course does not teach.
    for label, labelAr, tid, why, whyAr in NEW_IN_2026:
        if tid not in topics:
            faults.append(f"2026 change '{label}' points at unknown topic {tid}")
        if not labelAr or not whyAr:
            faults.append(f"2026 change '{label}' has no Arabic")

    # The dates of a cohort: real ISO dates, in order, spanning the teaching days.
    for c in COHORTS:
        try:
            a, b = date.fromisoformat(c["from"]), date.fromisoformat(c["to"])
        except (KeyError, ValueError):
            faults.append(f"cohort '{c.get('label', '?')}' has unreadable dates")
            continue
        span = (b - a).days + 1
        if span != COURSE["days"]:
            faults.append(
                f"cohort '{c['label']}' spans {span} days, course is {COURSE['days']}")
        if not c.get("labelAr"):
            faults.append(f"cohort '{c['label']}' has no Arabic label")

    # The agenda and the objectives must agree in both directions.
    taught = set()
    for day in AGENDA:
        for s in day["sessions"]:
            for tid in s["topics"]:
                if tid not in topics:
                    faults.append(f"day {day['day']} session {s['slot']} teaches unknown topic {tid}")
                taught.add(tid)
    untaught = sorted(set(topics) - taught)
    if untaught:
        faults.append(f"objectives with no session: {untaught}")

    links = read_links()
    for tid, url, _ in links:
        if tid not in topics:
            faults.append(f"resource attached to unknown topic {tid}: {url}")

    print(f"checking {len(links)} links")
    results = check_all([url for _, url, _ in links], workers=8)
    resources, dead = [], []
    for tid, url, name in links:
        r = results[url]
        if r["state"] in ("dead", "unreachable"):
            dead.append(f"{tid}  {r['state']} {r.get('status')}  {url}")
            continue
        resources.append({
            "topic": tid, "url": r["final"], "requested": url,
            "state": r["state"], "status": r["status"], "title": name,
        })
    states = {}
    for r in resources:
        states[r["state"]] = states.get(r["state"], 0) + 1
    print(f"  {len(resources)} usable, {len(dead)} unusable, states {states}")
    if dead:
        print("\nunusable links:", *dead, sep="\n  ", file=sys.stderr)
        faults.extend(dead)

    # A topic with no reading leaves a student nowhere to go after the session.
    bare = sorted(t for t in topics if not any(r["topic"] == t for r in resources))
    if bare:
        faults.append(f"topics with no working link: {bare}")

    if faults:
        print(f"\n{len(faults)} fault(s):", *faults, sep="\n  ", file=sys.stderr)
        if strict or any("unknown" in f or "no session" in f for f in faults):
            sys.exit(1)

    # The site says it follows the current blueprint, so the build stops when
    # nobody has read the study guide for a quarter.
    stale = (date.today() - date.fromisoformat(SOURCE["checked"])).days
    if stale > STALE_AFTER_DAYS:
        print(f"\nThe blueprint was last read {stale} days ago, in the study guide at",
              file=sys.stderr)
        print(f"  {SOURCE['url']}", file=sys.stderr)
        print("Read it again, update skills_measured_as_of and checked in data/objectives.py,",
              file=sys.stderr)
        print("then rebuild.", file=sys.stderr)
        sys.exit(1)
    if stale > STALE_WARN_DAYS:
        print(f"  the blueprint was last read {stale} days ago, read it again soon")
    due = SOURCE.get("next_revision", "")
    if SOURCE["checked"] < due <= date.today().isoformat():
        print(f"  Microsoft announced a revision for {due}, read the study guide again")

    course = assemble(resources, date.today().isoformat())
    OUT.write_text(json.dumps(course, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    c = course["counts"]
    print(f"\ncourse.json  {c['domains']} domains, {c['topics']} topics, "
          f"{c['sessions']} sessions, {c['resources']} working links")
    print(f"  skills measured as of {SOURCE['skills_measured_as_of']}, checked {SOURCE['checked']}")
    before = [c["label"] for c in course["cohorts"] if c["revised"]]
    print(f"  {len(course['cohorts'])} cohort(s) taught" +
          (f", blueprint revised since: {', '.join(before)}" if before else ""))


if __name__ == "__main__":
    main()
