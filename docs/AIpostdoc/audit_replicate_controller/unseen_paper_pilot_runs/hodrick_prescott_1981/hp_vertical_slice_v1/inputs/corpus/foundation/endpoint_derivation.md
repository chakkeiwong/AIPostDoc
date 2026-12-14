# Source-Led Endpoint Derivation

Equation (2) is written over `g[-1],g[0],g[1],...,g[T]`. Define

```text
q[t] = g[t] - 2*g[t-1] + g[t-2].
```

Only `g[1],...,g[T]` enter the data-fit term. Conditional on any proposed
observed-period trend, choose

```text
g[0]  = 2*g[1] - g[2],
g[-1] = 2*g[0] - g[1].
```

Then `q[2]=0` and `q[1]=0`. These choices minimize the two penalties involving
the otherwise free presample variables. The remaining curvature terms are

```text
sum(t=3..T) (g[t] - 2*g[t-1] + g[t-2])^2.
```

Therefore the source's `(T+2)`-variable formulation is equivalent, for the
observed-period trend, to

```text
min_g ||y-g||^2 + lambda ||D g||^2,
```

where `D` is the `(T-2) x T` second-difference matrix. The first-order condition
is

```text
(I + lambda D' D) g = y.
```

This is the endpoint contract tested by the pilot. It is derived from the
source indexing rather than borrowed silently from a software package.
