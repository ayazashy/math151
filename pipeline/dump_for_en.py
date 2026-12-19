# -*- coding: utf-8 -*-
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "public" / "data" / "math151.json").read_text("utf-8"))
OUT = ROOT / "pipeline" / "en_overlay" / "_src"
OUT.mkdir(parents=True, exist_ok=True)


def dump_lessons(fname: str, ch_ids: set[str]):
    out = {}
    for sk in DATA["skills"]:
        if sk["chapterId"] not in ch_ids or not sk.get("lesson"):
            continue
        les = sk["lesson"]
        out[sk["id"]] = {
            "summaryEn": les.get("summaryEn", ""),
            "definitions": [
                {
                    "titleEn": d.get("titleEn", ""),
                    "bodyAr": d.get("bodyAr", ""),
                    "noteAr": d.get("noteAr", ""),
                    "table": d.get("table"),
                }
                for d in les.get("definitions", [])
            ],
            "playbookAr": les.get("playbookAr", []),
            "workedExamples": [
                {
                    "titleAr": e.get("titleAr", ""),
                    "sourceTag": e.get("sourceTag", ""),
                    "problem": e.get("problem", ""),
                    "ideaAr": e.get("ideaAr", ""),
                    "stepsAr": e.get("stepsAr", []),
                    "answerAr": e.get("answerAr", ""),
                    "checkAr": e.get("checkAr", ""),
                    "table": e.get("table"),
                }
                for e in les.get("workedExamples", [])
            ],
            "pitfallsAr": les.get("pitfallsAr", []),
        }
    (OUT / fname).write_text(json.dumps(out, ensure_ascii=False, indent=2), "utf-8")
    print(f"Wrote {fname}: {len(out)} skills")


def dump_foundations():
    out = {
        "chapters": {},
        "skills": {},
    }
    for ch in DATA["chapters"]:
        cf = ch.get("foundation") or {}
        out["chapters"][ch["id"]] = {
            "includedSections": ch.get("includedSections", ""),
            "excludedSectionsAr": ch.get("excludedSectionsAr", ""),
            "foundation": {
                "summaryAr": cf.get("summaryAr", ""),
                "keyPointsAr": cf.get("keyPointsAr", []),
                "examFocusAr": cf.get("examFocusAr", ""),
            },
        }
    for sk in DATA["skills"]:
        sf = sk.get("foundation") or {}
        ex = sf.get("example") or {}
        out["skills"][sk["id"]] = {
            "malekRef": sk.get("malekRef", ""),
            "foundation": {
                "conceptAr": sf.get("conceptAr", ""),
                "conceptEn": sf.get("conceptEn", ""),
                "stepsAr": sf.get("stepsAr", []),
                "pitfallAr": sf.get("pitfallAr", ""),
                "example": {
                    "problemAr": ex.get("problemAr", ""),
                    "stepsAr": ex.get("stepsAr", []),
                    "answerAr": ex.get("answerAr", ""),
                },
            },
        }
    (OUT / "foundations_meta.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), "utf-8")
    print(f"Wrote foundations_meta.json: {len(out['chapters'])} ch, {len(out['skills'])} sk")


def dump_questions():
    qs = DATA["questions"]
    n = len(qs)
    cuts = [(0, 57, "questions_a.json"), (57, 114, "questions_b.json"), (114, n, "questions_c.json")]
    for lo, hi, fname in cuts:
        out = {}
        for q in qs[lo:hi]:
            sol = q["solution"]
            out[q["id"]] = {
                "skillId": q["skillId"],
                "stem_hint": q["stem"][:140],
                "hintAr": sol.get("hintAr", ""),
                "methodLabel": sol.get("methodLabel", ""),
                "stepsAr": sol.get("stepsAr", []),
                "rubricAr": sol.get("rubricAr", []),
                "finalAr": sol.get("finalAr", ""),
                "trapAr": sol.get("trapAr", ""),
            }
        (OUT / fname).write_text(json.dumps(out, ensure_ascii=False, indent=2), "utf-8")
        print(f"Wrote {fname}: {len(out)} questions")


if __name__ == "__main__":
    dump_lessons("lessons_ch1_ch2.json", {"ch1", "ch2"})
    dump_lessons("lessons_ch3_ch4.json", {"ch3", "ch4"})
    dump_lessons("lessons_ch5_ch6.json", {"ch5", "ch6"})
    dump_foundations()
    dump_questions()
