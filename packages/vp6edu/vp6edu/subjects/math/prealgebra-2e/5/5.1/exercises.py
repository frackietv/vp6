"""Exercises for 5.1 Decimals: names and places, decimals as fractions, ordering and
rounding."""

from fractions import Fraction

from vp6edu.answers import Choice, Exercise, Number

_PLACES = ("tenths", "hundredths", "thousandths")
_ONES = ("zero one two three four five six seven eight nine ten eleven twelve thirteen "
         "fourteen fifteen sixteen seventeen eighteen nineteen").split()
_TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()


def _words(n):
    """A whole number below 1,000 in words."""
    parts = []
    if n >= 100:
        parts.append(f"{_ONES[n // 100]} hundred")
        n %= 100
    if n >= 20:
        parts.append(_TENS[n // 10] + (f"-{_ONES[n % 10]}" if n % 10 else ""))
    elif n or not parts:
        parts.append(_ONES[n])
    return " ".join(parts)


def _decimal(rng, places, whole=(0, 99)):
    """A decimal with exactly that many places (its last digit not 0), as (Fraction, text)."""
    digits = rng.randint(1, 10 ** places - 1)
    if digits % 10 == 0:
        digits += rng.randint(1, 9)
    q = rng.randint(*whole) + Fraction(digits, 10 ** places)
    return q, _text(q, places)


def _text(q, places):
    scaled = round(abs(q) * 10 ** places)
    sign = "-" if q < 0 else ""
    return f"{sign}{scaled // 10 ** places}.{scaled % 10 ** places:0{places}d}"


def _round(q, places):
    """q rounded half up to that many places."""
    scaled = q * 10 ** places
    return Fraction(int(scaled + Fraction(1, 2)) if q >= 0 else -int(-scaled + Fraction(1, 2)),
                    10 ** places)


def write_from_words(rng):
    places = rng.randint(1, 3)
    whole = rng.randint(1, 30)
    part = rng.randint(1, 10 ** places - 1)
    if places > 1 and part < 10:
        part += 10 * rng.randint(0, 1)
    q = whole + Fraction(part, 10 ** places)
    return Exercise(f"Write as a decimal: *{_words(whole)} and {_words(part)} "
                    f"{_PLACES[places - 1]}*.", Number(q, form="decimal"),
                    hints=["*And* is the decimal point.",
                           f"The last digit is in the {_PLACES[places - 1]} place."],
                    solution=f"${_text(q, places)}$", skill="writing decimals")


def name_a_place(rng):
    q, text = _decimal(rng, 3, (1, 99))
    place = rng.randint(1, 3)
    digit = text.split(".")[1][place - 1]
    return Exercise(f"In ${text}$, which digit is in the {_PLACES[place - 1]} place?",
                    Number(int(digit)),
                    hints=["Tenths, hundredths, thousandths: counting right from the point."],
                    solution=f"The {_PLACES[place - 1]} digit of ${text}$ is ${digit}$.",
                    skill="place value")


def decimal_to_a_fraction(rng):
    places = rng.randint(1, 3)
    q, text = _decimal(rng, places, (0, 0))
    return Exercise(f"Write ${text}$ as a fraction in simplest form.",
                    Number(q, form="simplest"),
                    hints=[f"The last digit's place gives the denominator: "
                           f"$\\frac{{{round(q * 10 ** places)}}}{{{10 ** places}}}$.",
                           "Then simplify."],
                    solution=f"$\\frac{{{round(q * 10 ** places)}}}{{{10 ** places}}} = "
                             f"\\frac{{{q.numerator}}}{{{q.denominator}}}$",
                    skill="decimals as fractions")


def decimal_to_a_mixed_number(rng):
    places = rng.randint(1, 2)
    q, text = _decimal(rng, places, (1, 20))
    part = q - int(q)
    return Exercise(f"Write ${text}$ as a mixed number in simplest form.",
                    Number(q, form="mixed"),
                    hints=["The whole number stays; the decimal part becomes the fraction."],
                    solution=f"${int(q)}\\frac{{{part.numerator}}}{{{part.denominator}}}$",
                    skill="decimals as fractions")


def greater_of_two(rng):
    a, text_a = _decimal(rng, rng.randint(1, 2), (0, 0))
    b, text_b = _decimal(rng, 3 - (len(text_a) - 2), (0, 0))
    if a == b:
        b += Fraction(1, 100)
        text_b = _text(b, 2)
    right = "<" if a < b else ">"
    return Exercise(f"Which symbol goes between ${text_a}$ and ${text_b}$?",
                    Choice("A" if right == "<" else "B", ["<", ">"]),
                    hints=["Write zeros on the end so both have the same number of places.",
                           "Compare from the left."],
                    solution=f"${text_a} {right} {text_b}$", skill="ordering decimals")


def order_negatives(rng):
    a, text_a = _decimal(rng, 2, (0, 3))
    b, text_b = _decimal(rng, 1, (0, 3))
    a, b = -a, -b
    if a == b:
        b -= Fraction(1, 10)
    right = "<" if a < b else ">"
    return Exercise(f"Which symbol goes between $-{text_a}$ and $-{_text(-b, 1)}$?",
                    Choice("A" if right == "<" else "B", ["<", ">"]),
                    hints=["For negatives, the one closer to 0 is greater."],
                    solution=f"$-{text_a} {right} -{_text(-b, 1)}$", skill="ordering decimals")


def greatest_of_three(rng):
    base = rng.randint(1, 8)
    values = [Fraction(base, 10), Fraction(base * 10 + rng.randint(1, 9), 100),
              Fraction(base * 100 - rng.randint(1, 9) * 10 + rng.randint(1, 9), 1000)]
    texts = [_text(values[0], 1), _text(values[1], 2), _text(values[2], 3)]
    order = rng.sample(range(3), 3)
    return Exercise("Which is the greatest: " + ", ".join(f"${texts[i]}$" for i in order) + "?",
                    Number(max(values), form="decimal"),
                    hints=["Give them all three places, then compare."],
                    solution=f"${_text(max(values), 3)}$ is the greatest.",
                    skill="ordering decimals")


def round_to_a_place(rng):
    q, text = _decimal(rng, 4, (0, 99))
    places = rng.randint(1, 3)
    rounded = _round(q, places)
    names = ("tenth", "hundredth", "thousandth")
    return Exercise(f"Round ${text}$ to the nearest {names[places - 1]}.",
                    Number(rounded, form="decimal"),
                    hints=[f"Look at the digit just right of the {names[places - 1]}s place.",
                           "5 or more: add one to the place. Drop the digits after it."],
                    solution=f"${text} \\approx {_text(rounded, places)}$",
                    skill="rounding decimals")


def round_with_a_carry(rng):
    whole = rng.randint(1, 50)
    q = whole + Fraction(9 * 100 + 5 * 10 + rng.randint(5, 9), 1000)  # (like 3.95x)
    rounded = _round(q, 1)
    return Exercise(f"Round ${_text(q, 3)}$ to the nearest tenth.",
                    Number(rounded, form="decimal", mistakes={_text(whole + Fraction(9, 10), 1):
                                                              "The hundredths digit is 5: round "
                                                              "up, carrying into the ones."}),
                    hints=["The digit after the tenths is 5 or more: add one tenth.",
                           "Nine tenths and one more make a whole."],
                    solution=f"${_text(q, 3)} \\approx {_text(rounded, 1)}$",
                    skill="rounding decimals")


def round_money(rng):
    cents = rng.randint(100, 99999)
    tenths_of_a_cent = cents * 10 + rng.randint(1, 9)
    q = Fraction(tenths_of_a_cent, 1000)
    rounded = _round(q, 2)
    return Exercise(f"A price works out at \\${_text(q, 3)}. Round it to the nearest cent.",
                    Number(rounded, places=2),
                    hints=["A cent is a hundredth of a dollar."],
                    solution=f"\\${_text(rounded, 2)}", skill="rounding decimals")


def fastest_time(rng):
    times = sorted({Fraction(rng.randint(9500, 10500), 1000) for _ in range(4)})
    shown = rng.sample(times, len(times))
    return Exercise("Four runners' times, in seconds: " + ", ".join(f"${_text(t, 3)}$"
                                                                    for t in shown) +
                    ". What is the fastest (the least) time?", Number(min(times), form="decimal"),
                    hints=["Compare from the left: ones, tenths, hundredths, thousandths."],
                    solution=f"${_text(min(times), 3)}$ seconds.", skill="ordering decimals")
