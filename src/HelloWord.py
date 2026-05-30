"""Simple addition utility.

This module prompts the user for two numeric values, adds them using a
reusable function, and prints the result.
"""

def add_numbers(x, y):
    """Return the sum of two numbers.

    Parameters
    ----------
    x : float
        The first operand.
    y : float
        The second operand.

    Returns
    -------
    float
        The numeric sum of ``x`` and ``y``.
    """
    return x + y


def main():
    """Prompt the user for two numbers and print their sum."""
    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        total = add_numbers(a, b)
        print("The addition is:", total)
    except ValueError:
        print("Please enter valid numeric values.")


if __name__ == "__main__":
    main()