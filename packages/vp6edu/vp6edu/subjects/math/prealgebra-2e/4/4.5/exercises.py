"""Exercises for 4.5 Add and Subtract Fractions with Different Denominators: the LCD,
equivalent fractions with it, sums and differences, choosing the operation, the order
of operations and evaluating."""

import math
from fractions import Fraction

from vp6edu.answers import Exercise, Expression, Number

_DENOMINATORS = (2, 3, 4, 5, 6, 8, 9, 10, 12, 15)


def _f(q):
    q = Fraction(q)
    if q.denominator == 1:
        return str(q.numerator)
    return f"{'-' if q < 0 else ''}\\frac{{{abs(q.numerator)}}}{{{q.denominator}}}"


def _paren(q):
    return f"\\left({_f(q)}\\right)" if q < 0 else _f(q)


def _lcm(a, b):
    return a * b // math.gcd(a, b)


def _two(rng):
    """Two proper fractions with different denominators, in lowest terms."""
    b, d = rng.sample(_DENOMINATORS, 2)
    p = Fraction(rng.choice([n for n in range(1, b) if math.gcd(n, b) == 1]), b)
    q = Fraction(rng.choice([n for n in range(1, d) if math.gcd(n, d) == 1]), d)
    return p, q


def _rewrite(p, q):
    lcd = _lcm(p.denominator, q.denominator)
    return (f"\\frac{{{p.numerator * lcd // p.denominator}}}{{{lcd}}}",
            f"\\frac{{{q.numerator * lcd // q.denominator}}}{{{lcd}}}")


def find_the_lcd(rng):
    b, d = rng.sample(_DENOMINATORS, 2)
    lcd = _lcm(b, d)
    return Exercise(f"Find the least common denominator of $\\frac{{1}}{{{b}}}$ and "
                    f"$\\frac{{1}}{{{d}}}$.",
                    Number(lcd, mistakes={str(b * d): "That's a common denominator, but not the "
                                          "least."} if b * d != lcd else {}),
                    hints=["The LCD is the LCM of the denominators."],
                    solution=f"The LCM of ${b}$ and ${d}$ is ${lcd}$.", skill="the LCD")


def rewrite_with_the_lcd(rng):
    p, q = _two(rng)
    lcd = _lcm(p.denominator, q.denominator)
    return Exercise(f"Rewrite ${_f(p)}$ with the LCD of ${_f(p)}$ and ${_f(q)}$, which is ${lcd}$. "
                    "What is its numerator?", Number(p.numerator * lcd // p.denominator),
                    hints=[f"${p.denominator}$ times what is ${lcd}$? Multiply the top by it too."],
                    solution=f"${_f(p)} = {_rewrite(p, q)[0]}$", skill="equivalent fractions")


def add_with_different_denominators(rng):
    p, q = _two(rng)
    wrong = Fraction(p.numerator + q.numerator, p.denominator + q.denominator)
    first, second = _rewrite(p, q)
    return Exercise(f"Add: ${_f(p)} + {_f(q)}$", Number(p + q, form="simplest", mistakes={
                        str(wrong): "Don't add the denominators: rewrite with the LCD."}),
                    hints=["Find the LCD and rewrite both fractions with it.",
                           "Add the numerators, then simplify."],
                    solution=f"${first} + {second} = {_f(p + q)}$", skill="adding")


def subtract_with_different_denominators(rng):
    p, q = _two(rng)
    first, second = _rewrite(p, q)
    return Exercise(f"Subtract: ${_f(p)} - {_f(q)}$", Number(p - q, form="simplest"),
                    hints=["Rewrite both with the LCD, then subtract the numerators."],
                    solution=f"${first} - {second} = {_f(p - q)}$", skill="subtracting")


def add_a_negative(rng):
    p, q = _two(rng)
    p = -p
    return Exercise(f"Add: ${_f(p)} + {_f(q)}$", Number(p + q, form="simplest"),
                    hints=["Rewrite with the LCD; then add the numerators as integers."],
                    solution=f"${_f(p)} + {_f(q)} = {_f(p + q)}$", skill="adding")


def fraction_and_a_whole_number(rng):
    p = _two(rng)[0]
    n = rng.randint(1, 5)
    return Exercise(f"Subtract: ${n} - {_f(p)}$", Number(n - p, form="simplest"),
                    hints=[f"Write ${n}$ as a fraction with denominator ${p.denominator}$."],
                    solution=f"$\\frac{{{n * p.denominator}}}{{{p.denominator}}} - {_f(p)} = "
                             f"{_f(n - p)}$", skill="subtracting")


def add_with_a_variable(rng):
    b, d = rng.sample((2, 3, 4, 5, 6), 2)
    c = rng.randint(1, d - 1)
    lcd = _lcm(b, d)
    return Exercise(f"Add, as one fraction: $\\frac{{x}}{{{b}}} + \\frac{{{c}}}{{{d}}}$",
                    Expression(f"({lcd // b}x + {c * lcd // d})/{lcd}"),
                    hints=[f"The LCD is ${lcd}$."],
                    solution=f"$\\frac{{{lcd // b}x}}{{{lcd}}} + \\frac{{{c * lcd // d}}}{{{lcd}}} "
                             f"= \\frac{{{lcd // b}x + {c * lcd // d}}}{{{lcd}}}$",
                    skill="adding")


def which_operation(rng):
    p, q = _two(rng)
    op = rng.choice(["+", "-", "\\cdot", "\\div"])
    value = {"+": p + q, "-": p - q, "\\cdot": p * q, "\\div": p / q}[op]
    return Exercise(f"Simplify: ${_f(p)} {op} {_f(q)}$", Number(value, form="simplest"),
                    hints=["Adding or subtracting needs the LCD; multiplying or dividing doesn't."],
                    solution=f"${_f(p)} {op} {_f(q)} = {_f(value)}$", skill="fraction operations")


def order_of_operations(rng):
    p, q = _two(rng)
    r = Fraction(1, rng.choice([2, 3]))
    value = r ** 2 + p * q
    return Exercise(f"Simplify: $\\left({_f(r)}\\right)^2 + {_f(p)} \\cdot {_f(q)}$",
                    Number(value, form="simplest"),
                    hints=["The power first, then the product, then add with the LCD."],
                    solution=f"${_f(r ** 2)} + {_f(p * q)} = {_f(value)}$",
                    skill="the order of operations")


def complex_fraction_of_sums(rng):
    p, q = _two(rng)
    r, s = _two(rng)
    if r == s or r - s == 0:
        s = s / 2
    value = (p + q) / (r - s)
    return Exercise(f"Simplify: $\\frac{{{_f(p)} + {_f(q)}}}{{{_f(r)} - {_f(s)}}}$",
                    Number(value, form="simplest"),
                    hints=["Simplify the top and the bottom first.", "Then divide."],
                    solution=f"$\\frac{{{_f(p + q)}}}{{{_f(r - s)}}} = {_f(value)}$",
                    skill="complex fractions")


def evaluate_with_fractions(rng):
    p, q = _two(rng)
    x = -p if rng.random() < 0.5 else p
    return Exercise(f"Evaluate $x + {_f(q)}$ when $x = {_f(x)}$.",
                    Number(x + q, form="simplest"),
                    hints=["Put the value in, then add with the LCD."],
                    solution=f"${_f(x)} + {_f(q)} = {_f(x + q)}$", skill="evaluating")


def board_cut(rng):
    p, q = _two(rng)
    while p + q >= 1:
        p, q = p / 2, q
    return Exercise(f"From a board, ${_f(p)}$ of it is cut off, then ${_f(q)}$ of it. What "
                    "fraction of the board has been cut off?", Number(p + q, form="simplest"),
                    hints=["Add the two fractions, with the LCD."],
                    solution=f"${_f(p)} + {_f(q)} = {_f(p + q)}$", skill="word problems")
