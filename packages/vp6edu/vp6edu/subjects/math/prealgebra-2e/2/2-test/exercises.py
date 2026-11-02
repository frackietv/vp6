"""Exercises for the Chapter 2 practice test: one question of each kind the chapter
taught, from the sections' exercises.py (loaded from the folders beside this one), and
a problem that takes two steps."""

from pathlib import Path

from vp6edu.answers import Exercise, Solutions, load_exercises

_CHAPTER = Path(__file__).resolve().parent.parent
_s1, _s2, _s3, _s4, _s5 = (load_exercises(_CHAPTER / section / "exercises.py")
                           for section in ("2.1", "2.2", "2.3", "2.4", "2.5"))


def _from(maker, rng, section):
    exercise = maker(rng)
    exercise.skill = f"{exercise.skill or maker.__name__.replace('_', ' ')} ({section})"
    return exercise


def question_1(rng):
    return _from(_s1.true_or_false, rng, "2.1")


def question_2(rng):
    return _from(_s1.expression_or_equation, rng, "2.1")


def question_3(rng):
    return _from(_s1.simplify_a_power, rng, "2.1")


def question_4(rng):
    return _from(_s1.with_an_exponent, rng, "2.1")


def question_5(rng):
    return _from(_s2.evaluate_a_linear_expression, rng, "2.2")


def question_6(rng):
    return _from(_s2.evaluate_with_two_terms, rng, "2.2")


def question_7(rng):
    return _from(_s2.combine_terms_and_constants, rng, "2.2")


def question_8(rng):
    return _from(_s2.translate_a_phrase, rng, "2.2")


def question_9(rng):
    return _from(_s3.is_it_a_solution, rng, "2.3")


def question_10(rng):
    return _from(_s3.subtract_to_solve, rng, "2.3")


def question_11(rng):
    return _from(_s3.temperature_rise, rng, "2.3")


def question_12(rng):
    return _from(_s4.all_the_factors, rng, "2.4")


def question_13(rng):
    return _from(_s5.factor_a_three_digit_number, rng, "2.5")


def question_14(rng):
    return _from(_s5.lcm_with_primes, rng, "2.5")


def question_15(rng):
    a, x = rng.randint(2, 6), rng.randint(3, 9)
    b = rng.randint(1, 15)
    total = a * x * x + b
    return Exercise(f"Solve $y - {b} = {a}x^2$ when $x = {x}$.", Solutions([total], variable="y"),
                    hints=[f"First evaluate ${a}x^2$ at $x = {x}$.",
                           f"Then add ${b}$ to both sides."],
                    solution=f"${a} \\cdot {x}^2 = {a * x * x}$, so $y - {b} = {a * x * x}$ and "
                             f"$y = {total}$.", skill="two-step problems (2.2, 2.3)")
