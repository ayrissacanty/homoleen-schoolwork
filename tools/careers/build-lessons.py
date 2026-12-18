#!/usr/bin/env python3
"""Builds curriculum/lessons/careers/<course-id>.json from the unit content in tools/careers/lessons/*.py.

Each lessons module defines LIVE (course id -> what the AI instructor coaches on camera, with {unit} for the
unit title) and UNITS (unit id -> content). Unit content keys:
  b  blurb (what the learner can do after)        p  4-6 teaching points
  e  2-4 worked examples                          g  glossary {term: definition}
  w  2-3 whys                                     q  quiz: (question, [right answer, wrong, wrong, wrong])
  d  (do task, minutes)                           h  homework
The intro, wrap, teacher script, practice game and answer order are built here so every lesson has the same shape.
Run: python3 tools/careers/build-lessons.py   (then node tools/careers/check-lessons.mjs)
"""

import hashlib
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "tools" / "careers" / "lessons"
OUT = ROOT / "curriculum" / "lessons" / "careers"


def load_modules():
    live, units = {}, {}
    for f in sorted(SRC.glob("*.py")):
        spec = importlib.util.spec_from_file_location(f.stem, f)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        live.update(getattr(mod, "LIVE", {}))
        for k, v in getattr(mod, "UNITS", {}).items():
            if k in units:
                raise SystemExit(f"{k} is written twice")
            units[k] = v
    return live, units


def seeded(key, n):
    return int(hashlib.sha256(key.encode()).hexdigest(), 16) % n


def quiz(uid, items):
    out = []
    for i, (q, choices) in enumerate(items):
        right = choices[0]
        rest = choices[1:]
        pos = seeded(f"{uid}:{i}", 4)
        c = rest[:pos] + [right] + rest[pos:]
        out.append({"q": q, "c": c, "a": pos})
    return out


def lower_first(s):
    return s[:1].lower() + s[1:] if s and not s[:2].isupper() else s


def script(title, u):
    p, e = u["p"], u["e"]
    q0 = u["q"][0]
    steps = [
        {
            "say": f"Welcome in. Today's lesson is {title}. Before we start, tell me one thing you already know or wonder about it.",
            "mood": "smile",
            "gesture": "wave",
        },
        {"ask": True},
        {
            "say": "Good thinking. Hold on to that, because we'll come back to it.",
            "mood": "joy",
            "gesture": "nod",
        },
        {"board": {"side": "left", "title": title, "lines": p[:4]}},
        {"say": p[0], "mood": "smile", "gesture": "point"},
        {"say": p[1], "mood": "thinking"},
        {"board": {"side": "right", "title": "Let's work one", "lines": [e[0]]}},
        {
            "say": "Walk through it with me: " + e[0],
            "mood": "smile",
            "gesture": "point",
        },
        {"say": "Your turn. " + q0[0], "mood": "smile"},
        {"ask": True},
        {
            "say": f"The answer is: {q0[1][0]}. " + (u["w"][0] if u.get("w") else ""),
            "mood": "joy",
            "gesture": "clap",
        },
        {"say": "One more example: " + e[1], "mood": "thinking"},
        {"say": "Remember: " + lower_first(p[-1]), "mood": "smile", "gesture": "nod"},
    ]
    return steps


def build():
    doc = json.loads((ROOT / "curriculum" / "careers.json").read_text())
    live, units = load_modules()
    OUT.mkdir(parents=True, exist_ok=True)
    written = missing = 0
    for c in doc["courses"]:
        lessons = []
        for i, unit in enumerate(c["units"]):
            u = units.get(unit["id"])
            if not u:
                missing += 1
                continue
            title = unit["title"]
            games = c["interactive"]
            game = games[i % len(games)]
            task, minutes = u["d"]
            lessons.append(
                {
                    "id": f"{unit['id']}-lesson",
                    "subject": "careers",
                    "course": c["id"],
                    "unit": unit["id"],
                    "title": title,
                    "blurb": u["b"],
                    "intro": f"Welcome to {c['title']}. Today's topic: {title}. {u['b']}",
                    "points": u["p"],
                    "examples": u["e"],
                    "glossary": u["g"],
                    "whys": u["w"],
                    "script": script(title, u),
                    "quiz": quiz(unit["id"], u["q"]),
                    "practice": {
                        "game": game.split(":")[0].strip(),
                        "how": f"{game}. This round focuses on {title}; you score points for each correct step and get a hint after two misses.",
                    },
                    "live": live.get(
                        c["id"],
                        "The AI instructor watches your work on camera during {unit} and gives one correction at a time.",
                    ).replace("{unit}", f"the {title} unit"),
                    "doTask": {
                        "task": task,
                        "minutes": minutes,
                        "adultPresent": bool(c["handsOn"]) and not u.get("safe", False),
                    },
                    "homework": u["h"],
                    "wrap": f"Today you learned about {title}: "
                    + lower_first(u["p"][0]),
                    "credentialLink": "; ".join(
                        cr["name"]
                        for cr in c["credentials"]
                        if cr["name"] != "No standard exam"
                    )
                    or None,
                }
            )
            written += 1
        if lessons:
            for l in lessons:
                if l["credentialLink"] is None:
                    del l["credentialLink"]
            (OUT / f"{c['id']}.json").write_text(
                json.dumps(lessons, indent=1, ensure_ascii=False) + "\n"
            )
    print(f"career lessons built: {written} written, {missing} still to write")


if __name__ == "__main__":
    build()
