"""Exercises for 4.1 Visualize Fractions: parts of a whole, improper fractions and
mixed numbers, equivalent fractions, and ordering."""

from fractions import Fraction

from vp6edu.answers import Choice, Exercise, Number


def _f(a, b):
    return f"\\frac{{{a}}}{{{b}}}"


def shaded_part(rng):
    b = rng.randint(3, 12)
    a = rng.randint(1, b - 1)
    thing = rng.choice(["a bar", "a pizza", "a garden", "a cake"])
    return Exercise(f"{thing.capitalize()} is cut into {b} equal parts and {a} of them are "
                    "shaded. What fraction is shaded? (Type it as a/b.)", Number(Fraction(a, b)),
                    hints=["The denominator counts the equal parts; the numerator the parts "
                           "taken."],
                    solution=f"${_f(a, b)}$", skill="the meaning of fractions")


def part_left(rng):
    b = rng.randint(4, 12)
    a = rng.randint(1, b - 1)
    return Exercise(f"A pizza is cut into {b} equal slices and {a} are eaten. What fraction of "
                    "the pizza is left?", Number(Fraction(b - a, b), mistakes={
                        f"{a}/{b}": "That's what was eaten."}),
                    hints=[f"{b - a} of the {b} slices are left."],
                    solution=f"${_f(b - a, b)}$ is left.", skill="the meaning of fractions")


def improper_to_mixed(rng):
    b = rng.randint(2, 9)
    a = b * rng.randint(1, 6) + rng.randint(1, b - 1)
    whole, rest = divmod(a, b)
    return Exercise(f"Write ${_f(a, b)}$ as a mixed number.",
                    Number(Fraction(a, b), form="mixed"),
                    hints=[f"Divide: ${a} \\div {b}$.", "The quotient is the whole number; the "
                           "remainder over the denominator is the fraction."],
                    solution=f"${a} \\div {b} = {whole}$ R ${rest}$: ${whole}{_f(rest, b)}$.",
                    skill="improper fractions to mixed numbers")


def mixed_to_improper(rng):
    b = rng.randint(2, 9)
    whole, rest = rng.randint(1, 9), rng.randint(1, b - 1)
    a = whole * b + rest
    top = f"{whole} \\cdot {b} + {rest}"
    return Exercise(f"Write ${whole}{_f(rest, b)}$ as an improper fraction.",
                    Number(Fraction(a, b), form="fraction"),
                    hints=["Multiply the whole number by the denominator and add the numerator.",
                           "Keep the denominator."],
                    solution=f"${_f(top, b)} = {_f(a, b)}$",
                    skill="mixed numbers to improper fractions")


def whole_bars(rng):
    b = rng.choice([2, 3, 4, 5, 6, 8])
    a = b * rng.randint(2, 5) + rng.randint(1, b - 1)
    return Exercise(f"How many whole bars does ${_f(a, b)}$ fill (bars cut into {b} parts)?",
                    Number(a // b),
                    hints=[f"Each whole bar is ${b}$ parts: how many ${b}$s are in ${a}$?"],
                    solution=f"${a} \\div {b} = {a // b}$ R ${a % b}$: {a // b} whole bars.",
                    skill="improper fractions to mixed numbers")


def equivalent_numerator(rng):
    b = rng.randint(2, 9)
    a = rng.randint(1, b - 1)
    k = rng.randint(2, 8)
    return Exercise(f"${_f(a, b)} = {_f('?', b * k)}$. What is the missing numerator?",
                    Number(a * k),
                    hints=[f"${b}$ times what is ${b * k}$?", "Multiply the numerator by the same."],
                    solution=f"${b} \\cdot {k} = {b * k}$, so ${a} \\cdot {k} = {a * k}$: "
                             f"${_f(a * k, b * k)}$.", skill="equivalent fractions")


def equivalent_denominator(rng):
    b = rng.randint(2, 9)
    a = rng.randint(1, b - 1)
    k = rng.randint(2, 7)
    return Exercise(f"${_f(a, b)} = {_f(a * k, '?')}$. What is the missing denominator?",
                    Number(b * k),
                    hints=[f"${a}$ times what is ${a * k}$?"],
                    solution=f"${a} \\cdot {k} = {a * k}$, so ${b} \\cdot {k} = {b * k}$.",
                    skill="equivalent fractions")


def are_they_equivalent(rng):
    b = rng.randint(2, 7)
    a = rng.randint(1, b - 1)
    k = rng.randint(2, 5)
    c = a * k + rng.choice([0, 0, 1, -1])
    right = Fraction(a, b) == Fraction(c, b * k)
    return Exercise(f"Are ${_f(a, b)}$ and ${_f(c, b * k)}$ equivalent?",
                    Choice("A" if right else "B", ["yes", "no"]),
                    hints=[f"Multiply the top and bottom of ${_f(a, b)}$ by ${k}$."],
                    solution=f"${_f(a, b)} = {_f(a * k, b * k)}$: "
                             f"{'yes' if right else 'no'}.", skill="equivalent fractions")


def order_same_denominator(rng):
    b = rng.randint(5, 12)
    x, y = rng.sample(range(1, b), 2)
    sign = rng.choice([1, -1])
    p, q = Fraction(sign * x, b), Fraction(sign * y, b)
    right = "<" if p < q else ">"
    show = (lambda n: f"-{_f(abs(n), b)}") if sign < 0 else (lambda n: _f(n, b))
    return Exercise(f"Which symbol goes between ${show(sign * x)}$ and ${show(sign * y)}$?",
                    Choice("A" if right == "<" else "B", ["<", ">"]),
                    hints=["Same denominators: compare the numerators.",
                           "For negative fractions the order turns round."],
                    solution=f"${show(sign * x)} {right} {show(sign * y)}$",
                    skill="ordering fractions")


def order_unit_fractions(rng):
    b, d = rng.sample(range(2, 13), 2)
    right = "<" if Fraction(1, b) < Fraction(1, d) else ">"
    return Exercise(f"Which symbol goes between ${_f(1, b)}$ and ${_f(1, d)}$?",
                    Choice("A" if right == "<" else "B", ["<", ">"]),
                    hints=["The more parts a whole is cut into, the smaller each part."],
                    solution=f"${_f(1, b)} {right} {_f(1, d)}$", skill="ordering fractions")


def between_which_integers(rng):
    b = rng.randint(2, 9)
    a = b * rng.randint(1, 7) + rng.randint(1, b - 1)
    return Exercise(f"${_f(a, b)}$ lies between two consecutive whole numbers on the number "
                    "line. What is the smaller one?", Number(a // b),
                    hints=["Write it as a mixed number."],
                    solution=f"${_f(a, b)} = {a // b}{_f(a % b, b)}$: between ${a // b}$ and "
                             f"${a // b + 1}$.", skill="fractions on the number line")


def recipe_in_quarters(rng):
    cups = 4 * rng.randint(1, 5) + rng.choice([1, 3])
    return Exercise(f"A recipe uses {cups} quarter-cups of flour. How many cups is that, as a "
                    "mixed number?", Number(Fraction(cups, 4), form="mixed"),
                    hints=[f"{cups} quarters is ${_f(cups, 4)}$: divide by 4."],
                    solution=f"${_f(cups, 4)} = {cups // 4}{_f(cups % 4, 4)}$ cups.",
                    skill="improper fractions to mixed numbers")
