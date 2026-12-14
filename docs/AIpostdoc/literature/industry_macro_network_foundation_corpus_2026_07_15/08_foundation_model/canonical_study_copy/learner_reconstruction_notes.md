# Learner Reconstruction Notes

The model has three layers that should not be conflated:

1. **Shock layer:** common macro factors and industry-specific innovations.
2. **Propagation layer:** supplier-customer and capital dynamics transform
   structural innovations into industry output growth.
3. **Measurement layer:** aggregate and industry observables map model variables
   to production, prices, employment, and other data.

The S1 implementation completes a restricted propagation layer and a minimal
measurement layer. It accepts shocks as inputs rather than identifying them.

The most common conceptual error is to call every correlated industry movement
an aggregate shock. FSW show why this is wrong: independent structural sectoral
shocks become correlated after network propagation. The most common coding
error is to transpose the input-output matrix, which changes downstream effects
into upstream effects. Both errors have explicit tests.

The first real-data milestone should not add more theory. It should align BEA
technology shares with a small, defensible industry panel and test whether the
network improves observable industry response or covariance predictions over
the zero-network comparator.

