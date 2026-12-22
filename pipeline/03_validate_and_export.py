#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Stage 4 — Validate, Deduplicate, Verify KaTeX (0 errors) & Export public/data/math151.json.
"""
import json
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

PROJECT_ROOT = Path(__file__).resolve().parent.parent
PIPELINE_DIR = PROJECT_ROOT / "pipeline"
BATCHES_DIR = PIPELINE_DIR / "batches"
PUBLIC_DIR = PROJECT_ROOT / "public"
DATA_OUT = PUBLIC_DIR / "data" / "math151.json"
REPORT_OUT = PIPELINE_DIR / "AUDIT_REPORT.md"
CHECK_KATEX_MJS = PIPELINE_DIR / "check_katex.mjs"

sys.path.insert(0, str(PIPELINE_DIR))
from skills_taxonomy import SCOPES, CHAPTERS_META, SKILLS_META, VALID_CHAPTER_IDS, VALID_SKILL_MAP
from foundations_data import QUICK_REFERENCE, CHAPTER_DATA, SKILL_FOUNDATIONS


def load_all_lessons() -> dict:
    lessons = {}
    lessons_dir = PIPELINE_DIR / "lessons"
    if not lessons_dir.exists():
        return lessons
    import importlib.util
    for pyf in sorted(lessons_dir.glob("ch*.py")):
        spec = importlib.util.spec_from_file_location(pyf.stem, pyf)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        for attr in dir(mod):
            if attr.startswith("LESSONS_") and isinstance(getattr(mod, attr), dict):
                lessons.update(getattr(mod, attr))
    return lessons

# Privacy safety guard: fail export if excluded student identifiers appear anywhere
PRIVACY_TOKENS = ["adobe scan", "447102945", "21817"]

MATH_SPAN_RE = re.compile(r"\$\$([\s\S]*?)\$\$|\$([^$\n]+)\$")


def slugify(text: str) -> str:
    return re.sub(r"[^a-zA-Z0-9]+", "_", text.strip().lower()).strip("_") or "q"


def term_sort_key(term: str, exam_type: str) -> tuple:
    # Recent Hijri terms first: 1448-1 > 1446-2 > 1444-2 > 1444-1 > 1443-1 > 1442-1 > 1441-1 > archive/hw/ex
    m = re.match(r"(\d{4})-(\d)", str(term))
    if m:
        yr, sem = int(m.group(1)), int(m.group(2))
        type_rank = {"final": 3, "mid2": 2, "mid1": 1, "hw": 0, "exercise": 0}.get(exam_type, 0)
        return (1, yr, sem, type_rank)
    if str(term).lower() == "archive":
        return (0, 0, 0, 2)
    return (0, 0, 0, 0)


def normalize_stem(stem: str) -> str:
    s = stem.lower()
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"[^\w\\]+", "", s)
    return s[:200]


def collect_math_spans(label: str, text: str, bucket: list):
    if not text or not isinstance(text, str):
        return
    for m in MATH_SPAN_RE.finditer(text):
        if m.group(1) is not None:
            bucket.append({"id": label, "expr": m.group(1).strip(), "displayMode": True})
        elif m.group(2) is not None:
            bucket.append({"id": label, "expr": m.group(2).strip(), "displayMode": False})


def load_batches() -> list:
    items = []
    for bf in sorted(BATCHES_DIR.glob("*.json")):
        data = json.loads(bf.read_text(encoding="utf-8"))
        assert isinstance(data, list), f"{bf.name} must contain a JSON array"
        for q in data:
            q["_batchFile"] = bf.name
            items.append(q)
    return items


def build_figure_lookup() -> dict:
    fm_path = PIPELINE_DIR / "figures_manifest.json"
    if not fm_path.exists():
        return {}
    fm = json.loads(fm_path.read_text(encoding="utf-8"))
    lookup = defaultdict(lambda: {"stem": [], "solution": []})
    for row in fm.get("figures", []):
        key = (row["batch"], slugify(row.get("examId", "")), row.get("qLabel", ""))
        target = "solution" if row.get("target") == "solution" else "stem"
        lookup[key][target].append(row["relPath"])
    return lookup


def main():
    raw_items = load_batches()
    print(f"Loaded {len(raw_items)} raw records from {len(list(BATCHES_DIR.glob('*.json')))} batch files")

    fig_lookup = build_figure_lookup()
    errors = []

    # Build canonical records & deduplicate exact normalized stems
    canonical_by_key = {}
    all_questions = []

    for idx, raw in enumerate(raw_items, start=1):
        exam_id = str(raw.get("examId", "")).strip()
        exam_type = str(raw.get("examType", "exercise")).strip()
        term = str(raw.get("term", "1448-1")).strip()
        q_label = str(raw.get("qLabel", f"Q{idx}")).strip()
        ch_id = str(raw.get("chapterId", "")).strip()
        sk_id = str(raw.get("skillId", "")).strip()
        stem = str(raw.get("stem", "")).strip()
        sol = raw.get("solution") or {}

        if ch_id not in VALID_CHAPTER_IDS:
            errors.append(f"Invalid chapterId '{ch_id}' in {raw['_batchFile']} {exam_id} {q_label}")
            continue
        if sk_id not in VALID_SKILL_MAP:
            errors.append(f"Invalid skillId '{sk_id}' in {raw['_batchFile']} {exam_id} {q_label}")
            continue
        # Ensure skill matches chapter
        if VALID_SKILL_MAP[sk_id]["chapterId"] != ch_id:
            ch_id = VALID_SKILL_MAP[sk_id]["chapterId"]
        if not stem:
            errors.append(f"Empty stem in {raw['_batchFile']} {exam_id} {q_label}")
            continue
        if not sol.get("stepsAr") or not sol.get("finalAr") or not sol.get("hintAr"):
            errors.append(f"Incomplete solution in {raw['_batchFile']} {exam_id} {q_label}")
            continue

        fkey = (raw["_batchFile"], slugify(exam_id), q_label)
        stem_figs = list(fig_lookup.get(fkey, {}).get("stem", []))
        sol_figs = list(fig_lookup.get(fkey, {}).get("solution", []))
        # Also allow pre-populated figure paths if valid
        for p in raw.get("stemFigures", []) or []:
            if p not in stem_figs:
                stem_figs.append(p)
        for p in raw.get("solutionFigures", []) or []:
            if p not in sol_figs:
                sol_figs.append(p)

        # Verify figure files exist & > 1KB
        for fp in stem_figs + sol_figs:
            disk = PUBLIC_DIR / fp
            if not disk.exists() or disk.stat().st_size < 1024:
                errors.append(f"Missing or tiny figure '{fp}' for {exam_id} {q_label}")

        subparts = raw.get("subparts") or []
        norm_key = normalize_stem(stem) + "|" + "|".join(normalize_stem(s.get("text", "") if isinstance(s, dict) else str(s)) for s in subparts)
        is_dated_exam = exam_type in ("final", "mid1", "mid2") and term.lower() != "archive"
        exam_q_key = (
            f"EXAMQ:{slugify(exam_id)}:{re.sub(r'[^a-z0-9]+', '', q_label.lower())}"
            if is_dated_exam
            else None
        )
        occ = {"examId": exam_id, "term": term, "qLabel": q_label}

        existing = None
        if exam_q_key and exam_q_key in canonical_by_key:
            # Exact same question inside the same dated exam across overlapping PDFs
            existing = canonical_by_key[exam_q_key]
        elif (not is_dated_exam) and len(norm_key) > 35 and norm_key in canonical_by_key:
            # Exercise/hw/archive duplicate of an existing question — never collapse two distinct qLabels from the same exercise packet!
            cand = canonical_by_key[norm_key]
            if cand["examId"] != exam_id or cand["qLabel"] == q_label:
                existing = cand

        if existing is not None:
            # Prefer real dated exam metadata over exercise/hw/archive when merging
            type_prio = {"final": 4, "mid2": 3, "mid1": 2, "hw": 1, "exercise": 0}
            cur_prio = type_prio.get(exam_type, 0) if is_dated_exam else -1
            ext_is_dated = existing["examType"] in ("final", "mid1", "mid2") and existing["term"].lower() != "archive"
            ext_prio = type_prio.get(existing["examType"], 0) if ext_is_dated else -1
            if occ not in existing["occurrences"]:
                existing["occurrences"].append(occ)
                existing["repeatCount"] = len(existing["occurrences"])
            if cur_prio > ext_prio:
                existing["examId"] = exam_id
                existing["examType"] = exam_type
                existing["examTitleAr"] = raw.get("examTitleAr", existing["examTitleAr"])
                existing["examTitleEn"] = raw.get("examTitleEn", existing["examTitleEn"])
                existing["term"] = term
                existing["qLabel"] = q_label
                existing["qOrder"] = int(raw.get("qOrder", existing["qOrder"]))
                existing["isFinal"] = exam_type == "final"
            # Only backfill figures if canonical record is missing them (avoids duplicate crops)
            if not existing["stemFigures"] and stem_figs:
                existing["stemFigures"] = list(stem_figs)
            if not existing["solutionFigures"] and sol_figs:
                existing["solutionFigures"] = list(sol_figs)
            continue

        qid = f"{slugify(exam_id)}_{slugify(q_label)}"
        # Ensure unique ID
        base_qid = qid
        suffix = 2
        existing_ids = {q["id"] for q in all_questions}
        while qid in existing_ids:
            qid = f"{base_qid}_{suffix}"
            suffix += 1

        raw_formula = str(sol.get("formula", "")).strip()
        while (raw_formula.startswith("$$") and raw_formula.endswith("$$") and len(raw_formula) > 4):
            raw_formula = raw_formula[2:-2].strip()
        while (raw_formula.startswith("$") and raw_formula.endswith("$") and len(raw_formula) > 2):
            raw_formula = raw_formula[1:-1].strip()

        rec = {
            "id": qid,
            "kind": "written",
            "examId": exam_id,
            "examType": exam_type,
            "examTitleAr": raw.get("examTitleAr") or f"{exam_id}",
            "examTitleEn": raw.get("examTitleEn") or f"{exam_id}",
            "term": term,
            "qLabel": q_label,
            "qOrder": int(raw.get("qOrder", idx)),
            "points": float(raw.get("points", 2) or 2),
            "chapterId": ch_id,
            "skillId": sk_id,
            "section": VALID_SKILL_MAP[sk_id]["section"],
            "includedInFinal": bool(VALID_SKILL_MAP[sk_id].get("includedInFinal", True)),
            "isFinal": exam_type == "final",
            "isRecent": False,
            "stem": stem,
            "subparts": subparts,
            "stemFigures": stem_figs,
            "solutionFigures": sol_figs,
            "repeatCount": 1,
            "occurrences": [occ],
            "solution": {
                "hintAr": str(sol.get("hintAr", "")).strip(),
                "methodLabel": str(sol.get("methodLabel", "")).strip() or None,
                "formula": raw_formula or None,
                "stepsAr": [str(s).strip() for s in sol.get("stepsAr", []) if str(s).strip()],
                "rubricAr": [str(s).strip() for s in (sol.get("rubricAr") or []) if str(s).strip()],
                "finalAr": str(sol.get("finalAr", "")).strip(),
                "trapAr": str(sol.get("trapAr", "")).strip() or None,
            },
        }
        all_questions.append(rec)
        if len(norm_key) > 35 and (norm_key not in canonical_by_key or is_dated_exam):
            canonical_by_key[norm_key] = rec
        if exam_q_key:
            canonical_by_key[exam_q_key] = rec

    # Second pass: drop any exercise/hw/archive record created BEFORE a matching dated exam
    dated_by_norm = {}
    for q in all_questions:
        is_dated = q["examType"] in ("final", "mid1", "mid2") and q["term"].lower() != "archive"
        if not is_dated:
            continue
        nk = normalize_stem(q["stem"]) + "|" + "|".join(
            normalize_stem(s.get("text", "") if isinstance(s, dict) else str(s)) for s in (q.get("subparts") or [])
        )
        if len(nk) > 35 and nk not in dated_by_norm:
            dated_by_norm[nk] = q

    kept_questions = []
    for q in all_questions:
        is_dated = q["examType"] in ("final", "mid1", "mid2") and q["term"].lower() != "archive"
        if not is_dated:
            nk = normalize_stem(q["stem"]) + "|" + "|".join(
                normalize_stem(s.get("text", "") if isinstance(s, dict) else str(s)) for s in (q.get("subparts") or [])
            )
            if len(nk) > 35 and nk in dated_by_norm:
                target = dated_by_norm[nk]
                for occ in q["occurrences"]:
                    if occ not in target["occurrences"]:
                        target["occurrences"].append(occ)
                if not target["stemFigures"] and q["stemFigures"]:
                    target["stemFigures"] = list(q["stemFigures"])
                if not target["solutionFigures"] and q["solutionFigures"]:
                    target["solutionFigures"] = list(q["solutionFigures"])
                continue
        kept_questions.append(q)
    all_questions = kept_questions

    # Cross-exam repeat linking: populate repeatCount & occurrences across distinct dated exams
    repeat_groups = defaultdict(list)
    for q in all_questions:
        nk = normalize_stem(q["stem"]) + "|" + "|".join(
            normalize_stem(s.get("text", "") if isinstance(s, dict) else str(s)) for s in (q.get("subparts") or [])
        )
        if len(nk) > 35:
            repeat_groups[nk].append(q)
    for nk, grp in repeat_groups.items():
        merged_occ = []
        for q in grp:
            for occ in q["occurrences"]:
                if occ not in merged_occ:
                    merged_occ.append(occ)
        for q in grp:
            q["occurrences"] = list(merged_occ)
            q["repeatCount"] = len(merged_occ)

    # Sort questions recent-first by exam term, then qOrder
    all_questions.sort(
        key=lambda q: (
            -term_sort_key(q["term"], q["examType"])[0],
            -term_sort_key(q["term"], q["examType"])[1],
            -term_sort_key(q["term"], q["examType"])[2],
            -term_sort_key(q["term"], q["examType"])[3],
            q["examId"],
            q["qOrder"],
            q["qLabel"],
        )
    )

    # Group into Exams
    exams_map = {}
    for q in all_questions:
        eid = q["examId"]
        if eid not in exams_map:
            exams_map[eid] = {
                "id": eid,
                "examType": q["examType"],
                "term": q["term"],
                "titleAr": q.pop("examTitleAr"),
                "titleEn": q.pop("examTitleEn"),
                "questionIds": [],
                "totalPoints": 0,
                "isRecent": False,
            }
        else:
            q.pop("examTitleAr", None)
            q.pop("examTitleEn", None)
        exams_map[eid]["questionIds"].append(q["id"])
        exams_map[eid]["totalPoints"] += q["points"]

    exams_list = sorted(
        exams_map.values(),
        key=lambda e: (
            -term_sort_key(e["term"], e["examType"])[0],
            -term_sort_key(e["term"], e["examType"])[1],
            -term_sort_key(e["term"], e["examType"])[2],
            -term_sort_key(e["term"], e["examType"])[3],
            e["id"],
        ),
    )

    # Complete paper heuristic vs partial collection
    COMPLETE_EXAM_IDS = {
        "final_41-1", "final_42-1", "final_43-1", "final_44-1", "final_44-3", "final_45-1",
        "final_46-1", "final_46-2", "final_47-1", "final_47-2",
        "mid2_48-1", "mid2_46-2", "mid2_46-1", "mid2_45-2", "mid2_45-1",
        "mid1_47-2",
    }
    for ex in exams_list:
        ex["questionCount"] = len(ex["questionIds"])
        ex["totalPoints"] = int(ex["totalPoints"]) if ex["totalPoints"] == int(ex["totalPoints"]) else ex["totalPoints"]
        if ex["id"] in COMPLETE_EXAM_IDS or (ex["examType"] in ("mid1", "mid2") and ex["totalPoints"] >= 24) or (ex["examType"] == "final" and ex["totalPoints"] >= 35):
            ex["isCompletePaper"] = True
        else:
            ex["isCompletePaper"] = False
            if ex["examType"] in ("exercise", "hw"):
                ex["completenessNoteAr"] = "مجموعة تمارين / واجبات"
            elif ex["id"] == "final_44-2":
                ex["completenessNoteAr"] = f"مقتطفات من النهائي 1444-2 ({ex['totalPoints']}/40 درجة)"
            else:
                ex["completenessNoteAr"] = "مقتطفات مختارة من أرشيف النهائيات"

    # Mark recent finals (top 5 distinct finals by term)
    final_exams = [e for e in exams_list if e["examType"] == "final"]
    recent_final_ids = {e["id"] for e in final_exams[:5]}
    recent_mid_ids = {e["id"] for e in exams_list if e["examType"] in ("mid1", "mid2") and str(e["term"]).startswith(("1448", "1447", "1446"))}
    for ex in exams_list:
        ex["isRecent"] = ex["id"] in recent_final_ids or ex["id"] in recent_mid_ids
    for q in all_questions:
        q["isRecent"] = q["examId"] in recent_final_ids or q["examId"] in recent_mid_ids

    # Clean integer points
    for q in all_questions:
        if q["points"] == int(q["points"]):
            q["points"] = int(q["points"])

    # Load rich example-first lessons for all 26 skills
    all_lessons = load_all_lessons()
    print(f"Loaded {len(all_lessons)} skill lessons from pipeline/lessons/")
    total_worked_examples = 0

    # Compute Skill stats & Final priority tiers
    skills_out = []
    for sm in SKILLS_META:
        sid = sm["id"]
        sqs = [q for q in all_questions if q["skillId"] == sid]
        fqs = [q for q in sqs if q["examType"] == "final"]
        rfqs = [q for q in fqs if q["examId"] in recent_final_ids]
        lesson = all_lessons.get(sid)
        if not lesson:
            errors.append(f"Missing lesson module for skill '{sid}'")
        else:
            if not lesson.get("summaryAr"):
                errors.append(f"Lesson '{sid}' missing summaryAr")
            if len(lesson.get("definitions") or []) < 1:
                errors.append(f"Lesson '{sid}' needs >= 1 definition/law/theorem")
            if len(lesson.get("playbookAr") or []) < 2:
                errors.append(f"Lesson '{sid}' needs >= 2 playbook steps")
            exs = lesson.get("workedExamples") or []
            if len(exs) < 3:
                errors.append(f"Lesson '{sid}' needs >= 3 workedExamples (got {len(exs)})")
            if len(lesson.get("pitfallsAr") or []) < 2:
                errors.append(f"Lesson '{sid}' needs >= 2 pitfallsAr")
            for e_idx, ex in enumerate(exs, start=1):
                for req in ("titleAr", "sourceTag", "problem", "ideaAr", "stepsAr", "answerAr"):
                    if not ex.get(req):
                        errors.append(f"Lesson '{sid}' example #{e_idx} missing '{req}'")
                if ex.get("figure"):
                    fdisk = PUBLIC_DIR / ex["figure"]
                    if not fdisk.exists() or fdisk.stat().st_size < 1024:
                        errors.append(f"Lesson '{sid}' example #{e_idx} missing/tiny figure '{ex['figure']}'")
            total_worked_examples += len(exs)

        sk = {
            **sm,
            "formulas": [fc["tex"] for fc in (SKILL_FOUNDATIONS.get(sid, {}).get("formulaCards") or [])],
            "foundation": SKILL_FOUNDATIONS.get(sid),
            "lesson": lesson,
            "allCount": len(sqs),
            "mid1Count": sum(1 for q in sqs if q["examType"] == "mid1"),
            "mid2Count": sum(1 for q in sqs if q["examType"] == "mid2"),
            "finalCount": len(fqs),
            "exerciseCount": sum(1 for q in sqs if q["examType"] in ("exercise", "hw")),
            "distinctFinals": len({q["examId"] for q in fqs}),
            "recentFinalCount": len(rfqs),
            "distinctRecentFinals": len({q["examId"] for q in rfqs}),
            "finalTier": 0,
            "finalRank": None,
        }
        skills_out.append(sk)

    # Rank skills by Final frequency
    ranked_final = sorted(
        [s for s in skills_out if s["finalCount"] > 0],
        key=lambda s: (-s["finalCount"], -s["distinctFinals"], -s["allCount"], s["id"]),
    )
    for rank, sk in enumerate(ranked_final, start=1):
        sk["finalRank"] = rank
        fc = sk["finalCount"]
        if fc >= 6:
            sk["finalTier"] = 1
        elif fc >= 4:
            sk["finalTier"] = 2
        elif fc >= 2:
            sk["finalTier"] = 3
        else:
            sk["finalTier"] = 4

    # Build Chapters with stats & foundations
    chapters_out = []
    for cm in CHAPTERS_META:
        cid = cm["id"]
        cqs = [q for q in all_questions if q["chapterId"] == cid]
        cd = CHAPTER_DATA.get(cid, {})
        chapters_out.append({
            **cm,
            "questionCount": len(cqs),
            "repeatQuestionCount": sum(1 for q in cqs if q["repeatCount"] > 1),
            "mid1Count": sum(1 for q in cqs if q["examType"] == "mid1"),
            "mid2Count": sum(1 for q in cqs if q["examType"] == "mid2"),
            "finalCount": sum(1 for q in cqs if q["examType"] == "final"),
            "exerciseCount": sum(1 for q in cqs if q["examType"] in ("exercise", "hw")),
            "formulas": cd.get("formulas", []),
            "glossary": cd.get("glossary", []),
            "foundation": cd.get("foundation"),
        })

    # Apply English translation overlay (pipeline/en_overlay/*.json)
    from apply_en_overlay import apply_en_overlay
    apply_en_overlay(chapters_out, skills_out, all_questions, errors)

    # Collect ALL math spans for KaTeX strict verification
    math_spans = []
    for item in QUICK_REFERENCE:
        math_spans.append({"id": f"qref:{item['labelEn']}", "expr": item["tex"], "displayMode": False})
    for ch in chapters_out:
        for f in ch["formulas"]:
            math_spans.append({"id": f"{ch['id']}:formula:{f['labelEn']}", "expr": f["tex"], "displayMode": True})
            collect_math_spans(f"{ch['id']}:whenAr", f.get("whenAr", ""), math_spans)
        for g in ch["glossary"]:
            math_spans.append({"id": f"{ch['id']}:gloss:{g['nameEn']}", "expr": g["symbol"], "displayMode": False})
        cf = ch.get("foundation") or {}
        collect_math_spans(f"{ch['id']}:sum", cf.get("summaryAr", ""), math_spans)
        collect_math_spans(f"{ch['id']}:sumEn", cf.get("summaryEn", ""), math_spans)
        for kp in cf.get("keyPointsAr", []):
            collect_math_spans(f"{ch['id']}:kp", kp, math_spans)
        for kp in cf.get("keyPointsEn") or []:
            collect_math_spans(f"{ch['id']}:kpEn", kp, math_spans)
        collect_math_spans(f"{ch['id']}:focus", cf.get("examFocusAr", ""), math_spans)
        collect_math_spans(f"{ch['id']}:focusEn", cf.get("examFocusEn", ""), math_spans)
    for sk in skills_out:
        sf = sk.get("foundation") or {}
        collect_math_spans(f"{sk['id']}:concept", sf.get("conceptAr", ""), math_spans)
        collect_math_spans(f"{sk['id']}:conceptEn", sf.get("conceptEn", ""), math_spans)
        for st in sf.get("stepsAr", []):
            collect_math_spans(f"{sk['id']}:step", st, math_spans)
        collect_math_spans(f"{sk['id']}:pitfall", sf.get("pitfallAr", ""), math_spans)
        for fc in sf.get("formulaCards", []):
            math_spans.append({"id": f"{sk['id']}:fc:{fc['labelEn']}", "expr": fc["tex"], "displayMode": True})
        for t in sf.get("terms", []):
            if t.get("symbol"):
                math_spans.append({"id": f"{sk['id']}:term:{t['en']}", "expr": t["symbol"], "displayMode": False})
        ex = sf.get("example") or {}
        collect_math_spans(f"{sk['id']}:ex:prob", ex.get("problemAr", ""), math_spans)
        for st in ex.get("stepsAr", []):
            collect_math_spans(f"{sk['id']}:ex:step", st, math_spans)
        collect_math_spans(f"{sk['id']}:ex:ans", ex.get("answerAr", ""), math_spans)
        ls = sk.get("lesson") or {}
        collect_math_spans(f"{sk['id']}:lesson:sumAr", ls.get("summaryAr", ""), math_spans)
        collect_math_spans(f"{sk['id']}:lesson:sumEn", ls.get("summaryEn", ""), math_spans)
        for t in ls.get("terms") or []:
            if t.get("symbol"):
                math_spans.append({"id": f"{sk['id']}:lesson:term:{t.get('en')}", "expr": t["symbol"], "displayMode": False})
        for d_idx, df in enumerate(ls.get("definitions") or [], start=1):
            collect_math_spans(f"{sk['id']}:lesson:def{d_idx}:body", df.get("bodyAr", ""), math_spans)
            collect_math_spans(f"{sk['id']}:lesson:def{d_idx}:bodyEn", df.get("bodyEn", ""), math_spans)
            if df.get("tex"):
                math_spans.append({"id": f"{sk['id']}:lesson:def{d_idx}:tex", "expr": df["tex"], "displayMode": True})
            collect_math_spans(f"{sk['id']}:lesson:def{d_idx}:note", df.get("noteAr", ""), math_spans)
            collect_math_spans(f"{sk['id']}:lesson:def{d_idx}:noteEn", df.get("noteEn", ""), math_spans)
            for tb_key in ("table", "tableEn"):
                tb = df.get(tb_key) or {}
                for h in tb.get("headers") or []:
                    collect_math_spans(f"{sk['id']}:lesson:def{d_idx}:{tb_key}:th", h, math_spans)
                for row in tb.get("rows") or []:
                    for cell in row:
                        collect_math_spans(f"{sk['id']}:lesson:def{d_idx}:{tb_key}:td", cell, math_spans)
        for st in ls.get("playbookAr") or []:
            collect_math_spans(f"{sk['id']}:lesson:play", st, math_spans)
        for st in ls.get("playbookEn") or []:
            collect_math_spans(f"{sk['id']}:lesson:playEn", st, math_spans)
        for e_idx, lex in enumerate(ls.get("workedExamples") or [], start=1):
            collect_math_spans(f"{sk['id']}:lesson:wex{e_idx}:prob", lex.get("problem", ""), math_spans)
            collect_math_spans(f"{sk['id']}:lesson:wex{e_idx}:probEn", lex.get("problemEn", ""), math_spans)
            collect_math_spans(f"{sk['id']}:lesson:wex{e_idx}:idea", lex.get("ideaAr", ""), math_spans)
            collect_math_spans(f"{sk['id']}:lesson:wex{e_idx}:ideaEn", lex.get("ideaEn", ""), math_spans)
            for st in lex.get("stepsAr") or []:
                collect_math_spans(f"{sk['id']}:lesson:wex{e_idx}:step", st, math_spans)
            for st in lex.get("stepsEn") or []:
                collect_math_spans(f"{sk['id']}:lesson:wex{e_idx}:stepEn", st, math_spans)
            collect_math_spans(f"{sk['id']}:lesson:wex{e_idx}:ans", lex.get("answerAr", ""), math_spans)
            collect_math_spans(f"{sk['id']}:lesson:wex{e_idx}:ansEn", lex.get("answerEn", ""), math_spans)
            collect_math_spans(f"{sk['id']}:lesson:wex{e_idx}:chk", lex.get("checkAr", ""), math_spans)
            collect_math_spans(f"{sk['id']}:lesson:wex{e_idx}:chkEn", lex.get("checkEn", ""), math_spans)
        for pf in ls.get("pitfallsAr") or []:
            collect_math_spans(f"{sk['id']}:lesson:pitfall", pf, math_spans)
        for pf in ls.get("pitfallsEn") or []:
            collect_math_spans(f"{sk['id']}:lesson:pitfallEn", pf, math_spans)
    for q in all_questions:
        collect_math_spans(f"{q['id']}:stem", q["stem"], math_spans)
        for sp in q.get("subparts") or []:
            collect_math_spans(f"{q['id']}:sp:{sp.get('label')}", sp.get("text", ""), math_spans)
        sol = q["solution"]
        collect_math_spans(f"{q['id']}:hint", sol["hintAr"], math_spans)
        collect_math_spans(f"{q['id']}:hintEn", sol.get("hintEn") or "", math_spans)
        if sol.get("formula"):
            math_spans.append({"id": f"{q['id']}:formula", "expr": sol["formula"], "displayMode": True})
        for s_idx, st in enumerate(sol["stepsAr"], start=1):
            collect_math_spans(f"{q['id']}:step{s_idx}", st, math_spans)
        for s_idx, st in enumerate(sol.get("stepsEn") or [], start=1):
            collect_math_spans(f"{q['id']}:stepEn{s_idx}", st, math_spans)
        for r_idx, rb in enumerate(sol.get("rubricAr") or [], start=1):
            collect_math_spans(f"{q['id']}:rubric{r_idx}", rb, math_spans)
        for r_idx, rb in enumerate(sol.get("rubricEn") or [], start=1):
            collect_math_spans(f"{q['id']}:rubricEn{r_idx}", rb, math_spans)
        collect_math_spans(f"{q['id']}:final", sol["finalAr"], math_spans)
        collect_math_spans(f"{q['id']}:finalEn", sol.get("finalEn") or "", math_spans)
        collect_math_spans(f"{q['id']}:trap", sol.get("trapAr") or "", math_spans)
        collect_math_spans(f"{q['id']}:trapEn", sol.get("trapEn") or "", math_spans)

    # Run Node KaTeX check
    print(f"Validating {len(math_spans)} KaTeX expressions via check_katex.mjs...")
    proc = subprocess.run(
        ["node", str(CHECK_KATEX_MJS)],
        input=json.dumps(math_spans, ensure_ascii=False),
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    katex_res = json.loads(proc.stdout)
    katex_errors = katex_res.get("errors", [])
    print(f"KaTeX checked: {katex_res['checked']}, errors: {len(katex_errors)}")

    total_figs = sum(len(q["stemFigures"]) + len(q["solutionFigures"]) for q in all_questions)
    dataset = {
        "meta": {
            "totalQuestions": len(all_questions),
            "totalExams": len(exams_list),
            "completePapersCount": sum(1 for e in exams_list if e["isCompletePaper"]),
            "partialCollectionsCount": sum(1 for e in exams_list if not e["isCompletePaper"]),
            "totalSkills": len(skills_out),
            "includedSkillsCount": sum(1 for s in skills_out if s.get("includedInFinal", True)),
            "excludedSkillsCount": sum(1 for s in skills_out if not s.get("includedInFinal", True)),
            "totalWorkedExamples": total_worked_examples,
            "totalMid1Questions": sum(1 for q in all_questions if q["examType"] == "mid1"),
            "totalMid2Questions": sum(1 for q in all_questions if q["examType"] == "mid2"),
            "totalFinalQuestions": sum(1 for q in all_questions if q["examType"] == "final"),
            "totalExerciseQuestions": sum(1 for q in all_questions if q["examType"] in ("exercise", "hw")),
            "totalMid1Exams": sum(1 for e in exams_list if e["examType"] == "mid1"),
            "totalMid2Exams": sum(1 for e in exams_list if e["examType"] == "mid2"),
            "totalFinalExams": sum(1 for e in exams_list if e["examType"] == "final"),
            "totalExerciseSets": sum(1 for e in exams_list if e["examType"] in ("exercise", "hw")),
            "recentFinalCount": len(recent_final_ids),
            "totalRepeats": sum(1 for q in all_questions if q["repeatCount"] > 1),
            "totalFigures": total_figs,
            "chaptersCovered": len(chapters_out),
            "totalPoints": int(sum(q["points"] for q in all_questions)),
            "katexChecked": katex_res["checked"],
        },
        "quickReference": QUICK_REFERENCE,
        "scopes": SCOPES,
        "chapters": chapters_out,
        "skills": skills_out,
        "exams": exams_list,
        "questions": all_questions,
    }

    out_text = json.dumps(dataset, ensure_ascii=False, indent=2)
    low_text = out_text.lower()
    for ptok in PRIVACY_TOKENS:
        if ptok in low_text:
            errors.append(f"PRIVACY VIOLATION: forbidden token '{ptok}' found in dataset!")

    # Write Audit Report
    rep_lines = [
        "# MATH 151 Dataset Audit Report",
        "",
        f"- **Questions:** {dataset['meta']['totalQuestions']} (from {len(raw_items)} raw records, {dataset['meta']['totalRepeats']} repeated across sources)",
        f"- **Exams / Sets:** {dataset['meta']['totalExams']} ({dataset['meta']['completePapersCount']} complete papers, {dataset['meta']['partialCollectionsCount']} partial/exercise collections)",
        f"- **Figures:** {total_figs} WebP crops",
        f"- **KaTeX Expressions Checked:** {katex_res['checked']} (**{len(katex_errors)} errors**)",
        f"- **Structural/Privacy Errors:** {len(errors)}",
        "",
        "## Skill Coverage (`S1.1`–`S6.4`)",
        "| Skill | Chapter | Title | Final | Mid2 | Mid1 | Ex/HW | Total | Tier |",
        "|---|---|---|---:|---:|---:|---:|---:|:---:|",
    ]
    for s in skills_out:
        rep_lines.append(
            f"| `{s['id']}` | `{s['chapterId']}` | {s['titleEn']} | {s['finalCount']} | {s['mid2Count']} | {s['mid1Count']} | {s['exerciseCount']} | {s['allCount']} | T{s['finalTier']} |"
        )
    rep_lines.extend(["", "## Exams / Sources", "| ID | Type | Term | Qs | Pts | Complete |", "|---|---|---|---:|---:|:---:|"])
    for e in exams_list:
        rep_lines.append(f"| `{e['id']}` | `{e['examType']}` | `{e['term']}` | {e['questionCount']} | {e['totalPoints']} | {'Yes' if e['isCompletePaper'] else 'Partial'} |")

    if katex_errors:
        rep_lines.extend(["", "## KaTeX Errors"])
        for ke in katex_errors[:50]:
            rep_lines.append(f"- `{ke['id']}`: `{ke['expr']}` -> {ke['message']}")
    if errors:
        rep_lines.extend(["", "## Structural / Figure / Privacy Errors"])
        for er in errors[:50]:
            rep_lines.append(f"- {er}")

    REPORT_OUT.write_text("\n".join(rep_lines) + "\n", encoding="utf-8")

    DATA_OUT.parent.mkdir(parents=True, exist_ok=True)
    DATA_OUT.write_text(out_text, encoding="utf-8")
    print(f"Exported {DATA_OUT} ({len(out_text)//1024} KB)")
    print(f"Audit report: {REPORT_OUT}")

    if katex_errors or errors:
        print(f"VALIDATION ISSUES: {len(katex_errors)} KaTeX errors, {len(errors)} structural errors — inspect AUDIT_REPORT.md")
        sys.exit(1)
    print("ALL VALIDATION GATES PASSED (0 KaTeX errors, 0 structural errors, 0 privacy leaks)!")


if __name__ == "__main__":
    main()
