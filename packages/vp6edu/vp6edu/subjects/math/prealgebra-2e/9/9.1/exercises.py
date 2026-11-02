"""Exercises for 9.1 Use a Problem Solving Strategy: problems in words, number
problems, two numbers, and consecutive integers."""

from fractions import Fraction

from vp6edu.answers import Exercise, Number, Solutions

_WORDS = {2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight",
          9: "nine"}


def _f(q):
    return str(q.numerator) if q.denominator == 1 else \
        f"\\frac{{{q.numerator}}}{{{q.denominator}}}"


def sale_price(rng):
    k = rng.choice([Fraction(1, 2), Fraction(1, 3), Fraction(3, 4), Fraction(2, 3)])
    original = k.denominator * rng.randint(4, 30)
    return Exercise(f"A jacket is on sale for \\${k * original}, which is ${_f(k)}$ of its original "
                    "price. What was the original price, in dollars?", Number(original),
                    hints=[f"Let $p$ be the original price: ${k * original} = {_f(k)}p$."],
                    solution=f"$p = {k * original} \\cdot {_f(1 / k)} = {original}$: \\${original}.",
                    skill="the strategy")


def part_of_a_class(rng):
    k = rng.choice([Fraction(3, 5), Fraction(2, 3), Fraction(3, 4), Fraction(5, 6)])
    total = k.denominator * rng.randint(4, 10)
    return Exercise(f"{k * total} of the students in a class, ${_f(k)}$ of them, came on a trip. "
                    "How many students are in the class?", Number(total),
                    hints=[f"${_f(k)}s = {k * total}$."],
                    solution=f"$s = {k * total} \\cdot {_f(1 / k)} = {total}$", skill="the strategy")


def times_a_number_plus(rng):
    k, n, b = rng.randint(2, 9), rng.randint(-10, 15), rng.randint(1, 20)
    return Exercise(f"The sum of {_WORDS[k]} times a number and {b} is {k * n + b}. Find the "
                    "number.", Solutions([n], variable="n"),
                    hints=[f"${k}n + {b} = {k * n + b}$."],
                    solution=f"${k}n = {k * n}$, so $n = {n}$.", skill="number problems")


def difference_of_times_a_number(rng):
    k, n, b = rng.randint(2, 9), rng.randint(-10, 15), rng.randint(1, 20)
    return Exercise(f"The difference of {_WORDS[k]} times a number and {b} is {k * n - b}. Find "
                    "the number.", Solutions([n], variable="n"),
                    hints=[f"${k}n - {b} = {k * n - b}$."],
                    solution=f"${k}n = {k * n}$, so $n = {n}$.", skill="number problems")


def one_more_than_another(rng):
    n, d = rng.randint(-20, 40), rng.randint(2, 15)
    return Exercise(f"One number is {d} more than another. Their sum is {2 * n + d}. What is the "
                    "smaller number?", Number(n, mistakes={str(n + d): "That's the larger one."}),
                    hints=[f"Let $n$ be the smaller; the larger is $n + {d}$.",
                           f"$n + (n + {d}) = {2 * n + d}$."],
                    solution=f"$2n + {d} = {2 * n + d}$, so $n = {n}$ (and the other is ${n + d}$).",
                    skill="two numbers")


def less_than_twice_another(rng):
    n, d = rng.randint(3, 30), rng.randint(1, 9)
    total = n + 2 * n - d
    return Exercise(f"One number is {d} less than twice another. Their sum is {total}. What is the "
                    "smaller number?", Number(n),
                    hints=[f"Let $n$ be one number: the other is $2n - {d}$."],
                    solution=f"$n + 2n - {d} = {total}$, $3n = {total + d}$, $n = {n}$ (and "
                             f"${2 * n - d}$).", skill="two numbers")


def consecutive_integers(rng):
    n = rng.randint(-30, 40)
    return Exercise(f"The sum of two consecutive integers is {2 * n + 1}. What is the smaller?",
                    Number(n),
                    hints=["$n + (n + 1) = " + str(2 * n + 1) + "$."],
                    solution=f"$2n + 1 = {2 * n + 1}$, so $n = {n}$: ${n}$ and ${n + 1}$.",
                    skill="consecutive integers")


def three_consecutive(rng):
    n = rng.randint(-20, 40)
    return Exercise(f"The sum of three consecutive integers is {3 * n + 3}. What is the "
                    "smallest?", Number(n),
                    hints=["$n + (n + 1) + (n + 2)$."],
                    solution=f"$3n + 3 = {3 * n + 3}$, so $n = {n}$.", skill="consecutive integers")


def consecutive_odd(rng):
    n = 2 * rng.randint(-10, 30) + 1
    return Exercise(f"The sum of three consecutive odd integers is {3 * n + 6}. What is the "
                    "smallest?", Number(n),
                    hints=["Odd integers go up by 2: $n$, $n + 2$, $n + 4$."],
                    solution=f"$3n + 6 = {3 * n + 6}$, so $n = {n}$.",
                    skill="consecutive integers")


def consecutive_even(rng):
    n = 2 * rng.randint(-10, 30)
    return Exercise(f"The sum of two consecutive even integers is {2 * n + 2}. What is the larger?",
                    Number(n + 2, mistakes={str(n): "That's the smaller one."}),
                    hints=["Even integers go up by 2: $n$ and $n + 2$."],
                    solution=f"$2n + 2 = {2 * n + 2}$, so $n = {n}$; the larger is ${n + 2}$.",
                    skill="consecutive integers")


def ages(rng):
    child, gap = rng.randint(4, 20), rng.randint(20, 35)
    return Exercise(f"A mother is {gap} years older than her son. The sum of their ages is "
                    f"{2 * child + gap}. How old is the son?", Number(child),
                    hints=[f"Let $s$ be the son's age: the mother's is $s + {gap}$."],
                    solution=f"$2s + {gap} = {2 * child + gap}$, so $s = {child}$.",
                    skill="two numbers")
