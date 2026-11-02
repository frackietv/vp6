"""Exercises for the Chapter 9 review: makers from each section's exercises.py (loaded
from the folders beside this one), then a problem that mixes them."""

from pathlib import Path

from vp6edu.answers import Exercise, Number, load_exercises

_CHAPTER = Path(__file__).resolve().parent.parent
_s1, _s2, _s3, _s4, _s5, _s6, _s7 = (load_exercises(_CHAPTER / section / "exercises.py")
                                     for section in ("9.1", "9.2", "9.3", "9.4", "9.5", "9.6",
                                                     "9.7"))


def _from(maker, rng, section):
    exercise = maker(rng)
    exercise.skill = f"{exercise.skill or maker.__name__.replace('_', ' ')} ({section})"
    return exercise


def two_numbers(rng):
    return _from(_s1.one_more_than_another, rng, "9.1")


def consecutive_integers(rng):
    return _from(_s1.consecutive_odd, rng, "9.1")


def coins(rng):
    return _from(_s2.more_quarters_than_dimes, rng, "9.2")


def angles(rng):
    return _from(_s3.third_angle, rng, "9.3")


def pythagoras(rng):
    return _from(_s3.hypotenuse, rng, "9.3")


def rectangles(rng):
    return _from(_s4.width_from_the_perimeter, rng, "9.4")


def trapezoids(rng):
    return _from(_s4.trapezoid_area, rng, "9.4")


def circles(rng):
    return _from(_s5.area_from_a_diameter, rng, "9.5")


def volumes(rng):
    return _from(_s6.cylinder_volume, rng, "9.6")


def formulas(rng):
    return _from(_s7.solve_volume, rng, "9.7")


def rates(rng):
    return _from(_s7.rate, rng, "9.7")


def path_round_a_garden(rng):
    garden, path = rng.randint(4, 20), rng.randint(1, 3)
    outer = garden + 2 * path
    return Exercise(f"A square garden {garden} m on a side has a path {path} m wide all round "
                    "it. What is the path's area, in square metres?", Number(outer ** 2 - garden ** 2),
                    hints=[f"With the path the square is ${garden} + 2 \\cdot {path} = {outer}$ m "
                           "on a side.", "Subtract the garden's area."],
                    solution=f"${outer}^2 - {garden}^2 = {outer ** 2} - {garden ** 2} = "
                             f"{outer ** 2 - garden ** 2}$", skill="mixed problems")
