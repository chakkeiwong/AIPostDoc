#!/usr/bin/env bash
set -u

cd "$(dirname "$0")"
mkdir -p logs

printf 'candidate_id\tfile\tparser_exit\tladder_exit\n' > command_results.tsv

for mod in cand_l64a_l68a_eq8a.mod cand_l64a_l68a_eq8b.mod cand_l64a_l68b_eq8a.mod cand_l64a_l68b_eq8b.mod \
           cand_l64b_l68a_eq8a.mod cand_l64b_l68a_eq8b.mod cand_l64b_l68b_eq8a.mod cand_l64b_l68b_eq8b.mod
do
  base="${mod%.mod}"

  timeout 60 dynare-preprocessor "$mod" onlyjson json=parse notime \
    > "logs/${base}_parser_stdout.log" \
    2> "logs/${base}_parser_stderr.log"
  parser_exit=$?

  timeout 120 octave --no-gui --quiet --eval "setenv('XDG_RUNTIME_DIR','/tmp/bgs-convergence-ladder-runtime'); addpath('/usr/lib/dynare/matlab'); dynare ${mod} noclearall nograph nointeractive" \
    > "logs/${base}_ladder_stdout.log" \
    2> "logs/${base}_ladder_stderr.log"
  ladder_exit=$?

  if [ -f "${base}.log" ]; then
    cp "${base}.log" "logs/${base}.dynare.log"
  fi

  printf '%s\t%s\t%s\t%s\n' "$base" "$mod" "$parser_exit" "$ladder_exit" >> command_results.tsv
done
