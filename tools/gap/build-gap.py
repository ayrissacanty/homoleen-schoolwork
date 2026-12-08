"""Write gap module lessons into homoleen-schoolwork.

Usage (from the repo root): python3 tools/gap/build-gap.py . tools/gap/*.py
(Pass every module file each time; this script skips itself.)
Each module file defines MODULE (metadata) and L (lesson dicts).
"""

import importlib.util
import json
import sys
import zlib
from pathlib import Path

repo = Path(sys.argv[1])
gap_path = repo / "curriculum/gap-modules.json"
gap = json.loads(gap_path.read_text())
by_id = {m["id"]: m for m in gap["modules"]}


def spread(q, c, a):
    """Rotate 3+ choices by a stable amount so the right answer isn't always first."""
    if len(c) < 3:
        return c, a
    r = zlib.crc32(q.encode()) % len(c)
    return c[r:] + c[:r], (a - r) % len(c)


def spread_items(items):
    for it in items:
        it["c"], it["a"] = spread(it["q"], it["c"], it["a"])


def script_for(lesson, mod_id):
    first = lesson["examples"][0]
    return [
        {"say": lesson["intro"], "mood": "smile", "gesture": "wave"},
        {
            "board": {
                "side": "left",
                "title": lesson["title"],
                "lines": lesson["points"],
            }
        },
        {"say": "Watch me first. " + first, "mood": "thinking", "gesture": "point"},
        {"say": "Your turn. " + lesson["try_q"], "mood": "smile"},
        {"ask": True},
        {
            "say": "Here's the answer: " + lesson["try_a"].rstrip(".") + ".",
            "mood": "smile",
            "gesture": "point",
        },
        {"say": lesson["ifline"], "mood": "thinking"},
        {"say": lesson["wrap"], "mood": "joy", "gesture": "clap"},
    ]


for path in sys.argv[2:]:
    if Path(path).name == Path(__file__).name:
        continue
    spec = importlib.util.spec_from_file_location(Path(path).stem, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    meta, rows = mod.MODULE, mod.L
    mid = meta["id"]
    sessions = meta["weeks"] * meta["sessionsPerWeek"]
    assert len(rows) == sessions, f"{mid}: {len(rows)} lessons, expected {sessions}"
    out = []
    for r in rows:
        assert (
            len(r["quiz"]) >= 2 and len(r["points"]) >= 3 and len(r["examples"]) >= 2
        ), r["title"]
        for q in r["quiz"]:
            assert 0 <= q[2] < len(q[1]), (r["title"], q)
        lid = f"gap-{mid.lower()}-w{r['w']}s{r['s']}"
        out.append(
            {
                "id": lid,
                "subject": meta["subject"],
                "grades": meta["grades"],
                "band": meta["band"],
                "module": mid,
                "week": r["w"],
                "session": r["s"],
                "standards": r["std"],
                "title": r["title"],
                "blurb": r["blurb"],
                "intro": r["intro"],
                "points": r["points"],
                "examples": r["examples"],
                "practice": r["practice"],
                "wrap": r["wrap"],
                "homework": r["homework"],
                "glossary": r["glossary"],
                "whys": r["whys"],
                "misconception": r["ifline"],
                "pics": [],
                "videos": [],
                "script": script_for(r, mid),
                "quiz": [dict(zip(("q", "c", "a"), (q, *spread(q, c, a)))) for q, c, a in r["quiz"]],
                "source": "homoleen-schoolwork gap",
            }
        )
    spread_items(meta["preCheck"])
    spread_items(meta["checkpoint"]["items"])
    ids = [l["id"] for l in out]
    assert len(set(ids)) == len(ids), f"{mid}: duplicate ids"
    for item in meta["preCheck"]:
        assert item["lesson"] in ids, item
    (repo / f"curriculum/lessons/gap-{mid.lower()}.json").write_text(
        json.dumps(out, indent=1, ensure_ascii=False) + "\n"
    )
    m = by_id[mid]
    for k in (
        "weeks",
        "sessionsPerWeek",
        "minutes",
        "weekPlan",
        "olderReaders",
        "preCheck",
        "preCheckRule",
        "checkpoint",
    ):
        if k in meta:
            m[k] = meta[k]
    m["file"] = f"curriculum/lessons/gap-{mid.lower()}.json"
    m["lessons"] = ids
    print(mid, len(out), "lessons")

gap_path.write_text(json.dumps(gap, indent=1, ensure_ascii=False) + "\n")
