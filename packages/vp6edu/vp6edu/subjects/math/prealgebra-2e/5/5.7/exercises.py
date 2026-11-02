"""Exercises for 5.7 Simplify and Use Square Roots: perfect squares, opposites, roots
in the order of operations, estimating and approximating, variables, applications."""

import math

from vp6edu.answers import Choice, Exercise, Expression, Number


def root_of_a_perfect_square(rng):
    n = rng.randint(2, 20)
    return Exercise(f"Simplify: $\\sqrt{{{n * n}}}$", Number(n),
                    hints=[f"What positive number squared is ${n * n}$?"],
                    solution=f"${n}^2 = {n * n}$, so $\\sqrt{{{n * n}}} = {n}$.",
                    skill="square roots")


def opposite_of_a_root(rng):
    n = rng.randint(2, 15)
    return Exercise(f"Simplify: $-\\sqrt{{{n * n}}}$", Number(-n),
                    hints=["Take the root, then its opposite."],
                    solution=f"$-\\sqrt{{{n * n}}} = -{n}$", skill="square roots")


def is_it_real(rng):
    n = rng.randint(2, 12)
    shown, real, value = rng.choice([(f"\\sqrt{{-{n * n}}}", False, None),
                                     (f"-\\sqrt{{{n * n}}}", True, -n)])
    return Exercise(f"Is ${shown}$ a real number?", Choice("A" if real else "B", ["yes", "no"]),
                    hints=["No real number squared is negative."],
                    solution=f"${shown} = {value}$: yes." if real else
                    f"No real number squared is $-{n * n}$: no.", skill="square roots")


def sum_of_roots(rng):
    a, b = rng.randint(2, 12), rng.randint(2, 12)
    return Exercise(f"Simplify: $\\sqrt{{{a * a}}} + \\sqrt{{{b * b}}}$", Number(a + b),
                    hints=["Take each root, then add."],
                    solution=f"${a} + {b} = {a + b}$", skill="the order of operations")


def root_of_a_sum(rng):
    a, b, c = rng.choice([(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15),
                          (12, 16, 20)])
    return Exercise(f"Simplify: $\\sqrt{{{a * a} + {b * b}}}$", Number(c, mistakes={
                        str(a + b): "The radical groups: add under it first."}),
                    hints=["Simplify under the radical sign first."],
                    solution=f"$\\sqrt{{{a * a + b * b}}} = {c}$", skill="the order of operations")


def root_times_a_number(rng):
    k, n = rng.randint(2, 9), rng.randint(2, 12)
    m = rng.randint(1, 20)
    return Exercise(f"Simplify: ${k}\\sqrt{{{n * n}}} - {m}$", Number(k * n - m),
                    hints=["The root first, then multiply, then subtract."],
                    solution=f"${k} \\cdot {n} - {m} = {k * n - m}$",
                    skill="the order of operations")


def estimate_between(rng):
    n = rng.randint(3, 14)
    m = rng.randint(n * n + 1, (n + 1) ** 2 - 1)
    return Exercise(f"$\\sqrt{{{m}}}$ is between two consecutive whole numbers. What is the "
                    "smaller one?", Number(n),
                    hints=["Which perfect squares are on either side of " + f"${m}$?"],
                    solution=f"${n * n} < {m} < {(n + 1) ** 2}$, so ${n} < \\sqrt{{{m}}} < "
                             f"{n + 1}$.", skill="estimating")


def approximate_a_root(rng):
    m = rng.choice([n for n in range(2, 200) if math.isqrt(n) ** 2 != n])
    places = rng.randint(1, 2)
    return Exercise(f"Approximate $\\sqrt{{{m}}}$ to {places} decimal place"
                    f"{'s' if places > 1 else ''}.", Number(f"sqrt({m})", places=places),
                    hints=[f"It is between ${math.isqrt(m)}$ and ${math.isqrt(m) + 1}$.",
                           "Square decimals to close in, or use a calculator, then round."],
                    solution=f"$\\sqrt{{{m}}} \\approx {math.sqrt(m):.{places}f}$",
                    skill="approximating")


def root_of_a_variable(rng):
    k = rng.randint(2, 12)
    letter = rng.choice("xyn")
    return Exercise(f"Simplify $\\sqrt{{{k * k}{letter}^2}}$ (with ${letter}$ positive).",
                    Expression(f"{k}{letter}"),
                    hints=[f"What squared is ${k * k}{letter}^2$?"],
                    solution=f"$({k}{letter})^2 = {k * k}{letter}^2$, so the root is "
                             f"${k}{letter}$.", skill="variables")


def opposite_root_of_a_variable(rng):
    k = rng.randint(2, 10)
    return Exercise(f"Simplify $-\\sqrt{{{k * k}a^2}}$ (with $a$ positive).",
                    Expression(f"-{k}a"),
                    hints=["Take the root, then the opposite."],
                    solution=f"$-{k}a$", skill="variables")


def side_of_a_square(rng):
    area = rng.choice([rng.randint(2, 30) ** 2, rng.randint(50, 900)])
    side = math.sqrt(area)
    exact = math.isqrt(area) ** 2 == area
    return Exercise(f"A square patio has area {area} square feet. How long is each side, in feet"
                    f"{'' if exact else ', to the nearest tenth'}?",
                    Number(math.isqrt(area)) if exact else Number(f"sqrt({area})", places=1),
                    hints=["The side of a square is the square root of its area."],
                    solution=f"$\\sqrt{{{area}}} = {math.isqrt(area)}$ feet." if exact else
                    f"$\\sqrt{{{area}}} \\approx {side:.1f}$ feet.", skill="applications")


def time_to_fall(rng):
    seconds = rng.randint(1, 8)
    height = 16 * seconds * seconds
    return Exercise(f"A ball dropped from {height} feet takes about $\\frac{{\\sqrt{{h}}}}{{4}}$ "
                    "seconds to reach the ground, where $h$ is the height. How many seconds is "
                    "that?", Number(seconds),
                    hints=[f"$\\sqrt{{{height}}} = {4 * seconds}$."],
                    solution=f"$\\frac{{\\sqrt{{{height}}}}}{{4}} = \\frac{{{4 * seconds}}}{{4}} = "
                             f"{seconds}$ seconds.", skill="applications")
