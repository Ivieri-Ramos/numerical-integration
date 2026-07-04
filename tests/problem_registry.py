import sympy as sp
from dataclasses import dataclass

from src.utils import get_expr


@dataclass(frozen=True)
class TestDefinedIntegrals:
    """
    Data structure to define possible defined integrals to be tested using ``pytest.mark.parametrize``.
    """
    id_test: str
    function: sp.Expr
    variable: sp.Symbol
    bottom_limit: sp.Expr
    top_limit: sp.Expr
    expected_value: sp.Expr


x = sp.Symbol("x")

TESTS = [
    TestDefinedIntegrals(
        id_test="x**2",
        function=get_expr("x**2"),
        variable=x,
        bottom_limit=get_expr("0"),
        top_limit=get_expr("1"),
        expected_value=get_expr("1/3")
    ),
    TestDefinedIntegrals(
        id_test="sin(x)",
        function=sp.sin(x),
        variable=x,
        bottom_limit=get_expr("0"),
        top_limit=sp.pi,
        expected_value=get_expr("2")
    ),
    TestDefinedIntegrals(
        id_test="exp(x)",
        function=sp.exp(x),
        variable=x,
        bottom_limit=get_expr("0"),
        top_limit=get_expr("1"),
        expected_value=sp.E + get_expr("-1")
    )
]
