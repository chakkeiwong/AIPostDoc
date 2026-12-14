# Senior-PI Readout: D278 Active-CBL Prior/Support Contract

D278 found the core obstruction.  If we preserve the YAML recursion and the source nonnegative prior on `lambda_CBL`, then the total CBL coefficient cannot be zero: its support starts at a positive intercept. If we instead put zero in the total-coefficient support, we have made a model-change prior, not a reparameterization of the published lambda prior.

So the next decision is scientific, not computational: boundary-aware direct lambda under the paper-shadow reading, or an explicit total-coefficient model-change target.
