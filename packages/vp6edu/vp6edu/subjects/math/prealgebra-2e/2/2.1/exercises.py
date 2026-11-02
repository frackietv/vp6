"""Exercises for 2.1 Use the Language of Algebra: variables and constants, the symbols
of equality and inequality, expressions and equations, exponents and the order of
operations."""

from vp6edu.answers import Choice, Exercise, Number


_TEX = {"<": "<", ">": ">", "≠": "\\ne", "≤": "\\le", "≥": "\\ge"}


def _times(base, count):
    return " \\cdot ".join([str(base)] * count)


def variable_or_constant(rng):
    letter = rng.choice("abmnpxyz")
    a, b = rng.randint(2, 9), rng.randint(2, 19)
    options = [letter, str(a), str(b), f"{a}{letter}"]
    return Exercise(f"In the expression ${a}{letter} + {b}$, which is the variable?",
                    Choice("A", options),
                    hints=["A variable is a letter: it stands for a number that can change."],
                    solution=f"${letter}$ is the variable; ${a}$ and ${b}$ are constants.",
                    skill="variables and constants")


def true_or_false(rng):
    a, b = rng.randint(10, 99), rng.randint(10, 99)
    symbol, words, holds = rng.choice([("<", "is less than", a < b), (">", "is greater than", a > b),
                                       ("\\le", "is less than or equal to", a <= b),
                                       ("\\ge", "is greater than or equal to", a >= b),
                                       ("\\ne", "is not equal to", a != b)])
    return Exercise(f"Is ${a} {symbol} {b}$ true or false?",
                    Choice("A" if holds else "B", ["true", "false"]),
                    hints=[f"${symbol}$ means *{words}*.",
                           "The smaller number is further left on the number line."],
                    solution=f"${a}$ {words} ${b}$ is {'true' if holds else 'false'}.",
                    skill="inequality symbols")


def compare_with_a_symbol(rng):
    a = rng.randint(100, 999)
    b = rng.choice([a, a + rng.randint(1, 50), a - rng.randint(1, 50)])
    right = "<" if a < b else ">" if a > b else "="
    return Exercise(f"Which symbol goes between ${a}$ and ${b}$: ${a} \\; \\square \\; {b}$?",
                    Choice("ABC"[("<", ">", "=").index(right)], ["<", ">", "="]),
                    hints=["The point of the symbol < or > is towards the smaller number."],
                    solution=f"${a} {right} {b}$",
                    skill="inequality symbols")


def write_with_symbols(rng):
    a, b = rng.randint(3, 40), rng.randint(3, 40)
    words, right = rng.choice([("is less than", "<"), ("is greater than", ">"),
                               ("is not equal to", "≠"), ("is at most", "≤"),
                               ("is at least", "≥")])
    options = [f"{a} {s} {b}" for s in ("<", ">", "≠", "≤", "≥")]
    return Exercise(f"Write with symbols: *{a} {words} {b}*.",
                    Choice("ABCDE"[("<", ">", "≠", "≤", "≥").index(right)], options),
                    hints=["*At most* means *less than or equal to*; *at least*, *greater than "
                           "or equal to*."],
                    solution=f"${a} {_TEX[right]} {b}$",
                    skill="translating symbols")


def expression_or_equation(rng):
    a, b, letter = rng.randint(2, 12), rng.randint(2, 30), rng.choice("xynab")
    shown, kind = rng.choice([(f"{a}{letter} + {b}", "expression"),
                              (f"{a}{letter} + {b} = {a * 3 + b}", "equation"),
                              (f"{a} \\cdot {b}", "expression"),
                              (f"{a} \\cdot {b} = {a * b}", "equation"),
                              (f"{b} - {letter}", "expression"),
                              (f"{letter} - {a} = {b}", "equation")])
    return Exercise(f"Is ${shown}$ an expression or an equation?",
                    Choice("A" if kind == "expression" else "B", ["an expression", "an equation"]),
                    hints=["An equation has an equal sign; an expression doesn't."],
                    solution=f"${shown}$ is {'an ' + kind}.",
                    skill="expressions and equations")


def write_with_an_exponent(rng):
    base, times = rng.randint(2, 9), rng.randint(3, 6)
    product = _times(base, times)
    options = [f"{base}^{times}", f"{times}^{base}", f"{base} · {times}", str(base * times)]
    order = rng.sample(range(4), 4)
    return Exercise(f"Write ${product}$ in exponential form.",
                    Choice("ABCD"[order.index(0)], [options[i] for i in order]),
                    hints=["The base is the number multiplied; the exponent counts the factors."],
                    solution=f"${times}$ factors of ${base}$: ${base}^{times}$.",
                    skill="exponents")


def simplify_a_power(rng):
    base, exponent = rng.choice([(rng.randint(2, 5), rng.randint(2, 5)),
                                 (rng.randint(6, 12), 2), (rng.randint(6, 10), 3)])
    return Exercise(f"Simplify: ${base}^{exponent}$", Number(base ** exponent,
                    mistakes={str(base * exponent): f"${base}^{exponent}$ isn't ${base} \\cdot "
                              f"{exponent}$: multiply {exponent} factors of {base}."}),
                    hints=[f"${base}^{exponent}$ is {exponent} factors of ${base}$ multiplied."],
                    solution=f"${_times(base, exponent)} = {base ** exponent}$",
                    skill="exponents")


def multiply_before_adding(rng):
    a, b, c = rng.randint(2, 30), rng.randint(2, 9), rng.randint(2, 9)
    return Exercise(f"Simplify: ${a} + {b} \\cdot {c}$",
                    Number(a + b * c, mistakes={str((a + b) * c): "Multiply before you add."}),
                    hints=["Multiplication comes before addition."],
                    solution=f"${a} + {b} \\cdot {c} = {a} + {b * c} = {a + b * c}$",
                    skill="the order of operations")


def left_to_right(rng):
    b, c = rng.randint(2, 6), rng.randint(2, 6)
    a = b * rng.randint(2, 9)
    return Exercise(f"Simplify: ${a} \\div {b} \\cdot {c}$",
                    Number(a // b * c, mistakes={} if a % (b * c) else {
                        str(a // (b * c)): "Multiplication and division go left to right: "
                                           "divide first."}),
                    hints=["Multiplication and division are done as they come, from the left."],
                    solution=f"${a} \\div {b} \\cdot {c} = {a // b} \\cdot {c} = {a // b * c}$",
                    skill="the order of operations")


def parentheses_first(rng):
    a, b, c = rng.randint(2, 15), rng.randint(2, 15), rng.randint(2, 6)
    d = rng.randint(1, (a + b) * c - 1)
    return Exercise(f"Simplify: $({a} + {b}) \\cdot {c} - {d}$",
                    Number((a + b) * c - d, mistakes={str(a + b * c - d): "Work out the "
                                                      "parentheses first."}),
                    hints=["Parentheses first, then multiply, then subtract."],
                    solution=f"$({a} + {b}) \\cdot {c} - {d} = {a + b} \\cdot {c} - {d} = "
                             f"{(a + b) * c} - {d} = {(a + b) * c - d}$",
                    skill="the order of operations")


def with_an_exponent(rng):
    a, b, c = rng.randint(2, 20), rng.randint(2, 6), rng.randint(2, 5)
    return Exercise(f"Simplify: ${a} + {b}^2 \\cdot {c}$",
                    Number(a + b * b * c, mistakes={str((a + b) ** 2 * c): "The exponent "
                                                    f"belongs to {b} alone.",
                                                    str((a + b * b) * c): "Multiply before you "
                                                    "add."}),
                    hints=["Exponents come before multiplication, and that before addition."],
                    solution=f"${a} + {b}^2 \\cdot {c} = {a} + {b * b} \\cdot {c} = "
                             f"{a} + {b * b * c} = {a + b * b * c}$",
                    skill="the order of operations")


def nested_grouping(rng):
    d, e = rng.randint(1, 6), rng.randint(1, 6)
    c = d + e + rng.randint(1, 9)
    a, b = rng.randint(2, 20), rng.randint(2, 5)
    inner = c - (d + e)
    return Exercise(f"Simplify: ${a} + {b}[{c} - ({d} + {e})]$", Number(a + b * inner),
                    hints=["Start with the innermost grouping, the parentheses.",
                           "Then the brackets, then multiply, then add."],
                    solution=f"${a} + {b}[{c} - {d + e}] = {a} + {b}[{inner}] = {a} + "
                             f"{b * inner} = {a + b * inner}$",
                    skill="grouping symbols")


def a_fraction_bar(rng):
    d = rng.randint(2, 6)
    c = d + rng.randint(1, 5)
    q = rng.randint(2, 9)
    total = q * (c - d)
    a = rng.randint(1, total - 1)
    b = total - a
    return Exercise(f"Simplify: $\\frac{{{a} + {b}}}{{{c} - {d}}}$", Number(q),
                    hints=["A fraction bar groups: work out the top and the bottom first.",
                           "Then divide."],
                    solution=f"$\\frac{{{a} + {b}}}{{{c} - {d}}} = \\frac{{{total}}}{{{c - d}}} "
                             f"= {q}$",
                    skill="grouping symbols")
