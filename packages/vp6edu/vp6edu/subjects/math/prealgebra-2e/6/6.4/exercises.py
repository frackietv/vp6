"""Exercises for 6.4 Solve Simple Interest Applications: interest, the total paid or
held, and the principal, rate or time from the others."""

from fractions import Fraction

from vp6edu.answers import Exercise, Number


def _text(q):
    q = Fraction(q)
    places = 0
    while (q * 10 ** places).denominator != 1:
        places += 1
    scaled = abs(q) * 10 ** places
    whole, part = divmod(int(scaled), 10 ** places)
    return ("-" if q < 0 else "") + f"{whole:,}".replace(",", "{,}") + \
        (f".{part:0{places}d}" if places else "")


def _plain(q):
    """For the text outside maths: commas, no braces."""
    return _text(q).replace("{,}", ",")


def _terms(rng):
    principal = Fraction(rng.randint(4, 120) * 50)
    rate = Fraction(rng.choice([2, 3, 4, 5, 6, 7, 8]), 100) + Fraction(rng.choice([0, 0, 5]), 1000)
    years = rng.randint(1, 10)
    return principal, rate, years


def interest_earned(rng):
    p, r, t = _terms(rng)
    return Exercise(f"\\${_plain(p)} is saved at ${_text(r * 100)}\\%$ simple interest. How much "
                    f"interest does it earn in {t} years, in dollars?", Number(p * r * t, places=2),
                    hints=["$I = Prt$, with the rate as a decimal."],
                    solution=f"$I = {_text(p)} \\cdot {_text(r)} \\cdot {t} = {_text(p * r * t)}$",
                    skill="simple interest")


def interest_in_months(rng):
    p, r, _ = _terms(rng)
    months = rng.choice([6, 18, 30, 9, 15])
    t = Fraction(months, 12)
    return Exercise(f"\\${_plain(p)} is borrowed at ${_text(r * 100)}\\%$ simple interest for "
                    f"{months} months. How much interest is that, in dollars?",
                    Number(p * r * t, places=2),
                    hints=[f"Write the time in years: {months} months is ${_text(t)}$ years."],
                    solution=f"$I = {_text(p)} \\cdot {_text(r)} \\cdot {_text(t)} = "
                             f"{_text(p * r * t)}$", skill="simple interest")


def total_paid_back(rng):
    p, r, t = _terms(rng)
    interest = p * r * t
    return Exercise(f"\\${_plain(p)} is borrowed at ${_text(r * 100)}\\%$ simple interest for {t} "
                    "years. How much is paid back in all, in dollars?",
                    Number(p + interest, places=2, mistakes={_plain(interest): "That's the "
                                                             "interest: add the principal."}),
                    hints=["Find the interest, then add the principal."],
                    solution=f"$I = {_text(interest)}$; total ${_text(p)} + {_text(interest)} = "
                             f"{_text(p + interest)}$", skill="the total")


def balance_after(rng):
    p, r, t = _terms(rng)
    return Exercise(f"An account opens with \\${_plain(p)} and earns ${_text(r * 100)}\\%$ simple "
                    f"interest. What is the balance after {t} years, in dollars?",
                    Number(p * (1 + r * t), places=2),
                    hints=["Balance = principal + interest."],
                    solution=f"${_text(p)} + {_text(p * r * t)} = {_text(p * (1 + r * t))}$",
                    skill="the total")


def find_the_principal(rng):
    p, r, t = _terms(rng)
    interest = p * r * t
    return Exercise(f"An account earned \\${_plain(interest)} simple interest in {t} years at "
                    f"${_text(r * 100)}\\%$. What was the principal, in dollars?", Number(p),
                    hints=[f"${_text(interest)} = P \\cdot {_text(r)} \\cdot {t}$: solve for $P$."],
                    solution=f"$P = {_text(interest)} \\div {_text(r * t)} = {_text(p)}$",
                    skill="finding the principal")


def find_the_rate(rng):
    p, r, t = _terms(rng)
    interest = p * r * t
    return Exercise(f"A loan of \\${_plain(p)} cost \\${_plain(interest)} simple interest over {t} "
                    "years. What was the rate?", Number(r, form="percent"),
                    hints=[f"${_text(interest)} = {_text(p)} \\cdot r \\cdot {t}$: solve for $r$."],
                    solution=f"$r = {_text(interest)} \\div {_text(p * t)} = {_text(r)} = "
                             f"{_text(r * 100)}\\%$", skill="finding the rate")


def find_the_time(rng):
    p, r, t = _terms(rng)
    interest = p * r * t
    return Exercise(f"At ${_text(r * 100)}\\%$ simple interest, how many years does it take "
                    f"\\${_plain(p)} to earn \\${_plain(interest)}?", Number(t),
                    hints=[f"${_text(interest)} = {_text(p)} \\cdot {_text(r)} \\cdot t$."],
                    solution=f"$t = {_text(interest)} \\div {_text(p * r)} = {t}$ years.",
                    skill="finding the time")


def interest_per_year(rng):
    p, r, t = _terms(rng)
    return Exercise(f"A \\${_plain(p)} bond pays ${_text(r * 100)}\\%$ simple interest. How much "
                    "interest does it pay each year, in dollars?", Number(p * r, places=2),
                    hints=["One year: $t = 1$."],
                    solution=f"${_text(p)} \\cdot {_text(r)} = {_text(p * r)}$",
                    skill="simple interest")


def which_earns_more(rng):
    p = Fraction(rng.randint(10, 80) * 100)
    r1, t1 = Fraction(rng.choice([3, 4, 5]), 100), rng.randint(2, 6)
    r2, t2 = r1 + Fraction(1, 100), t1 - 1
    difference = p * (r1 * t1 - r2 * t2)
    return Exercise(f"\\${_plain(p)} can be saved at ${_text(r1 * 100)}\\%$ for {t1} years or at "
                    f"${_text(r2 * 100)}\\%$ for {t2} years. How many dollars more interest does "
                    "the first earn than the second? (Negative if it earns less.)",
                    Number(difference, places=2),
                    hints=["Work out both interests with $I = Prt$, then subtract."],
                    solution=f"${_text(p * r1 * t1)} - {_text(p * r2 * t2)} = {_text(difference)}$",
                    skill="simple interest")


def monthly_payment(rng):
    p = Fraction(rng.randint(10, 60) * 100)
    r = Fraction(rng.choice([4, 5, 6, 8, 10]), 100)
    t = rng.choice([1, 2, 3])
    total = p * (1 + r * t)
    return Exercise(f"A \\${_plain(p)} loan at ${_text(r * 100)}\\%$ simple interest is paid back "
                    f"in equal monthly payments over {t} year{'s' if t > 1 else ''}. What is each "
                    "payment, to the cent?", Number(total / (12 * t), places=2),
                    hints=["Find the total to pay back.", f"Divide it by the ${12 * t}$ months."],
                    solution=f"Total ${_text(total)}$; ${_text(total)} \\div {12 * t} \\approx "
                             f"{float(total / (12 * t)):.2f}$", skill="the total")
