"""Exercises for 4.3 Multiply and Divide Mixed Numbers and Complex Fractions: mixed
numbers multiplied and divided, translating, complex fractions, and the fraction bar
as a grouping symbol."""

from fractions import Fraction

from vp6edu.answers import Exercise, Number


def _f(q):
    q = Fraction(q)
    if q.denominator == 1:
        return str(q.numerator)
    return f"{'-' if q < 0 else ''}\\frac{{{abs(q.numerator)}}}{{{q.denominator}}}"


def _m(q):
    """A Fraction as a mixed number in TeX."""
    whole, part = divmod(abs(q), 1)
    sign = "-" if q < 0 else ""
    if part == 0:
        return f"{sign}{whole}"
    return sign + (f"{whole}" if whole else "") + f"\\frac{{{part.numerator}}}{{{part.denominator}}}"


def _mixed(rng):
    b = rng.randint(2, 8)
    return rng.randint(1, 5) + Fraction(rng.randint(1, b - 1), b)


def multiply_mixed_numbers(rng):
    p, q = _mixed(rng), _mixed(rng)
    return Exercise(f"Multiply: ${_m(p)} \\cdot {_m(q)}$", Number(p * q, form="simplest"),
                    hints=["Write both as improper fractions first.",
                           "Multiply, simplify, and write the answer as a mixed number."],
                    solution=f"${_f(p)} \\cdot {_f(q)} = {_f(p * q)} = {_m(p * q)}$",
                    skill="multiplying mixed numbers")


def mixed_times_a_whole_number(rng):
    p, n = _mixed(rng), rng.randint(2, 12)
    return Exercise(f"Multiply: ${n} \\cdot {_m(p)}$", Number(n * p, form="simplest"),
                    hints=[f"${_m(p)} = {_f(p)}$."],
                    solution=f"${n} \\cdot {_f(p)} = {_f(n * p)} = {_m(n * p)}$",
                    skill="multiplying mixed numbers")


def divide_mixed_numbers(rng):
    p, q = _mixed(rng), _mixed(rng)
    return Exercise(f"Divide: ${_m(p)} \\div {_m(q)}$", Number(p / q, form="simplest"),
                    hints=["Write both as improper fractions.",
                           "Multiply by the reciprocal of the second."],
                    solution=f"${_f(p)} \\cdot {_f(1 / q)} = {_f(p / q)}" +
                             (f" = {_m(p / q)}$" if p / q > 1 and (p / q).denominator > 1
                              else "$"), skill="dividing mixed numbers")


def divide_a_negative_mixed_number(rng):
    p, q = -_mixed(rng), Fraction(rng.randint(1, 5), rng.randint(6, 9))
    return Exercise(f"Divide: ${_m(p)} \\div {_f(q)}$", Number(p / q, form="simplest"),
                    hints=[f"${_m(p)} = {_f(p)}$; then multiply by ${_f(1 / q)}$."],
                    solution=f"${_f(p)} \\cdot {_f(1 / q)} = {_f(p / q)}$",
                    skill="dividing mixed numbers")


def translate_a_quotient(rng):
    p = Fraction(rng.randint(1, 8), rng.randint(9, 12)) * rng.choice([1, -1])
    q = Fraction(rng.randint(1, 5), rng.randint(2, 6))
    return Exercise(f"Translate and simplify: *the quotient of ${_f(p)}$ and ${_f(q)}$*.",
                    Number(p / q, form="simplest"),
                    hints=["*The quotient of a and b* is $a \\div b$."],
                    solution=f"${_f(p)} \\div {_f(q)} = {_f(p)} \\cdot {_f(1 / q)} = "
                             f"{_f(p / q)}$", skill="translating")


def translate_a_product(rng):
    p = Fraction(rng.randint(1, 5), rng.randint(6, 9))
    n = p.denominator * rng.randint(2, 9)
    return Exercise(f"Translate and simplify: *the product of ${_f(p)}$ and {n}*.",
                    Number(p * n),
                    hints=["*Product* means multiply."],
                    solution=f"${_f(p)} \\cdot {n} = {p * n}$", skill="translating")


def a_complex_fraction(rng):
    p, q = Fraction(rng.randint(1, 8), rng.randint(2, 9)), Fraction(rng.randint(1, 8),
                                                                     rng.randint(2, 9))
    p = p * rng.choice([1, -1])
    return Exercise(f"Simplify: $\\frac{{{_f(p)}}}{{{_f(q)}}}$", Number(p / q, form="simplest"),
                    hints=["The main fraction bar means divide.",
                           "Multiply the top by the reciprocal of the bottom."],
                    solution=f"${_f(p)} \\div {_f(q)} = {_f(p)} \\cdot {_f(1 / q)} = "
                             f"{_f(p / q)}$", skill="complex fractions")


def whole_over_a_fraction(rng):
    n, q = rng.randint(2, 12), Fraction(rng.randint(1, 5), rng.randint(6, 9))
    return Exercise(f"Simplify: $\\frac{{{n}}}{{{_f(q)}}}$", Number(n / q, form="simplest"),
                    hints=[f"${n} \\div {_f(q)}$: multiply by the reciprocal."],
                    solution=f"${n} \\cdot {_f(1 / q)} = {_f(n / q)}$", skill="complex fractions")


def fraction_bar_groups(rng):
    c = rng.randint(2, 5)
    r = rng.randint(1, 12)
    d = c * c + r  # (so the denominator, c² − d, is −r)
    bottom = -r
    a, b, e = rng.randint(1, 9), rng.randint(2, 6), rng.randint(1, 6)
    return Exercise(f"Simplify: $\\frac{{{a} + {b} \\cdot {e}}}{{{c}^2 - {d}}}$",
                    Number(Fraction(a + b * e, bottom), form="simplest"),
                    hints=["Simplify the numerator and the denominator first.",
                           "Then divide, with the integer sign rules."],
                    solution=f"$\\frac{{{a + b * e}}}{{{bottom}}} = "
                             f"{_f(Fraction(a + b * e, bottom))}$",
                    skill="the fraction bar")


def fraction_bar_to_a_fraction(rng):
    a, b, c, d = rng.randint(2, 9), rng.randint(2, 9), rng.randint(2, 6), rng.randint(2, 6)
    value = Fraction(a * b, c * d + c)
    return Exercise(f"Simplify: $\\frac{{{a} \\cdot {b}}}{{{c} \\cdot {d} + {c}}}$",
                    Number(value, form="simplest"),
                    hints=["Work out the top and the bottom.", "Then simplify the fraction."],
                    solution=f"$\\frac{{{a * b}}}{{{c * d + c}}} = {_f(value)}$",
                    skill="the fraction bar")


def servings(rng):
    portion = rng.choice([Fraction(1, 2), Fraction(1, 3), Fraction(1, 4), Fraction(2, 3),
                          Fraction(3, 4)])
    total = rng.randint(2, 6) + Fraction(rng.randint(1, 3), 4)
    servings = total / portion
    return Exercise(f"A pot holds ${_m(total)}$ quarts of soup. A serving is ${_f(portion)}$ of "
                    "a quart. How many servings are in the pot? (A mixed number if it isn't "
                    "whole.)", Number(servings, form="simplest"),
                    hints=["How many servings fit: divide."],
                    solution=f"${_f(total)} \\div {_f(portion)} = {_f(servings)}"
                             + (f" = {_m(servings)}$" if servings.denominator > 1 else "$"),
                    skill="word problems")


def area_of_a_garden(rng):
    p, q = _mixed(rng), _mixed(rng)
    return Exercise(f"A garden is ${_m(p)}$ yards long and ${_m(q)}$ yards wide. What is its "
                    "area, in square yards?", Number(p * q, form="simplest"),
                    hints=["Area: length times width, as improper fractions."],
                    solution=f"${_f(p)} \\cdot {_f(q)} = {_m(p * q)}$ square yards.",
                    skill="word problems")
