#!/usr/bin/env python3
"""Rendered official-figure comparison for BGS D268.

The metrics in this script are explanatory only. They are deliberately coarse
because the official RES PDF is grayscale and journal-rendered, while the
regenerated artifacts are local author-path plots with different color/style
choices. The scientific status is recorded explicitly in the TSV rows.
"""

from __future__ import annotations

import csv
import hashlib
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageOps


def find_repo_root(start: Path) -> Path:
    for parent in [start, *start.parents]:
        if (parent / ".git").exists() and (parent / "docs").exists():
            return parent
    raise RuntimeError(f"could not find repo root from {start}")


ROOT = find_repo_root(Path(__file__).resolve())
PKG = Path(__file__).resolve().parents[1]
OFFICIAL_DIR = PKG / "official_pages"
SHEETS = PKG / "comparison_sheets"
RUN = PKG / "run"

D266 = (
    ROOT
    / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/"
    / "bgs_d266_published_results_graph_table_replication_dossier_2026_06_30/generated_figures"
)
D267 = (
    ROOT
    / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/"
    / "bgs_d267_main_paper_irf_and_sampler_closure_2026_07_01/generated_figures"
)


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT))


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def crop_figure1() -> Path:
    """Crop the Figure 1 plot region from the official rendered page.

    Figure 1 is not exposed by pdfimages as a separate image object in the RES
    PDF, so this is a stable crop from the 180-dpi page render.
    """

    src = OFFICIAL_DIR / "official_main_page-08.png"
    out = OFFICIAL_DIR / "official_figure1_page_crop.png"
    im = Image.open(src).convert("RGB")
    # Page render is 1530 x 1980. This box covers the title and plotted object,
    # while excluding Table 1 below.
    box = (285, 175, 1265, 790)
    im.crop(box).save(out)
    return out


def to_gray_content(im: Image.Image, size: tuple[int, int] = (800, 600)) -> Image.Image:
    gray = ImageOps.grayscale(im)
    gray = ImageOps.autocontrast(gray)
    gray = ImageOps.contain(gray, size, method=Image.Resampling.LANCZOS)
    canvas = Image.new("L", size, 255)
    x = (size[0] - gray.width) // 2
    y = (size[1] - gray.height) // 2
    canvas.paste(gray, (x, y))
    return canvas


def image_distance(a: Path, b: Path) -> tuple[float, float]:
    """Return mean absolute difference and normalized RMS in [0, 1]."""

    ai = to_gray_content(Image.open(a))
    bi = to_gray_content(Image.open(b))
    diff = ImageChops.difference(ai, bi)
    hist = diff.histogram()
    n = ai.width * ai.height
    mad = sum(i * count for i, count in enumerate(hist) for _ in [0]) / (255.0 * n)
    rms = (sum((i * i) * count for i, count in enumerate(hist)) / n) ** 0.5 / 255.0
    return mad, rms


def labeled_panel(path: Path, label: str, width: int = 900) -> Image.Image:
    im = Image.open(path).convert("RGB")
    ratio = width / im.width
    height = max(1, int(im.height * ratio))
    im = im.resize((width, height), Image.Resampling.LANCZOS)
    label_h = 54
    panel = Image.new("RGB", (width, height + label_h), "white")
    panel.paste(im, (0, label_h))
    draw = ImageDraw.Draw(panel)
    draw.rectangle((0, 0, width - 1, label_h - 1), outline=(0, 0, 0), width=2)
    draw.text((14, 16), label, fill=(0, 0, 0))
    return panel


def make_sheet(fig: str, official: Path, generated: Path) -> Path:
    left = labeled_panel(official, f"{fig}: official RES rendered object")
    right = labeled_panel(generated, f"{fig}: regenerated author-path artifact")
    h = max(left.height, right.height)
    sheet = Image.new("RGB", (left.width + right.width + 30, h), "white")
    sheet.paste(left, (0, 0))
    sheet.paste(right, (left.width + 30, 0))
    stem = fig.lower().replace(" ", "")
    out = SHEETS / f"{stem}_official_vs_generated_side_by_side.png"
    sheet.save(out)
    return out


def main() -> None:
    SHEETS.mkdir(parents=True, exist_ok=True)
    RUN.mkdir(parents=True, exist_ok=True)
    fig1 = crop_figure1()

    rows = [
        {
            "figure": "Figure 1",
            "official_page": "RES main paper page 1035, rendered page 8",
            "official_artifact": fig1,
            "generated_artifact": D266 / "figure1_author_path_balance_sheet.png",
            "official_object_type": "page_crop_because_pdfimages_does_not_expose_figure1_as_separate_image",
            "comparison_status": "same_balance_sheet_object_visually_replayed_not_exact_journal_render",
            "claim_status": "object_level_author_path_replay",
            "nonclaim": "not_raw_FRED_reconstruction_not_exact_grayscale_visual_identity",
        },
        {
            "figure": "Figure 2",
            "official_page": "RES main paper page 1037, rendered page 10",
            "official_artifact": OFFICIAL_DIR / "official_embedded_fig-000.jpg",
            "generated_artifact": D266 / "figure2_author_path_counterfactuals.png",
            "official_object_type": "embedded_official_pdf_image",
            "comparison_status": "same_six_panel_counterfactual_object_visually_replayed_not_exact_color_or_style_render",
            "claim_status": "author_path_graph_replay",
            "nonclaim": "not_exact_obc_validation_not_independent_dynare_validation",
        },
        {
            "figure": "Figure 3",
            "official_page": "RES main paper page 1038, rendered page 11",
            "official_artifact": OFFICIAL_DIR / "official_embedded_fig-001.jpg",
            "generated_artifact": D266 / "figure3_author_path_counterfactuals.png",
            "official_object_type": "embedded_official_pdf_image",
            "comparison_status": "same_six_panel_counterfactual_object_visually_replayed_not_exact_color_or_style_render",
            "claim_status": "author_path_graph_replay",
            "nonclaim": "not_exact_obc_validation_not_independent_dynare_validation",
        },
        {
            "figure": "Figure 4",
            "official_page": "RES main paper page 1039, rendered page 12",
            "official_artifact": OFFICIAL_DIR / "official_embedded_fig-002.jpg",
            "generated_artifact": D267 / "figure4_author_path_irfs_prior_qek.png",
            "official_object_type": "embedded_official_pdf_image",
            "comparison_status": "bounded_same_panel_irf_object_generated_but_not_exact_sampler_backed_render",
            "claim_status": "partial_author_path_irf_diagnostic",
            "nonclaim": "not_2000_prior_2000_posterior_sampler_backed_reproduction_not_visual_identity",
        },
        {
            "figure": "Figure 5",
            "official_page": "RES main paper page 1041, rendered page 14",
            "official_artifact": OFFICIAL_DIR / "official_embedded_fig-003.jpg",
            "generated_artifact": D267 / "figure5_author_path_sigma_c_irf.png",
            "official_object_type": "embedded_official_pdf_image",
            "comparison_status": "bounded_same_three_panel_sigma_c_irf_object_generated_but_not_exact_sampler_backed_render",
            "claim_status": "partial_author_path_irf_diagnostic",
            "nonclaim": "not_2000_draw_sampler_backed_reproduction_not_visual_identity",
        },
    ]

    for row in rows:
        official = Path(row["official_artifact"])
        generated = Path(row["generated_artifact"])
        mad, rms = image_distance(official, generated)
        sheet = make_sheet(row["figure"], official, generated)
        row["official_artifact"] = rel(official)
        row["generated_artifact"] = rel(generated)
        row["comparison_sheet"] = rel(sheet)
        row["coarse_gray_mad"] = f"{mad:.4f}"
        row["coarse_gray_rms"] = f"{rms:.4f}"
        row["official_sha256"] = sha256(official)
        row["generated_sha256"] = sha256(generated)

    out = RUN / "d268_rendered_figure_comparison_status.tsv"
    fields = [
        "figure",
        "official_page",
        "official_object_type",
        "official_artifact",
        "generated_artifact",
        "comparison_sheet",
        "coarse_gray_mad",
        "coarse_gray_rms",
        "comparison_status",
        "claim_status",
        "nonclaim",
        "official_sha256",
        "generated_sha256",
    ]
    with out.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)

    manifest = RUN / "d268_artifact_manifest.tsv"
    with manifest.open("w", newline="") as f:
        writer = csv.writer(f, delimiter="\t")
        writer.writerow(["path", "exists", "bytes", "sha256"])
        for path in sorted(PKG.rglob("*")):
            if path.is_file():
                if path == manifest:
                    continue
                writer.writerow([rel(path), path.exists(), path.stat().st_size, sha256(path)])

    print(f"wrote {rel(out)}")
    print(f"wrote {rel(manifest)}")


if __name__ == "__main__":
    main()
