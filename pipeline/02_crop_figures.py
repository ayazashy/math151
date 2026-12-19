#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Stage 2 — Crop geometric diagrams (graphs, trees, Hasse diagrams, K-maps, logic circuits)
from rendered exam pages into public/figures/<exam_id>/<q_slug>_<idx>.webp.
"""
import json
import re
import sys
from pathlib import Path
from PIL import Image, ImageChops

sys.stdout.reconfigure(encoding="utf-8")

PROJECT_ROOT = Path(__file__).resolve().parent.parent
PIPELINE_DIR = PROJECT_ROOT / "pipeline"
PAGES_DIR = PIPELINE_DIR / "pages"
BATCHES_DIR = PIPELINE_DIR / "batches"
FIGURES_OUT = PROJECT_ROOT / "public" / "figures"

PAD_NORM = 6  # normalized 0..1000 safety padding around requested bbox
WHITE_MARGIN = 10  # pixels of crisp white margin after trimming


def slugify(text: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9]+", "_", text.strip().lower()).strip("_")
    return s or "q"


def trim_whitespace(img: Image.Image, margin: int = WHITE_MARGIN) -> Image.Image:
    rgb = img.convert("RGB")
    bg = Image.new("RGB", rgb.size, (255, 255, 255))
    diff = ImageChops.difference(rgb, bg)
    # Threshold faint scanner gray noise
    diff = diff.point(lambda p: 255 if p > 28 else 0)
    bbox = diff.getbbox()
    if not bbox:
        return rgb
    left = max(0, bbox[0] - margin)
    top = max(0, bbox[1] - margin)
    right = min(rgb.width, bbox[2] + margin)
    bottom = min(rgb.height, bbox[3] + margin)
    # Avoid collapsing tiny diagrams too aggressively
    if (right - left) < 40 or (bottom - top) < 40:
        return rgb
    return rgb.crop((left, top, right, bottom))


def resolve_source_image(crop: dict) -> Path:
    if crop.get("imageFile"):
        return PAGES_DIR / "standalone" / crop["imageFile"]
    doc_id = crop.get("docId", "")
    if doc_id == "standalone":
        name = crop.get("fileName") or crop.get("imageFile") or ""
        return PAGES_DIR / "standalone" / name
    page = int(crop["page"])
    return PAGES_DIR / doc_id / f"p{page:02d}.jpg"


def main():
    FIGURES_OUT.mkdir(parents=True, exist_ok=True)
    batch_files = sorted(BATCHES_DIR.glob("*.json"))
    if not batch_files:
        print("No batch JSON files found in pipeline/batches/")
        return

    total_crops = 0
    missing = []
    manifest_rows = []

    for bf in batch_files:
        items = json.loads(bf.read_text(encoding="utf-8"))
        for idx_item, q in enumerate(items, start=1):
            crops = q.get("figureCrops") or []
            if not crops:
                continue
            exam_id = slugify(q.get("examId", "misc"))
            q_slug = slugify(f"{q.get('qOrder', idx_item)}_{q.get('qLabel', '')}")
            out_dir = FIGURES_OUT / exam_id
            out_dir.mkdir(parents=True, exist_ok=True)

            for c_idx, crop in enumerate(crops, start=1):
                src = resolve_source_image(crop)
                if not src.exists():
                    missing.append((bf.name, q.get("examId"), q.get("qLabel"), str(src)))
                    continue

                bbox = crop.get("bbox")
                if not bbox or len(bbox) != 4:
                    missing.append((bf.name, q.get("examId"), q.get("qLabel"), f"invalid bbox: {bbox}"))
                    continue

                x1, y1, x2, y2 = [float(v) for v in bbox]
                # Clamp & pad in normalized 0..1000 space
                nx1 = max(0.0, min(1000.0, x1 - PAD_NORM)) / 1000.0
                ny1 = max(0.0, min(1000.0, y1 - PAD_NORM)) / 1000.0
                nx2 = max(0.0, min(1000.0, x2 + PAD_NORM)) / 1000.0
                ny2 = max(0.0, min(1000.0, y2 + PAD_NORM)) / 1000.0

                with Image.open(src) as im:
                    im = im.convert("RGB")
                    w, h = im.size
                    px1 = int(round(nx1 * w))
                    py1 = int(round(ny1 * h))
                    px2 = int(round(nx2 * w))
                    py2 = int(round(ny2 * h))
                    if px2 <= px1 + 10 or py2 <= py1 + 10:
                        missing.append((bf.name, q.get("examId"), q.get("qLabel"), f"degenerate bbox: {bbox}"))
                        continue
                    cropped = im.crop((px1, py1, px2, py2))
                    cropped = trim_whitespace(cropped, margin=WHITE_MARGIN)

                    # Resize overly huge crops to keep web bundle snappy
                    max_w = 1200
                    if cropped.width > max_w:
                        ratio = max_w / cropped.width
                        cropped = cropped.resize((max_w, int(cropped.height * ratio)), Image.Resampling.LANCZOS)

                    target_tag = "sol" if crop.get("target") == "solution" else "stem"
                    out_name = f"{q_slug}_{target_tag}_{c_idx}.webp"
                    out_path = out_dir / out_name
                    cropped.save(out_path, format="WEBP", quality=88, method=6)
                    rel_fig = f"figures/{exam_id}/{out_name}"
                    manifest_rows.append({
                        "batch": bf.name,
                        "examId": q.get("examId"),
                        "qLabel": q.get("qLabel"),
                        "target": crop.get("target", "stem"),
                        "relPath": rel_fig,
                        "width": cropped.width,
                        "height": cropped.height,
                        "sizeBytes": out_path.stat().st_size,
                        "source": src.name,
                        "bbox": bbox,
                    })
                    total_crops += 1

    (PIPELINE_DIR / "figures_manifest.json").write_text(
        json.dumps({"total": total_crops, "missing": missing, "figures": manifest_rows}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"Cropped {total_crops} figures into {FIGURES_OUT}")
    if missing:
        print(f"WARNING: {len(missing)} missing/invalid crops:")
        for m in missing:
            print("  -", m)


if __name__ == "__main__":
    main()
