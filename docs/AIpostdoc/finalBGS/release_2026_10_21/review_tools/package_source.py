#!/usr/bin/env python3
"""Package frozen manuscript inputs; neither run experiments nor certify prose."""
import argparse
import hashlib
import json
import shutil
import tarfile
from pathlib import Path


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--tag', required=True)
    parser.add_argument('--staging', required=True, type=Path)
    parser.add_argument('--archive', required=True, type=Path)
    args = parser.parse_args()
    release = Path(__file__).resolve().parents[1]
    repo = release.parents[3]
    frozen = release / 'build_evidence' / args.tag
    manifest = json.loads((frozen / 'manifest.json').read_text())
    stage = args.staging.resolve()
    if stage.exists() or args.archive.exists():
        parser.error('staging/archive already exists; use fresh paths')
    stage.mkdir(parents=True)
    inputs = {}
    compiled = set()
    for line in (frozen / 'bgs_release_candidate_2026_10_21.fls').read_text().splitlines():
        if not line.startswith('INPUT '):
            continue
        path = Path(line[6:])
        path = (path if path.is_absolute() else release.parent / path).resolve()
        if path.is_relative_to(repo) and path.is_file():
            compiled.add(path.relative_to(repo).as_posix())
    for rel, expected in manifest['source_hashes'].items():
        source = frozen / rel
        if sha(source) != expected:
            raise RuntimeError(f'frozen source mismatch: {rel}')
        inputs[(release / rel).relative_to(repo).as_posix()] = source
    for rel in compiled:
        if rel not in inputs:
            inputs[rel] = repo / rel
    records = []
    for rel, source in sorted(inputs.items()):
        destination = stage / rel
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)
        records.append({'path': rel, 'sha256': sha(destination),
                        'compiled_input': rel in compiled})
    (stage / 'dependency_manifest.json').write_text(json.dumps({
        'frozen_tag': args.tag, 'frozen_pdf_sha256': manifest['pdf_sha256'],
        'scope': 'Manuscript sources and image inputs only; not an experiment reproduction package.',
        'compiled_project_inputs': len(compiled), 'files': records}, indent=2) + '\n')
    (stage / 'SHA256SUMS').write_text(''.join(f"{x['sha256']}  {x['path']}\n" for x in records))
    (stage / 'build.sh').write_text('''#!/bin/sh
set -eu
bundle_root=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
cd "$bundle_root"
sha256sum -c SHA256SUMS > /dev/null
mkdir -p build
cd docs/AIpostdoc/finalBGS
latexmk -pdf -synctex=1 -interaction=nonstopmode -halt-on-error \\
  -outdir="$bundle_root/build" release_2026_10_21/bgs_release_candidate_2026_10_21.tex
''')
    (stage / 'README.md').write_text('''# BGS manuscript source bundle

Run `sh build.sh` from this directory. Requirements: a working TeX Live
installation with pdfLaTeX, latexmk and the packages used by the manuscript.
The verified local build uses TeX Live 2026. No network access or economic
simulation is needed. Output is `build/bgs_release_candidate_2026_10_21.pdf`.

`dependency_manifest.json` and `SHA256SUMS` identify all manuscript inputs.
Inactive inherited TeX is retained and identified separately from compiled
inputs. The relative directory layout keeps the frozen source unchanged.

This bundle reproduces the manuscript, including its retained historical
figures. It does not rerun the BGS model, likelihoods, counterfactuals or
samplers. Primary sources, scientific evidence and full review records remain
in the accompanying repository release directory and durable literature
corpus. No external publication or human acceptance is implied.
''')
    with tarfile.open(args.archive, 'w:gz') as archive:
        archive.add(stage, arcname='bgs_release_source', recursive=True)
    print(json.dumps({'archive': str(args.archive), 'archive_sha256': sha(args.archive),
                      'compiled_inputs': len(compiled), 'all_packaged_inputs': len(inputs)}, indent=2))


if __name__ == '__main__':
    main()
