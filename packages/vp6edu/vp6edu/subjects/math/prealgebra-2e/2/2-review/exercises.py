"""Exercises for the Chapter 2 review: makers from each section's exercises.py (loaded
from the folders beside this one), then problems that mix the sections."""

import math
from pathlib import Path

from vp6edu.answers import Exercise, Number, Solutions, load_exercises

_CHAPTER = Path(__file__).resolve().parent.parent
_s1, _s2, _s3, _s4, _s5 = (load_exercises(_CHAPTER / section / "exercises.py")
                           for section in ("2.1", "2.2", "2.3", "2.4", "2.5"))


def _from(maker, rng, section):
    exercise = maker(rng)
    exercise.skill = f"{exercise.skill or maker.__name__.replace('_', ' ')} ({section})"
    return exercise


def inequalities(rng):
    return _from(_s1.true_or_false, rng, "2.1")


def powers(rng):
    return _from(_s1.simplify_a_power, rng, "2.1")


def order_of_operations(rng):
    return _from(_s1.nested_grouping, rng, "2.1")


def evaluating(rng):
    return _from(_s2.evaluate_with_two_terms, rng, "2.2")


def like_terms(rng):
    return _from(_s2.combine_terms_and_constants, rng, "2.2")


def translating(rng):
    return _from(_s2.translate_twice_and_more, rng, "2.2")


def solving(rng):
    return _from(_s3.subtract_to_solve, rng, "2.3")


def solving_with_addition(rng):
    return _from(_s3.add_to_solve, rng, "2.3")


def divisibility(rng):
    return _from(_s4.divisibility_tests, rng, "2.4")


def primes(rng):
    return _from(_s4.prime_or_composite, rng, "2.4")


def factorizing(rng):
    return _from(_s5.factor_a_three_digit_number, rng, "2.5")


def least_common_multiples(rng):
    return _from(_s5.lcm_with_primes, rng, "2.5")


def solve_for_an_lcm(rng):
    a, b = rng.sample((4, 6, 8, 9, 10, 12, 15), 2)
    lcm = a * b // math.gcd(a, b)
    n = rng.randint(1, lcm - 1)
    return Exercise(f"Translate into an equation and solve: *the sum of n and {lcm - n} is the "
                    f"least common multiple of {a} and {b}*.", Solutions([n], variable="n"),
                    hints=[f"First find the LCM of ${a}$ and ${b}$.",
                           f"Then solve $n + {lcm - n} = \\text{{LCM}}$."],
                    solution=f"The LCM is ${lcm}$: $n + {lcm - n} = {lcm}$, so $n = {n}$.",
                    skill="mixed problems")


def ages(rng):
    nephew, more = rng.randint(5, 20), rng.randint(2, 12)
    return Exercise(f"Ama's age is {more} more than twice her nephew's. Her nephew is {nephew}. "
                    "How old is Ama?", Number(2 * nephew + more),
                    hints=[f"Twice the nephew's age is $2 \\cdot {nephew}$.",
                           f"Then add ${more}$."],
                    solution=f"$2 \\cdot {nephew} + {more} = {2 * nephew + more}$.",
                    skill="mixed problems")
