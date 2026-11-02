"""Exercises for the Chapter 7 review: makers from each section's exercises.py (loaded
from the folders beside this one), then problems that mix the sections."""

from pathlib import Path

from vp6edu.answers import Exercise, Expression, Number, load_exercises

_CHAPTER = Path(__file__).resolve().parent.parent
_s1, _s2, _s3, _s4, _s5 = (load_exercises(_CHAPTER / section / "exercises.py")
                           for section in ("7.1", "7.2", "7.3", "7.4", "7.5"))


def _from(maker, rng, section):
    exercise = maker(rng)
    exercise.skill = f"{exercise.skill or maker.__name__.replace('_', ' ')} ({section})"
    return exercise


def rational_or_not(rng):
    return _from(_s1.root_rational_or_not, rng, "7.1")


def sets_of_numbers(rng):
    return _from(_s1.sets_of_a_number, rng, "7.1")


def properties(rng):
    return _from(_s2.name_the_property, rng, "7.2")


def easy_pairs(rng):
    return _from(_s2.fractions_that_make_one, rng, "7.2")


def distributing(rng):
    return _from(_s3.distribute_a_negative, rng, "7.3")


def distributing_and_combining(rng):
    return _from(_s3.subtract_a_product, rng, "7.3")


def inverses(rng):
    return _from(_s4.multiplicative_inverse, rng, "7.4")


def zero(rng):
    return _from(_s4.zero_over_a_number, rng, "7.4")


def us_units(rng):
    return _from(_s5.us_to_smaller, rng, "7.5")


def metric_units(rng):
    return _from(_s5.metric_conversion, rng, "7.5")


def temperatures(rng):
    return _from(_s5.fahrenheit_to_celsius, rng, "7.5")


def distribute_two_products(rng):
    a, b, c, d, e, f = (rng.randint(1, 6) for _ in range(6))
    x, constant = a * b + d * e, a * c - d * f
    return Exercise(f"Simplify: ${a}({b}x + {c}) + {d}({e}x - {f})$",
                    Expression(f"{x}x + {constant}", form="simplified"),
                    hints=["Distribute both, then combine like terms."],
                    solution=f"${a * b}x + {a * c} + {d * e}x - {d * f} = {x}x "
                             f"{'+' if constant >= 0 else '-'} {abs(constant)}$",
                    skill="mixed problems")


def litres_in_a_recipe(rng):
    tenths = rng.randint(5, 40)
    return Exercise(f"A recipe calls for ${tenths / 10:g}$ litres of stock. How many millilitres "
                    "is that?", Number(tenths * 100),
                    hints=["A litre is 1,000 millilitres."],
                    solution=f"${tenths / 10:g} \\cdot 1000 = {tenths * 100}$ mL.",
                    skill="mixed problems")
