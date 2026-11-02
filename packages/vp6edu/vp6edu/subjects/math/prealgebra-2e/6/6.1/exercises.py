"""Exercises for 6.1 Understand Percent: percent as per hundred, percents as fractions
and decimals, decimals and fractions as percents."""

from fractions import Fraction

from vp6edu.answers import Exercise, Number


def _text(q):
    places = 0
    while (q * 10 ** places).denominator != 1:
        places += 1
    scaled = abs(q) * 10 ** places
    whole, part = divmod(int(scaled), 10 ** places)
    return ("-" if q < 0 else "") + f"{whole}" + (f".{part:0{places}d}" if places else "")


def _f(q):
    return str(q.numerator) if q.denominator == 1 else \
        f"\\frac{{{q.numerator}}}{{{q.denominator}}}"


def out_of_a_hundred(rng):
    n = rng.randint(1, 99)
    thing = rng.choice(["people in a survey like dogs", "seats on a train are taken",
                        "trees in a park are oaks"])
    return Exercise(f"{n} of 100 {thing}. What percent is that?",
                    Number(Fraction(n, 100), form="percent"),
                    hints=["Percent means *per hundred*."],
                    solution=f"${n}\\%$", skill="the meaning of percent")


def the_rest(rng):
    n = rng.randint(1, 99)
    return Exercise(f"{n}% of a class passed a test on the first try. What percent did not?",
                    Number(Fraction(100 - n, 100), form="percent"),
                    hints=["The whole class is 100%."],
                    solution=f"$100\\% - {n}\\% = {100 - n}\\%$", skill="the meaning of percent")


def percent_to_a_fraction(rng):
    n = rng.choice([p for p in range(2, 100) if Fraction(p, 100).denominator < 100])
    q = Fraction(n, 100)
    return Exercise(f"Write ${n}\\%$ as a fraction in simplest form.",
                    Number(q, form="simplest"),
                    hints=[f"${n}\\% = \\frac{{{n}}}{{100}}$; then simplify."],
                    solution=f"$\\frac{{{n}}}{{100}} = {_f(q)}$", skill="percents to fractions")


def big_percent_to_a_fraction(rng):
    n = rng.choice([120, 125, 140, 150, 175, 180, 200, 225, 250, 300])
    q = Fraction(n, 100)
    return Exercise(f"Write ${n}\\%$ as a fraction in simplest form (an improper fraction or a "
                    "whole number).", Number(q, form="fraction"),
                    hints=["More than 100% is more than one whole."],
                    solution=f"$\\frac{{{n}}}{{100}} = {_f(q)}$", skill="percents to fractions")


def percent_to_a_decimal(rng):
    n = rng.choice([rng.randint(1, 99), rng.randint(101, 300),
                    Fraction(rng.randint(1, 199), 10)])
    q = Fraction(n) / 100
    return Exercise(f"Write ${_text(Fraction(n))}\\%$ as a decimal.", Number(q, form="decimal",
                    mistakes={_text(q * 10): "Move the point two places, not one."}),
                    hints=["Divide by 100: move the decimal point two places left."],
                    solution=f"${_text(Fraction(n))}\\% = {_text(q)}$",
                    skill="percents to decimals")


def decimal_to_a_percent(rng):
    q = Fraction(rng.choice([rng.randint(1, 99), rng.randint(101, 250), rng.randint(1, 999)]),
                 rng.choice([100, 100, 1000]))
    return Exercise(f"Write ${_text(q)}$ as a percent.", Number(q, form="percent"),
                    hints=["Multiply by 100: move the point two places right."],
                    solution=f"${_text(q)} = {_text(q * 100)}\\%$", skill="decimals to percents")


def fraction_to_a_percent(rng):
    b = rng.choice([2, 4, 5, 8, 10, 16, 20, 25, 40, 50])
    a = rng.choice([n for n in range(1, b) if Fraction(n, b).denominator == b])
    q = Fraction(a, b)
    return Exercise(f"Write ${_f(q)}$ as a percent.", Number(q, form="percent"),
                    hints=["Write the fraction as a decimal, then move the point two places right."],
                    solution=f"${_f(q)} = {_text(q)} = {_text(q * 100)}\\%$",
                    skill="fractions to percents")


def mixed_number_to_a_percent(rng):
    b = rng.choice([2, 4, 5])
    q = rng.randint(1, 3) + Fraction(rng.randint(1, b - 1), b)
    whole, part = int(q), q - int(q)
    return Exercise(f"Write ${whole}{_f(part)}$ as a percent.", Number(q, form="percent"),
                    hints=["The whole number is 100% for each whole."],
                    solution=f"${whole}{_f(part)} = {_text(q)} = {_text(q * 100)}\\%$",
                    skill="fractions to percents")


def percent_of_a_grid(rng):
    shaded = rng.randint(5, 95)
    total = rng.choice([20, 25, 50])
    count = shaded * total // 100 or 1
    return Exercise(f"A grid has {total} squares and {count} are shaded. What percent is shaded?",
                    Number(Fraction(count, total), form="percent"),
                    hints=[f"$\\frac{{{count}}}{{{total}}}$ as a percent: make the denominator 100."],
                    solution=f"$\\frac{{{count}}}{{{total}}} = \\frac{{{count * 100 // total}}}"
                             f"{{100}} = {count * 100 // total}\\%$",
                    skill="fractions to percents")


def survey_as_a_fraction(rng):
    n = rng.choice([10, 20, 25, 30, 40, 45, 60, 75, 80])
    q = Fraction(n, 100)
    return Exercise(f"In a survey, {n}% of the people asked said yes. What fraction said yes, in "
                    "simplest form?", Number(q, form="simplest"),
                    hints=[f"$\\frac{{{n}}}{{100}}$, simplified."],
                    solution=f"$\\frac{{{n}}}{{100}} = {_f(q)}$", skill="percents to fractions")
