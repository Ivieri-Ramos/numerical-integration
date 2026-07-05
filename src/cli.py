import typer
import sympy as sp
from enum import Enum

from . import analytics
from . import utils

app = typer.Typer(help="Analytics calculator for Python")
x: sp.Symbol = sp.Symbol("x")

class ExpressionType(str, Enum):
    primitive = "primitive"
    original = "original"

@app.command()
def calculate_defined_integrals(
        expression: ExpressionType = typer.Argument(..., help="Can be 'primitive' or 'original'"),
        function: str = typer.Option(..., "--func", "-f", help="The function to be analyzed,"
                                                           " e.g. ('x**2')"),
        bottom_limit: str = typer.Option(..., "--bottom-limit", "-a", help="The bottom limit"),
        top_limit: str = typer.Option(..., "--top-limit", "-b", help="The top limit")
) -> None:
    """
    A CLI command to calculate the defined integral using the original function or its primitive.

    Args:
        expression(ExpressionType): The choice between 'primitive' or 'integral' (to call the correct function in analytics).
        function(str): The function to be analyzed.
        bottom_limit(str): The bottom limit of the integral.
        top_limit(str): The top limit of the integral.
    """
    try:
        valid_function: sp.Expr = utils.get_expr(function)
        valid_bottom_limit: sp.Expr = utils.get_expr(bottom_limit)
        valid_top_limit: sp.Expr = utils.get_expr(top_limit)

        result: sp.Expr

        if expression == ExpressionType.original:
            result = analytics.calculate_defined_integral(
                valid_function, x, valid_bottom_limit, valid_top_limit
            )
        else:
            result = analytics.evaluate_primitive(
                valid_function, x, valid_bottom_limit, valid_top_limit
            )

        typer.echo(f"Result of the integral: {result}")

    except sp.SympifyError:
        typer.echo("Invalid mathematics function. Verify the writing")
        raise typer.Exit(code=1)
    except Exception as e:
        typer.echo(f"Unexpected error: {e}")
        raise typer.Exit(code=1)
