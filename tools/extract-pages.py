#!/usr/bin/env python3.11
"""
extract-pages.py — batch PDF page extraction for the Bonaventure project.

Wraps the `pdftoppm` command-line tool (from Poppler) to extract one PNG per
printed page of a volume's PDF into `raw/vision/<volume>/p-NNN.png`. The
output directory is keyed off the *printed* page number, not the PDF page
index, so that callers can pass natural citations like "pp. 32–34" without
having to compute the PDF offset each time.

Design:

- Each volume has its own printed-page → PDF-page offset. Vol I pt 1:
  PDF page = printed page + 102. Offsets are configured below.
- The script is idempotent: it skips any page whose output file already
  exists. This lets you extract Dist. 1 on one run, Dist. 2 on another,
  and never re-OCR the overlapping pages.
- `pdftoppm` is invoked once per invocation, with a `-f N -l M` range and
  `-r <resolution>` dpi. Default is 200 dpi, which is a good balance
  between image clarity and file size (typical Vol I PDF page at 200 dpi
  is ~600 kB PNG).
- Prints a summary at the end: extracted vs. skipped vs. errored.

This script deliberately does NOT do any OCR. It just produces page images.
Vision OCR of the images is a separate step (currently done by me reading
the images directly via the Read tool; could be upgraded later to a vision
API backend without changing this script).

Usage:
    # Extract pp. 32–45 (printed page range) of Vol I:
    python3.11 tools/extract-pages.py --volume vol1 --pages 32-45

    # Force re-extraction even if files exist:
    python3.11 tools/extract-pages.py --volume vol1 --pages 32-45 --force

    # Extract a single page:
    python3.11 tools/extract-pages.py --volume vol1 --pages 32

    # Override the resolution (default 200 dpi):
    python3.11 tools/extract-pages.py --volume vol1 --pages 32-45 --dpi 300

Exit codes:
    0 — success (all requested pages were extracted or skipped as already-done)
    1 — one or more errors (pdftoppm failed, missing PDF, invalid range, etc.)
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path


# ----------------------------------------------------------------------------
# Volume configuration
# ----------------------------------------------------------------------------

@dataclass
class VolumeConfig:
    """
    Per-volume PDF location and the offset between printed-page numbers and
    PDF page indices. `printed_to_pdf(n)` returns the PDF page that contains
    printed page N.
    """
    name: str
    pdf_path: Path
    # offset = pdf_page - printed_page
    pdf_offset: int
    # Valid printed-page range for the PDF (inclusive).
    printed_min: int
    printed_max: int
    description: str = ""
    # Optional step changes in the offset, for a volume with unnumbered leaves
    # inserted mid-book: ((first_printed_page, offset_from_there_on), ...),
    # ascending. Pages below the first entry use `pdf_offset`.
    offset_steps: tuple = ()

    def printed_to_pdf(self, printed: int) -> int:
        offset = self.pdf_offset
        for first_printed, step_offset in self.offset_steps:
            if printed >= first_printed:
                offset = step_offset
        return printed + offset


# The repo root is the parent of the tools/ directory containing this file.
REPO_ROOT = Path(__file__).resolve().parent.parent

VOLUMES: dict[str, VolumeConfig] = {
    "vol1": VolumeConfig(
        name="vol1",
        pdf_path=REPO_ROOT / "raw" / "doctorisseraphic11bona.pdf",
        pdf_offset=102,          # PDF page = printed page + 102
        printed_min=1,
        printed_max=632,
        description="Opera Omnia, Tomus I pt 1 — Commentarius in I Librum Sententiarum (pp.1–~410)",
    ),
    "vol1-pt2": VolumeConfig(
        name="vol1-pt2",
        pdf_path=REPO_ROOT / "raw" / "doctorisseraphic12bona.pdf",
        pdf_offset=-410,         # PDF page = printed page − 410
        printed_min=411,
        printed_max=872,
        description="Opera Omnia, Tomus I pt 2 — Commentarius in I Librum Sententiarum (pp.~411–872)",
    ),
    "vol2": VolumeConfig(
        name="vol2",
        pdf_path=REPO_ROOT / "raw" / "doctorisseraphic02bona.pdf",
        pdf_offset=22,           # PDF page = printed page + 22 (verified 2026-05-13)
        # printed_min was 11 until 2026-08-20 — i.e. the tool could not reach the
        # Praelocutio, the littera or the capitula, because 11 is where the corpus's
        # FIRST CHUNK starts, not where the book starts. Same defect class as the
        # proemia gap itself: a configured floor standing in for a fact about the text.
        printed_min=1,
        printed_max=1030,
        description="Opera Omnia, Tomus II — Commentarius in II Librum Sententiarum",
    ),
    "vol3": VolumeConfig(
        name="vol3",
        pdf_path=REPO_ROOT / "raw" / "doctorisseraphic03bona.pdf",
        pdf_offset=22,           # PDF page = printed page + 22 (verified 2026-06-02: printed p.13/167/223 → PDF 35/189/245; PDF=936pp, 936 formfeeds)
        printed_min=1,
        printed_max=914,
        description="Opera Omnia, Tomus III — Commentarius in III Librum Sententiarum (40 dist., body pp.~6–905)",
    ),
    "vol4": VolumeConfig(
        name="vol4",
        pdf_path=REPO_ROOT / "raw" / "doctorisseraphic04bona.pdf",
        pdf_offset=20,           # PDF page = printed page + 20 (verified 2026-06-16: printed p.18→PDF 38, printed p.49→PDF 69; PDF=1094pp, two-column)
        printed_min=1,
        printed_max=1074,
        description="Opera Omnia, Tomus IV — Commentarius in IV Librum Sententiarum (50 dist., two-column)",
    ),
    "vol5": VolumeConfig(
        name="vol5",
        pdf_path=REPO_ROOT / "raw" / "doctorisseraphic05bona.pdf",
        pdf_offset=76,           # PDF page = printed page + 76 (verified 2026-07-28 at printed 174/176/201/320/507/530; PDF=690pp, two-column)
        printed_min=1,
        printed_max=582,
        description="Opera Omnia, Tomus V — Opuscula theologica (Breviloquium, Itinerarium, QD, Collationes; two-column, body pp.3–~579)",
    ),
    "vol6": VolumeConfig(
        name="vol6",
        pdf_path=REPO_ROOT / "raw" / "doctorisseraphic06bona.pdf",
        pdf_offset=42,           # PDF page = printed page + 42 (verified 2026-09-19 at printed 19/78/98/138/178/218/298/318/378/418/478/538/578/598; PDF=688pp, two-column; ⚠ worn-5-reads-as-3 in the raw folios, e.g. "38" is p.58 and "238" is p.258)
        printed_min=1,
        printed_max=634,
        description="Opera Omnia, Tomus VI — Commentarii in Sacram Scripturam I (Ecclesiastes, Sapientia, Ioannes, Collationes in Ioannem; two-column, body pp.3–634)",
    ),
    "vol7": VolumeConfig(
        name="vol7",
        pdf_path=REPO_ROOT / "raw" / "doctorisseraphic07bona.pdf",
        pdf_offset=26,           # PDF page = printed page + 26 (verified 2026-11-14 on the running-head folios of every 25th leaf, printed 24–604, and at the boundary leaves 3/11/604/607/652/655/657/858; PDF=892pp, two-column)
        printed_min=1,
        printed_max=858,         # body ends p. 655; p. 657 volume index; pp. 659–857 Index rerum for Tomes VI + VII; p. 858 Corrigenda et addenda (incl. six for Tome VI)
        description="Opera Omnia, Tomus VII — Commentarius in Evangelium S. Lucae (pp. 3–604) + Appendix: Expositio Threnorum (607–651), Expositio Orationis Dominicae (652–655); two-column",
    ),
    "vol8": VolumeConfig(
        name="vol8",
        pdf_path=REPO_ROOT / "raw" / "doctorisseraphic08bona.pdf",
        pdf_offset=130,          # PDF page = printed page + 130 for printed 1–68 (PDF=898pp, two-column, 300 dpi native)
        offset_steps=((69, 132),),  # ⚠ TWO-VALUED: an unnumbered plate leaf (the Lignum vitae tree, PDF 199, blank verso PDF 200) stands between printed 68 and 69, so printed 69+ = +132. Text-layer folios 2026-11-25; see manual-review/vol8-pilot-setup.md for the plate checks.
        printed_min=1,
        printed_max=758,         # body ends p. 678; pp. 679–750 Index alphabeticus; pp. 751–757 Index generalis; p. 758 Corrigenda et addenda
        description="Opera Omnia, Tomus VIII — Opuscula mystica (I–X, pp. 3–229) + Opuscula ad Ordinem spectantia (XI–XXIV, pp. 233–579) + Appendix of seven dubia (pp. 583–678); two-column",
    ),
    "vol9": VolumeConfig(
        name="vol9",
        pdf_path=REPO_ROOT / "raw" / "doctorisseraphic09bona.pdf",
        pdf_offset=28,           # PDF page = printed page + 28 (= archive leaf + 1). PDF=790pp. Folios agree on 373 text-layer pages, every 50-page band 10-744. ⚠ MRC PDF: its bitonal text mask breaks strokes. Read the plate with tools/fetch-leaves.py, not from here.
        printed_min=1,
        printed_max=746,         # body ends p. 731; pp. 733–746 Index sermonum
        description="Opera Omnia, Tomus IX — Sermones de tempore, de sanctis, de B. Virgine Maria, de diversis (pp. 3–731); two-column",
    ),
}


# ----------------------------------------------------------------------------
# Page-range parsing
# ----------------------------------------------------------------------------

def parse_range(spec: str) -> list[int]:
    """
    Parse a page-range spec. Supports single pages and hyphen-separated
    ranges; multiple comma-separated segments are allowed.

    Examples:
        "32"          → [32]
        "32-34"       → [32, 33, 34]
        "32,35-37"    → [32, 35, 36, 37]
    """
    pages: list[int] = []
    for segment in spec.split(","):
        segment = segment.strip()
        if not segment:
            continue
        if "-" in segment:
            lo, hi = segment.split("-", 1)
            try:
                lo_i, hi_i = int(lo), int(hi)
            except ValueError as e:
                raise ValueError(f"invalid range '{segment}'") from e
            if hi_i < lo_i:
                raise ValueError(f"range endpoints reversed: '{segment}'")
            pages.extend(range(lo_i, hi_i + 1))
        else:
            try:
                pages.append(int(segment))
            except ValueError as e:
                raise ValueError(f"invalid page '{segment}'") from e
    # Dedupe while preserving order.
    seen: set[int] = set()
    ordered: list[int] = []
    for p in pages:
        if p not in seen:
            seen.add(p)
            ordered.append(p)
    return ordered


# ----------------------------------------------------------------------------
# Extraction
# ----------------------------------------------------------------------------

# The Anthropic API rejects any single image whose base64 payload exceeds
# 5 MB (the messages.N.content.M: 400 error). base64 inflates the on-disk
# size ~1.37x, so a PNG larger than this threshold cannot be Read directly —
# it must be cropped first (tools/colcrop.py) before sending to the model.
MAX_SAFE_BYTES = 3_600_000  # ~4.9 MB once base64-encoded


@dataclass
class Result:
    extracted: list[int]
    skipped: list[int]
    # (printed_page, why) for files that exist but NOT at the requested dpi.
    stale: list[tuple[int, str]]
    errored: list[tuple[int, str]]
    # (printed_page, size_bytes) for files too large to Read without cropping.
    oversized: list[tuple[int, int]]


def _png_dpi(path: Path):
    """The dpi a PNG was rendered at, from its own pHYs chunk, or None."""
    try:
        from PIL import Image

        with Image.open(path) as im:
            d = im.info.get("dpi")
        return round(float(d[0])) if d else None
    except Exception:
        return None


def output_path(volume: str, printed: int) -> Path:
    return REPO_ROOT / "raw" / "vision" / volume / f"p-{printed:03d}.png"


def extract_one(
    config: VolumeConfig,
    printed: int,
    dpi: int,
    force: bool,
) -> tuple[str, str | None]:
    """
    Extract a single printed page. Returns (status, error_message).
    status ∈ {"extracted", "skipped", "error"}.
    """
    if printed < config.printed_min or printed > config.printed_max:
        return (
            "error",
            f"page {printed} out of range [{config.printed_min}, {config.printed_max}]",
        )

    out_path = output_path(config.name, printed)
    if out_path.exists() and not force:
        # ⛔⛔ A SKIP USED TO IGNORE THE DPI THE EXISTING FILE WAS MADE AT, and
        # that is a silent wrong-resolution read waiting to happen: at
        # `bon-praec-c6` (Vol V) pp. 526-529 had been pulled once at the default
        # dpi, a later `--dpi 450` request skipped all four as "already
        # existed", and two leaves were partially transcribed at 1143x1699
        # before the mismatch was caught by hand. pdftoppm writes the real dpi
        # into the PNG's pHYs chunk, so the test is exact and costs one open().
        actual = _png_dpi(out_path)
        if actual is None:
            return ("stale", "exists but its dpi could not be read — "
                             "re-extract with --force to be sure")
        if abs(actual - dpi) > 1:
            return ("stale", "exists at %d dpi, %d requested" % (actual, dpi))
        return ("skipped", None)

    out_path.parent.mkdir(parents=True, exist_ok=True)

    pdf_page = config.printed_to_pdf(printed)
    # pdftoppm's -f / -l are 1-indexed; it writes to <prefix>-<page>.png.
    # We use a temporary prefix, then rename the single output file so the
    # final name uses the *printed* page number, not the PDF page number.
    tmp_prefix = out_path.parent / f".tmp-{printed:03d}"
    cmd = [
        "pdftoppm",
        "-png",
        "-r", str(dpi),
        "-f", str(pdf_page),
        "-l", str(pdf_page),
        str(config.pdf_path),
        str(tmp_prefix),
    ]
    try:
        subprocess.run(cmd, check=True, capture_output=True)
    except subprocess.CalledProcessError as e:
        return ("error", f"pdftoppm exited {e.returncode}: {e.stderr.decode(errors='replace').strip()}")
    except FileNotFoundError:
        return ("error", "pdftoppm not found on PATH (brew install poppler)")

    # pdftoppm names files as <prefix>-<NNNNNN>.png where NNNNNN is zero-
    # padded to the width of the page count. Find the one file we just made.
    candidates = sorted(tmp_prefix.parent.glob(f"{tmp_prefix.name}-*.png"))
    if not candidates:
        return ("error", f"pdftoppm produced no output for pdf page {pdf_page}")
    if len(candidates) > 1:
        return ("error", f"pdftoppm produced multiple outputs: {[c.name for c in candidates]}")
    candidates[0].replace(out_path)
    return ("extracted", None)


def extract_pages(
    volume: str,
    pages: list[int],
    dpi: int = 200,
    force: bool = False,
) -> Result:
    if volume not in VOLUMES:
        raise ValueError(
            f"unknown volume '{volume}'; known: {sorted(VOLUMES.keys())}"
        )
    config = VOLUMES[volume]
    if not config.pdf_path.exists():
        raise FileNotFoundError(f"PDF not found at {config.pdf_path}")

    result = Result(extracted=[], skipped=[], errored=[], oversized=[], stale=[])
    for printed in pages:
        status, err = extract_one(config, printed, dpi, force)
        if status == "extracted":
            result.extracted.append(printed)
            size = output_path(volume, printed).stat().st_size
            if size > MAX_SAFE_BYTES:
                result.oversized.append((printed, size))
        elif status == "skipped":
            result.skipped.append(printed)
        elif status == "stale":
            result.stale.append((printed, err or ""))
        else:
            result.errored.append((printed, err or "unknown error"))
    return result


# ----------------------------------------------------------------------------
# CLI
# ----------------------------------------------------------------------------

def main() -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Extract one PNG per printed page of a Bonaventure volume "
            "into raw/vision/<volume>/p-NNN.png. Idempotent: skips pages "
            "whose output files already exist."
        )
    )
    parser.add_argument(
        "--volume", "-V", required=True, choices=sorted(VOLUMES.keys()),
        help="Which volume to extract from",
    )
    parser.add_argument(
        "--pages", "-p", required=True,
        help="Page range to extract, e.g. '32-45' or '32,35-37' (printed page numbers)",
    )
    parser.add_argument(
        "--dpi", type=int, default=200,
        help="Resolution in dpi (default: 200)",
    )
    parser.add_argument(
        "--force", "-f", action="store_true",
        help="Re-extract pages even if their output files already exist",
    )
    args = parser.parse_args()

    if not shutil.which("pdftoppm"):
        print("error: pdftoppm not found on PATH. Install poppler:", file=sys.stderr)
        print("  brew install poppler", file=sys.stderr)
        return 1

    try:
        pages = parse_range(args.pages)
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1

    try:
        result = extract_pages(args.volume, pages, dpi=args.dpi, force=args.force)
    except (ValueError, FileNotFoundError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1

    print(f"Volume: {args.volume} ({VOLUMES[args.volume].description})")
    print(f"Requested: {len(pages)} pages ({args.pages})")
    print(f"Extracted: {len(result.extracted)}")
    print(f"Skipped:   {len(result.skipped)} (already existed, at the requested dpi)")
    if result.stale:
        print(
            f"⛔ STALE: {len(result.stale)} page(s) exist at a DIFFERENT dpi and were "
            "NOT re-extracted. Do not read them as if they were the requested plate."
        )
        for printed, why in result.stale:
            print(f"  p. {printed}: {why}")
        print(f"      re-extract: python3.11 tools/extract-pages.py --volume "
              f"{args.volume} --pages <range> --dpi {args.dpi} --force")
    if result.oversized:
        print(
            f"⚠ Oversized: {len(result.oversized)} page(s) exceed ~{MAX_SAFE_BYTES // 1_000_000} MB — "
            "too large to Read directly (Anthropic API caps images at 5 MB base64)."
        )
        for printed, size in result.oversized:
            print(f"  p. {printed}: {size / 1_048_576:.1f} MB — crop before reading, e.g.")
            print(f"      python3.11 tools/colcrop.py {args.volume} {printed}")
    if result.errored:
        print(f"Errored:   {len(result.errored)}")
        for printed, err in result.errored:
            print(f"  p. {printed}: {err}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
