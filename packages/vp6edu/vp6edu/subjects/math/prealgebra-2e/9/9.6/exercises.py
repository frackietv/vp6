"""Exercises for 9.6 Solve Geometry Applications: Volume and Surface Area: boxes and
cubes, spheres, cylinders and cones, with π ≈ 3.14."""

from fractions import Fraction

from vp6edu.answers import Exercise, Number

_PI = Fraction("3.14")


def _text(q):
    q = Fraction(q)
    places = 0
    while (q * 10 ** places).denominator != 1 and places < 4:
        places += 1
    scaled = abs(q) * 10 ** places
    whole, part = divmod(int(scaled), 10 ** places)
    return ("-" if q < 0 else "") + f"{whole:,}".replace(",", "{,}") + \
        (f".{part:0{places}d}" if places else "")


def box_volume(rng):
    l, w, h = rng.randint(2, 20), rng.randint(2, 15), rng.randint(2, 12)
    return Exercise(f"A box is {l} in long, {w} in wide and {h} in high. What is its volume, in "
                    "cubic inches?", Number(l * w * h),
                    hints=["$V = LWH$."], solution=f"${l} \\cdot {w} \\cdot {h} = {l * w * h}$",
                    skill="rectangular solids")


def box_surface_area(rng):
    l, w, h = rng.randint(2, 15), rng.randint(2, 10), rng.randint(2, 10)
    s = 2 * (l * h + l * w + w * h)
    return Exercise(f"What is the surface area of a box {l} by {w} by {h} feet, in square feet?",
                    Number(s, mistakes={str(l * w * h): "That's the volume."}),
                    hints=["$S = 2LH + 2LW + 2WH$: two faces of each size."],
                    solution=f"$2({l * h}) + 2({l * w}) + 2({w * h}) = {s}$", skill="rectangular solids")


def cube(rng):
    s = rng.randint(2, 15)
    ask = rng.choice(["volume", "surface area"])
    value = s ** 3 if ask == "volume" else 6 * s * s
    unit = "cubic cm" if ask == "volume" else "square cm"
    return Exercise(f"What is the {ask} of a cube with sides of {s} cm, in {unit}?", Number(value),
                    hints=["$V = s^3$; $S = 6s^2$."],
                    solution=f"${s}^3 = {value}$" if ask == "volume" else f"$6 \\cdot {s}^2 = {value}$",
                    skill="rectangular solids")


def height_of_a_box(rng):
    l, w, h = rng.randint(2, 15), rng.randint(2, 10), rng.randint(2, 12)
    return Exercise(f"A box has volume {l * w * h} cubic metres, length {l} m and width {w} m. How "
                    "high is it, in metres?", Number(h),
                    hints=[f"${l * w * h} = {l} \\cdot {w} \\cdot H$."],
                    solution=f"$H = {l * w * h} \\div {l * w} = {h}$ m.", skill="rectangular solids")


def sphere_volume(rng):
    r = rng.choice([3, 6, 9, 12])
    v = Fraction(4, 3) * _PI * r ** 3
    return Exercise(f"A ball has radius {r} inches. What is its volume, in cubic inches, with "
                    "$\\pi \\approx 3.14$?", Number(v, form="decimal"),
                    hints=["$V = \\frac{4}{3}\\pi r^3$."],
                    solution=f"$\\frac{{4}}{{3}}(3.14)({r ** 3}) = {_text(v)}$", skill="spheres")


def sphere_surface_area(rng):
    r = rng.randint(1, 15)
    s = 4 * _PI * r * r
    return Exercise(f"What is the surface area of a sphere with radius {r} m, in square metres, "
                    "with $\\pi \\approx 3.14$?", Number(s, form="decimal"),
                    hints=["$S = 4\\pi r^2$."],
                    solution=f"$4(3.14)({r * r}) = {_text(s)}$", skill="spheres")


def cylinder_volume(rng):
    r, h = rng.randint(1, 10), rng.randint(2, 20)
    v = _PI * r * r * h
    return Exercise(f"A can has radius {r} cm and height {h} cm. What is its volume, in cubic cm, "
                    "with $\\pi \\approx 3.14$?", Number(v, form="decimal"),
                    hints=["$V = \\pi r^2 h$."],
                    solution=f"$3.14 \\cdot {r * r} \\cdot {h} = {_text(v)}$", skill="cylinders")


def cylinder_surface_area(rng):
    r, h = rng.randint(1, 8), rng.randint(2, 15)
    s = 2 * _PI * r * r + 2 * _PI * r * h
    return Exercise(f"What is the surface area of a cylinder with radius {r} ft and height {h} ft, "
                    "in square feet, with $\\pi \\approx 3.14$?", Number(s, form="decimal"),
                    hints=["$S = 2\\pi r^2 + 2\\pi r h$: two circles and the side."],
                    solution=f"$2(3.14)({r * r}) + 2(3.14)({r})({h}) = {_text(s)}$",
                    skill="cylinders")


def cone_volume(rng):
    r, h = rng.randint(1, 9), 3 * rng.randint(1, 8)
    v = _PI * r * r * h / 3
    return Exercise(f"A cone has radius {r} cm and height {h} cm. What is its volume, in cubic "
                    "cm, with $\\pi \\approx 3.14$?", Number(v, form="decimal",
                    mistakes={_text(_PI * r * r * h).replace("{,}", ","): "That's the cylinder: a "
                                                                        "cone holds a third."}),
                    hints=["$V = \\frac{1}{3}\\pi r^2 h$."],
                    solution=f"$\\frac{{1}}{{3}}(3.14)({r * r})({h}) = {_text(v)}$", skill="cones")


def fill_a_tank(rng):
    l, w, h = rng.randint(2, 6), rng.randint(2, 5), rng.randint(1, 4)
    return Exercise(f"A fish tank is {l} ft by {w} ft by {h} ft. How many cubic feet of water fill "
                    "it?", Number(l * w * h), hints=["Volume: $LWH$."],
                    solution=f"${l * w * h}$ cubic feet.", skill="rectangular solids")


def wrap_a_present(rng):
    s = rng.randint(2, 20)
    return Exercise(f"A present is a cube {s} inches on a side. How many square inches of paper "
                    "cover it exactly?", Number(6 * s * s), hints=["Six square faces."],
                    solution=f"$6 \\cdot {s}^2 = {6 * s * s}$ square inches.",
                    skill="rectangular solids")
