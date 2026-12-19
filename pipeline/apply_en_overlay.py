# -*- coding: utf-8 -*-
"""Merge English translation overlays from pipeline/en_overlay/*.json into exported dataset structures."""
import json
import re
from pathlib import Path

AR_RE = re.compile(r"[\u0600-\u06FF]")
OVERLAY_DIR = Path(__file__).resolve().parent / "en_overlay"


def _load(name: str) -> dict:
    p = OVERLAY_DIR / name
    if not p.exists():
        raise FileNotFoundError(f"Missing EN overlay file: {p}")
    return json.loads(p.read_text("utf-8"))


def _check_no_ar(label: str, val, errors: list[str]):
    if isinstance(val, str):
        if AR_RE.search(val):
            errors.append(f"EN overlay Arabic leak at {label}: {val[:80]!r}")
    elif isinstance(val, list):
        for i, item in enumerate(val):
            _check_no_ar(f"{label}[{i}]", item, errors)
    elif isinstance(val, dict):
        for k, v in val.items():
            _check_no_ar(f"{label}.{k}", v, errors)


def apply_en_overlay(chapters_out: list, skills_out: list, all_questions: list, errors: list[str]):
    fmeta = _load("foundations_meta.json")
    lessons_en = {}
    for fname in ("lessons_ch1_ch2.json", "lessons_ch3_ch4.json", "lessons_ch5_ch6.json"):
        lessons_en.update(_load(fname))
    q_en = {}
    for fname in ("questions_a.json", "questions_b.json", "questions_c.json"):
        q_en.update(_load(fname))

    # Chapters
    for ch in chapters_out:
        cid = ch["id"]
        cm = fmeta["chapters"].get(cid)
        if not cm:
            errors.append(f"EN overlay missing chapter {cid}")
            continue
        ch["includedSectionsEn"] = cm.get("includedSectionsEn") or ch.get("includedSections", "")
        ch["excludedSectionsEn"] = cm.get("excludedSectionsEn", "")
        _check_no_ar(f"{cid}.includedSectionsEn", ch["includedSectionsEn"], errors)
        _check_no_ar(f"{cid}.excludedSectionsEn", ch["excludedSectionsEn"], errors)
        if ch.get("foundation") and cm.get("foundation"):
            cf = ch["foundation"]
            cfe = cm["foundation"]
            cf["summaryEn"] = cfe.get("summaryEn", "")
            cf["keyPointsEn"] = cfe.get("keyPointsEn", [])
            cf["examFocusEn"] = cfe.get("examFocusEn", "")
            if len(cf["keyPointsEn"]) != len(cf.get("keyPointsAr", [])):
                errors.append(f"EN overlay {cid}.keyPointsEn length mismatch")
            _check_no_ar(f"{cid}.foundation", cfe, errors)

    # Skills (foundation + lesson)
    for sk in skills_out:
        sid = sk["id"]
        sm = fmeta["skills"].get(sid)
        if not sm:
            errors.append(f"EN overlay missing skill foundation {sid}")
        else:
            sk["malekRefEn"] = sm.get("malekRefEn") or sk.get("malekRef", "")
            _check_no_ar(f"{sid}.malekRefEn", sk["malekRefEn"], errors)
            if sk.get("foundation") and sm.get("foundation"):
                sf = sk["foundation"]
                sfe = sm["foundation"]
                sf["conceptEn"] = sfe.get("conceptEn") or sf.get("conceptEn", "")
                sf["stepsEn"] = sfe.get("stepsEn", [])
                sf["pitfallEn"] = sfe.get("pitfallEn", "")
                if len(sf["stepsEn"]) != len(sf.get("stepsAr", [])):
                    errors.append(f"EN overlay {sid}.foundation.stepsEn length mismatch")
                if sf.get("example") and sfe.get("example"):
                    ex = sf["example"]
                    exe = sfe["example"]
                    ex["problemEn"] = exe.get("problemEn", "")
                    ex["stepsEn"] = exe.get("stepsEn", [])
                    ex["answerEn"] = exe.get("answerEn", "")
                    if len(ex["stepsEn"]) != len(ex.get("stepsAr", [])):
                        errors.append(f"EN overlay {sid}.foundation.example.stepsEn length mismatch")
                _check_no_ar(f"{sid}.foundation", sfe, errors)

        les = sk.get("lesson")
        le = lessons_en.get(sid)
        if les and not le:
            errors.append(f"EN overlay missing lesson {sid}")
        elif les and le:
            les["playbookEn"] = le.get("playbookEn", [])
            les["pitfallsEn"] = le.get("pitfallsEn", [])
            if len(les["playbookEn"]) != len(les.get("playbookAr", [])):
                errors.append(f"EN overlay {sid}.lesson.playbookEn length mismatch")
            if len(les["pitfallsEn"]) != len(les.get("pitfallsAr", [])):
                errors.append(f"EN overlay {sid}.lesson.pitfallsEn length mismatch")

            defs_en = le.get("definitions", [])
            if len(defs_en) != len(les.get("definitions", [])):
                errors.append(f"EN overlay {sid}.lesson.definitions length mismatch")
            else:
                for df, dfe in zip(les["definitions"], defs_en):
                    df["bodyEn"] = dfe.get("bodyEn", "")
                    if dfe.get("noteEn"):
                        df["noteEn"] = dfe["noteEn"]
                    if dfe.get("tableEn"):
                        df["tableEn"] = dfe["tableEn"]

            exs_en = le.get("workedExamples", [])
            if len(exs_en) != len(les.get("workedExamples", [])):
                errors.append(f"EN overlay {sid}.lesson.workedExamples length mismatch")
            else:
                for ex, exe in zip(les["workedExamples"], exs_en):
                    ex["titleEn"] = exe.get("titleEn", "")
                    ex["sourceTagEn"] = exe.get("sourceTagEn", "")
                    ex["problemEn"] = exe.get("problemEn", "")
                    ex["ideaEn"] = exe.get("ideaEn", "")
                    ex["stepsEn"] = exe.get("stepsEn", [])
                    ex["answerEn"] = exe.get("answerEn", "")
                    if exe.get("checkEn"):
                        ex["checkEn"] = exe["checkEn"]
                    if exe.get("tableEn"):
                        ex["tableEn"] = exe["tableEn"]
                    if len(ex["stepsEn"]) != len(ex.get("stepsAr", [])):
                        errors.append(f"EN overlay {sid}.lesson.workedExamples stepsEn mismatch")

            _check_no_ar(f"{sid}.lesson", le, errors)

    # Questions
    for q in all_questions:
        qid = q["id"]
        qe = q_en.get(qid)
        if not qe:
            errors.append(f"EN overlay missing question {qid}")
            continue
        sol = q["solution"]
        sol["hintEn"] = qe.get("hintEn", "")
        if qe.get("methodLabelEn"):
            sol["methodLabelEn"] = qe["methodLabelEn"]
        sol["stepsEn"] = qe.get("stepsEn", [])
        sol["rubricEn"] = qe.get("rubricEn", [])
        sol["finalEn"] = qe.get("finalEn", "")
        if qe.get("trapEn"):
            sol["trapEn"] = qe["trapEn"]
        if len(sol["stepsEn"]) != len(sol.get("stepsAr", [])):
            errors.append(f"EN overlay {qid}.stepsEn length mismatch")
        if len(sol["rubricEn"]) != len(sol.get("rubricAr", [])):
            errors.append(f"EN overlay {qid}.rubricEn length mismatch")
        _check_no_ar(f"q:{qid}", qe, errors)
