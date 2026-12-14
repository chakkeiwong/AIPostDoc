#!/usr/bin/env python3
"""Generate D20 isolated investment-shock OccBin files."""

from __future__ import annotations

import hashlib
from pathlib import Path


RUN_DIR = Path(__file__).resolve().parent
PKG_DIR = RUN_DIR.parent
FOUNDATION_DIR = PKG_DIR.parent
D19_RUN = FOUNDATION_DIR / "bgs_d19_all_eight_occbin_interaction_ladder_l64_hotspot_2026_06_18" / "run"

CANDIDATES = [
    "cand_l64a_l68a_eq8a",
    "cand_l64a_l68a_eq8b",
    "cand_l64a_l68b_eq8a",
    "cand_l64a_l68b_eq8b",
    "cand_l64b_l68a_eq8a",
    "cand_l64b_l68a_eq8b",
    "cand_l64b_l68b_eq8a",
    "cand_l64b_l68b_eq8b",
]

SHOCKS = {
    "p025": 0.25,
    "m025": -0.25,
}

TAIL_MARKER = "// Measurement witness rows from BGS YAML lines 146-157 are intentionally comments here."
BASE_COMMAND_TAIL = "resid(1);\nsteady;\ncheck;\nmodel_diagnostics;"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def adapt_base(text: str, candidate: str, shock_label: str, shock: float) -> str:
    if TAIL_MARKER not in text:
        raise ValueError(f"tail marker not found for {candidate}")
    if BASE_COMMAND_TAIL not in text:
        raise ValueError(f"base command tail not found for {candidate}")
    body = text.split(BASE_COMMAND_TAIL, 1)[0].rstrip()
    body = body.replace(
        "[name='NRP-026 notional monetary policy rule OBC_ZLB_NO_RUN_GUARD YAML-L139']",
        "[name='NRP-026 notional monetary policy rule OBC_ZLB_ADAPTER_D20 YAML-L139']",
    )
    body = body.replace(
        "[name='NRP-028 constrained rate placeholder OBC_ZLB_NO_RUN_GUARD YAML-L143-L144']\n  r = rn;",
        "[name='NRP-028 constrained rate OBC_ZLB_ADAPTER_D20 YAML-L143-L144 BGS-C80', relax = 'ZLB']\n  r = rn;\n\n"
        "  [name='NRP-028 constrained rate OBC_ZLB_ADAPTER_D20 YAML-L143-L144 BGS-C80', bind = 'ZLB']\n  r = x_bar;",
    )
    if "relax = 'ZLB'" not in body or "bind = 'ZLB'" not in body:
        raise ValueError(f"OccBin bind/relax adapter transfer failed for {candidate}")
    body = body.replace(
        f"end;\n\n{TAIL_MARKER}",
        f"end;\n\noccbin_constraints;\n  name 'ZLB'; bind rn < x_bar; relax rn >= x_bar;\nend;\n\n{TAIL_MARKER}",
        1,
    )
    if "occbin_constraints;" not in body:
        raise ValueError(f"OccBin constraints insertion failed for {candidate}")
    tail = f"""

// D20 isolated OccBin EQ8 investment-shock discriminator.
// Diagnostic shock only; no policy IRF, branch truth, or BGS correctness claim.
steady;

shocks(surprise);
  var e_i;
  periods 1, 2;
  values {shock:.12g}, 0;
end;

occbin_setup;
occbin_solver(simul_periods=32, simul_check_ahead_periods=32);
"""
    return body + tail


def main() -> None:
    hash_rows = ["candidate\tbase_file\tsha256"]
    for candidate in CANDIDATES:
        source = D19_RUN / f"{candidate}_base.mod"
        target_base = RUN_DIR / f"{candidate}_base.mod"
        text = source.read_text(encoding="utf-8")
        target_base.write_text(text, encoding="utf-8")
        hash_rows.append(f"{candidate}\t{target_base.name}\t{sha256(target_base)}")
        for shock_label, shock in SHOCKS.items():
            target = RUN_DIR / f"{candidate}_d20_{shock_label}.mod"
            target.write_text(adapt_base(text, candidate, shock_label, shock), encoding="utf-8")
    (PKG_DIR / "candidate_hash_manifest.tsv").write_text("\n".join(hash_rows) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
