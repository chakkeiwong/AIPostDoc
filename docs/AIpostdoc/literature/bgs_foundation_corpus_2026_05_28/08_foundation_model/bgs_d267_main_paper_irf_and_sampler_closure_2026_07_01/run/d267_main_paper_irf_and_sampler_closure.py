#!/usr/bin/env python3
"""D267 main-paper Figure 4/5 and sampler closure.

This script is package-local. It uses the captured public author objects from
D140, writes generated artifacts into the D267 package, and records precise
blockers when exact author paths cannot be completed.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import importlib.util
import json
import os
import platform
import shutil
import subprocess
import sys
import time
import traceback
from pathlib import Path
from typing import Any

import numpy as np


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
FIGDIR = PKG / "generated_figures"

D140 = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d140_published_counterfactual_target_preflight_2026_06_28"
D140_RUNNER = D140 / "run/d140_counterfactual_author_path_preflight.py"
D140_OUTPUT = D140 / "output"
D140_AUTHOR = D140 / "author_code_witnesses"
META = D140_OUTPUT / "bgs_final0_meta.npz"
RES = D140_OUTPUT / "bgs_final0_res.npz"
SAMPLER = D140_OUTPUT / "bgs_final0_sampler.h5"

RESULT_JSON = RUN / "d267_main_paper_irf_and_sampler_result.json"
STATUS_TSV = RUN / "d267_main_paper_figure45_status.tsv"
MANIFEST_TSV = RUN / "d267_artifact_manifest.tsv"
NO_SAMPLER_CERT = PKG / "no_sampler_certificate.md"


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def git_commit() -> str:
    proc = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=str(ROOT),
        check=False,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return proc.stdout.strip() or f"UNKNOWN:{proc.stderr.strip()}"


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def jsonable(obj: Any) -> Any:
    if isinstance(obj, Path):
        return rel(obj)
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    if isinstance(obj, np.generic):
        return obj.item()
    return str(obj)


def load_d140_helpers():
    spec = importlib.util.spec_from_file_location("d140_helpers", D140_RUNNER)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load D140 helper module from {D140_RUNNER}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def load_model(result: dict[str, Any]):
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    Path(os.environ["NUMBA_CACHE_DIR"]).mkdir(parents=True, exist_ok=True)

    d140 = load_d140_helpers()
    mod0 = d140.load_author_model(result)
    result["d140_loader_status"] = "OK"
    return mod0


def render_pdf_to_png(pdf: Path, prefix: Path) -> Path | None:
    if shutil.which("pdftoppm") is None:
        return None
    proc = subprocess.run(
        ["pdftoppm", "-png", "-singlefile", "-r", "180", str(pdf), str(prefix)],
        check=False,
        cwd=str(ROOT),
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    if proc.returncode != 0:
        return None
    png = prefix.with_suffix(".png")
    return png if png.exists() else None


def row_base(source_item: str) -> dict[str, Any]:
    if source_item == "Figure 4":
        return {
            "source_item": "Figure 4",
            "published_object": "IRFs to private security purchase shock",
            "source_anchor": "official RES main paper, page 1039",
            "author_script": rel(D140_AUTHOR / "irfs1.py"),
            "input_artifacts": rel(META),
        }
    return {
        "source_item": "Figure 5",
        "published_object": "IRFs to capital security purchase shock for different sigma_c",
        "source_anchor": "official RES main paper, page 1041",
        "author_script": rel(D140_AUTHOR / "irfs2.py"),
        "input_artifacts": rel(META),
    }


def status_error(row: dict[str, Any], exc: BaseException) -> dict[str, Any]:
    row.update(
        {
            "runtime_status": "blocked_with_runtime_error",
            "claim_status": "not_replicated_precise_runtime_blocker",
            "comparison_status": "no_generated_graph",
            "nonclaim": "no_irf_graph_replication_claim",
            "error_type": type(exc).__name__,
            "error_tail": " | ".join(traceback.format_exc().splitlines()[-8:]),
        }
    )
    return row


def posterior_draws_from_stored_result(epsd0: dict[str, Any], n_posterior: int) -> np.ndarray:
    pars = np.asarray(epsd0["pars"], dtype=float)
    if n_posterior <= 0 or n_posterior > pars.shape[0]:
        return pars
    return pars[:n_posterior]


def generate_figure4(mod0, epsd0: dict[str, Any], n_prior: int, n_posterior: int) -> tuple[dict[str, Any], list[Path]]:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from grgrlib import figurator, pplot

    row = row_base("Figure 4")
    outputs: list[Path] = []
    try:
        mod0.prior["rootk1"][-2:] = [0.9, 0.05]
        mod0.prior["rootb1"][-2:] = [0.9, 0.05]
        mod0.prior["rootk2"][-2:] = [0.9, 0.05]
        mod0.prior["rootb2"][-2:] = [0.9, 0.05]
        mod0.prior["rho_cbl"][-2:] = [0.75, 0.05]

        pars0 = mod0.get_par("prior", nsamples=n_prior, verbose=True)
        pars1 = posterior_draws_from_stored_result(epsd0, n_posterior)

        def pfunc(par):
            r1 = mod0.get_par("rootk1", par)
            r2 = mod0.get_par("rootk2", par)
            smax = (np.log(np.log(r2) / np.log(r1))) / np.log(r1 / r2)
            xmax = (r1**smax - r2**smax) / (r1 - r2)
            sig = mod0.data["CB_Loans"].max() / xmax
            return mod0.irfs(("e_qe_k", sig, 0), par, T=40, linear=True)[0]

        ir_prior = np.array([pfunc(p).to_numpy() for p in pars0])
        ir_post = np.array([pfunc(p).to_numpy() for p in pars1])

        variables = ["y", "c", "w", "i", "Pi", "excessreturnkb", "lev", "n", "kb"]
        labels = [
            "Output",
            "Consumption",
            "wages",
            "Investment",
            "Inflation",
            "Credit spread",
            "Bank leverage",
            "Net worth of banks",
            "Capital held by banks",
        ]
        vi = mod0.vix(variables)
        factors = np.array((1, 1, 1, 1, 4, 4, 1, 1, 1))

        plt.rc("text", usetex=False)
        plt.rc("legend", fontsize=12)
        plt.rcParams["axes.prop_cycle"] = plt.cycler("color", plt.get_cmap("hot")(np.linspace(0.0, 0.5, 2)))

        figs, axs = figurator(3, 3, 1, figsize=(10, 8))
        pplot(factors * ir_prior[..., vi], labels=labels, sigma=0.05, alpha=0.2, ax=axs, colors="C0", legend="prior")
        pplot(factors * ir_post[..., vi], labels=labels, sigma=0.05, ax=axs, styles="--", colors="C1", legend="posterior")
        axs[6].legend()
        figs[0].tight_layout()

        pdf = FIGDIR / "figure4_author_path_irfs_prior_qek.pdf"
        png = FIGDIR / "figure4_author_path_irfs_prior_qek.png"
        figs[0].savefig(pdf)
        figs[0].savefig(png, dpi=180)
        rendered = render_pdf_to_png(pdf, FIGDIR / "figure4_author_path_irfs_prior_qek_pdf_render")
        plt.close(figs[0])

        outputs.extend([pdf, png])
        if rendered is not None:
            outputs.append(rendered)
        npz = RUN / "figure4_author_path_irf_arrays.npz"
        np.savez_compressed(npz, ir_prior=ir_prior, ir_posterior=ir_post, variables=np.array(variables))
        outputs.append(npz)

        row.update(
            {
                "runtime_status": "generated",
                "n_prior": n_prior,
                "n_posterior": int(pars1.shape[0]),
                "generated_pdf": rel(pdf),
                "generated_png": rel(png),
                "comparison_status": "author_path_irf_graph_generated_from_prior_and_stored_public_posterior_draws_rendered_overlay_pending",
                "claim_status": "partial_graph_regenerated_exact_sampler_backed_irf_blocked",
                "nonclaim": "not_exact_sampler_backed_author_get_par_posterior_path_not_independent_dynare_validation_not_final_published_visual_identity",
                "error_type": "",
                "error_tail": "",
            }
        )
        return row, outputs
    except Exception as exc:  # noqa: BLE001
        return status_error(row, exc), outputs


def generate_figure5(mod0, epsd0: dict[str, Any], n_posterior: int) -> tuple[dict[str, Any], list[Path]]:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from grgrlib import figurator, pplot

    row = row_base("Figure 5")
    outputs: list[Path] = []
    try:
        pars0 = posterior_draws_from_stored_result(epsd0, n_posterior)

        def get_irfs(pars):
            r1 = mod0.get_par("rootk1", pars) + 1e-5
            r2 = mod0.get_par("rootk2", pars)
            smax = (np.log(np.log(r2) / np.log(r1))) / np.log(r1 / r2)
            xmax = (r1**smax - r2**smax) / (r1 - r2)
            sig = mod0.data["CB_Loans"].max() / xmax
            return mod0.irfs(("e_qe_k", sig), pars)[0]

        ir_post = np.array([get_irfs(p).to_numpy() for p in pars0])
        pars1 = np.mean(np.asarray(epsd0["pars"], dtype=float), axis=0)
        pars1 = mod0.set_par("sig_c", 1.5, pars1)
        ir_alt = get_irfs(pars1)

        variables = ["Pi", "c", "l"]
        labels = ["Inflation", "Consumption", "Labor hours"]
        factors = np.array((4, 1, 1))

        plt.rc("text", usetex=False)
        plt.rc("legend", fontsize=12)
        plt.rcParams["axes.prop_cycle"] = plt.cycler("color", plt.get_cmap("hot")(np.linspace(0.0, 0.5, 2)))

        figs, axs = figurator(1, 3, 1, figsize=(12, 4))
        pplot(factors * ir_post[..., mod0.vix(variables)], ax=axs, colors="C0", legend="posterior", alpha=0.2)
        pplot(factors * ir_alt[variables], labels=labels, ax=axs, colors="C1", legend="prior $\\sigma_c$", styles="--")
        axs[-1].legend(framealpha=0.8)
        figs[0].tight_layout()

        pdf = FIGDIR / "figure5_author_path_sigma_c_irf.pdf"
        png = FIGDIR / "figure5_author_path_sigma_c_irf.png"
        figs[0].savefig(pdf)
        figs[0].savefig(png, dpi=180)
        rendered = render_pdf_to_png(pdf, FIGDIR / "figure5_author_path_sigma_c_irf_pdf_render")
        plt.close(figs[0])

        outputs.extend([pdf, png])
        if rendered is not None:
            outputs.append(rendered)
        npz = RUN / "figure5_author_path_irf_arrays.npz"
        np.savez_compressed(npz, ir_posterior=ir_post, ir_alt=np.asarray(ir_alt[variables]), variables=np.array(variables))
        outputs.append(npz)

        row.update(
            {
                "runtime_status": "generated",
                "n_prior": "",
                "n_posterior": int(pars0.shape[0]),
                "generated_pdf": rel(pdf),
                "generated_png": rel(png),
                "comparison_status": "author_path_irf_graph_generated_from_stored_public_posterior_draws_rendered_overlay_pending",
                "claim_status": "partial_graph_regenerated_exact_sampler_backed_irf_blocked",
                "nonclaim": "not_exact_sampler_backed_author_get_par_posterior_path_not_independent_dynare_validation_not_final_published_visual_identity",
                "error_type": "",
                "error_tail": "",
            }
        )
        return row, outputs
    except Exception as exc:  # noqa: BLE001
        return status_error(row, exc), outputs


def sampler_certificate(result: dict[str, Any]) -> Path:
    exact_name_hits = sorted((ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28").glob("**/bgs_final0_sampler.h5"))
    local_output_files = sorted(p.name for p in D140_OUTPUT.iterdir()) if D140_OUTPUT.exists() else []
    status = "present" if SAMPLER.exists() else "absent"
    result["bgs_final0_sampler_h5_status"] = status
    result["bgs_final0_sampler_h5_path"] = rel(SAMPLER)
    result["bgs_final0_sampler_h5_exact_name_hits"] = [rel(p) for p in exact_name_hits]

    text = f"""# D267 No-Sampler Certificate For Exact Tables 1--2

Date: 2026-07-01

## Question

Can the official author `mcmc_summary()` path be used to regenerate the
published RES Tables 1--2 exactly from the captured public BGS package?

## Finding

The required sampler file is `{rel(SAMPLER)}`.

Status: `{status}`.

The captured D140 output directory contains:

```text
{chr(10).join(local_output_files)}
```

Exact-name scan under the active BGS foundation corpus found:

```text
{chr(10).join(result['bgs_final0_sampler_h5_exact_name_hits']) if exact_name_hits else 'NO_EXACT_NAME_HITS'}
```

## Consequence

Exact author `mcmc_summary()` regeneration of Tables 1--2 is blocked unless
`bgs_final0_sampler.h5` is supplied or retrieved. The existing D266 table is a
stored-draw comparison against the 2,000 parameter draws in
`bgs_final0_res.npz`; it is useful evidence, but it is not exact sampler-backed
table regeneration and does not reproduce Appendix N traceplots.

## Nonclaims

This certificate does not claim that the official posterior is invalid. It
only records that the captured public package does not contain the exact
sampler artifact needed for the original table-summary route.
"""
    NO_SAMPLER_CERT.write_text(text, encoding="utf-8")
    return NO_SAMPLER_CERT


def write_manifest(paths: list[Path]) -> None:
    rows = []
    base_paths = [META, RES, SAMPLER, D140_AUTHOR / "irfs1.py", D140_AUTHOR / "irfs2.py", NO_SAMPLER_CERT, STATUS_TSV, RESULT_JSON]
    seen: set[Path] = set()
    for path in base_paths + paths:
        path = path.resolve()
        if path in seen:
            continue
        seen.add(path)
        exists = path.exists()
        rows.append(
            {
                "path": rel(path),
                "exists": exists,
                "size_bytes": path.stat().st_size if exists else "",
                "sha256": sha256(path) if exists else "",
            }
        )
    write_tsv(MANIFEST_TSV, rows, ["path", "exists", "size_bytes", "sha256"])


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--n-fig4-prior", type=int, default=2000)
    parser.add_argument("--n-fig4-posterior", type=int, default=2000)
    parser.add_argument("--n-fig5-posterior", type=int, default=1000)
    parser.add_argument("--skip-figures", action="store_true")
    args = parser.parse_args()

    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    FIGDIR.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D267",
        "goal": "main-paper Figure 4/5 author-path regeneration and exact sampler blocker closure",
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "git_commit": git_commit(),
        "nonclaims": [
            "no_source_yaml_data_model_edit",
            "no_unbounded_mcmc",
            "no_independent_dynare_irf_validation",
            "no_full_appendix_replication",
            "no_exact_table_regeneration_without_bgs_final0_sampler_h5",
            "no_final_BGS_truth_claim",
        ],
    }
    rows: list[dict[str, Any]] = []
    outputs: list[Path] = []
    try:
        outputs.append(sampler_certificate(result))
        if not args.skip_figures:
            mod0 = load_model(result)
            epsd0 = mod0.load_rdict()
            result["stored_result_draw_count"] = int(np.asarray(epsd0["pars"]).shape[0])
            result["stored_result_par_shape"] = list(np.asarray(epsd0["pars"]).shape)
            result["posterior_draw_source_for_figures"] = "bgs_final0_res.npz stored pars because bgs_final0_sampler.h5 is absent"
            row4, out4 = generate_figure4(mod0, epsd0, args.n_fig4_prior, args.n_fig4_posterior)
            rows.append(row4)
            outputs.extend(out4)
            row5, out5 = generate_figure5(mod0, epsd0, args.n_fig5_posterior)
            rows.append(row5)
            outputs.extend(out5)
            if hasattr(getattr(mod0, "pool", None), "terminate"):
                mod0.pool.terminate()
        result["verdict"] = "D267_COMPLETED_WITH_STATUS_ROWS"
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D267_BLOCKED_WITH_TOP_LEVEL_RUNTIME_ERROR"
        result["error_type"] = type(exc).__name__
        result["error_tail"] = traceback.format_exc().splitlines()[-20:]
    finally:
        fields = [
            "source_item",
            "published_object",
            "source_anchor",
            "author_script",
            "input_artifacts",
            "runtime_status",
            "n_prior",
            "n_posterior",
            "generated_pdf",
            "generated_png",
            "comparison_status",
            "claim_status",
            "nonclaim",
            "error_type",
            "error_tail",
        ]
        write_tsv(STATUS_TSV, rows, fields)
        result["figure45_status_tsv"] = rel(STATUS_TSV)
        result["artifact_manifest_tsv"] = rel(MANIFEST_TSV)
        result["no_sampler_certificate"] = rel(NO_SAMPLER_CERT)
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=jsonable) + "\n", encoding="utf-8")
        write_manifest(outputs)


if __name__ == "__main__":
    main()
