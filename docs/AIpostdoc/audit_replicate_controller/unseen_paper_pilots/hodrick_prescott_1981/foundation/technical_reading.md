# Hodrick-Prescott 1981 Technical Reading

Primary source: Discussion Paper 451, May 1981. The scanned PDF was inspected
directly as rendered page images on 2026-07-16 because its text layer is empty.

## Source Sequence

PDF page 4 / printed page 2 states the maintained prior: the growth component
varies smoothly through time, while the authors decline to specify a complete
probability model for the data.

PDF page 5 / printed page 3, Equation (1), decomposes each observed series:

```text
y[t] = g[t] + c[t],  t = 1,...,T.
```

The page defines smoothness through squared second differences of the growth
path and treats the cyclical component as the deviation from growth.

PDF page 6 / printed page 4, Equation (2), chooses `g[-1],...,g[T]` to minimize
the sum of squared cycles plus lambda times squared changes in growth rates:

```text
sum(t=1..T) c[t]^2
+ lambda * sum(t=1..T) ((g[t]-g[t-1])-(g[t-1]-g[t-2]))^2.
```

The same page states that larger lambda yields a smoother trend and that the
limit as lambda approaches infinity is the least-squares linear time trend.

PDF page 7 / printed page 5 gives a conditional-expectation interpretation
under an explicitly counterfactual iid-normal model. If the cycle and trend
second difference have standard deviations `sigma1` and `sigma2`, then
`sqrt(lambda) = sigma1/sigma2`. The authors explicitly say those components
are not actually iid normal; the model is a device for selecting lambda.

PDF page 8 / printed page 6 selects `sqrt(lambda)=5/(1/8)=40`, hence
`lambda=1600`, for quarterly data. It reports sensitivity comparisons at 400
and 6400 and cautions that long-looking cycles may be artifacts of the analysis
procedure.

## Scope

This pilot reconstructs the finite-sample filtering operator, endpoint
equivalence, and deterministic sensitivity behavior. It does not reconstruct
the paper's historical U.S. dataset, Table 1, Figure 1, every transformed
series, or the 1980/1997 versions.
