import pytest
import sympy as sp

from src.analytics import calculate_defined_integral
from tests import problem_registry


@pytest.mark.parametrize("problem", problem_registry.TESTS, ids=lambda p: p.id_test)
def test_analytic_integration(problem: problem_registry.TestDefinedIntegrals) -> None:
    """
    Tests the calculation of defined integrals using its original function.
    Args:
        problem: The problem to be tested, with a expected value to be asserted.
    """

    result: sp.Expr = calculate_defined_integral(
        problem.function,
        problem.variable,
        problem.bottom_limit,
        problem.top_limit)

    assert result.equals(problem.expected_value), f"Calculated: {result} | Expected: {problem.expected_value}"