"""Exercises for 9.7 Solve a Formula for a Specific Variable: distance, rate and time,
and formulas solved for a letter."""

from fractions import Fraction

from vp6edu.answers import Equation, Exercise, Number


def distance(rng):
    rate, time = rng.randint(20, 80), Fraction(rng.randint(2, 16), 2)
    return Exercise(f"A train travels at {rate} miles per hour for {float(time):g} hours. How far "
                    "does it go, in miles?", Number(rate * time, form="any"),
                    hints=["$d = rt$."], solution=f"$d = {rate} \\cdot {float(time):g} = "
                                                  f"{float(rate * time):g}$ miles.",
                    skill="distance, rate and time")


def rate(rng):
    rate, time = rng.randint(5, 30), Fraction(rng.randint(2, 20), 4)
    d = rate * time
    return Exercise(f"Ravi cycles {float(d):g} miles in {float(time):g} hours. What is his rate, in "
                    "miles per hour?", Number(rate),
                    hints=[f"${float(d):g} = r \\cdot {float(time):g}$."],
                    solution=f"$r = {float(d):g} \\div {float(time):g} = {rate}$", skill="distance, rate and time")


def time(rng):
    speed = rng.choice([40, 45, 50, 60, 65])
    hours = Fraction(rng.randint(4, 24), 4)
    d = speed * hours
    return Exercise(f"A car goes {float(d):g} miles at {speed} miles per hour. How many hours does "
                    "it take?", Number(hours, form="any"),
                    hints=[f"${float(d):g} = {speed}t$."],
                    solution=f"$t = {float(d):g} \\div {speed} = {float(hours):g}$ hours.",
                    skill="distance, rate and time")


def two_cars(rng):
    a, b = rng.randint(40, 60), rng.randint(40, 70)
    hours = rng.randint(2, 6)
    return Exercise(f"Two cars leave the same town in opposite directions, at {a} and {b} miles "
                    f"per hour. How far apart are they after {hours} hours, in miles?",
                    Number((a + b) * hours),
                    hints=["Each car's distance is $rt$: add them."],
                    solution=f"${a} \\cdot {hours} + {b} \\cdot {hours} = {(a + b) * hours}$ miles.",
                    skill="distance, rate and time")


def solve_d_rt(rng):
    letter = rng.choice(["t", "r"])
    other = "r" if letter == "t" else "t"
    return Exercise(f"Solve $d = rt$ for ${letter}$.", Equation(f"{letter} = d/{other}",
                    solved_for=letter),
                    hints=[f"Divide both sides by ${other}$."],
                    solution=f"${letter} = \\frac{{d}}{{{other}}}$", skill="solving formulas")


def solve_triangle_area(rng):
    letter = rng.choice(["h", "b"])
    other = "b" if letter == "h" else "h"
    return Exercise(f"Solve $A = \\frac{{1}}{{2}}bh$ for ${letter}$.",
                    Equation(f"{letter} = 2A/{other}", solved_for=letter),
                    hints=["Multiply both sides by 2.", f"Then divide by ${other}$."],
                    solution=f"${letter} = \\frac{{2A}}{{{other}}}$", skill="solving formulas")


def solve_perimeter(rng):
    letter = rng.choice(["L", "W"])
    other = "W" if letter == "L" else "L"
    return Exercise(f"Solve $P = 2L + 2W$ for ${letter}$.",
                    Equation(f"{letter} = (P - 2{other})/2", solved_for=letter),
                    hints=[f"Subtract $2{other}$ from both sides.", "Then divide by 2."],
                    solution=f"${letter} = \\frac{{P - 2{other}}}{{2}}$", skill="solving formulas")


def solve_interest(rng):
    letter = rng.choice(["r", "t", "P"])
    others = "*".join(c for c in "Prt" if c != letter)
    return Exercise(f"Solve $I = Prt$ for ${letter}$.",
                    Equation(f"{letter} = I/({others})", solved_for=letter),
                    hints=["Divide both sides by the other two letters."],
                    solution=f"${letter} = \\frac{{I}}{{{others.replace('*', '')}}}$",
                    skill="solving formulas")


def solve_volume(rng):
    letter = rng.choice(["L", "W", "H"])
    others = "*".join(c for c in "LWH" if c != letter)
    return Exercise(f"Solve $V = LWH$ for ${letter}$.",
                    Equation(f"{letter} = V/({others})", solved_for=letter),
                    hints=["Divide both sides by the other two letters."],
                    solution=f"${letter} = \\frac{{V}}{{{others.replace('*', '')}}}$",
                    skill="solving formulas")


def solve_linear_for_y(rng):
    a, b = rng.randint(1, 9), rng.randint(2, 9)
    c = rng.randint(1, 30)
    return Exercise(f"Solve ${a if a > 1 else ''}x + {b}y = {c}$ for $y$.",
                    Equation(f"y = ({c} - {a}x)/{b}", solved_for="y"),
                    hints=[f"Subtract ${a if a > 1 else ''}x$ from both sides.",
                           f"Then divide by ${b}$."],
                    solution=f"$y = \\frac{{{c} - {a if a > 1 else ''}x}}{{{b}}}$",
                    skill="solving formulas")


def solve_temperature(rng):
    return Exercise("Solve $F = \\frac{9}{5}C + 32$ for $C$.",
                    Equation("C = 5/9 (F - 32)", solved_for="C"),
                    hints=["Subtract 32 from both sides.", "Then multiply by $\\frac{5}{9}$."],
                    solution="$C = \\frac{5}{9}(F - 32)$", skill="solving formulas")
