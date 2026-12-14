#!/usr/bin/env bash
set -u

cd "$(dirname "$0")"
mkdir -p logs

printf 'file\tparser_exit\tdynare_exit\n' > command_results.tsv

for mod in d35_act_m175.mod
do
  base="${mod%.mod}"

  timeout 60 dynare-preprocessor "$mod" onlyjson json=parse notime \
    > "${base}.parser.log" \
    2> "${base}.parser.err"
  parser_exit=$?

  timeout 180 octave --no-gui --quiet --eval "setenv('XDG_RUNTIME_DIR','/tmp/bgs-d35-activated-qe-feedback-runtime'); addpath('/usr/lib/dynare/matlab'); dynare ${mod} noclearall nograph nointeractive" \
    > "${base}.dynare.stdout" \
    2> "${base}.dynare.err"
  dynare_exit=$?

  if [ -f "${base}.log" ]; then
    cp "${base}.log" "${base}.dynare.log"
  fi

  printf '%s\t%s\t%s\n' "$mod" "$parser_exit" "$dynare_exit" >> command_results.tsv
done
