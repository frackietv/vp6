"""Exercises for the Chapter 11 review: makers from each section's exercises.py (loaded
from the folders beside this one), then problems that mix the sections."""

from fractions import Fraction
from pathlib import Path

from vp6edu.answers import Exercise, Line, Point, load_exercises

_CHAPTER = Path(__file__).resolve().parent.parent
_s1, _s2, _s3, _s4 = (load_exercises(_CHAPTER / section / "exercises.py")
                      for section in ("11.1", "11.2", "11.3", "11.4"))


def _from(maker, rng, section):
    exercise = maker(rng)
    exercise.skill = f"{exercise.skill or maker.__name__.replace('_', ' ')} ({section})"
    return exercise


def plotting(rng):
    return _from(_s1.plot_a_point, rng, "11.1")


def quadrants(rng):
    return _from(_s1.which_quadrant, rng, "11.1")


def solutions(rng):
    return _from(_s1.standard_form_solution, rng, "11.1")


def graphing(rng):
    return _from(_s2.graph_a_line, rng, "11.2")


def vertical_and_horizontal(rng):
    return _from(_s2.horizontal_line, rng, "11.2")


def intercepts(rng):
    return _from(_s3.x_intercept, rng, "11.3")


def graphing_with_intercepts(rng):
    return _from(_s3.graph_with_intercepts, rng, "11.3")


def slopes(rng):
    return _from(_s4.slope_formula, rng, "11.4")


def point_and_slope(rng):
    return _from(_s4.next_point, rng, "11.4")


def where_it_crosses(rng):
    b = rng.choice([n for n in range(-6, 7) if n])
    run = rng.randint(1, 4) * rng.choice([1, -1])
    m = Fraction(-b, run)  # (so it reaches y = 0 at x = run)
    shown = str(m) if m.denominator == 1 else \
        f"{'-' if m < 0 else ''}\\frac{{{abs(m.numerator)}}}{{{m.denominator}}}"
    return Exercise(f"A line goes through $(0, {b})$ with slope ${shown}$. Place the point where "
                    "it crosses the $x$-axis.", Point(run, 0),
                    hints=["At the x-axis, $y = 0$: how far across do you go to come down (or up) "
                           f"{abs(b)}?"],
                    solution=f"$({run}, 0)$", skill="mixed problems", graph={})


def line_through_two_points(rng):
    b, m = rng.randint(-5, 5), rng.choice([n for n in range(-3, 4) if n])
    x2 = rng.randint(1, 3)
    return Exercise(f"Graph the line through $(0, {b})$ and $({x2}, {b + m * x2})$: place two "
                    "points on it.", Line(f"y = {m}x + {b}"),
                    hints=["Place the two points."],
                    solution=f"The line $y = {m}x {'+' if b >= 0 else '-'} {abs(b)}$.",
                    skill="mixed problems", graph={})
