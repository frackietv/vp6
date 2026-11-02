"""Exercises for 11.3 Graphing with Intercepts: reading intercepts, finding them from
equations (standard form and solved for y), graphing with them, and choosing a
method."""

from vp6edu.answers import Choice, Exercise, Line, Point


def _signed(rng, low, high):
    return rng.choice([1, -1]) * rng.randint(low, high)


def _standard(a, b, c):
    """Ax + By = C as text."""
    first = {1: "x", -1: "-x"}.get(a, f"{a}x")
    second = {1: "y", -1: "y"}.get(abs(b), f"{abs(b)}y")
    return f"{first} {'+' if b > 0 else '-'} {second} = {c}"


def _intercepts(rng):
    """A, B, C with whole-number intercepts: (A, B, C, x-intercept, y-intercept)."""
    p, q = _signed(rng, 1, 8), _signed(rng, 1, 8)  # (the intercepts)
    a, b = q, p  # (q·x + p·y = p·q passes through (p, 0) and (0, q))
    if a < 0:
        a, b = -a, -b
        return a, b, -p * q, p, q
    return a, b, p * q, p, q


def read_an_intercept(rng):
    p, q = _signed(rng, 1, 8), _signed(rng, 1, 8)
    which = rng.choice(["x", "y"])
    return Exercise(f"A line crosses the axes at $({p}, 0)$ and $(0, {q})$. Place its "
                    f"${which}$-intercept.", Point(p, 0) if which == "x" else Point(0, q),
                    hints=["The x-intercept is on the x-axis; the y-intercept on the y-axis."],
                    solution=f"$({p}, 0)$" if which == "x" else f"$(0, {q})$",
                    skill="intercepts", graph={})


def x_intercept(rng):
    a, b, c, p, q = _intercepts(rng)
    return Exercise(f"Find the $x$-intercept of ${_standard(a, b, c)}$ and place it.",
                    Point(p, 0),
                    hints=["Let $y = 0$ and solve for $x$."],
                    solution=f"${a}x = {c}$, so $x = {p}$: $({p}, 0)$.", skill="intercepts",
                    graph={})


def y_intercept(rng):
    a, b, c, p, q = _intercepts(rng)
    return Exercise(f"Find the $y$-intercept of ${_standard(a, b, c)}$ and place it.",
                    Point(0, q),
                    hints=["Let $x = 0$ and solve for $y$."],
                    solution=f"${b}y = {c}$, so $y = {q}$: $(0, {q})$.", skill="intercepts",
                    graph={})


def y_intercept_of_slope_form(rng):
    m, b = _signed(rng, 1, 6), _signed(rng, 1, 9)
    return Exercise(f"Find the $y$-intercept of $y = {m}x {'+' if b > 0 else '-'} {abs(b)}$ and "
                    "place it.", Point(0, b),
                    hints=["Let $x = 0$."], solution=f"$(0, {b})$", skill="intercepts", graph={})


def x_intercept_of_slope_form(rng):
    m = rng.choice([1, 2, 3, -1, -2, -3])
    x = _signed(rng, 1, 4)
    b = -m * x
    return Exercise(f"Find the $x$-intercept of $y = {m}x {'+' if b > 0 else '-'} {abs(b)}$ and "
                    "place it.", Point(x, 0),
                    hints=[f"Let $y = 0$: $0 = {m}x {'+' if b > 0 else '-'} {abs(b)}$."],
                    solution=f"$x = {x}$: $({x}, 0)$.", skill="intercepts", graph={})


def graph_with_intercepts(rng):
    a, b, c, p, q = _intercepts(rng)
    return Exercise(f"Graph ${_standard(a, b, c)}$ with its intercepts: place two points on the "
                    "line.", Line(f"{a}x + {b}y = {c}"),
                    hints=["Find both intercepts and place them."],
                    solution=f"The intercepts are $({p}, 0)$ and $(0, {q})$.",
                    skill="graphing with intercepts", graph={})


def through_the_origin(rng):
    a, b = rng.randint(1, 4), _signed(rng, 1, 4)
    return Exercise(f"Both intercepts of ${_standard(a, b, 0)}$ are $(0, 0)$. Find another point and "
                    "place two points on the line.", Line(f"{a}x + {b}y = 0"),
                    hints=[f"Try $x = {abs(b)}$: what is $y$?"],
                    solution=f"$(0, 0)$ and $({abs(b)}, {-a * abs(b) // b})$.",
                    skill="graphing with intercepts", graph={})


def best_method(rng):
    kind = rng.randint(0, 2)
    a, b = rng.randint(1, 6), rng.randint(1, 6)
    shown = [f"y = {a}x - {b}", f"{a}x + {b}y = {a * b * 2}", f"x = {a}"][kind]
    return Exercise(f"Which method is most convenient for graphing ${shown}$?",
                    Choice("ABC"[kind], ["plotting points", "the intercepts",
                                         "it is vertical or horizontal"]),
                    hints=["Solved for y: plot points. Ax + By = C: intercepts. One variable: "
                           "vertical or horizontal."],
                    solution=["Solved for $y$: plotting points.", "In the form $Ax + By = C$: the "
                              "intercepts.", "Only $x$: a vertical line."][kind],
                    skill="choosing a method")


def intercept_as_a_number(rng):
    a, b, c, p, q = _intercepts(rng)
    return Exercise(f"Where does ${_standard(a, b, c)}$ cross the $y$-axis? Give the point "
                    "(type it like `(0, 3)`).", Point(0, q),
                    hints=["Let $x = 0$."], solution=f"$(0, {q})$", skill="intercepts")


def check_an_intercept(rng):
    a, b, c, p, q = _intercepts(rng)
    claimed = p + rng.choice([0, 0, 1])
    right = claimed == p
    return Exercise(f"Is $({claimed}, 0)$ the $x$-intercept of ${_standard(a, b, c)}$?",
                    Choice("A" if right else "B", ["yes", "no"]),
                    hints=["Put the point in: is it a solution?"],
                    solution=f"${a}({claimed}) = {a * claimed}$, and $C = {c}$: "
                             f"{'yes' if right else 'no'}.", skill="intercepts")
