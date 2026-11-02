"""Exercises for the Chapter 10 review: makers from each section's exercises.py (loaded
from the folders beside this one), then problems that mix the sections."""

from pathlib import Path

from vp6edu.answers import Exercise, Expression, Number, load_exercises

_CHAPTER = Path(__file__).resolve().parent.parent
_s1, _s2, _s3, _s4, _s5, _s6 = (load_exercises(_CHAPTER / section / "exercises.py")
                                for section in ("10.1", "10.2", "10.3", "10.4", "10.5", "10.6"))


def _from(maker, rng, section):
    exercise = maker(rng)
    exercise.skill = f"{exercise.skill or maker.__name__.replace('_', ' ')} ({section})"
    return exercise


def subtracting(rng):
    return _from(_s1.subtract_polynomials, rng, "10.1")


def evaluating(rng):
    return _from(_s1.evaluate, rng, "10.1")


def powers(rng):
    return _from(_s2.product_to_a_power, rng, "10.2")


def monomials(rng):
    return _from(_s2.multiply_monomials, rng, "10.2")


def binomials(rng):
    return _from(_s3.binomials_with_coefficients, rng, "10.3")


def squares(rng):
    return _from(_s3.square_of_a_binomial, rng, "10.3")


def quotients(rng):
    return _from(_s4.divide_monomials, rng, "10.4")


def zero_exponents(rng):
    return _from(_s4.zero_exponent, rng, "10.4")


def negative_exponents(rng):
    return _from(_s5.negative_exponent, rng, "10.5")


def scientific_notation(rng):
    return _from(_s5.small_to_scientific, rng, "10.5")


def factoring(rng):
    return _from(_s6.factor_with_a_variable_gcf, rng, "10.6")


def area_left(rng):
    a, b = rng.randint(1, 9), rng.randint(1, 9)
    return Exercise(f"A rectangle is $(x + {a})$ long and $(x + {b})$ wide. A square of side $x$ "
                    "is cut out of it. Write the area left as a polynomial.",
                    Expression(f"{a + b}x + {a * b}", form="simplified"),
                    hints=["The rectangle's area minus the square's, $x^2$."],
                    solution=f"$x^2 + {a + b}x + {a * b} - x^2 = {a + b}x + {a * b}$",
                    skill="mixed problems")


def light_travels(rng):
    seconds, exponent = rng.randint(2, 9), rng.randint(1, 5)
    distance = 3 * seconds * 10 ** (8 + exponent)
    return Exercise(f"Light travels about $3 \\times 10^8$ metres a second. How far does it go in "
                    f"${seconds} \\times 10^{{{exponent}}}$ seconds, in scientific notation?",
                    Number(distance, form="scientific"),
                    hints=["Multiply the decimal parts; add the exponents; adjust."],
                    solution=f"${3 * seconds} \\times 10^{{{8 + exponent}}}$" +
                             (f" $= {3 * seconds / 10:g} \\times 10^{{{9 + exponent}}}$"
                              if 3 * seconds >= 10 else ""),
                    skill="mixed problems")
