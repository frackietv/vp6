"""Exercises for 2.3 Solving Equations Using the Subtraction and Addition Properties
of Equality: checking solutions, solving x + a = b and x − a = b, simplifying first,
translating sentences, and problems in words."""

from vp6edu.answers import Choice, Exercise, Number, Solutions


def is_it_a_solution(rng):
    a, x = rng.randint(2, 9), rng.randint(2, 15)
    b = rng.randint(1, 20)
    candidate = x + rng.choice([0, 0, 1, -1, 2])
    right = a * candidate - b == a * x - b
    return Exercise(f"Is ${candidate}$ a solution of ${a}x - {b} = {a * x - b}$?",
                    Choice("A" if right else "B", ["yes", "no"]),
                    hints=[f"Put ${candidate}$ in for $x$ and simplify the left side.",
                           f"Is it equal to ${a * x - b}$?"],
                    solution=f"${a} \\cdot {candidate} - {b} = {a * candidate - b}$, which "
                             f"{'is' if right else 'is not'} ${a * x - b}$: "
                             f"{'yes' if right else 'no'}.", skill="checking solutions")


def which_is_a_solution(rng):
    a, x = rng.randint(5, 40), rng.randint(5, 60)
    options = sorted({x, x + a, abs(x - a) or 1, x + 1} - {x})[:3] + [x]
    rng.shuffle(options)
    return Exercise(f"Which number is a solution of $y + {a} = {x + a}$?",
                    Choice("ABCD"[options.index(x)], [str(n) for n in options]),
                    hints=["Try each one: which makes the two sides equal?"],
                    solution=f"${x} + {a} = {x + a}$: $y = {x}$.", skill="checking solutions")


def subtract_to_solve(rng):
    a, x = rng.randint(5, 60), rng.randint(5, 90)
    letter = rng.choice("xyn")
    return Exercise(f"Solve: ${letter} + {a} = {x + a}$", Solutions([x], variable=letter,
                    mistakes={f"{letter} = {x + 2 * a}": f"{a} is added to {letter}: subtract "
                              f"{a} from both sides."}),
                    hints=[f"Undo the addition: subtract ${a}$ from both sides."],
                    solution=f"${letter} = {x + a} - {a} = {x}$. Check: ${x} + {a} = {x + a}$.",
                    skill="the subtraction property")


def add_to_solve(rng):
    a, x = rng.randint(5, 60), rng.randint(70, 150)
    letter = rng.choice("xym")
    return Exercise(f"Solve: ${letter} - {a} = {x - a}$", Solutions([x], variable=letter,
                    mistakes={f"{letter} = {x - 2 * a}": f"{a} is taken from {letter}: add {a} "
                              f"to both sides."}),
                    hints=[f"Undo the subtraction: add ${a}$ to both sides."],
                    solution=f"${letter} = {x - a} + {a} = {x}$. Check: ${x} - {a} = {x - a}$.",
                    skill="the addition property")


def variable_on_the_right(rng):
    a, x = rng.randint(5, 40), rng.randint(5, 60)
    return Exercise(f"Solve: ${x + a} = n + {a}$", Solutions([x], variable="n"),
                    hints=["The variable can be on either side: the same steps work.",
                           f"Subtract ${a}$ from both sides."],
                    solution=f"${x + a} - {a} = n$, so $n = {x}$.",
                    skill="the subtraction property")


def simplify_first(rng):
    a, b, x = rng.randint(5, 20), rng.randint(1, 4), rng.randint(5, 40)
    b = min(b, a - 1)
    return Exercise(f"Solve: $a + {a} - {b} = {x + a - b}$", Solutions([x], variable="a"),
                    hints=[f"Simplify the left side first: ${a} - {b} = {a - b}$.",
                           f"Then subtract ${a - b}$ from both sides."],
                    solution=f"$a + {a - b} = {x + a - b}$, so $a = {x}$.",
                    skill="simplifying first")


def simplify_the_right_side(rng):
    a, b, c = rng.randint(10, 40), rng.randint(10, 40), rng.randint(5, 30)
    return Exercise(f"Solve: $y - {c} = {a} + {b}$", Solutions([a + b + c], variable="y"),
                    hints=[f"Simplify the right side: ${a} + {b} = {a + b}$.",
                           f"Then add ${c}$ to both sides."],
                    solution=f"$y - {c} = {a + b}$, so $y = {a + b + c}$.",
                    skill="simplifying first")


def translate_and_solve_a_sum(rng):
    a, x = rng.randint(5, 50), rng.randint(5, 60)
    return Exercise(f"Translate into an equation and solve: *the sum of x and {a} is {x + a}*.",
                    Solutions([x]),
                    hints=[f"*The sum of x and {a}* is $x + {a}$; *is* is $=$."],
                    solution=f"$x + {a} = {x + a}$, so $x = {x}$.",
                    skill="translating and solving")


def translate_and_solve_a_difference(rng):
    a, x = rng.randint(5, 30), rng.randint(40, 99)
    phrase = rng.choice([f"{a} less than y is {x - a}", f"y decreased by {a} is {x - a}",
                         f"the difference of y and {a} is {x - a}"])
    return Exercise(f"Translate into an equation and solve: *{phrase}*.",
                    Solutions([x], variable="y"),
                    hints=[f"Each phrase is $y - {a}$; *is* is $=$.",
                           f"Add ${a}$ to both sides."],
                    solution=f"$y - {a} = {x - a}$, so $y = {x}$.",
                    skill="translating and solving")


def money_left(rng):
    spent, left = rng.randint(8, 60), rng.randint(5, 80)
    name = rng.choice(["Ravi", "Ines", "Tomás", "Mei"])
    return Exercise(f"After spending \\${spent}, {name} has \\${left} left. How many dollars "
                    "did they have at first?", Number(spent + left),
                    hints=["Let $d$ be what they had: $d - " + str(spent) + f" = {left}$."],
                    solution=f"$d - {spent} = {left}$, so $d = {spent + left}$: \\${spent + left}.",
                    skill="word problems")


def how_many_before(rng):
    added, now = rng.randint(4, 30), rng.randint(35, 90)
    thing = rng.choice(["students in the hall", "apps on the tablet", "plants in the garden"])
    return Exercise(f"There are {now} {thing} after {added} more were added. How many were "
                    "there before?", Number(now - added),
                    hints=[f"Let $b$ be the number before: $b + {added} = {now}$."],
                    solution=f"$b + {added} = {now}$, so $b = {now - added}$.",
                    skill="word problems")


def temperature_rise(rng):
    rise, now = rng.randint(3, 25), rng.randint(40, 95)
    return Exercise(f"The temperature rose {rise} degrees to {now}°F. What was it before, in "
                    "degrees Fahrenheit?", Number(now - rise),
                    hints=[f"Let $t$ be the temperature before: $t + {rise} = {now}$."],
                    solution=f"$t = {now} - {rise} = {now - rise}$ degrees.",
                    skill="word problems")
