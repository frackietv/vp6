"""Exercises for the Chapter 4 practice test: one question of each kind the chapter
taught, from the sections' exercises.py (loaded from the folders beside this one)."""

from pathlib import Path

from vp6edu.answers import load_exercises

_CHAPTER = Path(__file__).resolve().parent.parent
_s1, _s2, _s3, _s4, _s5, _s6, _s7 = (load_exercises(_CHAPTER / section / "exercises.py")
                                     for section in ("4.1", "4.2", "4.3", "4.4", "4.5", "4.6",
                                                     "4.7"))


def _from(maker, rng, section):
    exercise = maker(rng)
    exercise.skill = f"{exercise.skill or maker.__name__.replace('_', ' ')} ({section})"
    return exercise


def question_1(rng):
    return _from(_s1.mixed_to_improper, rng, "4.1")


def question_2(rng):
    return _from(_s1.order_unit_fractions, rng, "4.1")


def question_3(rng):
    return _from(_s2.simplify_a_fraction, rng, "4.2")


def question_4(rng):
    return _from(_s2.multiply_with_signs, rng, "4.2")


def question_5(rng):
    return _from(_s2.divide_two_fractions, rng, "4.2")


def question_6(rng):
    return _from(_s3.divide_mixed_numbers, rng, "4.3")


def question_7(rng):
    return _from(_s3.fraction_bar_groups, rng, "4.3")


def question_8(rng):
    return _from(_s4.subtract_to_a_negative, rng, "4.4")


def question_9(rng):
    return _from(_s5.add_with_different_denominators, rng, "4.5")


def question_10(rng):
    return _from(_s5.evaluate_with_fractions, rng, "4.5")


def question_11(rng):
    return _from(_s6.whole_minus_a_mixed_number, rng, "4.6")


def question_12(rng):
    return _from(_s6.add_with_different_denominators, rng, "4.6")


def question_13(rng):
    return _from(_s7.multiply_by_the_reciprocal, rng, "4.7")


def question_14(rng):
    return _from(_s7.translate_a_fraction_of, rng, "4.7")
