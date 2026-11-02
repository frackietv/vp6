"""Exercises for 11.1 Use the Rectangular Coordinate System: plotting points,
quadrants, checking solutions, tables of solutions, and finding solutions. Points are
placed on a Graph."""

from fractions import Fraction

from vp6edu.answers import Choice, Exercise, Number, Point

_QUADRANTS = ["I", "II", "III", "IV", "on an axis"]


def _quadrant(x, y):
    if x == 0 or y == 0:
        return 4
    return {(True, True): 0, (False, True): 1, (False, False): 2, (True, False): 3}[(x > 0, y > 0)]


def _signed(rng, low, high):
    return rng.choice([1, -1]) * rng.randint(low, high)


def _linear(a, b):
    """ax + b as text."""
    term = {1: "x", -1: "-x"}.get(a, f"{a}x")
    return term if not b else f"{term} {'+' if b > 0 else '-'} {abs(b)}"


def plot_a_point(rng):
    x, y = rng.randint(-8, 8), rng.randint(-8, 8)
    return Exercise(f"Plot the point $({x}, {y})$.", Point(x, y),
                    hints=[f"Start at the origin: go {abs(x)} {'right' if x >= 0 else 'left'}, "
                           f"then {abs(y)} {'up' if y >= 0 else 'down'}."],
                    solution=f"$({x}, {y})$: across first, then up or down.",
                    skill="plotting points", graph={})


def plot_a_point_on_an_axis(rng):
    n = _signed(rng, 1, 8)
    x, y = rng.choice([(n, 0), (0, n)])
    return Exercise(f"Plot the point $({x}, {y})$.", Point(x, y),
                    hints=["One coordinate is 0: the point is on an axis."],
                    solution=f"$({x}, {y})$ is on the {'x' if y == 0 else 'y'}-axis.",
                    skill="plotting points", graph={})


def which_quadrant(rng):
    x, y = _signed(rng, 1, 9), _signed(rng, 1, 9)
    if rng.random() < 0.15:
        x = 0
    q = _quadrant(x, y)
    return Exercise(f"Where is the point $({x}, {y})$?", Choice("ABCDE"[q], _QUADRANTS),
                    hints=["Quadrant I is upper right; they go counterclockwise.",
                           "A zero coordinate puts the point on an axis."],
                    solution=f"$({x}, {y})$: {_QUADRANTS[q] if q == 4 else 'quadrant ' + _QUADRANTS[q]}.",
                    skill="quadrants")


def from_a_description(rng):
    x, y = _signed(rng, 1, 7), _signed(rng, 1, 7)
    return Exercise(f"A point is {abs(x)} units {'right' if x > 0 else 'left'} of the y-axis and "
                    f"{abs(y)} units {'above' if y > 0 else 'below'} the x-axis. Place it.",
                    Point(x, y),
                    hints=["Left and below are negative."],
                    solution=f"$({x}, {y})$", skill="identifying points", graph={})


def is_it_a_solution(rng):
    a, b = _signed(rng, 1, 5), rng.randint(-9, 9)
    x = rng.randint(-5, 5)
    y = a * x + b + rng.choice([0, 0, 1, -1])
    right = y == a * x + b
    return Exercise(f"Is $({x}, {y})$ a solution of $y = {_linear(a, b)}$?",
                    Choice("A" if right else "B", ["yes", "no"]),
                    hints=[f"Put $x = {x}$ in: does it give $y = {y}$?"],
                    solution=f"${_linear(a, b).replace('x', f'({x})')} = {a * x + b}$: "
                             f"{'yes' if right else 'no'}.", skill="solutions")


def standard_form_solution(rng):
    a, b = rng.randint(1, 6), rng.randint(1, 6)
    x, y = rng.randint(-5, 5), rng.randint(-5, 5)
    c = a * x + b * y
    candidate = (x, y) if rng.random() < 0.5 else (x + 1, y)
    right = a * candidate[0] + b * candidate[1] == c
    return Exercise(f"Is $({candidate[0]}, {candidate[1]})$ a solution of ${a}x + {b}y = {c}$?",
                    Choice("A" if right else "B", ["yes", "no"]),
                    hints=["Put both values in and see whether the sides are equal."],
                    solution=f"${a}({candidate[0]}) + {b}({candidate[1]}) = "
                             f"{a * candidate[0] + b * candidate[1]}$: {'yes' if right else 'no'}.",
                    skill="solutions")


def complete_a_table(rng):
    a, b = _signed(rng, 1, 5), rng.randint(-9, 9)
    x = rng.randint(-5, 5)
    return Exercise(f"For $y = {_linear(a, b)}$, what is $y$ when $x = {x}$?", Number(a * x + b),
                    hints=[f"Put ${x}$ in for $x$."],
                    solution=f"$y = {a * x + b}$", skill="tables of solutions")


def x_from_y(rng):
    a, b = rng.choice([1, 2, 3, -1, -2]), rng.randint(-9, 9)
    x = rng.randint(-5, 5)
    y = a * x + b
    return Exercise(f"For $y = {_linear(a, b)}$, what is $x$ when $y = {y}$?", Number(x),
                    hints=[f"${y} = {_linear(a, b)}$: solve for $x$."],
                    solution=f"$x = {x}$", skill="tables of solutions")


def solution_with_x_zero(rng):
    a, b = rng.randint(1, 6), rng.randint(1, 6)
    y = _signed(rng, 1, 6)
    c = b * y
    return Exercise(f"Find the solution of ${a}x + {b}y = {c}$ with $x = 0$, and place it.",
                    Point(0, y),
                    hints=[f"With $x = 0$: ${b}y = {c}$."],
                    solution=f"$y = {y}$: the point $(0, {y})$.", skill="finding solutions",
                    graph={})


def solution_with_y_zero(rng):
    a, b = rng.randint(1, 6), rng.randint(1, 6)
    x = _signed(rng, 1, 6)
    c = a * x
    return Exercise(f"Find the solution of ${a}x + {b}y = {c}$ with $y = 0$, and place it.",
                    Point(x, 0),
                    hints=[f"With $y = 0$: ${a}x = {c}$."],
                    solution=f"$x = {x}$: the point $({x}, 0)$.", skill="finding solutions",
                    graph={})


def solution_with_a_fraction(rng):
    a, b = rng.choice([(2, 3), (3, 2), (4, 3), (2, 5)])
    x = 1
    c = rng.randint(1, 12)
    y = Fraction(c - a * x, b)
    return Exercise(f"For ${a}x + {b}y = {c}$, what is $y$ when $x = {x}$?", Number(y),
                    hints=[f"${a}({x}) + {b}y = {c}$: solve for $y$."],
                    solution=f"${b}y = {c - a * x}$, so $y = {_frac(y)}$.",
                    skill="finding solutions")


def _frac(q):
    return str(q.numerator) if q.denominator == 1 else \
        f"{'-' if q < 0 else ''}\\frac{{{abs(q.numerator)}}}{{{q.denominator}}}"
