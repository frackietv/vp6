"""Exercises for 9.5 Solve Geometry Applications: Circles and Irregular Figures:
circumference, area, the diameter from the circumference, half circles, and figures
made of simple shapes."""

from fractions import Fraction

from vp6edu.answers import Exercise, Number

_PI = Fraction("3.14")


def _text(q):
    q = Fraction(q)
    places = 0
    while (q * 10 ** places).denominator != 1:
        places += 1
    scaled = abs(q) * 10 ** places
    whole, part = divmod(int(scaled), 10 ** places)
    return ("-" if q < 0 else "") + f"{whole:,}".replace(",", "{,}") + \
        (f".{part:0{places}d}" if places else "")


def circumference_from_a_diameter(rng):
    d = rng.randint(2, 40)
    return Exercise(f"A circular pond has diameter {d} m. What is its circumference, in metres, "
                    "with $\\pi \\approx 3.14$?", Number(_PI * d, form="decimal"),
                    hints=["$C = \\pi d$."], solution=f"$3.14 \\cdot {d} = {_text(_PI * d)}$ m.",
                    skill="circles")


def area_from_a_diameter(rng):
    d = 2 * rng.randint(1, 15)
    return Exercise(f"A circular table top has diameter {d} inches. What is its area, in square "
                    "inches, with $\\pi \\approx 3.14$?",
                    Number(_PI * (d // 2) ** 2, form="decimal",
                           mistakes={_text(_PI * d * d).replace("{,}", ","): "Use the radius, half "
                                                                            "the diameter."}),
                    hints=["$A = \\pi r^2$, and $r$ is half of $d$."],
                    solution=f"$3.14 \\cdot {d // 2}^2 = {_text(_PI * (d // 2) ** 2)}$ square inches.",
                    skill="circles")


def area_with_a_decimal_radius(rng):
    r = Fraction(rng.randint(5, 60), 10)
    return Exercise(f"A circle has radius ${_text(r)}$ cm. What is its area, in square cm, with "
                    "$\\pi \\approx 3.14$?", Number(_PI * r * r, form="decimal"),
                    hints=["$A = \\pi r^2$: square the radius first."],
                    solution=f"$3.14 \\cdot {_text(r)}^2 = 3.14 \\cdot {_text(r * r)} = "
                             f"{_text(_PI * r * r)}$ square cm.", skill="circles")


def diameter_from_the_circumference(rng):
    d = rng.randint(2, 50)
    return Exercise(f"A wheel's circumference is ${_text(_PI * d)}$ inches. What is its diameter, "
                    "with $\\pi \\approx 3.14$?", Number(d),
                    hints=["$d = \\frac{C}{\\pi}$."],
                    solution=f"${_text(_PI * d)} \\div 3.14 = {d}$ inches.", skill="circles")


def half_circle(rng):
    d = 2 * rng.randint(1, 10)
    area = _PI * (d // 2) ** 2 / 2
    return Exercise(f"What is the area of a half circle with diameter {d} m, in square metres, "
                    "with $\\pi \\approx 3.14$?", Number(area, form="decimal"),
                    hints=["Half of $\\pi r^2$."],
                    solution=f"$\\frac{{1}}{{2}} \\cdot 3.14 \\cdot {d // 2}^2 = {_text(area)}$",
                    skill="circles")


def l_shape(rng):
    a, b = rng.randint(10, 30), rng.randint(8, 20)
    c, d = rng.randint(2, a - 3), rng.randint(2, b - 3)
    return Exercise(f"An L-shaped room is a {a} ft by {b} ft rectangle with a {c} ft by {d} ft "
                    "rectangle missing from one corner. What is its area, in square feet?",
                    Number(a * b - c * d),
                    hints=["The whole rectangle, minus the missing piece."],
                    solution=f"${a} \\cdot {b} - {c} \\cdot {d} = {a * b} - {c * d} = "
                             f"{a * b - c * d}$ square feet.", skill="irregular figures")


def window(rng):
    width = 2 * rng.randint(1, 4)
    height = rng.randint(2, 6)
    area = width * height + _PI * (width // 2) ** 2 / 2
    return Exercise(f"A window is a {width} ft by {height} ft rectangle with a half circle on its "
                    f"{width} ft top. What is its area, in square feet, with $\\pi \\approx 3.14$?",
                    Number(area, form="decimal"),
                    hints=["The rectangle, plus half a circle of radius half the width."],
                    solution=f"${width * height} + \\frac{{1}}{{2}} \\cdot 3.14 \\cdot "
                             f"{width // 2}^2 = {_text(area)}$ square feet.",
                    skill="irregular figures")


def rectangle_and_triangle(rng):
    width, height, tip = rng.randint(4, 15), rng.randint(3, 10), rng.randint(2, 8)
    area = Fraction(width * height) + Fraction(height * tip, 2)
    return Exercise(f"A figure is a {width} by {height} rectangle with a triangle on its {height} "
                    f"side, sticking out {tip} units. What is its area, in square units?",
                    Number(area, form="decimal"),
                    hints=["Rectangle $LW$ plus triangle $\\frac{1}{2}bh$."],
                    solution=f"${width * height} + \\frac{{1}}{{2}} \\cdot {height} \\cdot {tip} = "
                             f"{_text(area)}$", skill="irregular figures")


def ring(rng):
    outer, inner = rng.randint(5, 15), rng.randint(1, 4)
    area = _PI * (outer ** 2 - inner ** 2)
    return Exercise(f"A ring is a circle of radius {outer} cm with a circle of radius {inner} cm "
                    "cut out of its middle. What is its area, in square cm, with "
                    "$\\pi \\approx 3.14$?", Number(area, form="decimal"),
                    hints=["The big circle's area minus the small one's."],
                    solution=f"$3.14({outer}^2 - {inner}^2) = 3.14 \\cdot {outer ** 2 - inner ** 2} "
                             f"= {_text(area)}$ square cm.", skill="irregular figures")


def running_track(rng):
    straight, d = rng.randint(50, 120), 2 * rng.randint(10, 30)
    length = 2 * straight + _PI * d
    return Exercise(f"A running track has two straight sides of {straight} m and a half circle "
                    f"of diameter {d} m at each end. How long is one lap, in metres, with "
                    "$\\pi \\approx 3.14$?", Number(length, form="decimal"),
                    hints=["The two half circles together make one whole circle."],
                    solution=f"$2 \\cdot {straight} + 3.14 \\cdot {d} = {_text(length)}$ m.",
                    skill="irregular figures")
