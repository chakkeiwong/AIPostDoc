"""Numerical and orientation tests for the S1 production-network baseline."""

from __future__ import annotations

import unittest

import numpy as np

from production_network_baseline import (
    ProductionNetworkModel,
    aggregate_exposure,
    compose_productivity_shock,
    direct_network_decomposition,
    final_demand_response,
    impact_matrix,
    productivity_irf,
    transition_matrix,
    unit_cost_response,
)


class ProductionNetworkBaselineTests(unittest.TestCase):
    def setUp(self) -> None:
        # Industry 0 supplies 1, which supplies 2. There are no reverse links.
        self.chain = np.array(
            [
                [0.0, 0.2, 0.0],
                [0.0, 0.0, 0.3],
                [0.0, 0.0, 0.0],
            ]
        )
        self.capital = np.array([0.1, 0.1, 0.1])
        self.weights = np.array([0.2, 0.3, 0.5])

    def test_asymmetric_chain_has_correct_supplier_user_orientation(self) -> None:
        supplier_zero_shock = np.array([1.0, 0.0, 0.0])
        response = impact_matrix(self.chain) @ supplier_zero_shock
        np.testing.assert_allclose(response, [1.0, 0.2, 0.06])

        final_demand_for_industry_two = np.array([0.0, 0.0, 1.0])
        requirements = final_demand_response(self.chain, final_demand_for_industry_two)
        np.testing.assert_allclose(requirements, [0.06, 0.3, 1.0])

    def test_zero_network_limit_is_identity_and_independent_persistence(self) -> None:
        zero = np.zeros((3, 3))
        np.testing.assert_allclose(impact_matrix(zero), np.eye(3))
        np.testing.assert_allclose(transition_matrix(zero, self.capital), np.diag(self.capital))
        shock = np.array([0.5, -0.2, 0.1])
        paths = productivity_irf(zero, self.capital, shock, 3)
        np.testing.assert_allclose(paths[0], shock)
        np.testing.assert_allclose(paths[1], self.capital * shock)
        np.testing.assert_allclose(paths[2], self.capital**2 * shock)

    def test_quantity_and_unit_cost_system_residuals(self) -> None:
        demand = np.array([0.1, -0.2, 0.3])
        output = final_demand_response(self.chain, demand)
        np.testing.assert_allclose((np.eye(3) - self.chain) @ output, demand)

        productivity = np.array([0.01, 0.0, 0.0])
        costs = unit_cost_response(self.chain, productivity)
        np.testing.assert_allclose(
            (np.eye(3) - self.chain.T) @ costs,
            -productivity,
            atol=1e-15,
        )
        np.testing.assert_allclose(costs, [-0.01, -0.002, -0.0006])

    def test_impact_inverse_and_dynamic_recursion(self) -> None:
        impact = impact_matrix(self.chain)
        np.testing.assert_allclose((np.eye(3) - self.chain.T) @ impact, np.eye(3))
        transition = transition_matrix(self.chain, self.capital)
        shock = np.array([0.01, 0.0, 0.0])
        paths = productivity_irf(self.chain, self.capital, shock, 4)
        np.testing.assert_allclose(paths[0], impact @ shock)
        for period in range(1, 4):
            np.testing.assert_allclose(paths[period], transition @ paths[period - 1])

    def test_direct_plus_spillover_reconstructs_total(self) -> None:
        shock = np.array([0.01, 0.0, 0.0])
        parts = direct_network_decomposition(self.chain, self.capital, shock, 5)
        np.testing.assert_allclose(parts["direct"] + parts["spillover"], parts["total"])

    def test_aggregate_exposure_identity(self) -> None:
        shock = np.array([0.01, -0.02, 0.03])
        impact = impact_matrix(self.chain)
        exposure = aggregate_exposure(self.chain, self.weights)
        self.assertAlmostEqual(float(self.weights @ impact @ shock), float(exposure @ shock))

    def test_common_and_sectoral_shock_composition(self) -> None:
        loadings = np.array([[1.0, 0.0], [0.5, 0.5], [0.0, 1.0]])
        common = np.array([0.01, -0.02])
        sectoral = np.array([0.001, 0.002, 0.003])
        result = compose_productivity_shock(loadings, common, sectoral)
        np.testing.assert_allclose(result, [0.011, -0.003, -0.017])

    def test_static_and_dynamic_instability_are_separate_vetoes(self) -> None:
        with self.assertRaisesRegex(ValueError, "static input-output system"):
            impact_matrix(np.array([[1.0, 0.0], [0.0, 0.1]]))

        static_stable = np.array([[0.9, 0.0], [0.0, 0.0]])
        with self.assertRaisesRegex(ValueError, "restricted FSW dynamic system"):
            transition_matrix(static_stable, np.array([0.2, 0.1]))

    def test_model_rejects_economically_invalid_share_accounting(self) -> None:
        with self.assertRaisesRegex(ValueError, "positive fixed primary-factor residual"):
            ProductionNetworkModel(
                industry_names=("A", "B"),
                intermediate_shares=np.array([[0.5, 0.0], [0.0, 0.1]]),
                capital_shares=np.array([0.5, 0.2]),
                aggregation_weights=np.array([0.5, 0.5]),
            )


if __name__ == "__main__":
    unittest.main()
