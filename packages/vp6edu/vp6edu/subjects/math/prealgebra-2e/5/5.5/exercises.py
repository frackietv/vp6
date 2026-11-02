"""Exercises for 5.5 Averages and Probability: the mean (and a missing value), the
median (odd and even counts), the mode, and probabilities."""

from fractions import Fraction

from vp6edu.answers import Exercise, Number


def _text(q):
    places = 0
    while (q * 10 ** places).denominator != 1 and places < 6:
        places += 1
    scaled = abs(q) * 10 ** places
    whole, part = divmod(int(scaled), 10 ** places)
    return ("-" if q < 0 else "") + f"{whole}" + (f".{part:0{places}d}" if places else "")


def _f(q):
    return str(q.numerator) if q.denominator == 1 else \
        f"\\frac{{{q.numerator}}}{{{q.denominator}}}"


def _list(values):
    return ", ".join(f"${_text(Fraction(v))}$" for v in values)


def mean_of_whole_numbers(rng):
    count = rng.randint(4, 7)
    mean = rng.randint(50, 95)
    values = [mean + rng.randint(-15, 15) for _ in range(count - 1)]
    values.append(mean * count - sum(values))  # (so the mean comes out whole)
    rng.shuffle(values)
    return Exercise(f"Find the mean of {_list(values)}.", Number(mean),
                    hints=["Add them, then divide by how many there are."],
                    solution=f"$\\frac{{{sum(values)}}}{{{count}}} = {mean}$", skill="the mean")


def mean_of_decimals(rng):
    count = rng.choice([4, 5])
    values = [Fraction(rng.randint(10, 99), 10) for _ in range(count)]
    mean = sum(values) / count
    return Exercise(f"Find the mean of {_list(values)}.", Number(mean, form="decimal"),
                    hints=["Add with the points lined up, then divide."],
                    solution=f"$\\frac{{{_text(sum(values))}}}{{{count}}} = {_text(mean)}$",
                    skill="the mean")


def missing_score(rng):
    scores = [rng.randint(70, 95) for _ in range(3)]
    goal = rng.randint(80, 88)
    needed = 4 * goal - sum(scores)
    return Exercise(f"Jo's first three test scores are {_list(scores)}. What must the fourth be "
                    f"for a mean of {goal}?", Number(needed),
                    hints=[f"The four scores must add up to $4 \\cdot {goal} = {4 * goal}$."],
                    solution=f"${4 * goal} - {sum(scores)} = {needed}$", skill="the mean")


def median_of_an_odd_count(rng):
    values = rng.sample(range(10, 99), rng.choice([5, 7]))
    median = sorted(values)[len(values) // 2]
    return Exercise(f"Find the median of {_list(values)}.", Number(median),
                    hints=["Put them in order first.", "The median is the one in the middle."],
                    solution=f"In order: {_list(sorted(values))}: the median is ${median}$.",
                    skill="the median")


def median_of_an_even_count(rng):
    values = rng.sample(range(10, 99), rng.choice([4, 6]))
    ordered = sorted(values)
    middle = ordered[len(values) // 2 - 1:len(values) // 2 + 1]
    median = Fraction(sum(middle), 2)
    return Exercise(f"Find the median of {_list(values)}.", Number(median, form="decimal"),
                    hints=["Put them in order: there are two in the middle.",
                           "The median is the mean of the middle two."],
                    solution=f"In order: {_list(ordered)}: $\\frac{{{middle[0]} + {middle[1]}}}{{2}}"
                             f" = {_text(median)}$", skill="the median")


def median_or_mean(rng):
    values = sorted(rng.sample(range(20, 40), 4)) + [rng.randint(150, 300)]
    mean, median = Fraction(sum(values), len(values)), values[2]
    rng.shuffle(values)
    return Exercise(f"Find the median of {_list(values)}. (Compare it with the mean, "
                    f"${_text(mean)}$.)", Number(median, mistakes={_text(mean): "That's the "
                                                                   "mean, pulled up by the large "
                                                                   "value."}),
                    hints=["In order, the middle one of five is the third."],
                    solution=f"The median is ${median}$; the one large value pulls the mean up to "
                             f"${_text(mean)}$.", skill="the median")


def the_mode(rng):
    mode = rng.randint(1, 9)
    others = rng.sample([n for n in range(1, 10) if n != mode], 4)
    values = [mode] * 3 + others + [others[0]]
    rng.shuffle(values)
    return Exercise(f"Find the mode of {_list(values)}.", Number(mode),
                    hints=["Which value appears most often?"],
                    solution=f"${mode}$ appears three times.", skill="the mode")


def marble_probability(rng):
    red, blue, green = rng.randint(1, 8), rng.randint(1, 8), rng.randint(1, 8)
    colour, count = rng.choice([("red", red), ("blue", blue), ("green", green)])
    total = red + blue + green
    return Exercise(f"A bag holds {red} red, {blue} blue and {green} green marbles. One is picked "
                    f"without looking. What is the probability that it is {colour}? (A fraction.)",
                    Number(Fraction(count, total), form="simplest"),
                    hints=[f"{count} of the {total} marbles are {colour}."],
                    solution=f"$\\frac{{{count}}}{{{total}}}$" + (
                        f" $= \\frac{{{Fraction(count, total).numerator}}}"
                        f"{{{Fraction(count, total).denominator}}}$"
                        if Fraction(count, total).denominator != total else ""),
                    skill="probability")


def die_probability(rng):
    kind, faces = rng.choice([("an even number", (2, 4, 6)), ("a number less than 3", (1, 2)),
                              ("a 5", (5,)), ("a number greater than 2", (3, 4, 5, 6)),
                              ("a prime number", (2, 3, 5)), ("a 7", ())])
    return Exercise(f"A fair die is rolled. What is the probability of {kind}? (A fraction, or "
                    "0.)", Number(Fraction(len(faces), 6), form="simplest"),
                    hints=["A die has 6 equally likely faces: count the ones in the event."],
                    solution=f"{len(faces)} of the 6 faces: ${_f(Fraction(len(faces), 6))}$.",
                    skill="probability")


def spinner_not(rng):
    sections = rng.choice([4, 5, 8, 10, 20])
    coloured = rng.randint(1, sections - 1)
    return Exercise(f"A spinner has {sections} equal sections, {coloured} of them blue. What is "
                    "the probability of *not* landing on blue, as a decimal?",
                    Number(Fraction(sections - coloured, sections), form="decimal"),
                    hints=[f"{sections - coloured} of the {sections} sections aren't blue."],
                    solution=f"$\\frac{{{sections - coloured}}}{{{sections}}} = "
                             f"{_text(Fraction(sections - coloured, sections))}$",
                    skill="probability")
