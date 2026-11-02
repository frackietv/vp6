"""Exercises for the Chapter 3 review: makers from each section's exercises.py (loaded
from the folders beside this one), then problems that mix the sections."""

from pathlib import Path

from vp6edu.answers import Exercise, Number, Solutions, load_exercises

_CHAPTER = Path(__file__).resolve().parent.parent
_s1, _s2, _s3, _s4, _s5 = (load_exercises(_CHAPTER / section / "exercises.py")
                           for section in ("3.1", "3.2", "3.3", "3.4", "3.5"))


def _p(n):
    return f"({n})" if n < 0 else str(n)


def _from(maker, rng, section):
    exercise = maker(rng)
    exercise.skill = f"{exercise.skill or maker.__name__.replace('_', ' ')} ({section})"
    return exercise


def ordering(rng):
    return _from(_s1.order_two_negatives, rng, "3.1")


def absolute_values(rng):
    return _from(_s1.absolute_values_combined, rng, "3.1")


def adding_with_different_signs(rng):
    return _from(_s2.negative_plus_positive, rng, "3.2")


def adding_several(rng):
    return _from(_s2.add_four_integers, rng, "3.2")


def subtracting_a_negative(rng):
    return _from(_s3.minus_a_negative, rng, "3.3")


def changes(rng):
    return _from(_s3.temperature_change, rng, "3.3")


def multiplying(rng):
    return _from(_s4.multiply_two_integers, rng, "3.4")


def dividing(rng):
    return _from(_s4.divide_two_integers, rng, "3.4")


def powers(rng):
    return _from(_s4.power_of_a_negative, rng, "3.4")


def solving_by_dividing(rng):
    return _from(_s5.divide_to_solve, rng, "3.5")


def solving_by_adding(rng):
    return _from(_s5.subtract_to_solve, rng, "3.5")


def warming_overnight(rng):
    start, rate, hours = -rng.randint(5, 20), rng.randint(2, 5), rng.randint(3, 8)
    end = start + rate * hours
    return Exercise(f"At midnight it was ${start}$°F. It warmed {rate} degrees an hour for "
                    f"{hours} hours. What was the temperature then, in degrees Fahrenheit?",
                    Number(end),
                    hints=[f"The change: ${hours} \\cdot {rate}$ degrees.", "Add it to the start."],
                    solution=f"${start} + {hours} \\cdot {rate} = {start} + {rate * hours} = "
                             f"{end}$°F.", skill="mixed problems")


def rising_to_the_surface(rng):
    rate, minutes = rng.randint(5, 20), rng.randint(3, 12)
    depth = rate * minutes
    return Exercise(f"A submarine at ${-depth}$ feet rises {rate} feet a minute. Solve "
                    f"${-depth} + {rate}m = 0$ for the minutes $m$ until it reaches the surface.",
                    Solutions([minutes], variable="m"),
                    hints=[f"Add ${depth}$ to both sides, then divide by ${rate}$."],
                    solution=f"${rate}m = {depth}$, so $m = {minutes}$.", skill="mixed problems")


def evaluate_with_negatives(rng):
    x, b = -rng.randint(2, 7), rng.randint(2, 6)
    value = x * x - b * x
    return Exercise(f"Evaluate $x^2 - {b}x$ when $x = {x}$.", Number(value),
                    hints=[f"${_p(x)}^2 = {x * x}$, and ${b}{_p(x)} = {b * x}$."],
                    solution=f"${x * x} - {_p(b * x)} = {value}$", skill="mixed problems")
