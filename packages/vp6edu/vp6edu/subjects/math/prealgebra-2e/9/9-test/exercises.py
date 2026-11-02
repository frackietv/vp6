"""Exercises for the Chapter 9 practice test: one question of each kind the chapter
taught, from the sections' exercises.py (loaded from the folders beside this one)."""

from pathlib import Path

from vp6edu.answers import load_exercises

_CHAPTER = Path(__file__).resolve().parent.parent
_s1, _s2, _s3, _s4, _s5, _s6, _s7 = (load_exercises(_CHAPTER / section / "exercises.py")
                                     for section in ("9.1", "9.2", "9.3", "9.4", "9.5", "9.6",
                                                     "9.7"))


def _from(maker, rng, section):
    exercise = maker(rng)
    exercise.skill = f"{exercise.skill or maker.__name__.replace('_', ' ')} ({section})"
    return exercise


def question_1(rng):
    return _from(_s1.difference_of_times_a_number, rng, "9.1")


def question_2(rng):
    return _from(_s1.consecutive_integers, rng, "9.1")


def question_3(rng):
    return _from(_s2.fixed_number_of_coins, rng, "9.2")


def question_4(rng):
    return _from(_s3.complement, rng, "9.3")


def question_5(rng):
    return _from(_s3.ladder, rng, "9.3")


def question_6(rng):
    return _from(_s4.triangle_height, rng, "9.4")


def question_7(rng):
    return _from(_s4.twice_as_long, rng, "9.4")


def question_8(rng):
    return _from(_s5.diameter_from_the_circumference, rng, "9.5")


def question_9(rng):
    return _from(_s6.cube, rng, "9.6")


def question_10(rng):
    return _from(_s6.cone_volume, rng, "9.6")


def question_11(rng):
    return _from(_s7.solve_perimeter, rng, "9.7")


def question_12(rng):
    return _from(_s7.time, rng, "9.7")
