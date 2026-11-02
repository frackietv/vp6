"""Exercises for the Chapter 10 practice test: one question of each kind the chapter
taught, from the sections' exercises.py (loaded from the folders beside this one)."""

from pathlib import Path

from vp6edu.answers import load_exercises

_CHAPTER = Path(__file__).resolve().parent.parent
_s1, _s2, _s3, _s4, _s5, _s6 = (load_exercises(_CHAPTER / section / "exercises.py")
                                for section in ("10.1", "10.2", "10.3", "10.4", "10.5", "10.6"))


def _from(maker, rng, section):
    exercise = maker(rng)
    exercise.skill = f"{exercise.skill or maker.__name__.replace('_', ' ')} ({section})"
    return exercise


def question_1(rng):
    return _from(_s1.degree_of, rng, "10.1")


def question_2(rng):
    return _from(_s1.add_polynomials, rng, "10.1")


def question_3(rng):
    return _from(_s2.product_property, rng, "10.2")


def question_4(rng):
    return _from(_s2.product_to_a_power, rng, "10.2")


def question_5(rng):
    return _from(_s3.monomial_times_a_trinomial, rng, "10.3")


def question_6(rng):
    return _from(_s3.binomials_with_coefficients, rng, "10.3")


def question_7(rng):
    return _from(_s4.two_letters, rng, "10.4")


def question_8(rng):
    return _from(_s4.larger_below, rng, "10.4")


def question_9(rng):
    return _from(_s5.negative_exponent, rng, "10.5")


def question_10(rng):
    return _from(_s5.scientific_to_decimal, rng, "10.5")


def question_11(rng):
    return _from(_s5.multiply_in_scientific, rng, "10.5")


def question_12(rng):
    return _from(_s6.factor_with_a_variable_gcf, rng, "10.6")
