#!/usr/bin/env python3
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[7]
PKG = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d245_paper_shadow_omission_code_paper_reconciliation_preflight_2026_06_30"
LOCAL = PKG / "local_inputs"
RUN = PKG / "run"

BASE_YAML = LOCAL / "bgs_rnk_exo_l68a_d245_b16_base_copy.yaml"
BASE_MOD = LOCAL / "d245_b16_base_copy.mod"
CAND_YAML = LOCAL / "bgs_rnk_exo_l68a_d245_paper_shadow_omission.yaml"
CAND_MOD = LOCAL / "d245_paper_shadow_omission.mod"
LEDGER = RUN / "d245_five_object_delta_ledger.tsv"
MANIFEST = RUN / "d245_artifact_manifest.tsv"
RESULT = RUN / "d245_validation_result.json"

required_files = [BASE_YAML, BASE_MOD, CAND_YAML, CAND_MOD, LEDGER, MANIFEST]
missing_files = [str(path.relative_to(ROOT)) for path in required_files if not path.exists()]

base_yaml = BASE_YAML.read_text() if BASE_YAML.exists() else ""
cand_yaml = CAND_YAML.read_text() if CAND_YAML.exists() else ""
base_mod = BASE_MOD.read_text() if BASE_MOD.exists() else ""
cand_mod = CAND_MOD.read_text() if CAND_MOD.exists() else ""

checks = {
    "yaml_direct_incentive_changed": "(lamb_cbl+NU_CBL)*cbl" in base_yaml and "lamb_cbl*cbl" in cand_yaml,
    "yaml_nucbl_zeroed": "NU_CBL  : 0 # D245" in cand_yaml,
    "mod_direct_incentive_changed": "(lamb_cbl+DYN_NU_CBL)*cbl" in base_mod and "+ lamb_cbl*cbl;" in cand_mod,
    "mod_nucbl_zeroed": "DYN_NU_CBL = 0; // D245" in cand_mod,
    "mod_global_nucbl_zeroed": "NU_CBL = 0; // D245" in cand_mod,
    "mod_recursive_global_nucbl_absent": "NU_CBL = betabar*theta*rho_cbl*(MU*lamb_cbl+OM*R)" not in cand_mod,
    "mod_recursive_dyn_nucbl_absent": "DYN_NU_CBL = DYN_betabar*theta*rho_cbl*(DYN_MU*lamb_cbl+DYN_OM*DYN_R)" not in cand_mod,
    "yaml_old_incentive_absent": "(lamb_cbl+NU_CBL)*cbl" not in cand_yaml,
    "mod_old_incentive_absent": "(lamb_cbl+DYN_NU_CBL)*cbl" not in cand_mod,
    "cashflow_preserved_yaml": "(R-RCBL)/Y*cbl(-1)" in cand_yaml,
    "state_preserved_yaml": "cbl          = rho_cbl*cbl(-1) + e_cbl" in cand_yaml,
    "observable_preserved_yaml": "CBL       : 0 + cbl" in cand_yaml,
    "cashflow_preserved_mod": "(DYN_R-DYN_RCBL)/DYN_Y*cbl(-1)" in cand_mod,
    "state_preserved_mod": "cbl = rho_cbl*cbl(-1) + e_cbl;" in cand_mod,
    "observable_preserved_mod": "CBL = cbl;" in cand_mod,
    "lamb_cbl_fixed_value_preserved_mod": "lamb_cbl = 0.149;" in cand_mod,
    "lamb_cbl_fixed_value_preserved_yaml": "lamb_cbl  : 0.149" in cand_yaml,
    "lamb_cbl_active_prior_absent_yaml": "lamb_cbl:" not in cand_yaml,
    "lamb_cbl_not_silently_reactivated_mod": "removed from estimated_params: lamb_cbl,3.0,0.1,20,GAMMA_PDF,3.0,3.0" in cand_mod,
    "rho_cbl_estimation_preserved_mod": "rho_cbl,0.5,0.01,0.999,BETA_PDF,0.5,0.2" in cand_mod,
    "sig_cbl_estimation_preserved_mod": "stderr e_cbl,0.1,0.0001,100,INV_GAMMA_PDF,0.1,.25" in cand_mod,
    "candidate_mod_no_estimation_command": "estimation(" not in cand_mod,
    "base_mod_no_estimation_command": "estimation(" not in base_mod,
    "candidate_mod_no_authorized_runtime_residue": "AUTHORIZED_" not in cand_mod,
    "base_mod_no_authorized_runtime_residue": "AUTHORIZED_" not in base_mod,
}

ledger_rows = []
if LEDGER.exists():
    with LEDGER.open(newline="") as f:
        ledger_rows = list(csv.DictReader(f, delimiter="\t"))
ledger_status = {row.get("object_id"): row.get("status") for row in ledger_rows}
required_ledger = {
    "CBL_OBJECT_1": "CHANGED_BY_D245",
    "CBL_OBJECT_2": "PRESERVED",
    "CBL_OBJECT_3": "PRESERVED",
    "CBL_OBJECT_4": "PRESERVED",
    "CBL_OBJECT_5": "NUCBL_CHANGED_LAMBCBL_FIXED_VALUE_PRESERVED",
}
bad_ledger = {
    key: {"expected": expected, "actual": ledger_status.get(key)}
    for key, expected in required_ledger.items()
    if ledger_status.get(key) != expected
}

failed_checks = [name for name, ok in checks.items() if not ok]
verdict = "PASS" if not missing_files and not failed_checks and not bad_ledger else "FAIL"

payload = {
    "verdict": verdict,
    "missing_files": missing_files,
    "failed_checks": failed_checks,
    "bad_ledger": bad_ledger,
    "ledger_rows": len(ledger_rows),
    "nonclaims": [
        "no runtime",
        "no active-CBL repair",
        "no source YAML/data/model edit",
        "no final-BGS code",
    ],
}
RESULT.write_text(json.dumps(payload, indent=2) + "\n")
print(json.dumps(payload, indent=2))
