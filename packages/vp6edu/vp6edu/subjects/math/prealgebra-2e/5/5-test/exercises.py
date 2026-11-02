"""Exercises for the Chapter 5 practice test: one question of each kind the chapter
taught, from the sections' exercises.py (loaded from the folders beside this one)."""

from pathlib import Path

from vp6edu.answers import load_exercises

_CHAPTER = Path(__file__).resolve().parent.parent
_s1, _s2, _s3, _s4, _s5, _s6, _s7 = (load_exercises(_CHAPTER / section / "exercises.py")
                                     for section in ("5.1", "5.2", "5.3", "5.4", "5.5", "5.6",
                                                     "5.7"))


def _from(maker, rng, section):
    exercise = maker(rng)
    exercise.skill = f"{exercise.skill or maker.__name__.replace('_', ' ')} ({section})"
    return exercise


def question_1(rng):
    return _from(_s1.write_from_words, rng, "5.1")


def question_2(rng):
    return _from(_s1.round_to_a_place, rng, "5.1")


def question_3(rng):
    return _from(_s2.add_three_decimals, rng, "5.2")


def question_4(rng):
    return _from(_s2.multiply_with_signs, rng, "5.2")


def question_5(rng):
    return _from(_s2.divide_by_a_decimal, rng, "5.2")


def question_6(rng):
    return _from(_s3.repeating_decimal_rounded, rng, "5.3")


def question_7(rng):
    return _from(_s3.circumference, rng, "5.3")


def question_8(rng):
    return _from(_s4.multiply_by_a_decimal, rng, "5.4")


def question_9(rng):
    return _from(_s4.two_steps, rng, "5.4")


def question_10(rng):
    return _from(_s5.mean_of_decimals, rng, "5.5")


def question_11(rng):
    return _from(_s5.marble_probability, rng, "5.5")


def question_12(rng):
    return _from(_s6.unit_rate_of_speed, rng, "5.6")


def question_13(rng):
    return _from(_s7.root_of_a_sum, rng, "5.7")


def question_14(rng):
    return _from(_s7.side_of_a_square, rng, "5.7")
