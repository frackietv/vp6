"""Exercises for 2.2 Evaluate, Simplify, and Translate Expressions: evaluating,
coefficients and like terms, combining like terms, and phrases into expressions."""

from vp6edu.answers import Choice, Exercise, Expression, Number


def _term(coefficient, variable):
    return variable if coefficient == 1 else f"{coefficient}{variable}"


def evaluate_a_linear_expression(rng):
    a, b, x = rng.randint(2, 9), rng.randint(1, 20), rng.randint(2, 12)
    letter = rng.choice("xyn")
    return Exercise(f"Evaluate ${a}{letter} + {b}$ when ${letter} = {x}$.", Number(a * x + b),
                    hints=[f"Put ${x}$ in place of ${letter}$: ${a} \\cdot {x} + {b}$.",
                           "Multiply before you add."],
                    solution=f"${a} \\cdot {x} + {b} = {a * x} + {b} = {a * x + b}$",
                    skill="evaluating expressions")


def evaluate_a_difference(rng):
    x, a = rng.randint(3, 12), rng.randint(2, 6)
    b = rng.randint(1, a * x - 1)
    return Exercise(f"Evaluate ${a}m - {b}$ when $m = {x}$.", Number(a * x - b),
                    hints=[f"Replace $m$ by ${x}$, multiply, then subtract."],
                    solution=f"${a} \\cdot {x} - {b} = {a * x} - {b} = {a * x - b}$",
                    skill="evaluating expressions")


def evaluate_with_a_square(rng):
    x, a = rng.randint(2, 9), rng.randint(2, 5)
    return Exercise(f"Evaluate ${a}y^2$ when $y = {x}$.",
                    Number(a * x * x, mistakes={str((a * x) ** 2): f"The exponent belongs to $y$ "
                                                f"alone: square {x}, then multiply by {a}."}),
                    hints=["Exponents before multiplication: square first."],
                    solution=f"${a} \\cdot {x}^2 = {a} \\cdot {x * x} = {a * x * x}$",
                    skill="evaluating expressions")


def evaluate_with_two_terms(rng):
    x, b = rng.randint(2, 8), rng.randint(2, 9)
    return Exercise(f"Evaluate $a^2 + {b}a$ when $a = {x}$.", Number(x * x + b * x),
                    hints=[f"${x}^2 + {b} \\cdot {x}$: the power, then the product, then add."],
                    solution=f"${x}^2 + {b} \\cdot {x} = {x * x} + {b * x} = {x * x + b * x}$",
                    skill="evaluating expressions")


def evaluate_two_variables(rng):
    x, y = rng.randint(2, 12), rng.randint(2, 12)
    a, b = rng.randint(2, 6), rng.randint(2, 6)
    return Exercise(f"Evaluate ${a}x + {b}y$ when $x = {x}$ and $y = {y}$.",
                    Number(a * x + b * y),
                    hints=["Put each value in its own place, multiply, then add."],
                    solution=f"${a} \\cdot {x} + {b} \\cdot {y} = {a * x} + {b * y} = "
                             f"{a * x + b * y}$", skill="evaluating expressions")


def find_a_coefficient(rng):
    a, b, c = rng.randint(2, 12), rng.choice([1, rng.randint(2, 15)]), rng.randint(1, 30)
    asked = rng.choice(["x^2", "x"])
    right = a if asked == "x^2" else b
    return Exercise(f"What is the coefficient of ${asked}$ in ${_term(a, 'x^2')} + "
                    f"{_term(b, 'x')} + {c}$?", Number(right),
                    hints=["The coefficient is the number multiplying the variable part.",
                           "A term like $x$ alone has coefficient $1$."],
                    solution=f"The term with ${asked}$ is ${_term(right, asked)}$: its "
                             f"coefficient is ${right}$.", skill="coefficients")


def pick_like_terms(rng):
    letter = rng.choice("xyab")
    a, b, c, d = (rng.randint(2, 9) for _ in range(4))
    options = [f"{a}{letter} and {b}{letter}", f"{a}{letter} and {b}{letter}^2",
               f"{a}{letter} and {c}", f"{d}{letter}^2 and {d}"]
    order = rng.sample(range(4), 4)
    return Exercise("Which pair are like terms?",
                    Choice("ABCD"[order.index(0)], [options[i] for i in order]),
                    hints=["Like terms have the same variables with the same exponents."],
                    solution=f"${a}{letter}$ and ${b}{letter}$: both are ${letter}$ to the first "
                             "power.", skill="like terms")


def combine_two_like_terms(rng):
    a, b, letter = rng.randint(2, 15), rng.randint(2, 15), rng.choice("xyzn")
    return Exercise(f"Simplify: ${a}{letter} + {b}{letter}$",
                    Expression(f"{a + b}{letter}", form="simplified"),
                    hints=["Add the coefficients and keep the variable."],
                    solution=f"${a}{letter} + {b}{letter} = {a + b}{letter}$",
                    skill="combining like terms")


def combine_terms_and_constants(rng):
    a, b, c, d = rng.randint(2, 12), rng.randint(1, 20), rng.randint(2, 12), rng.randint(1, 20)
    return Exercise(f"Simplify: ${a}x + {b} + {c}x + {d}$",
                    Expression(f"{a + c}x + {b + d}", form="simplified"),
                    hints=["Gather the $x$ terms and the constants.",
                           f"${a}x + {c}x$ and ${b} + {d}$."],
                    solution=f"${a}x + {c}x + {b} + {d} = {a + c}x + {b + d}$",
                    skill="combining like terms")


def combine_squares_and_terms(rng):
    a, b, c, d = (rng.randint(2, 9) for _ in range(4))
    return Exercise(f"Simplify: ${a}y^2 + {b}y + {c}y^2 + {d}y$",
                    Expression(f"{a + c}y^2 + {b + d}y", form="simplified"),
                    hints=["$y^2$ terms with $y^2$ terms, $y$ terms with $y$ terms: they don't "
                           "mix."],
                    solution=f"${a}y^2 + {c}y^2 + {b}y + {d}y = {a + c}y^2 + {b + d}y$",
                    skill="combining like terms")


def translate_a_phrase(rng):
    a = rng.randint(2, 20)
    letter = rng.choice("xyn")
    phrase, expression, wrong = rng.choice([
        (f"{a} more than {letter}", f"{letter} + {a}", None),
        (f"{a} less than {letter}", f"{letter} - {a}", f"{a} - {letter}"),
        (f"the product of {a} and {letter}", f"{a}{letter}", None),
        (f"{letter} decreased by {a}", f"{letter} - {a}", f"{a} - {letter}"),
        (f"the sum of {letter} and {a}", f"{letter} + {a}", None),
        (f"the quotient of {letter} and {a}", f"{letter}/{a}", f"{a}/{letter}")])
    mistakes = {wrong: "Check the order: which is taken from (or divided into) which?"} if wrong \
        else {}
    return Exercise(f"Translate into an algebraic expression: *{phrase}*.",
                    Expression(expression, mistakes=mistakes),
                    hints=["*More than* and *sum* add; *less than*, *decreased by* and "
                           "*difference* subtract; *product* multiplies; *quotient* divides.",
                           f"*{a} less than {letter}* starts from ${letter}$."],
                    solution=f"${expression}$", skill="translating phrases")


def translate_twice_and_more(rng):
    a, b = rng.choice([2, 3]), rng.randint(2, 15)
    word = {2: "twice", 3: "three times"}[a]
    which = rng.choice(["more", "less"])
    expected = f"{a}n + {b}" if which == "more" else f"{a}n - {b}"
    return Exercise(f"Translate: *{b} {which} than {word} n*.",
                    Expression(expected, mistakes={f"{b} - {a}n": "Less than takes the "
                                                   f"{b} away."} if which == "less" else {}),
                    hints=[f"*{word.capitalize()} n* is ${a}n$.",
                           f"*{b} {which} than* it: {'add' if which == 'more' else 'subtract'} "
                           f"${b}$."],
                    solution=f"${expected}$", skill="translating phrases")


def coins_in_a_jar(rng):
    nickels = rng.randint(5, 40)
    return Exercise(f"A jar holds $q$ quarters and {nickels} more dimes than quarters. Write "
                    "an expression for the number of dimes.",
                    Expression(f"q + {nickels}"),
                    hints=[f"*{nickels} more than* the number of quarters."],
                    solution=f"$q + {nickels}$ dimes.", skill="translating word problems")
