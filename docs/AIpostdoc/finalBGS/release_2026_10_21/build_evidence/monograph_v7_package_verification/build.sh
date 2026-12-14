#!/bin/sh
set -eu
bundle_root=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
cd "$bundle_root"
sha256sum -c SHA256SUMS > /dev/null
mkdir -p build
cd docs/AIpostdoc/finalBGS
latexmk -pdf -synctex=1 -interaction=nonstopmode -halt-on-error \
  -outdir="$bundle_root/build" release_2026_10_21/bgs_release_candidate_2026_10_21.tex
