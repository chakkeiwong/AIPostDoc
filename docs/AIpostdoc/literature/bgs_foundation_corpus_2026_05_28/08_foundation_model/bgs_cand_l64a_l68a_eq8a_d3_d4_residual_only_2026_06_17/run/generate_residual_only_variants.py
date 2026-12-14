#!/usr/bin/env python3
"""Generate residual-only D3-D4 variants from the D0-D2 isolated candidate."""

from pathlib import Path


ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[6]
SOURCE = REPO / (
    "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/"
    "08_foundation_model/bgs_cand_l64a_l68a_eq8a_d0_d2_runtime_preflight_parser_2026_06_17/"
    "run/cand_l64a_l68a_eq8a.mod"
)

PROBES = {
    "cand_l64a_l68a_eq8a_zero.mod": {},
    "cand_l64a_l68a_eq8a_probe_l64.mod": {"rd": "0.01"},
    "cand_l64a_l68a_eq8a_probe_l68.mod": {"k": "0.01", "b": "0.02", "kb": "0", "bb": "0"},
    "cand_l64a_l68a_eq8a_probe_eq8.mod": {"eps_i": "0.01"},
    "cand_l64a_l68a_eq8a_probe_guard.mod": {
        "eps_qe_b": "0.01",
        "eps_qe_k": "0.02",
        "cbl": "0.03",
    },
}


def residual_only_base(text: str) -> str:
    replacements = {
        "steady;\n": "// D3-D4 residual-only transform: disabled unauthorized steady command\n",
        "check;\n": "// D3-D4 residual-only transform: disabled unauthorized check command\n",
        "model_diagnostics;\n": "// D3-D4 residual-only transform: disabled unauthorized model diagnostics command\n",
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    return text


def apply_probe(text: str, assignments: dict[str, str]) -> str:
    for name, value in assignments.items():
        old = f"  {name} = 0;\n"
        new = f"  {name} = {value}; // D4 artificial residual probe\n"
        if old not in text:
            raise RuntimeError(f"missing initval assignment for {name!r}")
        text = text.replace(old, new, 1)
    return text


def main() -> None:
    source_text = SOURCE.read_text()
    base_text = residual_only_base(source_text)
    if "steady;\n" in base_text or "check;\n" in base_text or "model_diagnostics;\n" in base_text:
        raise RuntimeError("forbidden diagnostic command remained active")
    if base_text.count("resid(1);") != 1:
        raise RuntimeError("expected exactly one active resid(1); command")
    for filename, assignments in PROBES.items():
        out = apply_probe(base_text, assignments)
        (ROOT / filename).write_text(out)
    manifest = ROOT / "variant_generation_manifest.tsv"
    with manifest.open("w") as fh:
        fh.write("file\tprobe_assignments\n")
        for filename, assignments in PROBES.items():
            probe = ",".join(f"{k}={v}" for k, v in assignments.items()) or "zero"
            fh.write(f"{filename}\t{probe}\n")


if __name__ == "__main__":
    main()
