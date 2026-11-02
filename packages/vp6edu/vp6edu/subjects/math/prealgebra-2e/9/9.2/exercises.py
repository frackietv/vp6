"""Exercises for 9.2 Solve Money Applications: the value of coins, coins related by
"more than" and "times as many", a fixed number of coins, tickets and stamps. Every
count is drawn first, so the answers are whole."""

from vp6edu.answers import Exercise, Number

_COINS = {"pennies": 1, "nickels": 5, "dimes": 10, "quarters": 25}


def _money(cents):
    return f"{cents // 100}.{cents % 100:02d}"


def value_of_coins(rng):
    kind = rng.choice(list(_COINS))
    count = rng.randint(5, 60)
    return Exercise(f"What is the value of {count} {kind}, in dollars?",
                    Number(count * _COINS[kind] / 100, places=2),
                    hints=["Number × value of one coin."],
                    solution=f"${count}({_COINS[kind] / 100:.2f}) = {_money(count * _COINS[kind])}$",
                    skill="the value of coins")


def total_of_two_kinds(rng):
    a, b = rng.sample(list(_COINS), 2)
    m, n = rng.randint(3, 30), rng.randint(3, 30)
    cents = m * _COINS[a] + n * _COINS[b]
    return Exercise(f"A purse holds {m} {a} and {n} {b}. What is their total value, in dollars?",
                    Number(cents / 100, places=2),
                    hints=["Find the value of each kind, then add."],
                    solution=f"${m}({_COINS[a] / 100:.2f}) + {n}({_COINS[b] / 100:.2f}) = "
                             f"{_money(cents)}$", skill="the value of coins")


def more_quarters_than_dimes(rng):
    dimes, more = rng.randint(3, 20), rng.randint(1, 8)
    cents = 10 * dimes + 25 * (dimes + more)
    return Exercise(f"Yuki has \\${_money(cents)} in dimes and quarters, with {more} more quarters "
                    "than dimes. How many dimes has she?", Number(dimes),
                    hints=[f"$0.10d + 0.25(d + {more}) = {_money(cents)}$.",
                           "Multiply by 100 to work in cents."],
                    solution=f"$10d + 25d + {25 * more} = {cents}$, $35d = {cents - 25 * more}$, "
                             f"$d = {dimes}$.", skill="coin problems")


def twice_as_many_nickels(rng):
    dimes = rng.randint(4, 30)
    cents = 5 * 2 * dimes + 10 * dimes
    return Exercise(f"A jar holds \\${_money(cents)} in nickels and dimes, with twice as many "
                    "nickels as dimes. How many dimes are there?", Number(dimes),
                    hints=["$0.05(2d) + 0.10d$ is the total value."],
                    solution=f"$10d + 10d = {cents}$, so $d = {dimes}$.", skill="coin problems")


def fixed_number_of_coins(rng):
    total = rng.randint(10, 40)
    quarters = rng.randint(1, total - 1)
    cents = 25 * quarters + 10 * (total - quarters)
    return Exercise(f"Raj has {total} coins, all dimes and quarters, worth \\${_money(cents)}. How "
                    "many quarters has he?", Number(quarters),
                    hints=[f"Let $q$ be the quarters: there are ${total} - q$ dimes.",
                           f"$25q + 10({total} - q) = {cents}$ in cents."],
                    solution=f"$15q + {10 * total} = {cents}$, $q = {quarters}$.",
                    skill="coin problems")


def nickels_and_pennies(rng):
    nickels, more = rng.randint(3, 25), rng.randint(2, 15)
    cents = 5 * nickels + (nickels + more)
    return Exercise(f"A cup holds {_money(cents)} dollars in nickels and pennies, with {more} more "
                    "pennies than nickels. How many nickels are there?", Number(nickels),
                    hints=[f"$5n + (n + {more}) = {cents}$ in cents."],
                    solution=f"$6n = {cents - more}$, so $n = {nickels}$.", skill="coin problems")


def tickets(rng):
    adult, child = rng.randint(8, 20), rng.randint(3, 7)
    adults, more = rng.randint(10, 120), rng.randint(5, 40)
    total = adult * adults + child * (adults + more)
    return Exercise(f"A play sold \\${total:,} of tickets: adults at \\${adult} and children at "
                    f"\\${child}, with {more} more child tickets than adult ones. How many adult "
                    "tickets were sold?", Number(adults),
                    hints=[f"${adult}a + {child}(a + {more}) = {total}$."],
                    solution=f"${adult + child}a + {child * more} = {total}$, so $a = {adults}$.",
                    skill="tickets and stamps")


def stamps(rng):
    count = rng.randint(10, 40)
    big = rng.randint(1, count - 1)
    high, low = rng.choice([(60, 45), (73, 50), (55, 35), (90, 60)])
    cents = high * big + low * (count - big)
    return Exercise(f"Ana bought {count} stamps, some at \\${high / 100:.2f} and the rest at "
                    f"\\${low / 100:.2f}, for \\${_money(cents)}. How many \\${high / 100:.2f} stamps "
                    "did she buy?", Number(big),
                    hints=[f"${high}s + {low}({count} - s) = {cents}$ in cents."],
                    solution=f"${high - low}s + {low * count} = {cents}$, so $s = {big}$.",
                    skill="tickets and stamps")


def tickets_fixed_total(rng):
    count = rng.randint(50, 300)
    students = rng.randint(1, count - 1)
    price_s, price_g = rng.choice([(4, 9), (5, 12), (3, 8), (6, 10)])
    total = price_s * students + price_g * (count - students)
    return Exercise(f"{count} people came to a concert: students paid \\${price_s} and the others "
                    f"\\${price_g}. The tickets brought in \\${total:,}. How many students came?",
                    Number(students),
                    hints=[f"${price_s}s + {price_g}({count} - s) = {total}$."],
                    solution=f"${price_g * count} - {price_g - price_s}s = {total}$, so "
                             f"$s = {students}$.", skill="tickets and stamps")


def change_in_coins(rng):
    quarters, dimes = rng.randint(1, 8), rng.randint(1, 8)
    cents = 25 * quarters + 10 * dimes
    return Exercise(f"Your change is \\${_money(cents)}, given as {quarters} quarters and some "
                    "dimes. How many dimes?", Number(dimes),
                    hints=[f"${25 * quarters} + 10d = {cents}$ in cents."],
                    solution=f"$10d = {cents - 25 * quarters}$, so $d = {dimes}$.",
                    skill="coin problems")
