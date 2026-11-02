"""Exercises for 5.4 Solve Equations with Decimals: checking solutions, the four
properties of equality with decimals, two steps, translating and problems in words."""

from fractions import Fraction

from vp6edu.answers import Choice, Exercise, Number, Solutions


def _text(q):
    places = 0
    while (q * 10 ** places).denominator != 1:
        places += 1
    scaled = abs(q) * 10 ** places
    whole, part = divmod(int(scaled), 10 ** places)
    return ("-" if q < 0 else "") + f"{whole}" + (f".{part:0{places}d}" if places else "")


def _p(q):
    return f"({_text(q)})" if q < 0 else _text(q)


def _decimal(rng, places, low=0, high=20, signed=False):
    q = rng.randint(low, high) + Fraction(rng.randint(1, 10 ** places - 1), 10 ** places)
    return -q if signed and rng.random() < 0.4 else q


def is_it_a_solution(rng):
    a, x, b = rng.randint(2, 6), _decimal(rng, 1, 0, 5, True), _decimal(rng, 1, 0, 9)
    candidate = x if rng.random() < 0.5 else x + Fraction(1, 10)
    right = candidate == x
    return Exercise(f"Is ${_text(candidate)}$ a solution of ${a}x + {_text(b)} = "
                    f"{_text(a * x + b)}$?", Choice("A" if right else "B", ["yes", "no"]),
                    hints=[f"Work out ${a}{_p(candidate)} + {_text(b)}$."],
                    solution=f"${a}{_p(candidate)} + {_text(b)} = {_text(a * candidate + b)}$: "
                             f"{'yes' if right else 'no'}.", skill="checking solutions")


def subtract_a_decimal(rng):
    x, a = _decimal(rng, 2, 0, 20, True), _decimal(rng, 1)
    return Exercise(f"Solve: $n + {_text(a)} = {_text(x + a)}$", Solutions([x], variable="n"),
                    hints=[f"Subtract ${_text(a)}$ from both sides; line up the points."],
                    solution=f"$n = {_text(x + a)} - {_text(a)} = {_text(x)}$",
                    skill="the subtraction property")


def add_a_decimal(rng):
    x, a = _decimal(rng, 1, 0, 20, True), _decimal(rng, 2)
    return Exercise(f"Solve: $m - {_text(a)} = {_text(x - a)}$", Solutions([x], variable="m"),
                    hints=[f"Add ${_text(a)}$ to both sides."],
                    solution=f"$m = {_text(x - a)} + {_text(a)} = {_text(x)}$",
                    skill="the addition property")


def divide_by_a_decimal(rng):
    a = _decimal(rng, 1, 0, 4) * rng.choice([1, -1])
    x = Fraction(rng.randint(1, 99), rng.choice([1, 10])) * rng.choice([1, -1])
    return Exercise(f"Solve: ${_text(a)}y = {_text(a * x)}$", Solutions([x], variable="y"),
                    hints=[f"Divide both sides by ${_text(a)}$."],
                    solution=f"$y = {_text(a * x)} \\div {_p(a)} = {_text(x)}$",
                    skill="the division property")


def multiply_by_a_decimal(rng):
    a = _decimal(rng, 1, 0, 4)
    c = Fraction(rng.randint(-40, 40) or 7, rng.choice([1, 10]))
    return Exercise(f"Solve: $\\frac{{a}}{{{_text(a)}}} = {_text(c)}$",
                    Solutions([a * c], variable="a"),
                    hints=[f"Multiply both sides by ${_text(a)}$."],
                    solution=f"$a = {_p(c)}({_text(a)}) = {_text(a * c)}$",
                    skill="the multiplication property")


def two_steps(rng):
    a = rng.randint(2, 9)
    x, b = _decimal(rng, 1, 0, 9, True), _decimal(rng, 2, 0, 9)
    return Exercise(f"Solve: ${a}x + {_text(b)} = {_text(a * x + b)}$", Solutions([x]),
                    hints=[f"First subtract ${_text(b)}$ from both sides.",
                           f"Then divide by ${a}$."],
                    solution=f"${a}x = {_text(a * x)}$, so $x = {_text(x)}$.", skill="two steps")


def translate_a_difference(rng):
    x, a = _decimal(rng, 2, 3, 20), _decimal(rng, 1, 0, 2)
    return Exercise(f"Translate and solve: *the difference of n and {_text(a)} is "
                    f"{_text(x - a)}*.", Solutions([x], variable="n"),
                    hints=[f"$n - {_text(a)} = {_text(x - a)}$."],
                    solution=f"$n = {_text(x - a)} + {_text(a)} = {_text(x)}$",
                    skill="translating and solving")


def translate_a_product(rng):
    a = -_decimal(rng, 1, 0, 5)
    x = Fraction(rng.randint(1, 40), rng.choice([1, 10, 2]))
    return Exercise(f"Translate and solve: *the product of {_text(a)} and y is "
                    f"{_text(a * x)}*.", Solutions([x], variable="y"),
                    hints=[f"${_text(a)}y = {_text(a * x)}$: divide both sides by ${_text(a)}$."],
                    solution=f"$y = {_text(a * x)} \\div ({_text(a)}) = {_text(x)}$",
                    skill="translating and solving")


def _money(q):
    return f"{float(q):.2f}"


def price_before_a_discount(rng):
    discount, now = Fraction(rng.randint(100, 1500), 100), Fraction(rng.randint(500, 9000), 100)
    return Exercise(f"After a \\${_money(discount)} discount, a jacket costs \\${_money(now)}. "
                    "What was its price before, in dollars?", Number(discount + now, places=2),
                    hints=[f"$p - {_money(discount)} = {_money(now)}$."],
                    solution=f"$p = {_money(now)} + {_money(discount)} = "
                             f"{_money(now + discount)}$: \\${_money(now + discount)}.",
                    skill="word problems")


def cost_per_kilogram(rng):
    kilos = Fraction(rng.randint(5, 40), 10)
    price = Fraction(rng.randint(15, 90), 10)
    total = kilos * price
    return Exercise(f"{_text(kilos)} kg of cheese cost \\${_money(total)}. Solve "
                    f"${_text(kilos)}p = {_text(total)}$ for the price $p$ of one kilogram, in "
                    "dollars.", Number(price, places=2),
                    hints=[f"Divide both sides by ${_text(kilos)}$."],
                    solution=f"$p = {_text(total)} \\div {_text(kilos)} = {_text(price)}$: "
                             f"\\${_money(price)}.", skill="word problems")
