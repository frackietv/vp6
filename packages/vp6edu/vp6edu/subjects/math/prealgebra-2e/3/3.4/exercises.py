"""Exercises for 3.4 Multiply and Divide Integers: the signs of products and
quotients, −1, powers of negatives, the order of operations, evaluating and
translating."""

from vp6edu.answers import Exercise, Number


def _p(n):
    return f"({n})" if n < 0 else str(n)


def _signed(rng, low, high):
    return rng.choice([1, -1]) * rng.randint(low, high)


def multiply_two_integers(rng):
    a, b = _signed(rng, 2, 15), _signed(rng, 2, 15)
    shown = f"{_p(a)}{_p(b)}" if b < 0 else f"{_p(a)} \\cdot {b}"
    return Exercise(f"Multiply: ${shown}$",
                    Number(a * b, mistakes={str(-a * b): "Check the sign: same signs give a "
                                            "positive product, different signs a negative."}),
                    hints=["Multiply the absolute values.",
                           "Same signs: positive. Different signs: negative."],
                    solution=f"${abs(a)} \\cdot {abs(b)} = {abs(a * b)}$; the signs are "
                             f"{'the same' if (a > 0) == (b > 0) else 'different'}: ${a * b}$.",
                    skill="multiplying integers")


def multiply_negatives(rng):
    a, b = -rng.randint(2, 12), -rng.randint(2, 12)
    return Exercise(f"Multiply: ${_p(a)}{_p(b)}$", Number(a * b, mistakes={str(-a * b): "Two "
                                                                           "negatives make a "
                                                                           "positive product."}),
                    hints=["Same signs: the product is positive."],
                    solution=f"${_p(a)}{_p(b)} = {a * b}$", skill="multiplying integers")


def times_minus_one(rng):
    n = _signed(rng, 2, 99)
    return Exercise(f"Multiply: $-1 \\cdot {_p(n)}$", Number(-n),
                    hints=["Multiplying by $-1$ gives the opposite."],
                    solution=f"$-1 \\cdot {_p(n)} = {-n}$", skill="multiplying by −1")


def three_factors(rng):
    a, b, c = _signed(rng, 2, 6), _signed(rng, 2, 6), _signed(rng, 2, 6)
    return Exercise(f"Multiply: ${_p(a)}{_p(b)}{_p(c)}$", Number(a * b * c),
                    hints=["Multiply two at a time, from the left.",
                           "An odd number of negative factors gives a negative product."],
                    solution=f"${_p(a)}{_p(b)} = {a * b}$, then ${_p(a * b)}{_p(c)} = "
                             f"{a * b * c}$", skill="multiplying integers")


def divide_two_integers(rng):
    b, q = _signed(rng, 2, 12), _signed(rng, 2, 15)
    a = b * q
    return Exercise(f"Divide: ${a} \\div {_p(b)}$",
                    Number(q, mistakes={str(-q): "Check the sign of the quotient."}),
                    hints=["Divide the absolute values.",
                           "Same signs: positive. Different signs: negative."],
                    solution=f"${a} \\div {_p(b)} = {q}$ because ${_p(b)} \\cdot {_p(q)} = {a}$.",
                    skill="dividing integers")


def divide_as_a_fraction(rng):
    b, q = -rng.randint(2, 12), _signed(rng, 2, 12)
    return Exercise(f"Simplify: $\\frac{{{b * q}}}{{{b}}}$", Number(q),
                    hints=["The fraction bar means divide."],
                    solution=f"$\\frac{{{b * q}}}{{{b}}} = {q}$", skill="dividing integers")


def power_of_a_negative(rng):
    a, n = rng.randint(2, 6), rng.choice([2, 2, 3, 4])
    if n == 4:
        a = min(a, 4)
    shown, value = rng.choice([(f"(-{a})^{n}", (-a) ** n), (f"-{a}^{n}", -(a ** n))])
    other = -value if n % 2 == 0 else None
    return Exercise(f"Simplify: ${shown}$", Number(value, mistakes={str(other): "Look at the "
                                                                    "parentheses: what is the "
                                                                    "base?"} if other else {}),
                    hints=["With parentheses, the base is the negative number.",
                           "Without them, the exponent belongs to the number alone; then take "
                           "the opposite."],
                    solution=f"${shown} = {value}$", skill="powers of negatives")


def order_of_operations(rng):
    a, b, c = rng.randint(5, 30), _signed(rng, 2, 9), -rng.randint(2, 4)
    value = a - 3 * b + c ** 2
    return Exercise(f"Simplify: ${a} - 3{_p(b)} + {_p(c)}^2$", Number(value),
                    hints=["Exponents first, then multiply, then add and subtract left to right."],
                    solution=f"${a} - {_p(3 * b)} + {c * c} = {value}$",
                    skill="the order of operations")


def multiply_then_divide(rng):
    a, b = _signed(rng, 2, 9), _signed(rng, 2, 9)
    c = rng.choice([d for d in range(-9, 10) if d and (a * b) % d == 0])
    d = rng.randint(1, 9)
    value = a * b // c - d
    return Exercise(f"Simplify: ${a}{_p(b)} \\div {_p(c)} - {d}$", Number(value),
                    hints=["Multiply and divide from left to right, then subtract."],
                    solution=f"${a * b} \\div {_p(c)} - {d} = {a * b // c} - {d} = {value}$",
                    skill="the order of operations")


def evaluate_a_quadratic(rng):
    x, b = -rng.randint(1, 5), rng.randint(2, 6)
    value = 2 * x * x - b * x + 1
    return Exercise(f"Evaluate $2x^2 - {b}x + 1$ when $x = {x}$.", Number(value),
                    hints=[f"Put ${_p(x)}$ in for $x$ everywhere, keeping the parentheses.",
                           f"${_p(x)}^2 = {x * x}$."],
                    solution=f"$2{_p(x)}^2 - {b}{_p(x)} + 1 = {2 * x * x} + {-b * x} + 1 = "
                             f"{value}$", skill="evaluating")


def evaluate_a_product(rng):
    x, y = _signed(rng, 2, 9), _signed(rng, 2, 9)
    return Exercise(f"Evaluate $-3xy$ when $x = {x}$ and $y = {y}$.", Number(-3 * x * y),
                    hints=["Multiply the three factors: $-3$, $x$ and $y$."],
                    solution=f"$-3{_p(x)}{_p(y)} = {-3 * x * y}$", skill="evaluating")


def translate_a_quotient(rng):
    b, q = -rng.randint(2, 9), rng.randint(2, 12)
    c = _signed(rng, 2, 15)
    return Exercise(f"Translate and simplify: *the quotient of {b * q} and {b}, increased by "
                    f"{c}*.", Number(q + c),
                    hints=[f"*The quotient of {b * q} and {b}* is ${b * q} \\div {_p(b)}$."],
                    solution=f"${b * q} \\div {_p(b)} + {_p(c)} = {q} + {_p(c)} = {q + c}$",
                    skill="translating")


def stock_losses(rng):
    days, loss = rng.randint(3, 8), rng.randint(2, 15)
    return Exercise(f"A share loses \\${loss} of its value on each of {days} days. What is the "
                    "total change in its value, in dollars?", Number(-days * loss),
                    hints=["A loss is negative: multiply the days by the change each day."],
                    solution=f"${days}(-{loss}) = {-days * loss}$ dollars.",
                    skill="applications")
