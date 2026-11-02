"""Exercises for the Chapter 3 practice test: one question of each kind the chapter
taught, from the sections' exercises.py (loaded from the folders beside this one)."""

from pathlib import Path

from vp6edu.answers import load_exercises

_CHAPTER = Path(__file__).resolve().parent.parent
_s1, _s2, _s3, _s4, _s5 = (load_exercises(_CHAPTER / section / "exercises.py")
                           for section in ("3.1", "3.2", "3.3", "3.4", "3.5"))


def _from(maker, rng, section):
    exercise = maker(rng)
    exercise.skill = f"{exercise.skill or maker.__name__.replace('_', ' ')} ({section})"
    return exercise


def question_1(rng):
    return _from(_s1.least_of_four, rng, "3.1")


def question_2(rng):
    return _from(_s1.minus_an_absolute_value, rng, "3.1")


def question_3(rng):
    return _from(_s1.integer_from_words, rng, "3.1")


def question_4(rng):
    return _from(_s2.add_two_negatives, rng, "3.2")


def question_5(rng):
    return _from(_s2.add_four_integers, rng, "3.2")


def question_6(rng):
    return _from(_s3.negative_minus_negative, rng, "3.3")


def question_7(rng):
    return _from(_s3.evaluate_a_difference, rng, "3.3")


def question_8(rng):
    return _from(_s3.temperature_change, rng, "3.3")


def question_9(rng):
    return _from(_s4.multiply_two_integers, rng, "3.4")


def question_10(rng):
    return _from(_s4.power_of_a_negative, rng, "3.4")


def question_11(rng):
    return _from(_s4.multiply_then_divide, rng, "3.4")


def question_12(rng):
    return _from(_s5.add_to_solve, rng, "3.5")


def question_13(rng):
    return _from(_s5.divide_to_solve, rng, "3.5")


def question_14(rng):
    return _from(_s5.translate_a_product, rng, "3.5")
