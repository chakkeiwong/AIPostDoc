# D123 Senior PI Readout

Date: 2026-06-27

D123 found the runtime bug behind the failed D122 long run attempt.

The BGS Python was being run from a shell whose active conda environment was
`tfgpu`. In that inherited environment, one target likelihood evaluation took
about `10`-`15` seconds. With a scrubbed `bgs-pydsge-py38` environment and
writable cache dirs, the same evaluation fell to about `2.5`-`3.4` seconds.

So the next move is not a model edit. It is to relaunch D122 under the patched
clean-env supervised worker. This still does not make the final report true;
it only makes the report-bearing posterior diagnostic executable enough to try.
