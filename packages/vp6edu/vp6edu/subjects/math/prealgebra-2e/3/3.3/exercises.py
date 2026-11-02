"""Exercises for 3.3 Subtract Integers: subtracting by adding the opposite, several
operations, evaluating, translating, and changes."""

from vp6edu.answers import Exercise, Number


def _p(n):
    return f"({n})" if n < 0 else str(n)


def negative_minus_positive(rng):
    a, b = -rng.randint(2, 50), rng.randint(2, 50)
    return Exercise(f"Subtract: ${a} - {b}$", Number(a - b, mistakes={str(a + b): "Subtracting "
                                                                      f"{b} adds −{b}: both are "
                                                                      "negative now."}),
                    hints=[f"Add the opposite: ${a} + (-{b})$."],
                    solution=f"${a} + (-{b}) = {a - b}$", skill="adding the opposite")


def minus_a_negative(rng):
    a, b = rng.randint(2, 50), -rng.randint(2, 50)
    return Exercise(f"Subtract: ${a} - {_p(b)}$", Number(a - b, mistakes={str(a + b): "Subtracting "
                                                                          "a negative adds its "
                                                                          "opposite."}),
                    hints=[f"Add the opposite: ${a} + {-b}$."],
                    solution=f"${a} - {_p(b)} = {a} + {-b} = {a - b}$",
                    skill="adding the opposite")


def negative_minus_negative(rng):
    a, b = -rng.randint(2, 50), -rng.randint(2, 50)
    return Exercise(f"Subtract: ${a} - {_p(b)}$", Number(a - b),
                    hints=[f"Add the opposite: ${a} + {-b}$."],
                    solution=f"${a} - {_p(b)} = {a} + {-b} = {a - b}$",
                    skill="adding the opposite")


def smaller_minus_larger(rng):
    a = rng.randint(2, 40)
    b = a + rng.randint(1, 40)
    return Exercise(f"Subtract: ${a} - {b}$", Number(a - b, mistakes={str(b - a): "Check the "
                                                                      "sign: you take away more "
                                                                      "than you have."}),
                    hints=[f"${a} + (-{b})$: different signs."],
                    solution=f"${a} + (-{b}) = {a - b}$", skill="adding the opposite")


def several_operations(rng):
    a, b, c, d = (rng.choice([1, -1]) * rng.randint(2, 20) for _ in range(4))
    shown = f"{a} - {_p(b)} + {_p(c)} - {_p(d)}"
    return Exercise(f"Simplify: ${shown}$", Number(a - b + c - d),
                    hints=["Change each subtraction to adding the opposite.",
                           "Then add from left to right."],
                    solution=f"${a} + {_p(-b)} + {_p(c)} + {_p(-d)} = {a - b + c - d}$",
                    skill="several operations")


def with_parentheses(rng):
    a, b, c = rng.randint(2, 20), -rng.randint(2, 20), rng.randint(2, 20)
    return Exercise(f"Simplify: ${a} - ({_p(b)} + {c})$", Number(a - (b + c)),
                    hints=["Parentheses first.", "Then subtract by adding the opposite."],
                    solution=f"${a} - ({b + c}) = {a} + {_p(-(b + c))} = {a - (b + c)}$",
                    skill="several operations")


def evaluate_a_difference(rng):
    x, y = rng.choice([1, -1]) * rng.randint(2, 25), rng.choice([1, -1]) * rng.randint(2, 25)
    return Exercise(f"Evaluate $x - y$ when $x = {x}$ and $y = {y}$.", Number(x - y),
                    hints=["Put the values in, keeping the negative ones in parentheses."],
                    solution=f"${x} - {_p(y)} = {x} + {_p(-y)} = {x - y}$", skill="evaluating")


def evaluate_from_a_constant(rng):
    a, n = rng.randint(5, 30), -rng.randint(2, 30)
    return Exercise(f"Evaluate ${a} - n$ when $n = {n}$.", Number(a - n),
                    hints=[f"${a} - {_p(n)}$: add the opposite."],
                    solution=f"${a} - {_p(n)} = {a} + {-n} = {a - n}$", skill="evaluating")


def translate_subtracted_from(rng):
    a, b = rng.randint(2, 20), -rng.randint(2, 20)
    return Exercise(f"Translate and simplify: *{b} subtracted from {a}*.", Number(a - b,
                    mistakes={str(b - a): f"*Subtracted from {a}*: start with {a}."}),
                    hints=[f"*{b} subtracted from {a}* is ${a} - {_p(b)}$."],
                    solution=f"${a} - {_p(b)} = {a - b}$", skill="translating")


def translate_difference(rng):
    a, b = -rng.randint(2, 20), rng.randint(2, 20)
    return Exercise(f"Translate and simplify: *the difference of {a} and {b}*.", Number(a - b),
                    hints=[f"*The difference of {a} and {b}* is ${a} - {b}$."],
                    solution=f"${a} - {b} = {a - b}$", skill="translating")


def temperature_change(rng):
    early, late = -rng.randint(2, 20), rng.randint(-5, 30)
    return Exercise(f"At dawn it was ${early}$°F; by afternoon it was ${late}$°F. By how many "
                    "degrees did the temperature rise?", Number(late - early),
                    hints=["The change is the later temperature minus the earlier one."],
                    solution=f"${late} - {_p(early)} = {late - early}$ degrees.",
                    skill="applications")


def height_above_depth(rng):
    high, low = rng.randint(50, 900), rng.randint(10, 300)
    return Exercise(f"A peak is {high} feet above sea level and a valley floor nearby is {low} "
                    "feet below sea level. How many feet higher is the peak?",
                    Number(high + low),
                    hints=[f"Below sea level is negative: ${high} - (-{low})$."],
                    solution=f"${high} - (-{low}) = {high + low}$ feet.", skill="applications")


def bills_paid(rng):
    balance, cheque = rng.randint(20, 150), rng.randint(160, 300)
    return Exercise(f"Kim has \\${balance} in the bank and writes a cheque for \\${cheque}. What "
                    "is the new balance, in dollars?", Number(balance - cheque),
                    hints=["The cheque is taken away from the balance."],
                    solution=f"${balance} - {cheque} = {balance - cheque}$ dollars.",
                    skill="applications")
