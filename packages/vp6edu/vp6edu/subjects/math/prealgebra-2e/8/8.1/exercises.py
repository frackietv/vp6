"""Exercises for 8.1 Solve Equations Using the Subtraction and Addition Properties of
Equality: integers, fractions and decimals; simplifying first; translating; and
applications."""

import math
from fractions import Fraction

from vp6edu.answers import Exercise, Number, Solutions


def _f(q):
    q = Fraction(q)
    if q.denominator == 1:
        return str(q.numerator)
    return f"{'-' if q < 0 else ''}\\frac{{{abs(q.numerator)}}}{{{q.denominator}}}"


def _signed(rng, low, high):
    return rng.choice([1, -1]) * rng.randint(low, high)


def _fraction(rng):
    b = rng.choice((2, 3, 4, 5, 6, 8, 10, 12))
    return Fraction(rng.choice([n for n in range(1, b) if math.gcd(n, b) == 1]), b)


def _plus(c):
    """'+ c' or '- |c|' for a term after another."""
    return f"+ {_f(c)}" if c >= 0 else f"- {_f(-c)}"


def integers(rng):
    x, a = _signed(rng, 1, 50), _signed(rng, 2, 40)
    letter = rng.choice("xyp")
    return Exercise(f"Solve: ${letter} {_plus(a)} = {x + a}$", Solutions([x], variable=letter),
                    hints=[f"{'Subtract' if a > 0 else 'Add'} ${abs(a)}$ on both sides."],
                    solution=f"${letter} = {x + a} {_plus(-a)} = {x}$", skill="integers")


def fractions(rng):
    x, a = _fraction(rng) * rng.choice([1, -1]), _fraction(rng)
    return Exercise(f"Solve: $y + {_f(a)} = {_f(x + a)}$", Solutions([x], variable="y"),
                    hints=[f"Subtract ${_f(a)}$ from both sides, with the LCD."],
                    solution=f"$y = {_f(x + a)} - {_f(a)} = {_f(x)}$", skill="fractions")


def decimals(rng):
    x = Fraction(_signed(rng, 1, 99), 10)
    a = Fraction(rng.randint(1, 99), 10)
    return Exercise(f"Solve: $n - {float(a):g} = {float(x - a):g}$", Solutions([x], variable="n"),
                    hints=[f"Add ${float(a):g}$ to both sides."],
                    solution=f"$n = {float(x - a):g} + {float(a):g} = {float(x):g}$",
                    skill="decimals")


def combine_like_terms_first(rng):
    a = rng.randint(2, 9)
    b, c = _signed(rng, 1, 15), _signed(rng, 1, 15)
    x = _signed(rng, 1, 20)
    right = x + b + c
    return Exercise(f"Solve: ${a + 1}m {_plus(b)} - {a}m {_plus(c)} = {right}$",
                    Solutions([x], variable="m"),
                    hints=[f"Combine like terms: ${a + 1}m - {a}m = m$ and ${b} {_plus(c)} = "
                           f"{b + c}$."],
                    solution=f"$m {_plus(b + c)} = {right}$, so $m = {x}$.",
                    skill="simplifying first")


def distribute_first(rng):
    a = rng.randint(3, 7)
    b = _signed(rng, 1, 9)
    x = _signed(rng, 1, 20)
    right = a * (x + b) - (a - 1) * x
    return Exercise(f"Solve: ${a}(x {_plus(b)}) - {a - 1}x = {right}$", Solutions([x]),
                    hints=["Distribute, then combine the $x$ terms.",
                           f"You should get $x {_plus(a * b)} = {right}$."],
                    solution=f"${a}x {_plus(a * b)} - {a - 1}x = {right}$, so $x {_plus(a * b)} = "
                             f"{right}$ and $x = {x}$.", skill="simplifying first")


def simplify_the_right_side(rng):
    x, a, c = _signed(rng, 1, 20), rng.randint(2, 30), rng.randint(2, 40)
    return Exercise(f"Solve: $k + {a} = {x + a + c} - {c}$", Solutions([x], variable="k"),
                    hints=[f"Simplify the right side first: ${x + a + c} - {c} = {x + a}$."],
                    solution=f"$k + {a} = {x + a}$, so $k = {x}$.", skill="simplifying first")


def translate_a_sum(rng):
    a, x = _signed(rng, 2, 30), _signed(rng, 2, 30)
    return Exercise(f"Translate and solve: *the sum of {a} and y is {a + x}*.",
                    Solutions([x], variable="y"),
                    hints=[f"${a} + y = {a + x}$."],
                    solution=f"$y = {a + x} - ({a}) = {x}$", skill="translating")


def translate_a_difference(rng):
    k = rng.randint(3, 9)
    x = _signed(rng, 2, 40)
    return Exercise(f"Translate and solve: *the difference of {k}n and {k - 1}n is {x}*.",
                    Solutions([x], variable="n"),
                    hints=[f"${k}n - {k - 1}n = {x}$: combine like terms."],
                    solution=f"$n = {x}$", skill="translating")


def price_of_a_bookmark(rng):
    book, mark = Fraction(rng.randint(500, 3000), 100), Fraction(rng.randint(50, 500), 100)
    return Exercise(f"Ines paid \\${float(book + mark):.2f} for a book and a bookmark. The book "
                    f"cost \\${float(book):.2f}. What did the bookmark cost, in dollars?",
                    Number(mark, places=2),
                    hints=[f"$b + {float(book):.2f} = {float(book + mark):.2f}$."],
                    solution=f"$b = {float(book + mark):.2f} - {float(book):.2f} = "
                             f"{float(mark):.2f}$", skill="applications")


def milk_needed(rng):
    have = rng.randint(0, 2) + Fraction(rng.choice([1, 3]), 4)
    more = rng.randint(1, 3) + Fraction(rng.choice([1, 2, 3]), 4)
    need = have + more
    return Exercise(f"A recipe needs ${_mixed(need)}$ cups of milk. Ana has ${_mixed(have)}$ cups. "
                    "How many more cups does she need? (A mixed number.)",
                    Number(more, form="simplest"),
                    hints=[f"$m + {_mixed(have)} = {_mixed(need)}$."],
                    solution=f"$m = {_mixed(need)} - {_mixed(have)} = {_mixed(more)}$",
                    skill="applications")


def _mixed(q):
    whole, part = divmod(q, 1)
    if part == 0:
        return str(whole)
    return (str(whole) if whole else "") + _f(part)


def temperature_dropped(rng):
    now, drop = _signed(rng, 1, 20), rng.randint(5, 30)
    return Exercise(f"The temperature dropped {drop} degrees overnight to ${now}$°F. What was it "
                    "before the drop?", Number(now + drop),
                    hints=[f"$t - {drop} = {now}$."],
                    solution=f"$t = {now} + {drop} = {now + drop}$°F", skill="applications")
