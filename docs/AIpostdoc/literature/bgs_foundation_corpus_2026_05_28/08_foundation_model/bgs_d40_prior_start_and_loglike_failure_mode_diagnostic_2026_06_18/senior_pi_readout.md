# D40 Senior-PI Readout

Date: 2026-06-18

D40 answers the immediate D39 question.

The pydsge BGS setup is not broadly failing at prior starts: 215 of 216 starts
had finite likelihood values and none threw an exception. The one nonfinite case
is a start-filtering issue, not a model-load or likelihood-engine blocker.

The next sampler step should not draw starts blindly. It should prefilter starts
for finite likelihood, store rejected starts, then run a short bounded sampler
pilot. That would still not be a posterior result.

