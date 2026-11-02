"""Exercises for 8.4 Solve Equations with Fraction or Decimal Coefficients: clearing
fractions with the LCD (with terms on both sides and parentheses) and clearing
decimals with a power of ten."""

import math
from fractions import Fraction

from vp6edu.answers import Exercise, Number, Solutions


def _f(q):
    q = Fraction(q)
    if q.denominator == 1:
        return str(q.numerator)
    return f"{'-' if q < 0 else ''}\\frac{{{abs(q.numerator)}}}{{{q.denominator}}}"


def _lcm(*numbers):
    result = 1
    for n in numbers:
        result = result * n // math.gcd(result, n)
    return result


def _plus(q):
    return f"+ {_f(q)}" if q >= 0 else f"- {_f(-q)}"


def _signed(rng, low, high):
    return rng.choice([1, -1]) * rng.randint(low, high)


def fraction_coefficient_and_constant(rng):
    a = Fraction(rng.randint(1, 5), rng.choice((2, 3, 4, 6)))
    b = Fraction(rng.randint(1, 5), rng.choice((2, 3, 4, 6, 8)))
    x = Fraction(_signed(rng, 1, 12), rng.choice((1, 1, 2)))
    c = a * x + b
    lcd = _lcm(a.denominator, b.denominator, c.denominator)
    return Exercise(f"Solve: ${_f(a)}x {_plus(b)} = {_f(c)}$", Solutions([x]),
                    hints=[f"Multiply every term by the LCD, ${lcd}$."],
                    solution=f"${_f(a * lcd)}x {_plus(b * lcd)} = {_f(c * lcd)}$, so "
                             f"$x = {_f(x)}$.", skill="clearing fractions")


def variable_over_numbers(rng):
    p, q = rng.sample((2, 3, 4, 5, 6), 2)
    x = _lcm(p, q) * _signed(rng, 1, 6)
    b = rng.randint(1, 9)
    d = Fraction(x, p) - Fraction(x, q) + b
    lcd = _lcm(p, q)
    wrong = Fraction(d - b) / (Fraction(lcd, p) - Fraction(lcd, q))
    return Exercise(f"Solve: $\\frac{{x}}{{{p}}} + {b} = \\frac{{x}}{{{q}}} {_plus(d)}$",
                    Solutions([x], mistakes={f"x = {wrong}": "Multiply every term by the LCD, "
                                             "the constants too."} if wrong != x else {}),
                    hints=[f"Multiply every term by ${lcd}$, the constants too."],
                    solution=f"${lcd // p}x + {b * lcd} = {lcd // q}x {_plus(d * lcd)}$, so "
                             f"$x = {x}$.", skill="clearing fractions")


def fractions_with_parentheses(rng):
    n = rng.choice((2, 3, 4))
    a, b = rng.randint(2, 5), _signed(rng, 1, 5)
    c = rng.randint(1, a - 1)
    x = _signed(rng, 1, 9)
    d = (a - c) * x + b  # (so that (1/n)(n·a·m + n·b) = c·m + d at m = x)
    return Exercise(f"Solve: $\\frac{{1}}{{{n}}}({n * a}m {_plus(n * b)}) = {c}m {_plus(d)}$",
                    Solutions([x], variable="m"),
                    hints=["Distribute first: the fraction divides each term.",
                           "Then collect the m terms on the left."],
                    solution=f"${a}m {_plus(b)} = {c}m {_plus(d)}$; ${a - c}m = {d - b}$; "
                             f"$m = {x}$.", skill="clearing fractions")


def thirds_and_halves(rng):
    a, b = rng.randint(1, 5), rng.randint(1, 5)
    x = 6 * _signed(rng, 1, 5)
    rhs = Fraction(a * x, 3) - Fraction(b, 2)
    return Exercise(f"Solve: $\\frac{{{a}}}{{3}}n - \\frac{{{b}}}{{2}} = {_f(rhs)}$",
                    Solutions([x], variable="n"),
                    hints=["The LCD of 3 and 2 is 6."],
                    solution=f"${2 * a}n - {3 * b} = {_f(rhs * 6)}$, so $n = {x}$.",
                    skill="clearing fractions")


def decimal_coefficients(rng):
    a, c = rng.randint(2, 9), rng.randint(1, 9)
    while a == c:
        c += 1
    x = _signed(rng, 1, 15)
    b = Fraction(rng.randint(1, 50), 10)
    d = Fraction(a - c, 10) * x + b  # (tenths, since x is an integer)
    sign = "+" if d >= 0 else "-"
    return Exercise(f"Solve: ${a / 10:g}k + {float(b):g} = {c / 10:g}k {sign} {abs(float(d)):g}$",
                    Solutions([x], variable="k"),
                    hints=["Multiply every term by 10 to clear the decimals."],
                    solution=f"${a}k + {float(b * 10):g} = {c}k {sign} {abs(float(d * 10)):g}$, so "
                             f"$k = {x}$.", skill="clearing decimals")


def hundredths(rng):
    a = rng.choice((5, 10, 15, 20, 25))
    b = rng.choice((5, 10, 20))
    x = rng.randint(2, 30)
    extra = rng.randint(1, 9)
    total = Fraction(a * x + b * (x + extra), 100)
    return Exercise(f"Solve: ${a / 100:g}d + {b / 100:g}(d + {extra}) = {float(total):g}$",
                    Solutions([x], variable="d"),
                    hints=["Multiply every term by 100.", "Then distribute and combine."],
                    solution=f"${a}d + {b}(d + {extra}) = {a * x + b * (x + extra)}$; "
                             f"${a + b}d = {(a + b) * x}$; $d = {x}$.",
                    skill="clearing decimals")


def coins(rng):
    dimes = rng.randint(3, 30)
    quarters = rng.randint(3, 30)
    total = Fraction(10 * dimes + 25 * quarters, 100)
    return Exercise(f"A jar holds {quarters} quarters and some dimes, \\${float(total):.2f} in "
                    f"all. Solve $0.25({quarters}) + 0.10d = {float(total):.2f}$ for the number "
                    "of dimes $d$.", Number(dimes),
                    hints=["Multiply by 100 to work in cents."],
                    solution=f"${25 * quarters} + 10d = {10 * dimes + 25 * quarters}$, so "
                             f"$d = {dimes}$.", skill="clearing decimals")


def fraction_of_a_trip(rng):
    k = Fraction(rng.choice((1, 2, 3)), rng.choice((4, 5)))
    total = k.denominator * rng.randint(4, 30)
    left = total - k * total
    return Exercise(f"After driving ${_f(k)}$ of a trip, Leo has {left} km left. How long is the "
                    "trip, in km? Solve $t - \\frac{" + str(k.numerator) + "}{" +
                    str(k.denominator) + "}t = " + str(left) + "$.", Number(total),
                    hints=[f"Multiply every term by ${k.denominator}$."],
                    solution=f"${k.denominator}t - {k.numerator}t = {left * k.denominator}$; "
                             f"${k.denominator - k.numerator}t = {left * k.denominator}$; "
                             f"$t = {total}$.", skill="clearing fractions")


def mean_of_two(rng):
    a = rng.randint(50, 90)
    mean = rng.randint(70, 95)
    b = 2 * mean - a
    return Exercise(f"The mean of two test scores is {mean}. One is {a}. Solve "
                    f"$\\frac{{{a} + s}}{{2}} = {mean}$ for the other score $s$.", Number(b),
                    hints=["Multiply both sides by 2."],
                    solution=f"${a} + s = {2 * mean}$, so $s = {b}$.", skill="clearing fractions")


def same_denominator_both_sides(rng):
    b = rng.choice((3, 4, 5, 6))
    p, q = rng.sample(range(1, 2 * b), 2)
    x = b * _signed(rng, 1, 6)
    c = rng.randint(1, 9)
    e = Fraction(p - q, b) * x - c
    return Exercise(f"Solve: $\\frac{{{p}}}{{{b}}}x - {c} = \\frac{{{q}}}{{{b}}}x {_plus(e)}$",
                    Solutions([x]),
                    hints=[f"Multiply every term by ${b}$."],
                    solution=f"${p}x - {c * b} = {q}x {_plus(e * b)}$; ${p - q}x = "
                             f"{_f(e * b + c * b)}$; $x = {x}$.", skill="clearing fractions")
