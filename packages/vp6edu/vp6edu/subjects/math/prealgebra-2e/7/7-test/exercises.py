"""Exercises for the Chapter 7 practice test: one question of each kind the chapter
taught, from the sections' exercises.py (loaded from the folders beside this one)."""

from pathlib import Path

from vp6edu.answers import load_exercises

_CHAPTER = Path(__file__).resolve().parent.parent
_s1, _s2, _s3, _s4, _s5 = (load_exercises(_CHAPTER / section / "exercises.py")
                           for section in ("7.1", "7.2", "7.3", "7.4", "7.5"))


def _from(maker, rng, section):
    exercise = maker(rng)
    exercise.skill = f"{exercise.skill or maker.__name__.replace('_', ' ')} ({section})"
    return exercise


def question_1(rng):
    return _from(_s1.which_are_irrational, rng, "7.1")


def question_2(rng):
    return _from(_s1.decimal_as_a_ratio, rng, "7.1")


def question_3(rng):
    return _from(_s2.name_the_property, rng, "7.2")


def question_4(rng):
    return _from(_s2.reciprocals_that_make_one, rng, "7.2")


def question_5(rng):
    return _from(_s3.distribute_a_whole_number, rng, "7.3")


def question_6(rng):
    return _from(_s3.minus_parentheses, rng, "7.3")


def question_7(rng):
    return _from(_s3.subtract_a_product, rng, "7.3")


def question_8(rng):
    return _from(_s4.additive_inverse, rng, "7.4")


def question_9(rng):
    return _from(_s4.zero_over_a_number, rng, "7.4")


def question_10(rng):
    return _from(_s5.us_to_larger, rng, "7.5")


def question_11(rng):
    return _from(_s5.metric_conversion, rng, "7.5")


def question_12(rng):
    return _from(_s5.celsius_to_fahrenheit, rng, "7.5")
