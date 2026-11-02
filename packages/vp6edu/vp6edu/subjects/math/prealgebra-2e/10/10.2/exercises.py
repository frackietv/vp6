"""Exercises for 10.2 Use Multiplication Properties of Exponents: powers of numbers,
the product, power and product-to-a-power properties, several together, and
multiplying monomials."""

from fractions import Fraction

from vp6edu.answers import Exercise, Expression, Number


def _mono(c, powers):
    """A monomial as text: c with each (letter, power)."""
    body = "".join(letter if p == 1 else f"{letter}^{p}" for letter, p in powers if p)
    if not body:
        return str(c)
    return ("-" if c == -1 else "" if c == 1 else str(c)) + body


def _tex(c, powers):
    body = "".join(letter if p == 1 else f"{letter}^{{{p}}}" for letter, p in powers if p)
    if not body:
        return str(c)
    return ("-" if c == -1 else "" if c == 1 else str(c)) + body


def _q(q):
    return str(q.numerator) if q.denominator == 1 else \
        f"\\frac{{{q.numerator}}}{{{q.denominator}}}"


def power_of_a_number(rng):
    base, exponent = rng.choice([(rng.randint(-5, -2), rng.randint(2, 4)),
                                 (Fraction(1, rng.randint(2, 4)), rng.randint(2, 3)),
                                 (rng.randint(2, 6), rng.randint(2, 4))])
    shown = f"({base})" if base < 0 else (f"\\left(\\frac{{1}}{{{Fraction(base).denominator}}}\\right)"
                                         if isinstance(base, Fraction) else str(base))
    return Exercise(f"Simplify: ${shown}^{exponent}$", Number(Fraction(base) ** exponent),
                    hints=[f"{exponent} factors of the base."],
                    solution=f"${shown}^{exponent} = {_q(Fraction(base) ** exponent)}$",
                    skill="exponents")


def product_property(rng):
    m, n = rng.randint(2, 12), rng.randint(2, 12)
    letter = rng.choice("xymn")
    return Exercise(f"Simplify: ${letter}^{{{m}}} \\cdot {letter}^{{{n}}}$",
                    Expression(f"{letter}^{m + n}", form="simplified",
                               mistakes={f"{letter}^{m * n}": "Multiplying powers of the same base "
                                                              "adds the exponents."}),
                    hints=["Same base: add the exponents."],
                    solution=f"${letter}^{{{m} + {n}}} = {letter}^{{{m + n}}}$",
                    skill="the product property")


def product_with_a_bare_letter(rng):
    n = rng.randint(2, 15)
    return Exercise(f"Simplify: $a \\cdot a^{{{n}}}$", Expression(f"a^{n + 1}", form="simplified"),
                    hints=["$a$ is $a^1$."],
                    solution=f"$a^{{1 + {n}}} = a^{{{n + 1}}}$", skill="the product property")


def product_of_numbers(rng):
    base = rng.choice([2, 3])
    m, n = rng.randint(1, 4), rng.randint(1, 4)
    return Exercise(f"Simplify ${base}^{m} \\cdot {base}^{n}$ to a number.",
                    Number(base ** (m + n)),
                    hints=["Add the exponents, then work out the power."],
                    solution=f"${base}^{{{m + n}}} = {base ** (m + n)}$",
                    skill="the product property")


def power_property(rng):
    m, n = rng.randint(2, 9), rng.randint(2, 6)
    letter = rng.choice("kpy")
    return Exercise(f"Simplify: $({letter}^{{{m}}})^{{{n}}}$",
                    Expression(f"{letter}^{m * n}", form="simplified",
                               mistakes={f"{letter}^{m + n}": "A power to a power multiplies the "
                                                              "exponents."}),
                    hints=["A power to a power: multiply the exponents."],
                    solution=f"${letter}^{{{m} \\cdot {n}}} = {letter}^{{{m * n}}}$",
                    skill="the power property")


def product_to_a_power(rng):
    c, m, n = rng.choice([-3, -2, 2, 3, 4, 5]), rng.randint(1, 4), rng.randint(2, 4)
    return Exercise(f"Simplify: $({_tex(c, [('y', m)])})^{n}$",
                    Expression(_mono(c ** n, [("y", m * n)]), form="simplified",
                               mistakes={_mono(c, [("y", m * n)]): f"Raise {c} to the power too."}),
                    hints=["Each factor is raised to the power: the number and the variable."],
                    solution=f"$({c})^{n}(y^{{{m}}})^{n} = {_tex(c ** n, [('y', m * n)])}$",
                    skill="product to a power")


def two_letters_to_a_power(rng):
    c, a, b, n = rng.randint(2, 5), rng.randint(1, 4), rng.randint(1, 3), rng.randint(2, 3)
    return Exercise(f"Simplify: $({_tex(c, [('a', a), ('b', b)])})^{n}$",
                    Expression(_mono(c ** n, [("a", a * n), ("b", b * n)]), form="simplified"),
                    hints=["Raise each factor to the power."],
                    solution=f"${_tex(c ** n, [('a', a * n), ('b', b * n)])}$",
                    skill="product to a power")


def several_properties(rng):
    a, b, c, d = rng.randint(2, 4), rng.randint(2, 3), rng.randint(2, 3), rng.randint(1, 6)
    total = a * b + d
    return Exercise(f"Simplify: $({c}n^{{{a}}})^{b} \\cdot n^{{{d}}}$",
                    Expression(_mono(c ** b, [("n", total)]), form="simplified"),
                    hints=[f"First $({c}n^{{{a}}})^{b} = {c ** b}n^{{{a * b}}}$.", "Then add the "
                           "exponents."],
                    solution=f"${c ** b}n^{{{a * b}}} \\cdot n^{{{d}}} = {_tex(c ** b, [('n', total)])}$",
                    skill="several properties")


def multiply_monomials(rng):
    c1, c2 = rng.choice([n for n in range(-9, 10) if n not in (0, 1)]), rng.randint(2, 9)
    m, n = rng.randint(1, 6), rng.randint(1, 6)
    return Exercise(f"Multiply: $({_tex(c1, [('a', m)])})({_tex(c2, [('a', n)])})$",
                    Expression(_mono(c1 * c2, [("a", m + n)]), form="simplified"),
                    hints=["Multiply the coefficients; add the exponents."],
                    solution=f"${c1} \\cdot {c2} \\cdot a^{{{m} + {n}}} = "
                             f"{_tex(c1 * c2, [('a', m + n)])}$", skill="multiplying monomials")


def multiply_two_variable_monomials(rng):
    c1, c2 = rng.randint(2, 8), rng.choice([-6, -5, -4, -3, -2, 2, 3, 4])
    x1, x2, y1, y2 = rng.randint(1, 5), rng.randint(1, 5), rng.randint(1, 5), rng.randint(1, 5)
    return Exercise(f"Multiply: $({_tex(c1, [('x', x1), ('y', y1)])})({_tex(c2, [('x', x2), ('y', y2)])})$",
                    Expression(_mono(c1 * c2, [("x", x1 + x2), ("y", y1 + y2)]), form="simplified"),
                    hints=["Multiply the coefficients; for each letter add the exponents."],
                    solution=f"${_tex(c1 * c2, [('x', x1 + x2), ('y', y1 + y2)])}$",
                    skill="multiplying monomials")


def area_of_a_square(rng):
    c, m = rng.randint(2, 9), rng.randint(1, 5)
    return Exercise(f"A square's side is ${_tex(c, [('x', m)])}$. Write its area as a monomial.",
                    Expression(_mono(c * c, [("x", 2 * m)]), form="simplified"),
                    hints=["Area is the side squared."],
                    solution=f"$({_tex(c, [('x', m)])})^2 = {_tex(c * c, [('x', 2 * m)])}$",
                    skill="multiplying monomials")
