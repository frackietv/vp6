"""Exercises for 5.6 Ratios and Rate: ratios (with units made the same), rates, unit
rates, unit prices and the better buy, and phrases into expressions."""

import math
from fractions import Fraction

from vp6edu.answers import Choice, Exercise, Expression, Number


def _money(q):
    return f"{float(q):.2f}"


def simplify_a_ratio(rng):
    a, b = rng.randint(1, 9), rng.randint(2, 9)
    while math.gcd(a, b) != 1:
        a += 1  # (some number after a shares no factor with b)
    k = rng.randint(2, 12)
    return Exercise(f"Write the ratio of ${a * k}$ to ${b * k}$ as a fraction in simplest form.",
                    Number(Fraction(a, b), form="fraction",
                           mistakes={f"{b}/{a}": "The first number goes on top."}),
                    hints=["Write it as a fraction and simplify."],
                    solution=f"$\\frac{{{a * k}}}{{{b * k}}} = \\frac{{{a}}}{{{b}}}$",
                    skill="ratios")


def ratio_of_a_class(rng):
    girls, boys = rng.randint(8, 20), rng.randint(8, 20)
    if girls % boys == 0:  # (a whole-number ratio: make it a fraction)
        boys += 1
    ratio = Fraction(girls, boys)
    return Exercise(f"A class has {girls} girls and {boys} boys. What is the ratio of girls to "
                    "boys, as a fraction in simplest form?", Number(ratio, form="fraction"),
                    hints=["Girls on top, boys below; then simplify.",
                           "A ratio stays a fraction, even when it is more than 1."],
                    solution=f"$\\frac{{{girls}}}{{{boys}}} = \\frac{{{ratio.numerator}}}"
                             f"{{{ratio.denominator}}}$", skill="ratios")


def ratio_with_units(rng):
    one, many, small, factor = rng.choice([("foot", "feet", "inches", 12),
                                           ("hour", "hours", "minutes", 60),
                                           ("metre", "metres", "centimetres", 100),
                                           ("pound", "pounds", "ounces", 16)])
    a, b = rng.randint(2, factor - 1), rng.randint(1, 3)
    big = one if b == 1 else many
    ratio = Fraction(a, b * factor)
    return Exercise(f"Write the ratio of {a} {small} to {b} {big} as a fraction in simplest "
                    "form.", Number(ratio, form="fraction"),
                    hints=[f"Make the units the same: {b} {big} is {b * factor} {small}."],
                    solution=f"$\\frac{{{a}}}{{{b * factor}}} = \\frac{{{ratio.numerator}}}"
                             f"{{{ratio.denominator}}}$", skill="ratios")


def unit_rate_of_speed(rng):
    speed, hours = rng.randint(30, 70), rng.randint(2, 8)
    return Exercise(f"A car goes {speed * hours} miles in {hours} hours. What is its speed, in "
                    "miles per hour?", Number(speed),
                    hints=["Miles per hour: divide the miles by the hours."],
                    solution=f"${speed * hours} \\div {hours} = {speed}$ miles per hour.",
                    skill="unit rates")


def unit_rate_of_pay(rng):
    wage, hours = Fraction(rng.randint(1100, 2800), 100), rng.randint(5, 40)
    return Exercise(f"Ben earns \\${_money(wage * hours)} for {hours} hours of work. What is "
                    "his pay per hour, in dollars?", Number(wage, places=2),
                    hints=["Divide the pay by the hours."],
                    solution=f"${_money(wage * hours)} \\div {hours} = {_money(wage)}$: "
                             f"\\${_money(wage)} per hour.", skill="unit rates")


def miles_per_gallon(rng):
    mpg, gallons = rng.randint(18, 45), rng.randint(8, 16)
    return Exercise(f"A car goes {mpg * gallons} miles on {gallons} gallons of fuel. How many "
                    "miles per gallon is that?", Number(mpg),
                    hints=["Divide the miles by the gallons."],
                    solution=f"${mpg * gallons} \\div {gallons} = {mpg}$", skill="unit rates")


def heartbeats(rng):
    beats, seconds = rng.randint(10, 25), rng.choice([10, 15, 20, 30])
    per_minute = Fraction(beats * 60, seconds)
    return Exercise(f"A nurse counts {beats} heartbeats in {seconds} seconds. How many beats per "
                    "minute is that?", Number(per_minute, form="decimal"),
                    hints=[f"A minute is 60 seconds: $\\frac{{60}}{{{seconds}}}$ times as long."],
                    solution=f"${beats} \\cdot \\frac{{60}}{{{seconds}}} = "
                             f"{float(per_minute):g}$ beats per minute.", skill="unit rates")


def unit_price(rng):
    count, price = rng.choice([4, 6, 8, 12, 24]), Fraction(rng.randint(15, 250), 100)
    return Exercise(f"A pack of {count} batteries costs \\${_money(count * price)}. What is the "
                    "unit price, in dollars per battery?", Number(price, places=2),
                    hints=["Divide the price by the number of batteries."],
                    solution=f"${_money(count * price)} \\div {count} = {_money(price)}$",
                    skill="unit prices")


def better_buy(rng):
    small, large = rng.choice([(12, 18), (16, 24), (10, 32), (8, 20), (6, 15)])
    p_small = Fraction(rng.randint(15, 40), 100)
    p_large = p_small + Fraction(rng.choice([-3, -2, -1, 1, 2]), 100)
    cheaper = "the large one" if p_large < p_small else "the small one"
    return Exercise(f"A {small}-ounce bottle of shampoo costs \\${_money(small * p_small)} and a "
                    f"{large}-ounce bottle costs \\${_money(large * p_large)}. Which is the "
                    "better buy?", Choice("A" if cheaper == "the small one" else "B",
                                          [f"the {small}-ounce bottle", f"the {large}-ounce "
                                                                        "bottle"]),
                    hints=["Find each one's price per ounce, then compare."],
                    solution=f"${_money(small * p_small)} \\div {small} = {_money(p_small)}$ and "
                             f"${_money(large * p_large)} \\div {large} = {_money(p_large)}$ "
                             f"dollars an ounce: {cheaper}.", skill="unit prices")


def translate_a_ratio(rng):
    a, b = rng.randint(2, 15), rng.randint(2, 9)
    return Exercise(f"Translate into an expression: *the ratio of {a} more than n to {b}*.",
                    Expression(f"(n + {a})/{b}"),
                    hints=[f"*{a} more than n* is $n + {a}$; *the ratio of ... to {b}* puts it over "
                           f"${b}$."],
                    solution=f"$\\frac{{n + {a}}}{{{b}}}$", skill="translating")


def translate_per(rng):
    hours = rng.randint(2, 9)
    return Exercise(f"Translate into an expression: *d dollars for {hours} hours*, as dollars "
                    "per hour.", Expression(f"d/{hours}"),
                    hints=["Per hour: divide by the hours."],
                    solution=f"$\\frac{{d}}{{{hours}}}$ dollars per hour.", skill="translating")
