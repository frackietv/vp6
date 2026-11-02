"""Exercises for 9.4 Use Properties of Rectangles, Triangles, and Trapezoids:
perimeters and areas, a side from the perimeter or the area, a height from the area,
and trapezoids."""

from vp6edu.answers import Choice, Exercise, Number


def which_measure(rng):
    thing, kind = rng.choice([("the carpet for a floor", "square"),
                              ("the fence round a garden", "linear"),
                              ("the water in a tank", "cubic"),
                              ("the paint for a wall", "square"),
                              ("the ribbon round a box", "linear"),
                              ("the sand in a sandbox", "cubic")])
    return Exercise(f"Would {thing} be measured in linear, square or cubic units?",
                    Choice("ABC"[("linear", "square", "cubic").index(kind)],
                           ["linear", "square", "cubic"]),
                    hints=["A length is linear; covering a surface is square; filling a space is "
                           "cubic."],
                    solution=f"In {kind} units.", skill="units of measure")


def rectangle_perimeter_and_area(rng):
    length, width = rng.randint(4, 30), rng.randint(2, 20)
    ask = rng.choice(["perimeter", "area"])
    value = 2 * length + 2 * width if ask == "perimeter" else length * width
    return Exercise(f"A rectangle is {length} m long and {width} m wide. What is its {ask}"
                    f"{', in metres' if ask == 'perimeter' else ', in square metres'}?",
                    Number(value, mistakes={str(length * width if ask == "perimeter" else
                                                2 * length + 2 * width):
                                            f"That's the {'area' if ask == 'perimeter' else 'perimeter'}."}),
                    hints=["$P = 2L + 2W$; $A = LW$."],
                    solution=f"$P = 2 \\cdot {length} + 2 \\cdot {width} = {value}$ m." if
                    ask == "perimeter" else f"$A = {length} \\cdot {width} = {value}$ square metres.",
                    skill="rectangles")


def length_from_the_area(rng):
    length, width = rng.randint(4, 25), rng.randint(2, 15)
    return Exercise(f"A rectangular garden has area {length * width} square feet and width {width} "
                    "feet. How long is it, in feet?", Number(length),
                    hints=[f"${length * width} = L \\cdot {width}$."],
                    solution=f"$L = {length * width} \\div {width} = {length}$ feet.",
                    skill="rectangles")


def width_from_the_perimeter(rng):
    width, more = rng.randint(2, 20), rng.randint(1, 10)
    perimeter = 2 * (width + more) + 2 * width
    return Exercise(f"A rectangle's length is {more} cm more than its width, and its perimeter is "
                    f"{perimeter} cm. What is its width, in cm?", Number(width),
                    hints=[f"$2(w + {more}) + 2w = {perimeter}$."],
                    solution=f"$4w + {2 * more} = {perimeter}$, so $w = {width}$ cm.",
                    skill="rectangles")


def twice_as_long(rng):
    width, k = rng.randint(2, 20), rng.choice([2, 3])
    perimeter = 2 * k * width + 2 * width
    return Exercise(f"A rectangle's length is {'twice' if k == 2 else 'three times'} its width, "
                    f"and its perimeter is {perimeter} inches. What is its width?", Number(width),
                    hints=[f"$2({k}w) + 2w = {perimeter}$."],
                    solution=f"${2 * k + 2}w = {perimeter}$, so $w = {width}$ inches.",
                    skill="rectangles")


def triangle_area(rng):
    base, height = rng.randint(3, 30), rng.randint(2, 20)
    area = base * height / 2
    return Exercise(f"A triangle has base {base} inches and height {height} inches. What is its "
                    "area, in square inches?", Number(f"{area:g}", mistakes={
                        str(base * height): "Half of base times height."}),
                    hints=["$A = \\frac{1}{2}bh$."],
                    solution=f"$\\frac{{1}}{{2}} \\cdot {base} \\cdot {height} = {area:g}$ square "
                             "inches.", skill="triangles")


def triangle_height(rng):
    base, height = rng.randint(2, 20), rng.randint(2, 20)
    area = base * height / 2
    return Exercise(f"A triangle has area {area:g} square feet and base {base} feet. How tall is "
                    "it, in feet?", Number(height),
                    hints=[f"${area:g} = \\frac{{1}}{{2}} \\cdot {base} \\cdot h$."],
                    solution=f"${area:g} = {base / 2:g}h$, so $h = {height}$ feet.",
                    skill="triangles")


def triangle_perimeter(rng):
    a, b = rng.randint(3, 20), rng.randint(3, 20)
    c = rng.randint(abs(a - b) + 1, a + b - 1)
    return Exercise(f"A triangle's sides are {a}, {b} and {c} cm. What is its perimeter, in cm?",
                    Number(a + b + c), hints=["Add the three sides."],
                    solution=f"${a} + {b} + {c} = {a + b + c}$ cm.", skill="triangles")


def equilateral_side(rng):
    side = rng.randint(3, 40)
    return Exercise(f"An equilateral triangle has perimeter {3 * side} cm. How long is each side?",
                    Number(side), hints=["Its three sides are equal."],
                    solution=f"${3 * side} \\div 3 = {side}$ cm.", skill="triangles")


def trapezoid_area(rng):
    small, big, height = rng.randint(2, 15), rng.randint(16, 30), rng.randint(2, 12)
    area = height * (small + big) / 2
    return Exercise(f"A trapezoid's bases are {small} m and {big} m, and its height is {height} m. "
                    "What is its area, in square metres?", Number(f"{area:g}"),
                    hints=["$A = \\frac{1}{2}h(b + B)$."],
                    solution=f"$\\frac{{1}}{{2}} \\cdot {height} \\cdot ({small} + {big}) = "
                             f"{area:g}$ square metres.", skill="trapezoids")


def trapezoid_height(rng):
    small, big, height = rng.randint(2, 10), rng.randint(11, 20), rng.randint(2, 12)
    area = height * (small + big) / 2
    return Exercise(f"A trapezoid has area {area:g} square inches and bases {small} and {big} "
                    "inches. What is its height, in inches?", Number(height),
                    hints=[f"${area:g} = \\frac{{1}}{{2}}h({small} + {big})$."],
                    solution=f"${area:g} = {(small + big) / 2:g}h$, so $h = {height}$.",
                    skill="trapezoids")
