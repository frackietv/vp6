"""Exercises for 5.3 Decimals and Fractions: fractions to decimals (ending and
repeating), ordering fractions and decimals, the order of operations, and circles."""

from fractions import Fraction

from vp6edu.answers import Choice, Exercise, Number

_PI = Fraction("3.14")


def _text(q):
    places = 0
    while (q * 10 ** places).denominator != 1:
        places += 1
    scaled = abs(q) * 10 ** places
    whole, part = divmod(int(scaled), 10 ** places)
    return ("-" if q < 0 else "") + f"{whole}" + (f".{part:0{places}d}" if places else "")


def _f(q):
    return f"{'-' if q < 0 else ''}\\frac{{{abs(q.numerator)}}}{{{q.denominator}}}"


def _ending(rng):
    """A fraction whose decimal ends."""
    b = rng.choice((2, 4, 5, 8, 10, 16, 20, 25, 40))
    return Fraction(rng.choice([n for n in range(1, b) if Fraction(n, b).denominator == b]), b)


def _repeating(rng):
    b = rng.choice((3, 6, 7, 9, 11, 12, 15))
    return Fraction(rng.choice([n for n in range(1, b) if Fraction(n, b).denominator == b]), b)


def fraction_to_a_decimal(rng):
    q = _ending(rng)
    return Exercise(f"Write ${_f(q)}$ as a decimal.", Number(q, form="decimal"),
                    hints=[f"Divide ${q.numerator}$ by ${q.denominator}$, writing zeros after the "
                           "point."],
                    solution=f"${q.numerator} \\div {q.denominator} = {_text(q)}$",
                    skill="fractions to decimals")


def mixed_number_to_a_decimal(rng):
    q = rng.randint(1, 9) + _ending(rng)
    whole, part = int(q), q - int(q)
    return Exercise(f"Write ${whole}{_f(part)}$ as a decimal.", Number(q, form="decimal"),
                    hints=["The whole number stays in front of the point; divide the fraction."],
                    solution=f"${whole} + {_text(part)} = {_text(q)}$",
                    skill="fractions to decimals")


def repeating_decimal_rounded(rng):
    q = _repeating(rng)
    places = rng.randint(2, 3)
    return Exercise(f"Write ${_f(q)}$ as a decimal rounded to {places} decimal places.",
                    Number(q, places=places),
                    hints=["Divide until you have one more digit than you need, then round."],
                    solution=f"${_f(q)} = {float(q):.6f}\\ldots \\approx {float(q):.{places}f}$",
                    skill="repeating decimals")


def does_it_end(rng):
    q = _ending(rng) if rng.random() < 0.5 else _repeating(rng)
    ends = all(p in (2, 5) for p in _prime_factors(q.denominator))
    return Exercise(f"Does the decimal for ${_f(q)}$ end, or repeat for ever?",
                    Choice("A" if ends else "B", ["it ends", "it repeats"]),
                    hints=["In simplest form, a denominator with no prime factors but 2 and 5 "
                           "gives a decimal that ends."],
                    solution=f"${q.denominator}$'s prime factors: "
                             f"{', '.join(map(str, sorted(set(_prime_factors(q.denominator)))))}: "
                             f"{'it ends' if ends else 'it repeats'}.",
                    skill="repeating decimals")


def _prime_factors(n):
    found, p = [], 2
    while n > 1:
        while n % p == 0:
            found.append(p)
            n //= p
        p += 1
    return found


def greater_of_a_fraction_and_a_decimal(rng):
    q = _ending(rng)
    d = q + Fraction(rng.choice([-1, 1]) * rng.randint(1, 9), 100)
    d = max(d, Fraction(1, 100))
    right = "<" if q < d else ">" if q > d else "="
    return Exercise(f"Which symbol goes between ${_f(q)}$ and ${_text(d)}$?",
                    Choice("ABC"["<>=".index(right)], ["<", ">", "="]),
                    hints=["Write the fraction as a decimal first."],
                    solution=f"${_f(q)} = {_text(q)}$, so ${_f(q)} {right} {_text(d)}$.",
                    skill="ordering")


def least_of_three(rng):
    p, q = _ending(rng), _ending(rng)
    while p == q:
        q = _ending(rng)
    d = (p + q) / 2
    values = [(p, _f(p)), (q, _f(q)), (d, _text(d))]
    rng.shuffle(values)
    least = min(v for v, _ in values)
    return Exercise("Which is the least: " + ", ".join(f"${t}$" for _, t in values) + "? "
                    "(Give it as a decimal.)", Number(least, form="decimal"),
                    hints=["Write each as a decimal, then compare."],
                    solution="As decimals: " + ", ".join(f"${_text(v)}$" for v, _ in values) +
                             f": the least is ${_text(least)}$.", skill="ordering")


def order_of_operations(rng):
    a = Fraction(1, rng.choice((2, 4, 5)))
    b = Fraction(rng.randint(10, 99), 10)
    c = Fraction(rng.randint(1, 15), 10)
    value = a * b - c * c
    return Exercise(f"Simplify: ${_f(a)}({_text(b)}) - {_text(c)}^2$",
                    Number(value, form="decimal"),
                    hints=[f"${_f(a)} = {_text(a)}$.", "The power first, then the product."],
                    solution=f"${_text(a * b)} - {_text(c * c)} = {_text(value)}$",
                    skill="the order of operations")


def circumference(rng):
    r = rng.randint(2, 25)
    by_diameter = rng.random() < 0.5
    given = f"diameter {2 * r}" if by_diameter else f"radius {r}"
    return Exercise(f"A circle has {given} cm. Find its circumference in cm, with "
                    "$\\pi \\approx 3.14$.", Number(2 * _PI * r, form="decimal"),
                    hints=["$C = \\pi d = 2\\pi r$."],
                    solution=f"$C = 3.14 \\cdot {2 * r} = {_text(2 * _PI * r)}$ cm.",
                    skill="circles")


def area_of_a_circle(rng):
    r = rng.randint(2, 15)
    return Exercise(f"Find the area of a circle with radius {r} m, in square metres, with "
                    "$\\pi \\approx 3.14$.", Number(_PI * r * r, form="decimal",
                                                    mistakes={_text(2 * _PI * r): "That's the "
                                                              "circumference: area is "
                                                              "$\\pi r^2$."}),
                    hints=["$A = \\pi r^2$: square the radius first."],
                    solution=f"$A = 3.14 \\cdot {r}^2 = 3.14 \\cdot {r * r} = {_text(_PI * r * r)}$ "
                             "square metres.", skill="circles")


def area_from_a_diameter(rng):
    d = 2 * rng.randint(2, 12)
    r = d // 2
    return Exercise(f"A round rug is {d} feet across. What is its area, in square feet, with "
                    "$\\pi \\approx 3.14$?", Number(_PI * r * r, form="decimal",
                                                    mistakes={_text(_PI * d * d): "Use the "
                                                              "radius, half the diameter."}),
                    hints=[f"The radius is half of ${d}$."],
                    solution=f"$r = {r}$; $A = 3.14 \\cdot {r * r} = {_text(_PI * r * r)}$ square "
                             "feet.", skill="circles")


def wheel_turns(rng):
    d = rng.choice((50, 60, 70, 80))
    turns = rng.randint(10, 100)
    distance = _PI * d * turns
    return Exercise(f"A bicycle wheel is {d} cm across. How far, in cm, does the bicycle go "
                    f"when the wheel turns {turns} times? Use $\\pi \\approx 3.14$.",
                    Number(distance, form="decimal"),
                    hints=["Each turn goes one circumference: $\\pi d$."],
                    solution=f"$3.14 \\cdot {d} \\cdot {turns} = {_text(distance)}$ cm.",
                    skill="circles")
