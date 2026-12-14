# D296 Active-Lambda Same-Surface Synthetic Validation

This package runs a bounded generated-data validation preflight for the live
active-lambda paper-shadow surface after D295. It uses package-local copies of
the D285 active-lambda YAML, data, mode file, Dynare runtime `.mod`, and
generated runtime folder.

The phase tests same-object pydsge--Dynare synthetic likelihood parity. It does
not claim posterior recovery, exact OBC validation, structural effect-size
validation, final BGS truth, or paper error.
