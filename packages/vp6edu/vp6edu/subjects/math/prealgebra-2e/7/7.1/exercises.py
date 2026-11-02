"""Exercises for 7.1 Rational and Irrational Numbers: ratios of integers, telling
rational from irrational, and the sets of real numbers."""

import math
from fractions import Fraction

from vp6edu.answers import Choice, Exercise, Number

_SETS = ["counting numbers", "whole numbers", "integers", "rational numbers",
         "irrational numbers", "real numbers"]


def _text(q):
    places = 0
    while (q * 10 ** places).denominator != 1:
        places += 1
    scaled = abs(q) * 10 ** places
    whole, part = divmod(int(scaled), 10 ** places)
    return ("-" if q < 0 else "") + f"{whole}" + (f".{part:0{places}d}" if places else "")


def decimal_as_a_ratio(rng):
    q = Fraction(rng.randint(1, 999), rng.choice([10, 100]))
    while q.denominator == 1:
        q += Fraction(1, 10)
    return Exercise(f"Write ${_text(q)}$ as a ratio of integers in simplest form.",
                    Number(q, form="fraction"),
                    hints=["The last digit's place gives the denominator; then simplify."],
                    solution=f"${_text(q)} = \\frac{{{q.numerator}}}{{{q.denominator}}}$",
                    skill="rational numbers")


def integer_as_a_ratio(rng):
    n = rng.choice([1, -1]) * rng.randint(2, 50)
    return Exercise(f"Which ratio of integers equals ${n}$?",
                    Choice("A", [f"{n}/1", f"1/{n}", f"{n}/0", f"{n}/{n}"]),
                    hints=["Any integer is itself over 1."],
                    solution=f"${n} = \\frac{{{n}}}{{1}}$", skill="rational numbers")


def repeating_decimal_as_a_fraction(rng):
    q = rng.choice([Fraction(1, 3), Fraction(2, 3), Fraction(1, 9), Fraction(4, 9),
                    Fraction(5, 9), Fraction(7, 9), Fraction(1, 11), Fraction(5, 11)])
    digits = f"{float(q):.6f}"
    return Exercise(f"${digits}\\ldots$ (the digits repeat) is a rational number. Which fraction "
                    "is it?", Choice("A", [str(q), str(Fraction(q.numerator + 1, q.denominator)),
                                           str(Fraction(q.numerator, q.denominator + 1)),
                                           f"{digits[2:4]}/100"]),
                    hints=["Divide each fraction's numerator by its denominator and compare."],
                    solution=f"$\\frac{{{q.numerator}}}{{{q.denominator}}} = {digits}\\ldots$",
                    skill="rational numbers")


def root_rational_or_not(rng):
    n = rng.choice([rng.randint(2, 15) ** 2, rng.choice([n for n in range(2, 200)
                                                         if math.isqrt(n) ** 2 != n])])
    square = math.isqrt(n) ** 2 == n
    return Exercise(f"Is $\\sqrt{{{n}}}$ rational or irrational?",
                    Choice("A" if square else "B", ["rational", "irrational"]),
                    hints=[f"Is ${n}$ a perfect square?"],
                    solution=f"$\\sqrt{{{n}}} = {math.isqrt(n)}$: rational." if square else
                    f"${n}$ isn't a perfect square, so $\\sqrt{{{n}}}$ is irrational.",
                    skill="irrational numbers")


def decimal_rational_or_not(rng):
    kind = rng.randint(0, 2)
    if kind == 0:
        shown, rational = f"{rng.randint(1, 99) / 100}", True
    elif kind == 1:
        d = str(rng.randint(1, 9)) + str(rng.randint(0, 9))
        shown, rational = f"0.{d * 3}\\ldots", True
    else:
        shown, rational = "0.1010010001\\ldots", False
    return Exercise(f"Is ${shown}$ rational or irrational? (Where there are dots, the pattern "
                    "goes on as it started.)", Choice("A" if rational else "B",
                                                      ["rational", "irrational"]),
                    hints=["A decimal that ends or repeats is rational."],
                    solution="It ends or repeats: rational." if rational else
                    "The zeros grow longer each time: it never repeats, so it is irrational.",
                    skill="irrational numbers")


def which_are_irrational(rng):
    candidates = [(f"√{n * n}", False) for n in rng.sample(range(2, 13), 2)] + \
        [(f"√{n}", True) for n in rng.sample([2, 3, 5, 7, 10, 11, 13, 17, 20], 2)] + \
        [("π", True), (f"{rng.randint(1, 9)}/{rng.randint(2, 9)}", False),
         (f"0.{rng.randint(1, 9)}{rng.randint(1, 9)}", False)]
    chosen = rng.sample(candidates, 5)
    right = [letter for letter, (_, irrational) in zip("ABCDE", chosen) if irrational]
    return Exercise("Which of these numbers are irrational? Check every one that is (or none).",
                    Choice(right, [text for text, _ in chosen]),
                    hints=["The root of a perfect square is rational; π is irrational."],
                    solution="Irrational: " + (", ".join(t for t, i in chosen if i) or "none") + ".",
                    skill="irrational numbers")


def _sets_of(kind):
    return {"counting": [0, 1, 2, 3, 5], "zero": [1, 2, 3, 5], "negative": [2, 3, 5],
            "fraction": [3, 5], "irrational": [4, 5]}[kind]


def sets_of_a_number(rng):
    kind = rng.choice(["counting", "zero", "negative", "fraction", "irrational"])
    shown = {"counting": str(rng.randint(1, 99)), "zero": "0",
             "negative": str(-rng.randint(1, 99)),
             "fraction": f"{rng.randint(1, 8)}/{rng.randint(9, 12)}",
             "irrational": rng.choice(["√2", "√7", "π", "√30"])}[kind]
    right = ["ABCDEF"[i] for i in _sets_of(kind)]
    return Exercise(f"To which sets does {shown} belong? Check every one.",
                    Choice(right, _SETS),
                    hints=["Counting ⊂ whole ⊂ integers ⊂ rational ⊂ real; irrational ⊂ real.",
                           "Every number here is real."],
                    solution=f"{shown}: " + ", ".join(_SETS[i] for i in _sets_of(kind)) + ".",
                    skill="the real numbers")


def which_are_integers(rng):
    numbers = [str(rng.randint(-20, -1)), "0", f"{rng.randint(1, 9)}/2",
               f"√{rng.randint(2, 9) ** 2}", f"{rng.randint(1, 9)}.5", "√5"]
    chosen = rng.sample(numbers, 5)

    def integer(text):
        return text.lstrip("-").isdigit() or (text.startswith("√") and
                                              math.isqrt(int(text[1:])) ** 2 == int(text[1:]))
    right = [letter for letter, text in zip("ABCDE", chosen) if integer(text)]
    return Exercise("Which of these numbers are integers? Check every one that is.",
                    Choice(right, chosen),
                    hints=["Integers: the whole numbers and their opposites.",
                           "The root of a perfect square is a whole number."],
                    solution="Integers: " + (", ".join(t for t in chosen if integer(t)) or "none")
                             + ".", skill="the real numbers")


def between_two_integers(rng):
    n = rng.choice([n for n in range(2, 150) if math.isqrt(n) ** 2 != n])
    return Exercise(f"$\\sqrt{{{n}}}$ is irrational. Between which two consecutive integers does "
                    "it lie? Give the smaller.", Number(math.isqrt(n)),
                    hints=["Find the perfect squares on either side."],
                    solution=f"${math.isqrt(n) ** 2} < {n} < {(math.isqrt(n) + 1) ** 2}$, so "
                             f"${math.isqrt(n)} < \\sqrt{{{n}}} < {math.isqrt(n) + 1}$.",
                    skill="irrational numbers")


def negative_root(rng):
    n = rng.randint(2, 12)
    return Exercise(f"Is $-\\sqrt{{{n * n}}}$ an integer?", Choice("A", ["yes", "no"]),
                    hints=["Take the root, then the opposite."],
                    solution=f"$-\\sqrt{{{n * n}}} = -{n}$: an integer.",
                    skill="the real numbers")
