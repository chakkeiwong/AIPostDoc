#!/usr/bin/env python3
"""Generate a D35 activated endogenous QE feedback OccBin probe."""

from __future__ import annotations

import hashlib
from pathlib import Path


RUN_DIR = Path(__file__).resolve().parent
PKG_DIR = RUN_DIR.parent
FOUNDATION_DIR = PKG_DIR.parent
D21_RUN = FOUNDATION_DIR / "bgs_d21_targeted_lambdak_qe_cbl_mechanism_diagnostic_2026_06_18" / "run"

CANDIDATE = "cand_l64a_l68a_eq8a"
SCENARIO = "activated_phi05_m175"
SOURCE = D21_RUN / f"{CANDIDATE}_base.mod"
TARGET_BASE = RUN_DIR / f"{CANDIDATE}_base.mod"
TARGET = RUN_DIR / "d35_act_m175.mod"

TAIL_MARKER = "// Measurement witness rows from BGS YAML lines 146-157 are intentionally comments here."
BASE_COMMAND_TAIL = "resid(1);\nsteady;\ncheck;\nmodel_diagnostics;"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def adapt_base(text: str) -> str:
    if TAIL_MARKER not in text:
        raise ValueError("tail marker not found")
    if BASE_COMMAND_TAIL not in text:
        raise ValueError("base command tail not found")

    body = text.split(BASE_COMMAND_TAIL, 1)[0].rstrip()
    body = body.replace("phi_qeb = 0;", "phi_qeb = 0.5; // D35 diagnostic activation, not benchmark default")
    body = body.replace("phi_qek = 0;", "phi_qek = 0.5; // D35 diagnostic activation, not benchmark default")
    body = body.replace(
        "[name='NRP-026 notional monetary policy rule OBC_ZLB_NO_RUN_GUARD YAML-L139']",
        "[name='NRP-026 notional monetary policy rule OBC_ZLB_ADAPTER_D35_ACTIVATED_QE YAML-L139']",
    )
    body = body.replace(
        "[name='NRP-028 constrained rate placeholder OBC_ZLB_NO_RUN_GUARD YAML-L143-L144']\n  r = rn;",
        "[name='NRP-028 constrained rate OBC_ZLB_ADAPTER_D35_ACTIVATED_QE YAML-L143-L144 BGS-C80', relax = 'ZLB']\n"
        "  r = rn;\n\n"
        "  [name='NRP-028 constrained rate OBC_ZLB_ADAPTER_D35_ACTIVATED_QE YAML-L143-L144 BGS-C80', bind = 'ZLB']\n"
        "  r = x_bar;",
    )
    if "relax = 'ZLB'" not in body or "bind = 'ZLB'" not in body:
        raise ValueError("OccBin bind/relax adapter transfer failed")
    body = body.replace(
        f"end;\n\n{TAIL_MARKER}",
        f"end;\n\noccbin_constraints;\n  name 'ZLB'; bind rn < x_bar; relax rn >= x_bar;\nend;\n\n{TAIL_MARKER}",
        1,
    )
    if "occbin_constraints;" not in body:
        raise ValueError("OccBin constraints insertion failed")

    tail = """

// D35 activated endogenous QE feedback diagnostic.
// Non-benchmark scenario: phi_qeb = phi_qek = 0.5 in this copy only.
// Diagnostic shock only; no benchmark validation, pydsge validation, posterior
// counterfactual claim, QE transmission claim, branch truth, or final BGS model.
steady;

shocks(surprise);
  var e_r;
  periods 1, 2;
  values -1.75, 0;
end;

occbin_setup;
occbin_solver(simul_periods=32, simul_check_ahead_periods=32);
"""
    return body + tail


def main() -> None:
    text = SOURCE.read_text(encoding="utf-8")
    TARGET_BASE.write_text(text, encoding="utf-8")
    TARGET.write_text(adapt_base(text), encoding="utf-8")
    manifest = [
        "artifact\tpath\tsha256",
        f"source\t{SOURCE}\t{sha256(SOURCE)}",
        f"target_base\t{TARGET_BASE.name}\t{sha256(TARGET_BASE)}",
        f"activated_probe\t{TARGET.name}\t{sha256(TARGET)}",
    ]
    (PKG_DIR / "candidate_hash_manifest.tsv").write_text("\n".join(manifest) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
