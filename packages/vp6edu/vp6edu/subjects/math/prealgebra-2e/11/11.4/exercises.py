"""Exercises for 11.4 Understand Slope of a Line: rise over run, horizontal and
vertical lines, the slope formula, graphing from a point and a slope, and slopes in
the world."""

from fractions import Fraction

from vp6edu.answers import Choice, Exercise, Line, Number, Point


def _f(q):
    q = Fraction(q)
    if q.denominator == 1:
        return str(q.numerator)
    return f"{'-' if q < 0 else ''}\\frac{{{abs(q.numerator)}}}{{{q.denominator}}}"


def _signed(rng, low, high):
    return rng.choice([1, -1]) * rng.randint(low, high)


def rise_over_run(rng):
    rise, run = _signed(rng, 1, 9), rng.randint(1, 9)
    return Exercise(f"From one point on a line to another you go {abs(rise)} units "
                    f"{'up' if rise > 0 else 'down'} and {run} units right. What is the slope?",
                    Number(Fraction(rise, run), form="simplest",
                           mistakes={str(Fraction(run, rise)): "Rise over run: the vertical change "
                                                               "goes on top."}),
                    hints=["Slope is rise over run; down is a negative rise."],
                    solution=f"$m = \\frac{{{rise}}}{{{run}}} = {_f(Fraction(rise, run))}$",
                    skill="rise over run")


def rising_or_falling(rng):
    m = _signed(rng, 1, 5)
    return Exercise(f"A line has slope ${m}$. Going from left to right, does it rise or fall?",
                    Choice("A" if m > 0 else "B", ["it rises", "it falls"]),
                    hints=["A positive slope rises; a negative one falls."],
                    solution="It rises." if m > 0 else "It falls.", skill="rise over run")


def horizontal_or_vertical(rng):
    n = rng.randint(-8, 8)
    vertical = rng.random() < 0.5
    return Exercise(f"What is the slope of the line ${'x' if vertical else 'y'} = {n}$?",
                    Choice("B" if vertical else "A", ["0", "undefined", "1", "-1"]),
                    hints=["A horizontal line has no rise; a vertical line has no run."],
                    solution="Vertical: undefined." if vertical else "Horizontal: $0$.",
                    skill="horizontal and vertical lines")


def slope_formula(rng):
    x1, y1 = rng.randint(-6, 6), rng.randint(-6, 6)
    x2 = x1 + rng.choice([n for n in range(-6, 7) if n])
    y2 = rng.randint(-6, 6)
    m = Fraction(y2 - y1, x2 - x1)
    wrong = Fraction(x2 - x1, y2 - y1) if y2 != y1 else None
    return Exercise(f"Find the slope of the line through $({x1}, {y1})$ and $({x2}, {y2})$.",
                    Number(m, form="simplest", mistakes={str(wrong): "The change in $y$ goes on "
                                                         "top."} if wrong is not None and wrong != m
                           else {}),
                    hints=["$m = \\frac{y_2 - y_1}{x_2 - x_1}$: subtract in the same order."],
                    solution=f"$m = \\frac{{{y2} - ({y1})}}{{{x2} - ({x1})}} = "
                             f"\\frac{{{y2 - y1}}}{{{x2 - x1}}} = {_f(m)}$", skill="the slope formula")


def slope_with_negatives(rng):
    x1, y1 = -rng.randint(1, 8), rng.randint(1, 8)
    x2, y2 = rng.randint(1, 8), -rng.randint(1, 8)
    m = Fraction(y2 - y1, x2 - x1)
    return Exercise(f"Find the slope through $({x1}, {y1})$ and $({x2}, {y2})$.",
                    Number(m, form="simplest"),
                    hints=["Careful with the signs: subtracting a negative adds."],
                    solution=f"$\\frac{{{y2} - {y1}}}{{{x2} - ({x1})}} = \\frac{{{y2 - y1}}}"
                             f"{{{x2 - x1}}} = {_f(m)}$", skill="the slope formula")


def same_x(rng):
    x = rng.randint(-6, 6)
    y1, y2 = rng.sample(range(-6, 7), 2)
    return Exercise(f"What is the slope through $({x}, {y1})$ and $({x}, {y2})$?",
                    Choice("B", ["0", "undefined", "1", "-1"]),
                    hints=["The run is $0$."],
                    solution="The run is $0$: the line is vertical and its slope is undefined.",
                    skill="horizontal and vertical lines")


def next_point(rng):
    x, y = rng.randint(-5, 3), rng.randint(-5, 3)
    rise, run = _signed(rng, 1, 4), rng.randint(1, 3)
    return Exercise(f"A line goes through $({x}, {y})$ with slope ${_f(Fraction(rise, run))}$. "
                    f"Place the point you reach going {run} unit{'s' if run > 1 else ''} right.",
                    Point(x + run, y + rise),
                    hints=[f"From $({x}, {y})$: {run} right and {abs(rise)} "
                           f"{'up' if rise > 0 else 'down'}."],
                    solution=f"$({x + run}, {y + rise})$", skill="graphing from a point and a slope",
                    graph={})


def graph_from_a_point(rng):
    x, y = rng.randint(-4, 3), rng.randint(-4, 3)
    m = _signed(rng, 1, 3)
    b = y - m * x
    return Exercise(f"Graph the line through $({x}, {y})$ with slope ${m}$: place two points on "
                    "it.", Line(f"y = {m}x + {b}"),
                    hints=["Place the point, then count the rise and the run for another."],
                    solution=f"$({x}, {y})$ and $({x + 1}, {y + m})$.",
                    skill="graphing from a point and a slope", graph={})


def ramp(rng):
    rise, run = rng.randint(1, 4), rng.choice([12, 16, 20, 24, 30, 36])
    return Exercise(f"A ramp rises {rise} feet over a run of {run} feet. What is its slope, as a "
                    "fraction in simplest form?", Number(Fraction(rise, run), form="simplest"),
                    hints=["Rise over run."],
                    solution=f"$\\frac{{{rise}}}{{{run}}} = {_f(Fraction(rise, run))}$",
                    skill="applications")


def road_grade(rng):
    rise, run = rng.randint(5, 40), rng.choice([100, 200, 250, 400, 500])
    return Exercise(f"A road rises {rise} feet over {run} feet. What is its grade, as a percent?",
                    Number(Fraction(rise, run), form="percent"),
                    hints=["The grade is the slope, written as a percent."],
                    solution=f"$\\frac{{{rise}}}{{{run}}} = {float(Fraction(rise, run)):g} = "
                             f"{float(Fraction(rise * 100, run)):g}\\%$", skill="applications")
