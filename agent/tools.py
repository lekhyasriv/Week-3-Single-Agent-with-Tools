
import ast
import math
import operator

from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


# Configuration limits
MAX_EXPRESSION_LENGTH = 100
MAX_AST_NODES = 100
MAX_NUMBER_VALUE = 10**50

MAX_TEXT_LENGTH = 100_000
MAX_TIMEZONE_LENGTH = 100


def calculator(expression: str) -> str:
    """Safely evaluate a basic mathematical expression."""

    if not isinstance(expression, str):
        return "Invalid mathematical expression."

    expression = expression.strip()

    if not expression or len(expression) > MAX_EXPRESSION_LENGTH:
        return "Invalid mathematical expression."

    allowed = set("0123456789+-*/().%")

    if not all(char in allowed or char.isspace() for char in expression):
        return "Invalid mathematical expression."

    operators = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Mod: operator.mod,
        ast.UAdd: operator.pos,
        ast.USub: operator.neg,
    }

    def validate_number(value):
        if not isinstance(value, (int, float)):
            raise ValueError("Invalid number")

        if abs(value) > MAX_NUMBER_VALUE:
            raise ValueError("Number too large")

        if isinstance(value, float) and not math.isfinite(value):
            raise ValueError("Invalid number")

        return value

    def evaluate(node):

        if isinstance(node, ast.Expression):
            return evaluate(node.body)

        if isinstance(node, ast.Constant):
            if type(node.value) not in (int, float):
                raise ValueError("Invalid number")

            return validate_number(node.value)

        if isinstance(node, ast.BinOp) and type(node.op) in operators:
            left = evaluate(node.left)
            right = evaluate(node.right)

            result = operators[type(node.op)](left, right)

            return validate_number(result)

        if isinstance(node, ast.UnaryOp) and type(node.op) in operators:
            result = operators[type(node.op)](evaluate(node.operand))

            return validate_number(result)

        raise ValueError("Unsupported operation")

    try:
        tree = ast.parse(expression, mode="eval")

        if sum(1 for _ in ast.walk(tree)) > MAX_AST_NODES:
            return "Invalid mathematical expression."

        result = evaluate(tree)

        return str(result)

    except SyntaxError:
        return "Invalid mathematical expression."

    except (ValueError, TypeError, ArithmeticError, RecursionError):
        return "Unable to calculate the expression."


def word_counter(text: str) -> str:
    """Count words in the provided text."""

    if not isinstance(text, str):
        return "Invalid input: text must be a string."

    if len(text) > MAX_TEXT_LENGTH:
        return "Input text is too long."

    try:
        count = len(text.split())
        return f"The text contains {count} words."

    except (MemoryError, RecursionError):
        return "Unable to process the provided text."


def get_current_datetime(timezone: str = "Asia/Kolkata") -> str:
    """Get the current date and time for a given timezone."""

    if not isinstance(timezone, str):
        return "Invalid timezone: timezone must be a string."

    timezone = timezone.strip()

    if not timezone or len(timezone) > MAX_TIMEZONE_LENGTH:
        return "Invalid timezone."

    try:
        tz = ZoneInfo(timezone)
        current_time = datetime.now(tz)

        return current_time.strftime(
            "%A, %d %B %Y, %I:%M:%S %p %Z"
        )

    except (ZoneInfoNotFoundError, ValueError, TypeError):
        return f"Invalid timezone: {timezone}"

    except OSError:
        return "Unable to retrieve the current date and time."
