"""Exercises for 7.3 Distributive Property: distributing whole numbers, fractions and
negatives, a minus sign in front, distributing then combining, and evaluating."""

from fractions import Fraction

from vp6edu.answers import Exercise, Expression, Number


def _f(q):
    q = Fraction(q)
    if q.denominator == 1:
        return str(q.numerator)
    return f"{'-' if q < 0 else ''}\\frac{{{abs(q.numerator)}}}{{{q.denominator}}}"


def _term(k, letter):
    """k·letter written as in algebra: x, -x, 3x."""
    return {1: letter, -1: f"-{letter}"}.get(k, f"{k}{letter}")


def _linear(k, letter, c):
    """kx + c in TeX, its sign written properly."""
    if not c:
        return _term(k, letter)
    return f"{_term(k, letter)} {'+' if c > 0 else '-'} {abs(c)}"


def distribute_a_whole_number(rng):
    a, b, c = rng.randint(2, 9), rng.randint(1, 9), rng.randint(1, 15)
    letter, sign = rng.choice("xyn"), rng.choice([1, -1])
    inner = _linear(b, letter, sign * c)
    return Exercise(f"Simplify: ${a}({inner})$", Expression(_linear(a * b, letter, a * sign * c),
                    form="expanded", mistakes={_linear(a * b, letter, sign * c): f"Distribute to "
                                               f"every term: {a} times {c} too."}),
                    hints=[f"Multiply ${a}$ by each term inside."],
                    solution=f"${a} \\cdot {_term(b, letter)} {'+' if sign > 0 else '-'} {a} "
                             f"\\cdot {c} = {_linear(a * b, letter, a * sign * c)}$",
                    skill="distributing")


def distribute_a_fraction(rng):
    d = rng.choice([2, 3, 4, 5, 6])
    n = rng.randint(1, d - 1)
    p = Fraction(n, d)
    b, c = d * rng.randint(1, 4), d * rng.randint(1, 5)
    return Exercise(f"Simplify: ${_f(p)}({b}a + {c})$",
                    Expression(_linear(p * b, "a", p * c), form="expanded"),
                    hints=[f"${_f(p)} \\cdot {b}a$ and ${_f(p)} \\cdot {c}$."],
                    solution=f"${_linear(int(p * b), 'a', int(p * c))}$", skill="distributing")


def distribute_a_decimal(rng):
    a = Fraction(rng.randint(1, 9), 10) + rng.randint(0, 2)
    b, c = rng.randint(2, 9), rng.randint(2, 20)
    return Exercise(f"Simplify: ${float(a):g}({b}x + {c})$",
                    Expression(f"{float(a * b):g}x + {float(a * c):g}", form="expanded"),
                    hints=["Multiply the decimal by each term."],
                    solution=f"${float(a * b):g}x + {float(a * c):g}$", skill="distributing")


def distribute_a_negative(rng):
    a, b, c = -rng.randint(2, 9), rng.randint(1, 9), rng.randint(1, 12)
    sign = rng.choice([1, -1])
    inner = _linear(b, "p", sign * c)
    return Exercise(f"Simplify: ${a}({inner})$",
                    Expression(_linear(a * b, "p", a * sign * c), form="expanded"),
                    hints=["A negative factor changes the sign of every term inside."],
                    solution=f"${_linear(a * b, 'p', a * sign * c)}$", skill="negatives")


def minus_parentheses(rng):
    b, c = rng.randint(2, 9), rng.randint(1, 15)
    sign = rng.choice([1, -1])
    return Exercise(f"Simplify: $-({_linear(b, 'y', sign * c)})$",
                    Expression(_linear(-b, "y", -sign * c), form="expanded"),
                    hints=["A minus sign in front is $-1$ times the parentheses."],
                    solution=f"${_linear(-b, 'y', -sign * c)}$", skill="negatives")


def subtract_a_product(rng):
    n, a, c = rng.randint(5, 20), rng.randint(2, 6), rng.randint(1, 9)
    sign = rng.choice([1, -1])
    constant = n - a * sign * c
    expected = _linear(-a, "x", constant)
    wrong = _linear((n - a), "x", (n - a) * sign * c)
    return Exercise(f"Simplify: ${n} - {a}({_linear(1, 'x', sign * c)})$",
                    Expression(expected, form="simplified", mistakes={wrong: "Don't subtract "
                               f"first: distribute the {a} before subtracting."}),
                    hints=[f"Distribute $-{a}$ first.", "Then combine the constants."],
                    solution=f"${n} - {a}x {'-' if sign > 0 else '+'} {a * c} = {expected}$",
                    skill="distributing and combining")


def distribute_twice(rng):
    a, b, c, d = rng.randint(2, 6), rng.randint(1, 9), rng.randint(2, 5), rng.randint(1, 9)
    if a == c:  # (the k terms would cancel)
        a += 1
    return Exercise(f"Simplify: ${a}(k + {b}) - ({c}k - {d})$",
                    Expression(_linear(a - c, "k", a * b + d), form="simplified"),
                    hints=[f"${a}k + {a * b}$, and $-{c}k + {d}$.", "Then combine like terms."],
                    solution=f"${a}k + {a * b} - {c}k + {d} = {_linear(a - c, 'k', a * b + d)}$",
                    skill="distributing and combining")


def evaluate_both_ways(rng):
    a, c = rng.randint(2, 9) * rng.choice([1, -1]), rng.randint(1, 9)
    x = rng.randint(-6, 6)
    return Exercise(f"Evaluate ${a}(x + {c})$ when $x = {x}$.", Number(a * (x + c)),
                    hints=["Parentheses first, or distribute first: both give the same."],
                    solution=f"${a}({x} + {c}) = {a} \\cdot {x + c} = {a * (x + c)}$",
                    skill="evaluating")


def evaluate_a_negative_factor(rng):
    a, b, c = -rng.randint(2, 6), rng.randint(2, 6), rng.randint(1, 9)
    y = rng.randint(-5, 6)
    value = a * (b * y - c)
    return Exercise(f"Evaluate ${a}({b}y - {c})$ when $y = {y}$.", Number(value),
                    hints=[f"Inside first: ${b} \\cdot ({y}) - {c} = {b * y - c}$."],
                    solution=f"${a} \\cdot ({b * y - c}) = {value}$", skill="evaluating")


def mental_math(rng):
    a, n = rng.randint(3, 9), rng.choice([98, 99, 101, 102, 199, 201, 49, 51])
    near = (n + 5) // 10 * 10
    return Exercise(f"Use the distributive property to work out ${a} \\cdot {n}$ in your head: "
                    f"${a}({near} {'-' if n < near else '+'} {abs(near - n)})$.", Number(a * n),
                    hints=[f"${a} \\cdot {near} {'-' if n < near else '+'} {a} \\cdot {abs(near - n)}$."],
                    solution=f"${a * near} {'-' if n < near else '+'} {a * abs(near - n)} = "
                             f"{a * n}$", skill="evaluating")
