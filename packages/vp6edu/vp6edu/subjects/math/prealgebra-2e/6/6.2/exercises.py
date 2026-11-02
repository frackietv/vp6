"""Exercises for 6.2 Solve General Applications of Percent: the three kinds of percent
equation, applications, and percent increase and decrease."""

from fractions import Fraction

from vp6edu.answers import Exercise, Number


def _text(q):
    places = 0
    while (q * 10 ** places).denominator != 1:
        places += 1
    scaled = abs(q) * 10 ** places
    whole, part = divmod(int(scaled), 10 ** places)
    return ("-" if q < 0 else "") + f"{whole:,}".replace(",", "{,}") + \
        (f".{part:0{places}d}" if places else "")


def _percent(rng):
    return Fraction(rng.choice([5, 10, 12, 15, 20, 25, 30, 35, 40, 45, 60, 75, 80, 120, 150]), 100)


def find_the_amount(rng):
    p = _percent(rng)
    base = rng.randint(2, 60) * 20
    return Exercise(f"What is ${_text(p * 100)}\\%$ of ${_text(Fraction(base))}$?",
                    Number(p * base, form="decimal"),
                    hints=["*Of* means multiply: write the percent as a decimal."],
                    solution=f"$n = {_text(p)} \\cdot {_text(Fraction(base))} = {_text(p * base)}$",
                    skill="finding the amount")


def find_the_base(rng):
    p = _percent(rng)
    base = rng.randint(2, 40) * 20
    amount = p * base
    return Exercise(f"${_text(amount)}$ is ${_text(p * 100)}\\%$ of what number?",
                    Number(base, mistakes={_text(p * amount).replace("{,}", ","): "That's the "
                                           "percent of the amount: here the whole is unknown."}),
                    hints=[f"${_text(amount)} = {_text(p)}n$.", f"Divide by ${_text(p)}$."],
                    solution=f"$n = {_text(amount)} \\div {_text(p)} = {_text(Fraction(base))}$",
                    skill="finding the base")


def find_the_percent(rng):
    p = _percent(rng)
    base = rng.randint(2, 40) * 20
    amount = p * base
    return Exercise(f"What percent of ${_text(Fraction(base))}$ is ${_text(amount)}$?",
                    Number(p, form="percent"),
                    hints=[f"${_text(amount)} = p \\cdot {_text(Fraction(base))}$: divide."],
                    solution=f"$p = \\frac{{{_text(amount)}}}{{{_text(Fraction(base))}}} = "
                             f"{_text(p)} = {_text(p * 100)}\\%$", skill="finding the percent")


def bus_riders(rng):
    p = _percent(rng)
    while p > 1:
        p = p / 2
    students = rng.randint(10, 60) * 20
    return Exercise(f"A school has {students} students and ${_text(p * 100)}\\%$ of them take the "
                    "bus. How many take the bus?", Number(p * students, form="decimal"),
                    hints=["The base is all the students."],
                    solution=f"${_text(p)} \\cdot {students} = {_text(p * students)}$ students.",
                    skill="applications")


def tip_on_a_meal(rng):
    bill = Fraction(rng.randint(20, 120))
    p = Fraction(rng.choice([15, 18, 20]), 100)
    return Exercise(f"A meal costs \\${bill}. What is a ${_text(p * 100)}\\%$ tip, in dollars?",
                    Number(p * bill, places=2),
                    hints=["The tip is the percent of the bill."],
                    solution=f"${_text(p)} \\cdot {bill} = {_text(p * bill)}$: "
                             f"\\${float(p * bill):.2f}.", skill="applications")


def test_score(rng):
    total = rng.choice([20, 25, 40, 50, 80])
    right = rng.randint(total // 2, total)
    return Exercise(f"Kai got {right} of {total} questions right. What percent is that?",
                    Number(Fraction(right, total), form="percent"),
                    hints=[f"$\\frac{{{right}}}{{{total}}}$ as a percent."],
                    solution=f"$\\frac{{{right}}}{{{total}}} = {_text(Fraction(right, total))} = "
                             f"{_text(Fraction(right * 100, total))}\\%$",
                    skill="applications")


def whole_from_a_part(rng):
    p = Fraction(rng.choice([20, 25, 40, 50, 60, 75]), 100)
    whole = rng.randint(4, 40) * 4
    return Exercise(f"${_text(p * 100)}\\%$ of a garden, {_text(p * whole)} square feet, is "
                    "planted with tomatoes. How big is the whole garden, in square feet?",
                    Number(whole),
                    hints=[f"${_text(p * whole)} = {_text(p)}g$."],
                    solution=f"$g = {_text(p * whole)} \\div {_text(p)} = {whole}$ square feet.",
                    skill="applications")


def percent_increase(rng):
    original = rng.randint(4, 60) * 50
    p = Fraction(rng.choice([4, 5, 8, 10, 12, 15, 20, 25, 30, 40, 50]), 100)
    new = original + p * original
    return Exercise(f"A town grew from ${_text(Fraction(original))}$ to ${_text(new)}$ people. What "
                    "was the percent increase?", Number(p, form="percent"),
                    hints=["Find the change first.", "Divide it by the original number."],
                    solution=f"$\\frac{{{_text(new - original)}}}{{{_text(Fraction(original))}}} "
                             f"= {_text(p)} = {_text(p * 100)}\\%$", skill="percent change")


def percent_decrease(rng):
    original = rng.randint(4, 40) * 10
    p = Fraction(rng.choice([5, 10, 15, 20, 25, 30, 40, 60]), 100)
    new = original - p * original
    wrong = (original - new) / new
    return Exercise(f"A price fell from \\${original} to \\${_text(new)}. What was the percent "
                    "decrease?", Number(p, form="percent", mistakes={
                        f"{_text(wrong * 100)}%": "Divide by the original price, not the new one."}
                        if (wrong * 1000).denominator == 1 else {}),
                    hints=["The change, divided by the original price."],
                    solution=f"$\\frac{{{_text(original - new)}}}{{{original}}} = {_text(p)} = "
                             f"{_text(p * 100)}\\%$", skill="percent change")


def new_value_after_an_increase(rng):
    original = rng.randint(10, 80) * 10
    p = Fraction(rng.choice([5, 10, 20, 25, 50]), 100)
    return Exercise(f"A salary of \\${_text(Fraction(original * 100))} rises by "
                    f"${_text(p * 100)}\\%$. What is the new salary, in dollars?",
                    Number(original * 100 * (1 + p)),
                    hints=["Find the increase, then add it."],
                    solution=f"${_text(p)} \\cdot {_text(Fraction(original * 100))} = "
                             f"{_text(p * original * 100)}$; the new salary is "
                             f"${_text(original * 100 * (1 + p))}$.", skill="percent change")
