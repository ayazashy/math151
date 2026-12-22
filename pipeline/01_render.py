#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Stage 0 — Manifest, Exam Page Rendering & Lecture Text Extraction for MATH 151.
STRICT PRIVACY EXCLUSION: Adobe Scan 17 Nov 2026.pdf is NEVER read, rendered, or referenced.
"""
import hashlib
import json
import shutil
import sys
from pathlib import Path
import pymupdf
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")

SOURCE_ROOT = Path(r"C:\Users\f\OneDrive - King Saud University\academic\448\ريض151")
PROJECT_ROOT = Path(__file__).resolve().parent.parent
PIPELINE_DIR = PROJECT_ROOT / "pipeline"
PAGES_DIR = PIPELINE_DIR / "pages"
TEXT_DIR = PIPELINE_DIR / "extracted_text"
LECT_TEXT_DIR = TEXT_DIR / "lectures"

# Strictly excluded personal graded student booklet
EXCLUDED_FILES = {"Adobe Scan 17 Nov 2026.pdf"}

EXAM_PDFS = [
    ("final_41-1", "411 final exam.pdf", True),
    ("final_42-1", "421 final exam.pdf", False),
    ("final_44-1", "441 final exam.pdf", False),
    ("final_46-1", "answer-Final-Math151-461.pdf", False),
    ("final_46-2", "Answer-final-Math151-462.pdf", False),
    ("mid1_47-2", "472 mid 1.pdf", False),
    ("mid2_46-2_packet", "462 mid2.pdf", False),
    ("mix_past_finals", "mix past finals.pdf", False),
    ("ex_ch2_proofs", r"ch2 proofs\proofs excercise from past finals.pdf", False),
    ("ex_ch5_trees", r"ch5 trees\trees excercise past finals.pdf", False),
    ("ex_ch6_boolean", r"ch6 boolean algebra\ch6 excercise.pdf", False),
]

STANDALONE_IMAGES = [
    ("mid2_48-1", "481 mid2.jpg"),
    ("final_47-1_p1", "471 final p1.jpg"),
    ("final_47-1_p2", "471 final p2.jpg"),
    ("final_47-2_p1", "472 final p1.jpg"),
    ("final_47-2_p2", "472 final p2.jpg"),
    ("hw_ex3", "h.w ex _3.jpeg"),
    ("hw_ex4", "h.w ex _4.png"),
    ("hw_ex8", "h.w ex _ 8.png"),
]

LECTURE_PDFS = [
    ("syllabus", "syllabus_46.pdf"),
    ("ch1_malek", r"ch1 logic\2027 Math151 #1-Propositional Logic  1448H Lect.pdf"),
    ("ch1_beamer", r"ch1 logic\logic_1.pdf"),
    ("ch2_quantifiers", r"ch2 proofs\2027 Math151 #(2)The Universal Quantifier.pdf"),
    ("ch2_direct", r"ch2 proofs\2027 Math151#(3,1) (A) Direct proof.pdf"),
    ("ch2_contraposition", r"ch2 proofs\2027 Math151#(3,1) (B) Proof by contraposition.pdf"),
    ("ch2_contradiction", r"ch2 proofs\2027 Math151 #(3.1) (C) Proof by Contradiction.pdf"),
    ("ch2_induction", r"ch2 proofs\2027 Math151 # (3.2) Mathematical Induction 1st Princible.pdf"),
    ("ch2_beamer", r"ch2 proofs\proofs_1.pdf"),
    ("ch3_ops", r"ch3 relation\2027 Math151 #(4.1)Operations on Relations-1.pdf"),
    ("ch3_equiv", r"ch3 relation\2027 Math151 #(4.2)Equivalence Relation.pdf"),
    ("ch3_poset", r"ch3 relation\2027 Math151 #(4.3) Partial order Relation-1.pdf"),
    ("ch3_props", r"ch3 relation\2027 Math151 #(4.4)Properties of Relations.pdf"),
    ("ch3_beamer", r"ch3 relation\relation_5.pdf"),
    ("ch4_term", r"ch4 graph\2027_Math151_#5,1+5_2Graph_Terminology_and_Special_Types_of_Graphs.pdf"),
    ("ch4_iso", r"ch4 graph\2027 Math151 #(5.3)Isomorphic Graphs.pdf"),
    ("ch4_beamer", r"ch4 graph\graph_1.pdf"),
    ("ch5_trees", r"ch5 trees\2027 Math151 #(5.5) trees.pdf"),
    ("ch5_traversal", r"ch5 trees\2027 Math151 #(5.6) trees traversal & Binary trees.pdf"),
    ("ch5_beamer", r"ch5 trees\Tree.pdf"),
    ("ch6_malek", r"ch6 boolean algebra\( 6 )BOOLEAN ALGEBRAS 2023.pdf"),
    ("ch6_beamer", r"ch6 boolean algebra\boolean algebra_0.pdf"),
]

DPI = 180
MAX_DIM = 2200
JPEG_QUALITY = 88


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def render_pdf(doc_id: str, rel_path: str, dump_digital: bool) -> dict:
    pdf_path = SOURCE_ROOT / rel_path
    assert pdf_path.name not in EXCLUDED_FILES, f"Blocked excluded file: {pdf_path.name}"
    if not pdf_path.exists():
        raise FileNotFoundError(f"Missing PDF: {pdf_path}")

    out_dir = PAGES_DIR / doc_id
    out_dir.mkdir(parents=True, exist_ok=True)

    doc = pymupdf.open(str(pdf_path))
    n_pages = len(doc)
    page_files = []
    digital_chunks = []

    for i, page in enumerate(doc, start=1):
        out_jpg = out_dir / f"p{i:02d}.jpg"
        zoom = DPI / 72.0
        rect = page.rect
        max_side = max(rect.width * zoom, rect.height * zoom)
        if max_side > MAX_DIM:
            zoom = MAX_DIM / max(rect.width, rect.height)
        pix = page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), alpha=False)
        img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
        img.save(out_jpg, format="JPEG", quality=JPEG_QUALITY, optimize=True)
        page_files.append(f"pipeline/pages/{doc_id}/p{i:02d}.jpg")

        if dump_digital:
            txt = page.get_text("text").strip()
            digital_chunks.append(f"\n===== PAGE {i} =====\n{txt}\n")

    doc.close()

    if dump_digital:
        TEXT_DIR.mkdir(parents=True, exist_ok=True)
        (TEXT_DIR / f"{doc_id}.txt").write_text("".join(digital_chunks), encoding="utf-8")

    return {
        "docId": doc_id,
        "sourceRel": rel_path.replace("\\", "/"),
        "fileName": pdf_path.name,
        "pages": n_pages,
        "sizeBytes": pdf_path.stat().st_size,
        "sha256": sha256_file(pdf_path),
        "pageFiles": page_files,
        "digitalText": f"pipeline/extracted_text/{doc_id}.txt" if dump_digital else None,
    }


def main():
    PAGES_DIR.mkdir(parents=True, exist_ok=True)
    LECT_TEXT_DIR.mkdir(parents=True, exist_ok=True)
    standalone_dir = PAGES_DIR / "standalone"
    standalone_dir.mkdir(parents=True, exist_ok=True)

    manifest = {
        "sourceRoot": str(SOURCE_ROOT),
        "excluded": sorted(EXCLUDED_FILES),
        "exams": [],
        "standaloneImages": [],
        "lectures": [],
    }

    total_exam_pages = 0
    for doc_id, rel_path, dump_digital in EXAM_PDFS:
        print(f"Rendering {doc_id} ({rel_path})...")
        info = render_pdf(doc_id, rel_path, dump_digital)
        manifest["exams"].append(info)
        total_exam_pages += info["pages"]
        print(f"  -> {info['pages']} pages rendered")

    for doc_id, rel_path in STANDALONE_IMAGES:
        src = SOURCE_ROOT / rel_path
        assert src.name not in EXCLUDED_FILES
        dst = standalone_dir / f"{doc_id}{src.suffix.lower()}"
        shutil.copy2(src, dst)
        with Image.open(dst) as im:
            w, h = im.size
        manifest["standaloneImages"].append({
            "docId": doc_id,
            "sourceRel": rel_path,
            "file": f"pipeline/pages/standalone/{dst.name}",
            "width": w,
            "height": h,
            "sha256": sha256_file(src),
        })
        print(f"Copied standalone {doc_id} -> {dst.name} ({w}x{h})")

    total_lect_pages = 0
    for doc_id, rel_path in LECTURE_PDFS:
        pdf_path = SOURCE_ROOT / rel_path
        assert pdf_path.name not in EXCLUDED_FILES
        doc = pymupdf.open(str(pdf_path))
        n = len(doc)
        total_lect_pages += n
        parts = [f"\n--- PAGE {i} ---\n{p.get_text('text').strip()}\n" for i, p in enumerate(doc, start=1)]
        doc.close()
        out_txt = LECT_TEXT_DIR / f"{doc_id}.txt"
        out_txt.write_text("".join(parts), encoding="utf-8")
        manifest["lectures"].append({
            "docId": doc_id,
            "sourceRel": rel_path.replace("\\", "/"),
            "pages": n,
            "textFile": f"pipeline/extracted_text/lectures/{doc_id}.txt",
        })
        print(f"Extracted lecture {doc_id}: {n}p")

    manifest["totals"] = {
        "examPdfs": len(EXAM_PDFS),
        "examPages": total_exam_pages,
        "standaloneImages": len(STANDALONE_IMAGES),
        "lecturePdfs": len(LECTURE_PDFS),
        "lecturePages": total_lect_pages,
    }

    manifest_path = PIPELINE_DIR / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nDONE! Manifest written to {manifest_path}")
    print(f"Exam PDFs: {len(EXAM_PDFS)} ({total_exam_pages}p), Standalone imgs: {len(STANDALONE_IMAGES)}, Lectures: {len(LECTURE_PDFS)} ({total_lect_pages}p)")


if __name__ == "__main__":
    main()
