"""Exercises for the Chapter 8 practice test: one question of each kind the chapter
taught, from the sections' exercises.py (loaded from the folders beside this one)."""

from pathlib import Path

from vp6edu.answers import load_exercises

_CHAPTER = Path(__file__).resolve().parent.parent
_s1, _s2, _s3, _s4 = (load_exercises(_CHAPTER / section / "exercises.py")
                      for section in ("8.1", "8.2", "8.3", "8.4"))


def _from(maker, rng, section):
    exercise = maker(rng)
    exercise.skill = f"{exercise.skill or maker.__name__.replace('_', ' ')} ({section})"
    return exercise


def question_1(rng):
    return _from(_s1.decimals, rng, "8.1")


def question_2(rng):
    return _from(_s1.combine_like_terms_first, rng, "8.1")


def question_3(rng):
    return _from(_s2.divide_both_sides, rng, "8.2")


def question_4(rng):
    return _from(_s2.multiply_by_the_reciprocal, rng, "8.2")


def question_5(rng):
    return _from(_s2.opposite_of_the_variable, rng, "8.2")


def question_6(rng):
    return _from(_s3.both_kinds_on_both_sides, rng, "8.3")


def question_7(rng):
    return _from(_s3.with_parentheses, rng, "8.3")


def question_8(rng):
    return _from(_s3.every_number, rng, "8.3")


def question_9(rng):
    return _from(_s4.variable_over_numbers, rng, "8.4")


def question_10(rng):
    return _from(_s4.hundredths, rng, "8.4")


def question_11(rng):
    return _from(_s3.gym_plans, rng, "8.3")
