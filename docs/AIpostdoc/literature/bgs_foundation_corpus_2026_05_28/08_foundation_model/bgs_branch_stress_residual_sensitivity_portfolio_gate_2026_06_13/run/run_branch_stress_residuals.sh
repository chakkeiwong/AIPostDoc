#!/usr/bin/env bash
set -u

cd "$(dirname "$0")"
mkdir -p logs

printf 'file\tparser_exit\tresid_exit\n' > command_results.tsv

for mod in basea_zero.mod basea_l64.mod basea_l68.mod basea_eq8.mod basea_guard.mod \
           l64b_zero.mod l64b_l64.mod l64b_l68.mod l64b_eq8.mod l64b_guard.mod \
           l68b_zero.mod l68b_l64.mod l68b_l68.mod l68b_eq8.mod l68b_guard.mod \
           eq8b_zero.mod eq8b_l64.mod eq8b_l68.mod eq8b_eq8.mod eq8b_guard.mod
do
  base="${mod%.mod}"

  timeout 60 dynare-preprocessor "$mod" onlyjson json=parse notime \
    > "logs/${base}_parser_stdout.log" \
    2> "logs/${base}_parser_stderr.log"
  parser_exit=$?

  timeout 90 octave --no-gui --quiet --eval "setenv('XDG_RUNTIME_DIR','/tmp/bgs-branch-stress-runtime'); addpath('/usr/lib/dynare/matlab'); dynare ${mod} noclearall nograph nointeractive" \
    > "logs/${base}_resid_stdout.log" \
    2> "logs/${base}_resid_stderr.log"
  resid_exit=$?

  if [ -f "${base}.log" ]; then
    cp "${base}.log" "logs/${base}.dynare.log"
  fi

  printf '%s\t%s\t%s\n' "$mod" "$parser_exit" "$resid_exit" >> command_results.tsv
done
