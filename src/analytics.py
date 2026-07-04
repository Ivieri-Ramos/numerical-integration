import sympy as sp


def evaluate_primitive(primitive: sp.Expr, variable: sp.Symbol,
                       bottom_limit: sp.Expr, top_limit: sp.Expr) -> sp.Expr:
    """
    Calculate the FTC (The Fundamental Theorem of Calculus) from its primitive in an interval
    :math:`[a, b]` using the formula :math:`F(b) - F(a)`.

    Args:
        primitive (sp.Expr): The primitive of the original function.
        variable (sp.Symbol): Symbolic variable utilized in the integration (e.g.: ``sp.Symbol('x')``).
        bottom_limit (sp.Expr): Bottom limit, usually described as 'a'.
        top_limit (sp.Expr): Top limit, usually described as 'b'.

    Returns:
        sp.Expr: Symbolic result of the FTC applied in the interval :math:`[a, b]`.

    See Also:
        calculate_defined_integral: If you want to calculate the defined integral of a function
        without knowing its primitive, consider to use this function instead.
    """

    bottom_value: sp.Expr = primitive.subs(variable, bottom_limit)
    top_value: sp.Expr = primitive.subs(variable, top_limit)

    return top_value - bottom_value


def calculate_defined_integral(function: sp.Expr, variable: sp.Symbol,
                               bottom_limit: sp.Expr, top_limit: sp.Expr) -> sp.Expr:
    """
    Calculate the FTC (The Fundamental Theorem of Calculus) from the original function
    in an interval :math:`[a, b]` finding its primitive and using the formula :math:`F(b) - F(a)`.

    Warnings:
        You must use as a parameter a function that was not integrated, otherwise,
        the function will be integrated again, giving the wrong result.

    Args:
        function (sp.Expr): The original function that will be applied to the FTC.
        variable (sp.Symbol): Symbolic variable utilized in the integration (e.g.: ``sp.Symbol('x')``).
        bottom_limit (sp.Expr): Bottom limit, usually described as 'a'.
        top_limit (sp.Expr): Top limit, usually described as 'b'

    Returns:
        sp.Expr: Symbolic result of the FTC applied in the interval :math:`[a, b]`.

    See Also:
        evaluate_primitive: Consider to use this function instead if will know/have its primitive.
    """

    result: sp.Expr = sp.integrate(function, (variable, bottom_limit, top_limit))

    return result
