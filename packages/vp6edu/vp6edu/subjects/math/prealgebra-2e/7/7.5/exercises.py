"""Exercises for 7.5 Systems of Measurement: US conversions, mixed units, metric
conversions, between the systems, and temperatures."""

from fractions import Fraction

from vp6edu.answers import Exercise, Number

_US = [("feet", "inches", 12), ("yards", "feet", 3), ("pounds", "ounces", 16),
       ("hours", "minutes", 60), ("minutes", "seconds", 60), ("gallons", "quarts", 4),
       ("quarts", "pints", 2), ("pints", "cups", 2), ("days", "hours", 24), ("weeks", "days", 7)]
_PREFIXES = {"kilo": 1000, "": 1, "centi": Fraction(1, 100), "milli": Fraction(1, 1000)}


def _text(q):
    q = Fraction(q)
    places = 0
    while (q * 10 ** places).denominator != 1:
        places += 1
    scaled = abs(q) * 10 ** places
    whole, part = divmod(int(scaled), 10 ** places)
    return ("-" if q < 0 else "") + f"{whole:,}".replace(",", "{,}") + \
        (f".{part:0{places}d}" if places else "")


def us_to_smaller(rng):
    big, small, factor = rng.choice(_US)
    n = rng.randint(2, 15)
    return Exercise(f"Convert {n} {big} to {small}.", Number(n * factor),
                    hints=[f"$1$ {big[:-1] if big != 'feet' else 'foot'} $= {factor}$ {small}: "
                           "multiply."],
                    solution=f"${n} \\cdot {factor} = {n * factor}$ {small}.",
                    skill="US conversions")


def us_to_larger(rng):
    big, small, factor = rng.choice(_US)
    n = factor * rng.randint(2, 12) + rng.choice([0, 0, factor // 2])
    value = Fraction(n, factor)
    return Exercise(f"Convert {n} {small} to {big}. (A decimal or a fraction if it isn't whole.)",
                    Number(value, form="any"),
                    hints=[f"Multiply by $\\frac{{1}}{{{factor}}}$: divide by ${factor}$."],
                    solution=f"${n} \\div {factor} = {_text(value) if (value * 100).denominator == 1 else value}$ "
                             f"{big}.", skill="US conversions")


def two_steps_of_us_units(rng):
    yards = rng.randint(2, 20)
    return Exercise(f"Convert {yards} yards to inches.", Number(yards * 36),
                    hints=["Yards to feet, then feet to inches: $3 \\cdot 12$."],
                    solution=f"${yards} \\cdot 3 \\cdot 12 = {yards * 36}$ inches.",
                    skill="US conversions")


def mixed_units_to_inches(rng):
    feet, inches = rng.randint(3, 7), rng.randint(1, 11)
    return Exercise(f"How many inches is {feet} ft {inches} in?", Number(feet * 12 + inches),
                    hints=["Convert the feet, then add the inches."],
                    solution=f"${feet} \\cdot 12 + {inches} = {feet * 12 + inches}$ inches.",
                    skill="mixed units")


def subtract_mixed_units(rng):
    a_ft, a_in = rng.randint(5, 9), rng.randint(0, 6)
    b_ft, b_in = rng.randint(1, a_ft - 2), rng.randint(a_in + 1, 11)
    left = a_ft * 12 + a_in - (b_ft * 12 + b_in)
    return Exercise(f"A board {a_ft} ft {a_in} in long has {b_ft} ft {b_in} in cut off. How many "
                    "inches are left?", Number(left),
                    hints=["Write both in inches, then subtract."],
                    solution=f"${a_ft * 12 + a_in} - {b_ft * 12 + b_in} = {left}$ inches.",
                    skill="mixed units")


def metric_conversion(rng):
    unit = rng.choice(["metre", "gram", "litre"])
    start, end = rng.sample(list(_PREFIXES), 2)
    amount = Fraction(rng.randint(1, 999), rng.choice([1, 10, 100]))
    value = amount * _PREFIXES[start] / _PREFIXES[end]
    return Exercise(f"Convert ${_text(amount)}$ {start}{unit}s to {end}{unit}s.",
                    Number(value, form="decimal"),
                    hints=[f"1 {start}{unit} is ${_text(Fraction(_PREFIXES[start]) / _PREFIXES[end])}$ "
                           f"{end}{unit}s."],
                    solution=f"${_text(amount)} \\cdot {_text(Fraction(_PREFIXES[start]) / _PREFIXES[end])}"
                             f" = {_text(value)}$ {end}{unit}s.", skill="metric conversions")


def metric_mixed(rng):
    m, cm = rng.randint(1, 5), rng.randint(5, 95)
    return Exercise(f"A ribbon is {m} m {cm} cm long. How many centimetres is that?",
                    Number(m * 100 + cm),
                    hints=["A metre is 100 cm."],
                    solution=f"${m} \\cdot 100 + {cm} = {m * 100 + cm}$ cm.", skill="metric conversions")


def inches_to_centimetres(rng):
    inches = rng.randint(2, 40)
    return Exercise(f"Convert {inches} inches to centimetres ($1$ inch $= 2.54$ cm).",
                    Number(Fraction(254, 100) * inches, form="decimal"),
                    hints=["Multiply by 2.54."],
                    solution=f"${inches} \\cdot 2.54 = {_text(Fraction(254, 100) * inches)}$ cm.",
                    skill="between the systems")


def kilograms_to_pounds(rng):
    kg = rng.randint(2, 90)
    return Exercise(f"About how many pounds is {kg} kg? Use $1$ kg $\\approx 2.2$ pounds.",
                    Number(Fraction(22, 10) * kg, form="decimal"),
                    hints=["Multiply by 2.2."],
                    solution=f"${kg} \\cdot 2.2 = {_text(Fraction(22, 10) * kg)}$ pounds.",
                    skill="between the systems")


def fahrenheit_to_celsius(rng):
    c = rng.randint(-10, 40)
    f = Fraction(9, 5) * c + 32
    while f.denominator != 1:
        c += 1
        f = Fraction(9, 5) * c + 32
    return Exercise(f"Convert ${f}$°F to Celsius.", Number(c),
                    hints=["$C = \\frac{5}{9}(F - 32)$."],
                    solution=f"$\\frac{{5}}{{9}}({f} - 32) = \\frac{{5}}{{9}} \\cdot {f - 32} = "
                             f"{c}$°C", skill="temperature")


def celsius_to_fahrenheit(rng):
    c = 5 * rng.randint(-4, 8)
    f = Fraction(9, 5) * c + 32
    return Exercise(f"Convert ${c}$°C to Fahrenheit.", Number(f),
                    hints=["$F = \\frac{9}{5}C + 32$."],
                    solution=f"$\\frac{{9}}{{5}} \\cdot {c} + 32 = {f}$°F", skill="temperature")
