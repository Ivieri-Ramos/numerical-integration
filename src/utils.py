import sympy as sp

def get_expr(expression: str) -> sp.Expr:
    """
    Converts a string expression into a SymPy expression.
    Args:
        expression(str): The expression to convert into a SymPy expression.

    Returns:
        sp.Expr: The string expression converted into a SymPy expression.
    """
    return sp.S(expression)