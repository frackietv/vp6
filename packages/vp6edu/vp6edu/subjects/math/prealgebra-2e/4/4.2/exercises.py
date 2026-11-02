"""Exercises for 4.2 Multiply and Divide Fractions: simplifying, multiplying (whole
numbers and signs too), reciprocals, dividing, and problems in words."""

from fractions import Fraction

from vp6edu.answers import Exercise, Number


def _f(q):
    """A Fraction in TeX, its sign in front."""
    q = Fraction(q)
    if q.denominator == 1:
        return str(q.numerator)
    return f"{'-' if q < 0 else ''}\\frac{{{abs(q.numerator)}}}{{{q.denominator}}}"


def _paren(q):
    return f"\\left({_f(q)}\\right)" if q < 0 else _f(q)


def _proper(rng, top=12):
    b = rng.randint(2, top)
    return Fraction(rng.randint(1, b - 1), b)


def simplify_a_fraction(rng):
    q = _proper(rng, 9)
    k = rng.randint(2, 12)
    a, b = q.numerator * k, q.denominator * k
    return Exercise(f"Simplify: $\\frac{{{a}}}{{{b}}}$", Number(q, form="simplest"),
                    hints=[f"What factor do ${a}$ and ${b}$ share?",
                           "Divide it out of both; keep going until no factor is shared."],
                    solution=f"$\\frac{{{a}}}{{{b}}} = \\frac{{{q.numerator} \\cdot {k}}}"
                             f"{{{q.denominator} \\cdot {k}}} = {_f(q)}$",
                    skill="simplifying fractions")


def simplify_a_negative(rng):
    q = -_proper(rng, 9)
    k = rng.randint(2, 9)
    a, b = abs(q.numerator) * k, q.denominator * k
    return Exercise(f"Simplify: $-\\frac{{{a}}}{{{b}}}$", Number(q, form="simplest"),
                    hints=["Simplify the fraction; the sign stays."],
                    solution=f"$-\\frac{{{a}}}{{{b}}} = {_f(q)}$", skill="simplifying fractions")


def multiply_two_fractions(rng):
    p, q = _proper(rng), _proper(rng)
    return Exercise(f"Multiply: ${_f(p)} \\cdot {_f(q)}$", Number(p * q, form="simplest"),
                    hints=["Multiply the numerators and the denominators.", "Then simplify."],
                    solution=f"$\\frac{{{p.numerator} \\cdot {q.numerator}}}{{{p.denominator} "
                             f"\\cdot {q.denominator}}} = {_f(p * q)}$",
                    skill="multiplying fractions")


def multiply_with_signs(rng):
    p, q = _proper(rng) * rng.choice([1, -1]), -_proper(rng)
    return Exercise(f"Multiply: ${_f(p)} \\cdot {_paren(q)}$", Number(p * q, form="simplest",
                    mistakes={str(-p * q): "Check the sign: the integer rules apply."}),
                    hints=["Same signs give a positive product, different signs a negative one."],
                    solution=f"${_f(p)} \\cdot {_paren(q)} = {_f(p * q)}$",
                    skill="multiplying fractions")


def whole_number_times_a_fraction(rng):
    q = _proper(rng)
    n = rng.randint(2, 30)
    return Exercise(f"Multiply: ${n} \\cdot {_f(q)}$", Number(n * q, form="simplest"),
                    hints=[f"Write ${n}$ as $\\frac{{{n}}}{{1}}$."],
                    solution=f"$\\frac{{{n} \\cdot {q.numerator}}}{{{q.denominator}}} = "
                             f"{_f(n * q)}$", skill="multiplying fractions")


def a_fraction_of_a_number(rng):
    q = _proper(rng, 8)
    n = q.denominator * rng.randint(2, 15)
    return Exercise(f"What is ${_f(q)}$ of ${n}$?", Number(q * n),
                    hints=["*Of* means multiply."],
                    solution=f"${_f(q)} \\cdot {n} = {q * n}$", skill="multiplying fractions")


def reciprocal(rng):
    q = _proper(rng) * rng.choice([1, -1])
    q = q if rng.random() < 0.7 else Fraction(rng.randint(2, 12))
    return Exercise(f"What is the reciprocal of ${_f(q)}$?", Number(1 / q, mistakes={
                        str(-1 / q): "A reciprocal has the same sign."}),
                    hints=["Turn the fraction upside down; a whole number $n$ is "
                           "$\\frac{n}{1}$."],
                    solution=f"${_f(q)} \\cdot {_paren(1 / q)} = 1$: ${_f(1 / q)}$.",
                    skill="reciprocals")


def divide_two_fractions(rng):
    p, q = _proper(rng), _proper(rng)
    return Exercise(f"Divide: ${_f(p)} \\div {_f(q)}$", Number(p / q, form="simplest",
                    mistakes={str(p * q): "Multiply by the reciprocal of the divisor."}),
                    hints=["Dividing is multiplying by the reciprocal.",
                           f"${_f(p)} \\cdot {_f(1 / q)}$."],
                    solution=f"${_f(p)} \\cdot {_f(1 / q)} = {_f(p / q)}$",
                    skill="dividing fractions")


def divide_by_a_whole_number(rng):
    p, n = -_proper(rng), rng.randint(2, 9)
    return Exercise(f"Divide: ${_f(p)} \\div {n}$", Number(p / n, form="simplest"),
                    hints=[f"The reciprocal of ${n}$ is $\\frac{{1}}{{{n}}}$."],
                    solution=f"${_f(p)} \\cdot \\frac{{1}}{{{n}}} = {_f(p / n)}$",
                    skill="dividing fractions")


def how_many_pieces(rng):
    size = Fraction(1, rng.choice([2, 3, 4, 6, 8]))
    length = rng.randint(2, 12)
    return Exercise(f"A ribbon {length} feet long is cut into pieces ${_f(size)}$ of a foot long. "
                    "How many pieces are there?", Number(length / size),
                    hints=[f"How many ${_f(size)}$s fit in ${length}$? Divide."],
                    solution=f"${length} \\div {_f(size)} = {length} \\cdot {size.denominator} = "
                             f"{length * size.denominator}$ pieces.", skill="word problems")


def part_of_a_class(rng):
    q = _proper(rng, 6)
    students = q.denominator * rng.randint(4, 8)
    return Exercise(f"${_f(q)}$ of the {students} students in a class walk to school. How many "
                    "walk?", Number(q * students),
                    hints=["*Of* means multiply."],
                    solution=f"${_f(q)} \\cdot {students} = {q * students}$ students.",
                    skill="word problems")


def area_of_a_tile(rng):
    p, q = _proper(rng, 8), _proper(rng, 8)
    return Exercise(f"A rectangular tile is ${_f(p)}$ of a foot long and ${_f(q)}$ of a foot "
                    "wide. What is its area, in square feet?", Number(p * q, form="simplest"),
                    hints=["Area is length times width."],
                    solution=f"${_f(p)} \\cdot {_f(q)} = {_f(p * q)}$ square feet.",
                    skill="word problems")
