"""Exercises for 10.4 Divide Monomials: the quotient property (either way round),
zero exponents, quotients to a power, and dividing monomials."""

import math

from vp6edu.answers import Exercise, Expression, Number


def _power(letter, p):
    return "" if p == 0 else letter if p == 1 else f"{letter}^{{{p}}}"


def larger_on_top(rng):
    n = rng.randint(1, 8)
    m = n + rng.randint(1, 9)
    letter = rng.choice("xyk")
    return Exercise(f"Simplify: $\\frac{{{letter}^{{{m}}}}}{{{letter}^{{{n}}}}}$",
                    Expression(f"{letter}^{m - n}", form="simplified",
                               mistakes={f"{letter}^{m // n}": "Dividing powers subtracts the "
                                                               "exponents."} if m % n == 0 else {}),
                    hints=["Same base: subtract the exponents."],
                    solution=f"${letter}^{{{m} - {n}}} = {_power(letter, m - n)}$",
                    skill="the quotient property")


def larger_below(rng):
    m = rng.randint(1, 8)
    n = m + rng.randint(1, 9)
    return Exercise(f"Simplify: $\\frac{{b^{{{m}}}}}{{b^{{{n}}}}}$",
                    Expression(f"1/b^{n - m}", form="simplified"),
                    hints=["The bigger power is below: the answer is 1 over a power."],
                    solution=f"$\\frac{{1}}{{b^{{{n} - {m}}}}} = \\frac{{1}}{{{_power('b', n - m)}}}$",
                    skill="the quotient property")


def numbers_with_exponents(rng):
    base = rng.choice([2, 3, 5, 10])
    m = rng.randint(3, 8)
    n = rng.randint(1, m - 1)
    return Exercise(f"Simplify to a number: $\\frac{{{base}^{{{m}}}}}{{{base}^{{{n}}}}}$",
                    Number(base ** (m - n)),
                    hints=["Subtract the exponents, then work out the power."],
                    solution=f"${base}^{{{m - n}}} = {base ** (m - n)}$",
                    skill="the quotient property")


def zero_exponent(rng):
    c = rng.choice([n for n in range(-12, 13) if n not in (0, 1)])
    shown, value = rng.choice([(f"({c}x)^0", 1), (f"{c}x^0", c), (f"{abs(c)}^0", 1)])
    return Exercise(f"Simplify: ${shown}$", Number(value),
                    hints=["Anything (but 0) to the power 0 is 1.", "Look at the base: what is "
                           "raised to the power 0?"],
                    solution=f"${shown} = {value}$", skill="zero exponents")


def quotient_to_a_power(rng):
    b, m = rng.randint(2, 5), rng.randint(2, 4)
    return Exercise(f"Simplify: $\\left(\\frac{{x}}{{{b}}}\\right)^{m}$",
                    Expression(f"x^{m}/{b ** m}", form="simplified"),
                    hints=["Raise the top and the bottom to the power."],
                    solution=f"$\\frac{{x^{m}}}{{{b ** m}}}$", skill="quotient to a power")


def letters_to_a_power(rng):
    p, q, m = rng.randint(1, 4), rng.randint(1, 4), rng.randint(2, 3)
    return Exercise(f"Simplify: $\\left(\\frac{{{_power('a', p)}}}{{{_power('b', q)}}}\\right)^{m}$",
                    Expression(f"a^{p * m}/b^{q * m}", form="simplified"),
                    hints=["Quotient to a power, then a power to a power."],
                    solution=f"$\\frac{{a^{{{p * m}}}}}{{b^{{{q * m}}}}}$",
                    skill="quotient to a power")


def divide_monomials(rng):
    q, d = rng.randint(2, 9), rng.choice([n for n in range(-9, 10) if n not in (0, 1)])
    m, n = rng.randint(4, 10), rng.randint(1, 3)
    return Exercise(f"Divide: $\\frac{{{q * d}m^{{{m}}}}}{{{d}m^{{{n}}}}}$",
                    Expression(f"{q}m^{m - n}", form="simplified"),
                    hints=["Divide the coefficients; subtract the exponents."],
                    solution=f"$\\frac{{{q * d}}}{{{d}}}m^{{{m} - {n}}} = {q}{_power('m', m - n)}$",
                    skill="dividing monomials")


def two_letters(rng):
    a, b = rng.randint(2, 9), rng.randint(2, 9)
    k = rng.randint(1, 5)
    top, bottom = a * k, b * k
    g = math.gcd(top, bottom)
    p1, p2 = rng.randint(1, 4), rng.randint(5, 8)  # (more p below)
    q1, q2 = rng.randint(5, 8), rng.randint(1, 4)  # (more q on top)
    num, den = top // g, bottom // g
    expected = f"{num}q^{q1 - q2}/({den}p^{p2 - p1})" if den != 1 else f"{num}q^{q1 - q2}/p^{p2 - p1}"
    return Exercise(f"Divide: $\\frac{{{top}p^{{{p1}}}q^{{{q1}}}}}{{{bottom}p^{{{p2}}}q^{{{q2}}}}}$",
                    Expression(expected, form="simplified"),
                    hints=[f"Simplify $\\frac{{{top}}}{{{bottom}}}$.",
                           "More $p$s below: they stay below; more $q$s on top: they stay on top."],
                    solution=f"$\\frac{{{num}{_power('q', q1 - q2)}}}{{{den if den != 1 else ''}"
                             f"{_power('p', p2 - p1)}}}$", skill="dividing monomials")


def several_properties(rng):
    a, m, n = rng.randint(2, 4), rng.randint(2, 4), rng.randint(1, 5)
    top = 2 * m
    return Exercise(f"Simplify: $\\frac{{({a}x^{{{m}}})^2}}{{x^{{{n}}}}}$",
                    Expression(f"{a * a}x^{top - n}" if top > n else
                               (f"{a * a}" if top == n else f"{a * a}/x^{n - top}"),
                               form="simplified"),
                    hints=[f"First $({a}x^{{{m}}})^2 = {a * a}x^{{{top}}}$.", "Then subtract the "
                           "exponents."],
                    solution=f"$\\frac{{{a * a}x^{{{top}}}}}{{x^{{{n}}}}}$, simplified.",
                    skill="several properties")


def area_over_a_side(rng):
    c, w, l = rng.randint(2, 6), rng.randint(1, 3), rng.randint(1, 4)
    area_c = c * rng.randint(2, 5)
    return Exercise(f"A rectangle's area is ${area_c}x^{{{w + l}}}$ and its width is ${c}x^{{{w}}}$. "
                    "Write its length as a monomial.", Expression(f"{area_c // c}x^{l}", form="simplified"),
                    hints=["Length is area divided by width."],
                    solution=f"$\\frac{{{area_c}x^{{{w + l}}}}}{{{c}x^{{{w}}}}} = "
                             f"{area_c // c}{_power('x', l)}$", skill="dividing monomials")
