"""Exercises for 3.2 Add Integers: same signs, different signs, several numbers,
evaluating, translating and applications."""

from vp6edu.answers import Exercise, Number


def _p(n):
    return f"({n})" if n < 0 else str(n)


def _sum(numbers):
    return " + ".join(_p(n) if i else str(n) for i, n in enumerate(numbers))


def add_two_negatives(rng):
    a, b = -rng.randint(2, 60), -rng.randint(2, 60)
    return Exercise(f"Add: ${_sum([a, b])}$", Number(a + b, mistakes={str(-(a + b)): "Both are "
                                                                      "negative: so is the sum."}),
                    hints=["Same signs: add the absolute values and keep the sign."],
                    solution=f"${abs(a)} + {abs(b)} = {abs(a + b)}$, negative: ${a + b}$.",
                    skill="same signs")


def negative_plus_positive(rng):
    a, b = -rng.randint(2, 60), rng.randint(2, 60)
    if abs(a) == b:
        b += 1
    return Exercise(f"Add: ${_sum([a, b])}$", Number(a + b, mistakes={str(-(a + b)): "Take the "
                                                                      "sign of the number with "
                                                                      "the larger absolute "
                                                                      "value."}),
                    hints=["Different signs: subtract the smaller absolute value from the "
                           "larger.", "The sum has the sign of the one with the larger absolute "
                           "value."],
                    solution=f"${max(abs(a), b)} - {min(abs(a), b)} = {abs(a + b)}$; the sum is "
                             f"${a + b}$.", skill="different signs")


def positive_plus_negative(rng):
    a, b = rng.randint(2, 60), -rng.randint(2, 60)
    if a == abs(b):
        a += 1
    return Exercise(f"Add: ${_sum([a, b])}$", Number(a + b, mistakes={str(-(a + b)): "Check the "
                                                                      "sign: which has the "
                                                                      "larger absolute value?"}),
                    hints=["Different signs: subtract the absolute values, keep the sign of "
                           "the larger."],
                    solution=f"${max(a, abs(b))} - {min(a, abs(b))} = {abs(a + b)}$; the sum is "
                             f"${a + b}$.", skill="different signs")


def opposites_add_to_zero(rng):
    a = rng.randint(5, 200)
    order = rng.choice([[a, -a], [-a, a]])
    return Exercise(f"Add: ${_sum(order)}$", Number(0),
                    hints=["A number and its opposite make neutral pairs."],
                    solution=f"${_sum(order)} = 0$", skill="opposites")


def add_four_integers(rng):
    numbers = [rng.choice([1, -1]) * rng.randint(2, 25) for _ in range(4)]
    positives = sum(n for n in numbers if n > 0)
    negatives = sum(n for n in numbers if n < 0)
    return Exercise(f"Add: ${_sum(numbers)}$", Number(sum(numbers)),
                    hints=["Add the positive numbers, then the negative ones, then combine."],
                    solution=f"Positives ${positives}$, negatives ${negatives}$: "
                             f"${positives} + {_p(negatives)} = {sum(numbers)}$.",
                    skill="several integers")


def evaluate_a_sum(rng):
    x, a = rng.choice([1, -1]) * rng.randint(2, 30), rng.choice([1, -1]) * rng.randint(2, 30)
    return Exercise(f"Evaluate $x + {_p(a)}$ when $x = {x}$.", Number(x + a),
                    hints=[f"Put ${_p(x)}$ in for $x$ and add."],
                    solution=f"${_sum([x, a])} = {x + a}$", skill="evaluating")


def evaluate_two_variables(rng):
    x, y = -rng.randint(2, 20), rng.randint(2, 20)
    return Exercise(f"Evaluate $x + y + {_p(-5)}$ when $x = {x}$ and $y = {y}$.",
                    Number(x + y - 5),
                    hints=["Put the values in, then add from left to right."],
                    solution=f"${_sum([x, y, -5])} = {x + y} + (-5) = {x + y - 5}$",
                    skill="evaluating")


def translate_a_sum(rng):
    a, b, c = -rng.randint(2, 20), rng.randint(2, 30), -rng.randint(2, 20)
    return Exercise(f"Translate and simplify: *the sum of {a} and {b}, increased by {c}*.",
                    Number(a + b + c),
                    hints=[f"*The sum of {a} and {b}* is ${_sum([a, b])}$; *increased by* adds."],
                    solution=f"${_sum([a, b, c])} = {a + b + c}$", skill="translating")


def temperature_rises(rng):
    start, rise = -rng.randint(3, 25), rng.randint(5, 40)
    return Exercise(f"The temperature at dawn was ${start}$°F. By noon it had risen {rise} "
                    "degrees. What was the temperature at noon, in degrees Fahrenheit?",
                    Number(start + rise),
                    hints=["Rising adds a positive number."],
                    solution=f"${_sum([start, rise])} = {start + rise}$°F.",
                    skill="applications")


def yards_gained_and_lost(rng):
    plays = [rng.choice([1, -1]) * rng.randint(1, 15) for _ in range(3)]
    words = ", then ".join(("gains" if n > 0 else "loses") + f" {abs(n)} yards" for n in plays)
    return Exercise(f"A football team {words}. What is the total change in yards? (A loss is "
                    "negative.)", Number(sum(plays)),
                    hints=["Gains are positive, losses negative: add them."],
                    solution=f"${_sum(plays)} = {sum(plays)}$ yards.", skill="applications")


def bank_balance(rng):
    owed, deposit = rng.randint(10, 120), rng.randint(20, 200)
    return Exercise(f"Leo's account is overdrawn: its balance is $-{owed}$ dollars. He deposits "
                    f"\\${deposit}. What is the new balance, in dollars?",
                    Number(deposit - owed),
                    hints=["The deposit is added to the balance."],
                    solution=f"${-owed} + {deposit} = {deposit - owed}$ dollars.",
                    skill="applications")


def depth_of_a_diver(rng):
    down, up = rng.randint(20, 90), rng.randint(5, 19)
    return Exercise(f"A diver goes down {down} feet below the surface, then comes up {up} feet. "
                    "Where is the diver now, as an integer (the surface is 0)?",
                    Number(-down + up),
                    hints=["Below the surface is negative; coming up adds."],
                    solution=f"${-down} + {up} = {up - down}$ feet.", skill="applications")
