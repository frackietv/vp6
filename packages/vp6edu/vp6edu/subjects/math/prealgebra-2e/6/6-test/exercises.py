"""Exercises for the Chapter 6 practice test: one question of each kind the chapter
taught, from the sections' exercises.py (loaded from the folders beside this one)."""

from pathlib import Path

from vp6edu.answers import load_exercises

_CHAPTER = Path(__file__).resolve().parent.parent
_s1, _s2, _s3, _s4, _s5 = (load_exercises(_CHAPTER / section / "exercises.py")
                           for section in ("6.1", "6.2", "6.3", "6.4", "6.5"))


def _from(maker, rng, section):
    exercise = maker(rng)
    exercise.skill = f"{exercise.skill or maker.__name__.replace('_', ' ')} ({section})"
    return exercise


def question_1(rng):
    return _from(_s1.big_percent_to_a_fraction, rng, "6.1")


def question_2(rng):
    return _from(_s1.percent_to_a_decimal, rng, "6.1")


def question_3(rng):
    return _from(_s1.fraction_to_a_percent, rng, "6.1")


def question_4(rng):
    return _from(_s2.find_the_base, rng, "6.2")


def question_5(rng):
    return _from(_s2.find_the_percent, rng, "6.2")


def question_6(rng):
    return _from(_s2.percent_decrease, rng, "6.2")


def question_7(rng):
    return _from(_s3.sales_tax, rng, "6.3")


def question_8(rng):
    return _from(_s3.commission, rng, "6.3")


def question_9(rng):
    return _from(_s3.discount_rate, rng, "6.3")


def question_10(rng):
    return _from(_s4.interest_earned, rng, "6.4")


def question_11(rng):
    return _from(_s4.find_the_principal, rng, "6.4")


def question_12(rng):
    return _from(_s5.variable_below, rng, "6.5")


def question_13(rng):
    return _from(_s5.map_scale, rng, "6.5")
