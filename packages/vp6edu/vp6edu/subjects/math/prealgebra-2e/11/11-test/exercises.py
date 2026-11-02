"""Exercises for the Chapter 11 practice test: one question of each kind the chapter
taught, from the sections' exercises.py (loaded from the folders beside this one)."""

from pathlib import Path

from vp6edu.answers import load_exercises

_CHAPTER = Path(__file__).resolve().parent.parent
_s1, _s2, _s3, _s4 = (load_exercises(_CHAPTER / section / "exercises.py")
                      for section in ("11.1", "11.2", "11.3", "11.4"))


def _from(maker, rng, section):
    exercise = maker(rng)
    exercise.skill = f"{exercise.skill or maker.__name__.replace('_', ' ')} ({section})"
    return exercise


def question_1(rng):
    return _from(_s1.which_quadrant, rng, "11.1")


def question_2(rng):
    return _from(_s1.solution_with_y_zero, rng, "11.1")


def question_3(rng):
    return _from(_s2.on_the_line, rng, "11.2")


def question_4(rng):
    return _from(_s2.value_from_standard_form, rng, "11.2")


def question_5(rng):
    return _from(_s2.horizontal_line, rng, "11.2")


def question_6(rng):
    return _from(_s3.y_intercept, rng, "11.3")


def question_7(rng):
    return _from(_s4.slope_with_negatives, rng, "11.4")


def question_8(rng):
    return _from(_s4.ramp, rng, "11.4")


def question_9(rng):
    return _from(_s4.next_point, rng, "11.4")


def question_10(rng):
    return _from(_s3.graph_with_intercepts, rng, "11.3")
