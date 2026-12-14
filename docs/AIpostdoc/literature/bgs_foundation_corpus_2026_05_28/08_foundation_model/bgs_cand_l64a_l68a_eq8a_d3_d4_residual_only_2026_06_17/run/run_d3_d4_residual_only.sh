#!/usr/bin/env bash
set -u

cd "$(dirname "$0")"
mkdir -p logs

printf 'file\tparser_exit\tresid_exit\n' > command_results.tsv

for mod in cand_l64a_l68a_eq8a_zero.mod \
           cand_l64a_l68a_eq8a_probe_l64.mod \
           cand_l64a_l68a_eq8a_probe_l68.mod \
           cand_l64a_l68a_eq8a_probe_eq8.mod \
           cand_l64a_l68a_eq8a_probe_guard.mod
do
  base="${mod%.mod}"

  timeout 60 dynare-preprocessor "$mod" onlyjson json=parse notime \
    > "logs/${base}_parser_stdout.log" \
    2> "logs/${base}_parser_stderr.log"
  parser_exit=$?

  timeout 90 octave --no-gui --quiet --eval "setenv('XDG_RUNTIME_DIR','/tmp/bgs-cand-d3-d4-runtime'); addpath('/usr/lib/dynare/matlab'); dynare ${mod} noclearall nograph nointeractive" \
    > "logs/${base}_resid_stdout.log" \
    2> "logs/${base}_resid_stderr.log"
  resid_exit=$?

  if [ -f "${base}.log" ]; then
    cp "${base}.log" "logs/${base}.dynare.log"
  fi

  printf '%s\t%s\t%s\n' "$mod" "$parser_exit" "$resid_exit" >> command_results.tsv
done

