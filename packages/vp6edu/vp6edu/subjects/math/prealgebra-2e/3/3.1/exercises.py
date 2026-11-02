"""Exercises for 3.1 Introduction to Integers: ordering, opposites, absolute value,
and integers in words."""

from vp6edu.answers import Choice, Exercise, Number


def _paren(n):
    return f"({n})" if n < 0 else str(n)


def order_two_integers(rng):
    a, b = rng.sample(range(-20, 21), 2)
    right = "<" if a < b else ">"
    return Exercise(f"Which symbol goes between ${a}$ and ${b}$: ${a} \\; \\square \\; {b}$?",
                    Choice("A" if right == "<" else "B", ["<", ">"]),
                    hints=["The number further right on the number line is greater.",
                           "Every negative number is less than every positive number."],
                    solution=f"${a} {right} {b}$", skill="ordering integers")


def order_two_negatives(rng):
    a, b = rng.sample(range(-30, 0), 2)
    right = "<" if a < b else ">"
    return Exercise(f"Which symbol goes between ${a}$ and ${b}$: ${a} \\; \\square \\; {b}$?",
                    Choice("A" if right == "<" else "B", ["<", ">"]),
                    hints=["Of two negative numbers, the one closer to 0 is greater."],
                    solution=f"${a}$ is to the {'left' if a < b else 'right'} of ${b}$: "
                             f"${a} {right} {b}$.", skill="ordering integers")


def least_of_four(rng):
    numbers = rng.sample(range(-15, 16), 4)
    least = min(numbers)
    return Exercise("Which number is the least: " + ", ".join(f"${n}$" for n in numbers) + "?",
                    Number(least, mistakes={str(min(numbers, key=abs)): "That's the closest to "
                                            "0, not the least."} if min(numbers, key=abs) !=
                           least else {}),
                    hints=["The least is the one furthest left on the number line."],
                    solution=f"${least}$ is furthest left.", skill="ordering integers")


def the_opposite(rng):
    n = rng.choice([rng.randint(1, 50), -rng.randint(1, 50)])
    return Exercise(f"What is the opposite of ${n}$?", Number(-n),
                    hints=["The opposite is the same distance from 0, on the other side."],
                    solution=f"The opposite of ${n}$ is ${-n}$.", skill="opposites")


def opposite_of_a_negative(rng):
    n = rng.randint(2, 99)
    return Exercise(f"Simplify: $-(-{n})$", Number(n),
                    hints=["$-a$ means *the opposite of* $a$. The opposite of a negative number "
                           "is positive."],
                    solution=f"$-(-{n}) = {n}$", skill="opposites")


def opposite_of_a_variable(rng):
    x = rng.choice([rng.randint(2, 30), -rng.randint(2, 30)])
    return Exercise(f"Evaluate $-x$ when $x = {x}$.", Number(-x),
                    hints=[f"Put ${_paren(x)}$ in for $x$: $-{_paren(x)}$."],
                    solution=f"$-{_paren(x)} = {-x}$", skill="opposites")


def absolute_value(rng):
    n = rng.choice([rng.randint(1, 99), -rng.randint(1, 99), 0])
    return Exercise(f"Simplify: $|{n}|$", Number(abs(n)),
                    hints=["Absolute value is the distance from 0: never negative."],
                    solution=f"$|{n}| = {abs(n)}$", skill="absolute value")


def minus_an_absolute_value(rng):
    n = rng.choice([rng.randint(2, 40), -rng.randint(2, 40)])
    return Exercise(f"Simplify: $-|{n}|$", Number(-abs(n), mistakes={str(abs(n)): "The minus "
                                                                    "sign outside the bars "
                                                                    "stays."}),
                    hints=["First the absolute value, then its opposite."],
                    solution=f"$-|{n}| = -{abs(n)}$", skill="absolute value")


def absolute_values_combined(rng):
    a, b = -rng.randint(5, 30), rng.randint(1, 20)
    op = rng.choice(["+", "-", "\\cdot"])
    value = {"+": abs(a) + abs(b), "-": abs(a) - abs(b), "\\cdot": abs(a) * abs(b)}[op]
    return Exercise(f"Simplify: $|{a}| {op} |{b}|$", Number(value),
                    hints=["Find each absolute value first, then do the operation."],
                    solution=f"${abs(a)} {op} {abs(b)} = {value}$", skill="absolute value")


def inside_the_bars(rng):
    a, b, c = rng.randint(10, 30), rng.randint(2, 9), rng.randint(2, 20)
    return Exercise(f"Simplify: $|{a} - {b}| + |-{c}|$", Number(a - b + c),
                    hints=["Bars group like parentheses: simplify inside them first."],
                    solution=f"$|{a - b}| + |-{c}| = {a - b} + {c} = {a - b + c}$",
                    skill="absolute value")


def integer_from_words(rng):
    n = rng.randint(3, 400)
    words, sign = rng.choice([(f"{n} feet below sea level", -1), (f"a gain of {n} points", 1),
                              (f"a debt of \\${n}", -1), (f"{n} metres above sea level", 1),
                              (f"a loss of {n} yards", -1), (f"{n} degrees below zero", -1),
                              (f"a deposit of \\${n}", 1)])
    return Exercise(f"Write as an integer: {words}.", Number(sign * n),
                    hints=["Below, debt and loss are negative; above, gain and deposit positive."],
                    solution=f"${sign * n}$", skill="integers in words")


def temperature_colder(rng):
    a, b = rng.sample(range(-25, 10), 2)
    colder = min(a, b)
    return Exercise(f"It is ${a}$°F in one town and ${b}$°F in another. Which temperature is "
                    "colder?", Number(colder),
                    hints=["The colder temperature is the smaller number."],
                    solution=f"${colder} < {max(a, b)}$: ${colder}$°F is colder.",
                    skill="integers in words")
