"""Exercises for 7.4 Properties of Identity, Inverses, and Zero: identities, additive
and multiplicative inverses, the properties of zero, and simplifying with them."""

from fractions import Fraction

from vp6edu.answers import Choice, Exercise, Expression, Number

_NAMES = ["identity property of addition", "identity property of multiplication",
          "inverse property of addition", "inverse property of multiplication"]


def _f(q):
    q = Fraction(q)
    if q.denominator == 1:
        return str(q.numerator)
    return f"{'-' if q < 0 else ''}\\frac{{{abs(q.numerator)}}}{{{q.denominator}}}"


def _number(rng):
    return Fraction(rng.choice([1, -1]) * rng.randint(1, 9), rng.randint(2, 9)) or Fraction(1, 2)


def name_the_property(rng):
    q = _number(rng)
    kind = rng.randint(0, 3)
    shown = [f"{_f(q)} + 0 = {_f(q)}", f"{_f(q)} \\cdot 1 = {_f(q)}",
             f"{_f(q)} + \\left({_f(-q)}\\right) = 0", f"{_f(q)} \\cdot {_f(1 / q)} = 1"][kind]
    return Exercise(f"Which property does ${shown}$ show?", Choice("ABCD"[kind], _NAMES),
                    hints=["Identity: adding 0 or multiplying by 1. Inverse: getting 0 or 1."],
                    solution=f"The {_NAMES[kind]}.", skill="naming the properties")


def additive_inverse(rng):
    q = _number(rng)
    return Exercise(f"What is the additive inverse of ${_f(q)}$?", Number(-q),
                    hints=["The additive inverse is the opposite: they add to 0."],
                    solution=f"${_f(q)} + \\left({_f(-q)}\\right) = 0$: ${_f(-q)}$.",
                    skill="inverses")


def multiplicative_inverse(rng):
    q = _number(rng)
    return Exercise(f"What is the multiplicative inverse of ${_f(q)}$?",
                    Number(1 / q, mistakes={str(-1 / q): "A reciprocal keeps the sign."}),
                    hints=["The multiplicative inverse is the reciprocal: they multiply to 1."],
                    solution=f"${_f(q)} \\cdot {_f(1 / q)} = 1$: ${_f(1 / q)}$.",
                    skill="inverses")


def inverse_of_a_decimal(rng):
    d = rng.choice([Fraction(1, 4), Fraction(1, 2), Fraction(1, 5), Fraction(1, 10),
                    Fraction(5, 4), Fraction(2, 5)])
    return Exercise(f"What is the multiplicative inverse of ${float(d):g}$?",
                    Number(1 / d, form="any"),
                    hints=[f"Write ${float(d):g}$ as a fraction first."],
                    solution=f"${float(d):g} = {_f(d)}$, whose reciprocal is ${_f(1 / d)}$.",
                    skill="inverses")


def zero_over_a_number(rng):
    n = rng.randint(2, 50) * rng.choice([1, -1])
    over_zero = rng.random() < 0.5
    shown = f"\\frac{{{n}}}{{0}}" if over_zero else f"\\frac{{0}}{{{n}}}"
    return Exercise(f"Simplify ${shown}$: is it 0, or undefined?",
                    Choice("B" if over_zero else "A", ["0", "undefined"]),
                    hints=["Zero divided by a number is 0; a number divided by zero is undefined."],
                    solution="Undefined: no number times 0 makes " + f"${n}$." if over_zero else
                    "$0$: zero shared out is still zero.", skill="the properties of zero")


def times_zero(rng):
    a, b = rng.randint(11, 99), rng.randint(11, 99)
    return Exercise(f"Simplify: ${a} \\cdot {b} \\cdot 0$", Number(0),
                    hints=["Anything times 0 is 0."],
                    solution="$0$", skill="the properties of zero")


def opposites_cancel(rng):
    a = Fraction(rng.randint(11, 99), 10)
    b = rng.randint(-20, 20) or 7
    return Exercise(f"Simplify: ${float(a):g} + ({b}) + (-{float(a):g})$", Number(b),
                    hints=[f"${float(a):g}$ and $-{float(a):g}$ are additive inverses."],
                    solution=f"$0 + ({b}) = {b}$", skill="simplifying")


def reciprocals_cancel(rng):
    q = abs(_number(rng))
    while q == 1:
        q = Fraction(3, 4)
    n = rng.randint(11, 99)
    return Exercise(f"Simplify: ${_f(q)} \\cdot {n} \\cdot {_f(1 / q)}$", Number(n),
                    hints=["Two factors are multiplicative inverses."],
                    solution=f"$1 \\cdot {n} = {n}$", skill="simplifying")


def coefficient_cancels(rng):
    a, b = rng.randint(2, 9), rng.randint(2, 15)
    letter = rng.choice("xyn")
    return Exercise(f"Simplify: $\\frac{{{a}}}{{{b}}}({b}{letter})$", Expression(f"{a}{letter}"),
                    hints=[f"Regroup: $\\left(\\frac{{{a}}}{{{b}}} \\cdot {b}\\right){letter}$."],
                    solution=f"${a}{letter}$", skill="simplifying")


def zero_over_an_expression(rng):
    c = rng.randint(1, 9)
    return Exercise(f"Simplify $\\frac{{0}}{{m + {c}}}$, where $m \\ne -{c}$.", Number(0),
                    hints=["The denominator isn't zero."],
                    solution="$0$", skill="the properties of zero")
