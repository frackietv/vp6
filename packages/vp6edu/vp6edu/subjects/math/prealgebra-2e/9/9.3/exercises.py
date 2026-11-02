"""Exercises for 9.3 Use Properties of Angles, Triangles, and the Pythagorean
Theorem: supplements and complements, angles related by words, the angles of a
triangle, similar triangles, and the Pythagorean theorem."""

import math

from vp6edu.answers import Exercise, Number

_TRIPLES = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (6, 8, 10), (9, 12, 15),
            (20, 21, 29), (12, 16, 20)]


def supplement(rng):
    a = rng.randint(5, 175)
    return Exercise(f"What is the supplement of a ${a}°$ angle, in degrees?", Number(180 - a,
                    mistakes={str(90 - a): "That's the complement: supplements add up to 180°."}
                    if a < 90 else {}),
                    hints=["Supplementary angles add up to 180°."],
                    solution=f"$180 - {a} = {180 - a}°$", skill="angles")


def complement(rng):
    a = rng.randint(3, 87)
    return Exercise(f"What is the complement of a ${a}°$ angle, in degrees?", Number(90 - a,
                    mistakes={str(180 - a): "That's the supplement: complements add up to 90°."}),
                    hints=["Complementary angles add up to 90°."],
                    solution=f"$90 - {a} = {90 - a}°$", skill="angles")


def angles_more_than(rng):
    total = rng.choice([90, 180])
    d = rng.randint(2, 40) * 2
    smaller = (total - d) // 2
    kind = "complementary" if total == 90 else "supplementary"
    return Exercise(f"Two angles are {kind}; one is ${d}°$ more than the other. What is the "
                    "smaller, in degrees?", Number(smaller),
                    hints=[f"$a + (a + {d}) = {total}$."],
                    solution=f"$2a = {total - d}$, so $a = {smaller}°$.", skill="angles")


def angles_times(rng):
    k = rng.choice([2, 3, 4, 5, 8, 9])
    total = rng.choice([90, 180])
    while total % (k + 1):
        k += 1
    kind = "complementary" if total == 90 else "supplementary"
    return Exercise(f"Two angles are {kind}, and one is {k} times the other. What is the smaller, "
                    "in degrees?", Number(total // (k + 1)),
                    hints=[f"$a + {k}a = {total}$."],
                    solution=f"${k + 1}a = {total}$, so $a = {total // (k + 1)}°$.",
                    skill="angles")


def third_angle(rng):
    a, b = rng.randint(20, 100), rng.randint(20, 59)
    return Exercise(f"A triangle has angles of ${a}°$ and ${b}°$. What is the third, in degrees?",
                    Number(180 - a - b),
                    hints=["The angles of a triangle add up to 180°."],
                    solution=f"$180 - {a} - {b} = {180 - a - b}°$", skill="triangles")


def right_triangle_angle(rng):
    a = rng.randint(10, 80)
    return Exercise(f"In a right triangle, one acute angle is ${a}°$. What is the other, in "
                    "degrees?", Number(90 - a),
                    hints=["The right angle is 90°, so the other two add up to 90°."],
                    solution=f"$90 - {a} = {90 - a}°$", skill="triangles")


def angles_in_a_ratio(rng):
    x, k = rng.choice([10, 12, 15, 20]), rng.randint(2, 5)
    third = 180 - (k + 1) * x  # (at least 180 − 6·20 = 60, so a real angle)
    return Exercise(f"One angle of a triangle is $x$, another is ${k}x$ and the third is "
                    f"${third}°$. What is $x$, in degrees?", Number(x),
                    hints=[f"$x + {k}x + {third} = 180$."],
                    solution=f"${k + 1}x = {(k + 1) * x}$, so $x = {x}°$.", skill="triangles")


def similar_triangles(rng):
    a, b, c = rng.choice(_TRIPLES)
    k = rng.choice([2, 3, 4]) if rng.random() < 0.5 else rng.choice([1.5, 2.5])
    return Exercise(f"Two triangles are similar. The first has sides {a}, {b} and {c}; the "
                    f"shortest side of the second is {a * k:g}. How long is its longest side?",
                    Number(f"{c * k:g}"),
                    hints=[f"The sides are in proportion: $\\frac{{{c}}}{{{a}}} = "
                           f"\\frac{{x}}{{{a * k:g}}}$."],
                    solution=f"$x = {a * k:g} \\cdot \\frac{{{c}}}{{{a}}} = {c * k:g}$",
                    skill="similar triangles")


def hypotenuse(rng):
    a, b, c = rng.choice(_TRIPLES)
    return Exercise(f"A right triangle's legs are {a} and {b}. How long is the hypotenuse?",
                    Number(c, mistakes={str(a + b): "Add the squares, then take the root."}),
                    hints=["$c^2 = a^2 + b^2$."],
                    solution=f"$c^2 = {a * a} + {b * b} = {c * c}$, so $c = {c}$.",
                    skill="the Pythagorean theorem")


def a_leg(rng):
    a, b, c = rng.choice(_TRIPLES)
    return Exercise(f"A right triangle's hypotenuse is {c} and one leg is {a}. How long is the "
                    "other leg?", Number(b),
                    hints=[f"${a}^2 + b^2 = {c}^2$."],
                    solution=f"$b^2 = {c * c} - {a * a} = {b * b}$, so $b = {b}$.",
                    skill="the Pythagorean theorem")


def hypotenuse_rounded(rng):
    a, b = rng.randint(2, 12), rng.randint(2, 12)
    while math.isqrt(a * a + b * b) ** 2 == a * a + b * b:
        b += 1
    return Exercise(f"A right triangle's legs are {a} and {b}. How long is the hypotenuse, to "
                    "the nearest tenth?", Number(f"sqrt({a * a + b * b})", places=1),
                    hints=[f"$c = \\sqrt{{{a}^2 + {b}^2}}$."],
                    solution=f"$c = \\sqrt{{{a * a + b * b}}} \\approx {math.sqrt(a * a + b * b):.1f}$",
                    skill="the Pythagorean theorem")


def ladder(rng):
    a, b, c = rng.choice(_TRIPLES)
    return Exercise(f"A {c}-foot ladder leans against a wall with its foot {a} feet from the wall. "
                    "How high up the wall does it reach, in feet?", Number(b),
                    hints=["The ladder is the hypotenuse."],
                    solution=f"$h = \\sqrt{{{c}^2 - {a}^2}} = \\sqrt{{{b * b}}} = {b}$ feet.",
                    skill="the Pythagorean theorem")
