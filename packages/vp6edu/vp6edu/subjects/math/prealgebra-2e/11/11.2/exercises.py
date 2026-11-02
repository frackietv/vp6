"""Exercises for 11.2 Graphing Linear Equations: points on the line, values for a
table, graphing lines (placed on a Graph), and vertical and horizontal lines."""

from fractions import Fraction

from vp6edu.answers import Choice, Exercise, Line, Number


def _f(q):
    q = Fraction(q)
    if q.denominator == 1:
        return str(q.numerator)
    return f"{'-' if q < 0 else ''}\\frac{{{abs(q.numerator)}}}{{{q.denominator}}}"


def _slope_form(m, b, tex=True):
    """y = mx + b as text (TeX or typed)."""
    m, b = Fraction(m), Fraction(b)
    if m == 0:
        return f"y = {_f(b) if tex else b}"
    coefficient = {1: "", -1: "-"}.get(m, _f(m) if tex else f"{m}")
    if not tex and m.denominator != 1:
        coefficient = f"({m})"
    rest = "" if b == 0 else f" {'+' if b > 0 else '-'} {_f(abs(b)) if tex else abs(b)}"
    return f"y = {coefficient}x{rest}"


def _signed(rng, low, high):
    return rng.choice([1, -1]) * rng.randint(low, high)


def on_the_line(rng):
    m, b = _signed(rng, 1, 4), rng.randint(-6, 6)
    x = rng.randint(-4, 4)
    y = m * x + b + rng.choice([0, 0, 1, -2])
    right = y == m * x + b
    return Exercise(f"Is $({x}, {y})$ on the graph of ${_slope_form(m, b)}$?",
                    Choice("A" if right else "B", ["yes", "no"]),
                    hints=["A point is on the graph when its coordinates are a solution."],
                    solution=f"At $x = {x}$, $y = {m * x + b}$: {'yes' if right else 'no'}.",
                    skill="solutions and the graph")


def value_with_a_fraction(rng):
    m = Fraction(rng.choice([1, -1]) * rng.randint(1, 3), rng.choice([2, 3]))
    b = rng.randint(-5, 5)
    x = m.denominator * rng.randint(-3, 3)
    return Exercise(f"For ${_slope_form(m, b)}$, what is $y$ when $x = {x}$?", Number(m * x + b),
                    hints=[f"Multiply ${_f(m)} \\cdot {x}$ first."],
                    solution=f"$y = {_f(m)}({x}) {'+' if b >= 0 else '-'} {abs(b)} = {m * x + b}$",
                    skill="tables of solutions")


def value_from_standard_form(rng):
    a, b = rng.randint(1, 5), rng.randint(1, 5)
    x, y = rng.randint(-4, 4), rng.randint(-4, 4)
    c = a * x + b * y
    return Exercise(f"For ${a}x + {b}y = {c}$, what is $y$ when $x = {x}$?", Number(y),
                    hints=[f"${a}({x}) + {b}y = {c}$: solve for $y$."],
                    solution=f"${b}y = {c - a * x}$, so $y = {y}$.", skill="tables of solutions")


def graph_a_line(rng):
    m, b = _signed(rng, 1, 3), rng.randint(-5, 5)
    return Exercise(f"Graph ${_slope_form(m, b)}$: place two points on it.",
                    Line(_slope_form(m, b, tex=False)),
                    hints=["Choose two values of $x$, work out $y$ for each, and place the points."],
                    solution=f"For example $(0, {b})$ and $(1, {m + b})$.", skill="graphing lines",
                    graph={})


def graph_a_line_with_a_fraction(rng):
    m = Fraction(rng.choice([1, -1]), rng.choice([2, 3]))
    b = rng.randint(-4, 4)
    d = m.denominator
    return Exercise(f"Graph ${_slope_form(m, b)}$: place two points on it.",
                    Line(_slope_form(m, b, tex=False)),
                    hints=[f"Choose multiples of ${d}$ for $x$, so $y$ is whole."],
                    solution=f"For example $(0, {b})$ and $({d}, {m * d + b})$.",
                    skill="graphing lines", graph={})


def graph_standard_form(rng):
    a, b = rng.choice([(1, 1), (1, 2), (2, 1), (1, -1), (2, 3), (3, 2)])
    x, y = rng.randint(-3, 3), rng.randint(-3, 3)
    c = a * x + b * y
    return Exercise(f"Graph ${a if a > 1 else ''}x {'+' if b > 0 else '-'} "
                    f"{abs(b) if abs(b) > 1 else ''}y = {c}$: place two points on it.",
                    Line(f"{a}x + {b}y = {c}"),
                    hints=["Find two solutions: try $x = 0$, then $y = 0$ (or another value)."],
                    solution=f"For example $({x}, {y})$ is a solution.", skill="graphing lines",
                    graph={})


def vertical_line(rng):
    a = rng.randint(-7, 7)
    return Exercise(f"Graph $x = {a}$: place two points on it.", Line(f"x = {a}"),
                    hints=[f"Every point on it has $x = {a}$."],
                    solution=f"A vertical line through $({a}, 0)$.", skill="vertical and horizontal",
                    graph={})


def horizontal_line(rng):
    b = rng.randint(-7, 7)
    return Exercise(f"Graph $y = {b}$: place two points on it.", Line(f"y = {b}"),
                    hints=[f"Every point on it has $y = {b}$."],
                    solution=f"A horizontal line through $(0, {b})$.",
                    skill="vertical and horizontal", graph={})


def which_is_vertical(rng):
    n = rng.randint(2, 9)
    options = [f"x = {n}", f"y = {n}", f"y = {n}x", f"x + y = {n}"]
    order = rng.sample(range(4), 4)
    return Exercise("Which line is vertical?", Choice("ABCD"[order.index(0)],
                                                       [options[i] for i in order]),
                    hints=["A vertical line has the same $x$ all the way up."],
                    solution=f"$x = {n}$", skill="vertical and horizontal")


def which_point_is_on(rng):
    a, b = rng.randint(1, 4), rng.randint(1, 4)
    x, y = rng.randint(-3, 3), rng.randint(-3, 3)
    c = a * x + b * y
    points = [(x, y), (x + 1, y), (x, y + 1), (y, x) if (y, x) != (x, y) else (x - 1, y)]
    points = [p for p in points if a * p[0] + b * p[1] != c or p == (x, y)]
    order = rng.sample(range(len(points)), len(points))
    shown = [f"({points[i][0]}, {points[i][1]})" for i in order]
    return Exercise(f"Which point is on the graph of ${a}x + {b}y = {c}$?",
                    Choice("ABCD"[order.index(0)], shown),
                    hints=["Test each point in the equation."],
                    solution=f"${a}({x}) + {b}({y}) = {c}$: $({x}, {y})$.",
                    skill="solutions and the graph")
