"""Exercises for 10.5 Integer Exponents and Scientific Notation: negative exponents,
exponent properties with them, scientific notation both ways, and multiplying and
dividing in scientific notation."""

from fractions import Fraction

from vp6edu.answers import Exercise, Expression, Number


def _text(q):
    q = Fraction(q)
    places = 0
    while (q * 10 ** places).denominator != 1:
        places += 1
    scaled = abs(q) * 10 ** places
    whole, part = divmod(int(scaled), 10 ** places)
    return ("-" if q < 0 else "") + f"{whole:,}".replace(",", "{,}") + \
        (f".{part:0{places}d}" if places else "")


def _scientific(rng, low, high):
    """A number a × 10^n with a of 1–3 digits: (value, a, n)."""
    digits = rng.choice([rng.randint(1, 9), rng.randint(11, 99), rng.randint(101, 999)])
    while digits % 10 == 0:
        digits += 1
    a = Fraction(digits, 10 ** (len(str(digits)) - 1))
    n = rng.randint(low, high)
    return a * Fraction(10) ** n, a, n


def negative_exponent(rng):
    base, n = rng.randint(2, 6), rng.randint(1, 3)
    return Exercise(f"Simplify: ${base}^{{-{n}}}$", Number(Fraction(1, base ** n), form="simplest",
                    mistakes={str(-base ** n): "A negative exponent is a reciprocal, not a "
                                               "negative number."}),
                    hints=["$a^{-n} = \\frac{1}{a^n}$."],
                    solution=f"$\\frac{{1}}{{{base}^{n}}} = \\frac{{1}}{{{base ** n}}}$",
                    skill="negative exponents")


def one_over_a_negative_exponent(rng):
    base, n = rng.randint(2, 5), rng.randint(1, 3)
    return Exercise(f"Simplify: $\\frac{{1}}{{{base}^{{-{n}}}}}$", Number(base ** n),
                    hints=["$\\frac{1}{a^{-n}} = a^n$."],
                    solution=f"${base}^{n} = {base ** n}$", skill="negative exponents")


def variable_with_a_negative_exponent(rng):
    n = rng.randint(1, 8)
    c = rng.randint(2, 9)
    return Exercise(f"Write ${c}y^{{-{n}}}$ with a positive exponent.",
                    Expression(f"{c}/y^{n}", form="simplified",
                               mistakes={f"1/({c}y^{n})": f"The exponent belongs to y alone: the {c} "
                                                          "stays on top."}),
                    hints=["Only $y$ has the negative exponent."],
                    solution=f"$\\frac{{{c}}}{{y^{{{n}}}}}$", skill="negative exponents")


def product_with_negative_exponents(rng):
    a, b = rng.randint(2, 9), rng.randint(2, 9)
    total = b - a
    while total == 0:
        b += 1
        total = b - a
    expected = f"m^{total}" if total > 0 else f"1/m^{-total}"
    return Exercise(f"Simplify $m^{{-{a}}} \\cdot m^{{{b}}}$, with a positive exponent.",
                    Expression(expected, form="simplified"),
                    hints=["Add the exponents: $-" + str(a) + f" + {b}$."],
                    solution=f"$m^{{{total}}}$" + ("" if total > 0 else
                                                   f" $= \\frac{{1}}{{m^{{{-total}}}}}$"),
                    skill="integer exponents")


def power_of_a_negative_power(rng):
    a, b = rng.randint(1, 5), rng.randint(2, 4)
    return Exercise(f"Simplify $(k^{{-{a}}})^{b}$, with a positive exponent.",
                    Expression(f"1/k^{a * b}", form="simplified"),
                    hints=["Multiply the exponents, then write the reciprocal."],
                    solution=f"$k^{{-{a * b}}} = \\frac{{1}}{{k^{{{a * b}}}}}$",
                    skill="integer exponents")


def large_to_scientific(rng):
    value, a, n = _scientific(rng, 3, 10)
    return Exercise(f"Write ${_text(value)}$ in scientific notation (type it like `4.8*10^7`).",
                    Number(value, form="scientific"),
                    hints=["Move the point to just after the first digit; count the places."],
                    solution=f"${_text(a)} \\times 10^{{{n}}}$", skill="scientific notation")


def small_to_scientific(rng):
    value, a, n = _scientific(rng, -8, -1)
    return Exercise(f"Write ${_text(value)}$ in scientific notation (type it like `7.2*10^-4`).",
                    Number(value, form="scientific"),
                    hints=["Move the point right to just after the first nonzero digit.",
                           "A small number has a negative exponent."],
                    solution=f"${_text(a)} \\times 10^{{{n}}}$", skill="scientific notation")


def scientific_to_decimal(rng):
    value, a, n = _scientific(rng, -6, 7)
    return Exercise(f"Write ${_text(a)} \\times 10^{{{n}}}$ as a decimal.",
                    Number(value, form="decimal" if n < 0 else None),
                    hints=[f"Move the point {abs(n)} places {'right' if n > 0 else 'left'}."],
                    solution=f"${_text(value)}$", skill="scientific notation")


def multiply_in_scientific(rng):
    a, b = rng.randint(2, 9), rng.randint(2, 9)
    m, n = rng.randint(-6, 8), rng.randint(-6, 8)
    value = Fraction(a * b) * Fraction(10) ** (m + n)
    return Exercise(f"Multiply $({a} \\times 10^{{{m}}})({b} \\times 10^{{{n}}})$ and give the "
                    "answer in scientific notation.", Number(value, form="scientific"),
                    hints=["Multiply the decimal parts; add the exponents.",
                           "If the decimal part is 10 or more, adjust it."],
                    solution=f"${a * b} \\times 10^{{{m + n}}}$" +
                             (f" $= {_text(Fraction(a * b, 10))} \\times 10^{{{m + n + 1}}}$"
                              if a * b >= 10 else ""), skill="multiplying and dividing")


def divide_in_scientific(rng):
    q, b = rng.randint(1, 4), rng.randint(2, 4)
    a = q * b
    m, n = rng.randint(2, 12), rng.randint(-4, 6)
    value = Fraction(q) * Fraction(10) ** (m - n)
    return Exercise(f"Divide $\\frac{{{a} \\times 10^{{{m}}}}}{{{b} \\times 10^{{{n}}}}}$ and give "
                    "the answer in scientific notation.", Number(value, form="scientific"),
                    hints=["Divide the decimal parts; subtract the exponents."],
                    solution=f"${q} \\times 10^{{{m - n}}}$", skill="multiplying and dividing")
