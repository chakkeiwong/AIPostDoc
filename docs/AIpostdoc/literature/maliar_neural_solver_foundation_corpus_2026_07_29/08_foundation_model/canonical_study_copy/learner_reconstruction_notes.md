# Learner Reconstruction Notes

Date: 2026-07-30

## The Smallest Useful Mental Model

The consumption-saving example asks a household to choose what share of
cash-on-hand to consume today. Saving relaxes tomorrow's budget, but the
household cannot consume more than current cash-on-hand. Four persistent
shocks move returns, impatience, permanent income, and transitory income.

Two functions summarize the decision. The consumption share enforces the
budget boundary directly. A normalized multiplier says how strongly the Euler
condition pushes against that boundary. The Fischer--Burmeister equation then
expresses the economic statement that either the household saves strictly and
the Euler condition holds with equality, or the borrowing constraint binds.

## Why The AiO Product Appears

At a fixed current state, the Euler residual contains an expectation over
tomorrow's shocks. Accuracy is judged by the square of that conditional mean,
not by the mean squared realized residual. Two independent future-shock draws
allow the square of the conditional mean to be written as the expectation of a
product. Reusing one draw would instead add conditional variance and solve a
different optimization problem.

This distinction explains why the shock streams must share the current state
but remain independent of each other. It also explains why lower minibatch loss
does not establish policy accuracy: the policy still needs a fresh,
higher-precision residual or reference-policy check.

## Where The Companion Notebook Can Mislead

The notebook makes the method concrete, but its objective calls the residual
function with permanent and transitory income innovations reversed. Since
these shocks have different persistence and scale, a reader should follow the
published shock definitions and the residual function body, not copy the call
site literally.

## Why SmallNK Comes Later

SmallNK is useful because it connects a neural policy map to perturbation,
filtering, and HMC code. It cannot teach whether we reproduced the Maliar
consumption-saving method, because it changes the economic model and omits the
occasionally binding constraint. It therefore enters only after the method has
been checked on the source example.

## Questions A Reader Should Now Be Able To Answer

1. Why is the Maliar consumption-saving example the first benchmark?
2. Why must the two AiO shock draws be independent but conditional on the same state?
3. What economic alternatives does the Fischer--Burmeister equation represent?
4. Why is the notebook shock-order mismatch scientifically material?
5. What can SmallNK test that the source example cannot, and why does it come later?
