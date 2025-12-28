def add(a: float, b: float) -> float:
    """Return the sum of two numbers."""
    return a + b

def subtract(a: float, b: float) -> float:
    """Return the difference of two numbers."""
    return a - b

def multiply(a: float, b: float) -> float:
    """Return the product of two numbers."""
    return a * b

def divide(a: float, b: float) -> float:
    """Return the quotient of two numbers. Raises ValueError on division by zero."""
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b

def calculate(expression: str) -> float:
    """Evaluate a mathematical expression and return the result."""
    try:
        result = eval(expression)
        return result
    except Exception as e:
        raise ValueError(f"Error evaluating expression: {e}")