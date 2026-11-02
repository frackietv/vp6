"""Exercises for 7.2 Commutative and Associative Properties: naming the property,
evaluating with easy pairs, and simplifying expressions."""

from fractions import Fraction

from vp6edu.answers import Choice, Exercise, Expression, Number

_PROPERTIES = ["commutative property of addition", "commutative property of multiplication",
               "associative property of addition", "associative property of multiplication"]


def _f(q):
    q = Fraction(q)
    if q.denominator == 1:
        return str(q.numerator)
    return f"{'-' if q < 0 else ''}\\frac{{{abs(q.numerator)}}}{{{q.denominator}}}"


def name_the_property(rng):
    a, b, c = rng.sample(range(2, 30), 3)
    x = rng.choice("xyn")
    kind = rng.randint(0, 3)
    shown = [f"{a} + {x} = {x} + {a}", f"{a} \\cdot {x} = {x} \\cdot {a}",
             f"({a} + {b}) + {c} = {a} + ({b} + {c})",
             f"({a} \\cdot {b}) \\cdot {c} = {a} \\cdot ({b} \\cdot {c})"][kind]
    return Exercise(f"Which property does ${shown}$ show?", Choice("ABCD"[kind], _PROPERTIES),
                    hints=["Commutative: the order changes. Associative: the grouping changes."],
                    solution=f"The {_PROPERTIES[kind]}.", skill="naming the properties")


def does_order_matter(rng):
    a, b = rng.sample(range(2, 20), 2)
    op, commutes = rng.choice([("+", True), ("-", False), ("\\cdot", True), ("\\div", False)])
    return Exercise(f"Is ${a} {op} {b} = {b} {op} {a}$ true for these numbers?",
                    Choice("A" if commutes else "B", ["yes", "no"]),
                    hints=["Addition and multiplication are commutative; subtraction and "
                           "division aren't."],
                    solution="Yes: the operation is commutative." if commutes else
                    "No: swapping changes the result.", skill="naming the properties")


def add_with_an_easy_pair(rng):
    a = rng.randint(11, 89)
    b = 100 - a
    c = rng.randint(11, 99)
    return Exercise(f"Evaluate: ${a} + {c} + {b}$", Number(a + b + c),
                    hints=[f"Swap: ${a} + {b}$ is easy."],
                    solution=f"${a} + {b} + {c} = 100 + {c} = {a + b + c}$",
                    skill="evaluating")


def multiply_with_an_easy_pair(rng):
    a, b = rng.choice([(25, 4), (5, 20), (50, 2), (125, 8), (4, 25)])
    c = rng.randint(11, 99)
    return Exercise(f"Evaluate: ${a} \\cdot {c} \\cdot {b}$", Number(a * b * c),
                    hints=[f"${a} \\cdot {b}$ first."],
                    solution=f"${a} \\cdot {b} \\cdot {c} = {a * b} \\cdot {c} = "
                             f"{a * b * c:,}$".replace(",", "{,}"), skill="evaluating")


def fractions_that_make_one(rng):
    b = rng.randint(3, 12)
    a = rng.randint(1, b - 1)
    c = Fraction(rng.randint(1, 9), rng.randint(2, 9))
    return Exercise(f"Evaluate: $\\frac{{{a}}}{{{b}}} + {_f(c)} + \\frac{{{b - a}}}{{{b}}}$",
                    Number(1 + c, form="simplest"),
                    hints=[f"$\\frac{{{a}}}{{{b}}} + \\frac{{{b - a}}}{{{b}}} = 1$."],
                    solution=f"$1 + {_f(c)} = {_f(1 + c)}$", skill="evaluating")


def reciprocals_that_make_one(rng):
    p = Fraction(rng.randint(2, 9), rng.randint(2, 9))
    while p == 1:
        p = Fraction(p.numerator + 1, p.denominator)
    n = rng.randint(11, 99)
    return Exercise(f"Evaluate: ${_f(p)} \\cdot {n} \\cdot {_f(1 / p)}$", Number(n),
                    hints=["Two of the factors are reciprocals."],
                    solution=f"${_f(p)} \\cdot {_f(1 / p)} = 1$, so the product is ${n}$.",
                    skill="evaluating")


def decimals_that_make_wholes(rng):
    a = Fraction(rng.randint(101, 899), 100)
    b = (int(a) + 1) - a
    c = rng.randint(5, 40)
    return Exercise(f"Evaluate: ${float(a):g} + {c} + {float(b):g}$", Number(a + b + c),
                    hints=[f"${float(a):g} + {float(b):g}$ makes a whole number."],
                    solution=f"${float(a):g} + {float(b):g} = {a + b}$; plus ${c}$ is "
                             f"${a + b + c}$.", skill="evaluating")


def regroup_a_product(rng):
    a, b = rng.choice([(-24, Fraction(3, 8)), (-36, Fraction(5, 12)), (18, Fraction(-2, 9)),
                       (-15, Fraction(4, 5)), (28, Fraction(-3, 7))])
    c = rng.randint(3, 12)
    return Exercise(f"Simplify: ${a} \\cdot {c} \\cdot {_f(b)}$", Number(a * b * c),
                    hints=[f"${a} \\cdot {_f(b)}$ first: it is an integer."],
                    solution=f"${a} \\cdot {_f(b)} = {a * b}$; times ${c}$ is ${a * b * c}$.",
                    skill="simplifying")


def reorder_like_terms(rng):
    a, b, c, d = rng.randint(2, 12), rng.randint(2, 20), rng.randint(2, 12), rng.randint(2, 20)
    letter = rng.choice("abmn")
    return Exercise(f"Simplify: ${a}{letter} + {b} + {c}{letter} - {d}$",
                    Expression(f"{a + c}{letter} + {b - d}", form="simplified"),
                    hints=["Reorder so the like terms are together."],
                    solution=f"${a}{letter} + {c}{letter} + {b} - {d} = {a + c}{letter} "
                             f"{'+' if b >= d else '-'} {abs(b - d)}$", skill="simplifying")


def regroup_a_sum(rng):
    k = rng.randint(2, 9)
    p = Fraction(rng.randint(1, 4), 5)
    return Exercise(f"Simplify: $\\left({k}m + {_f(p)}\\right) + {_f(1 - p)}$",
                    Expression(f"{k}m + 1", form="simplified"),
                    hints=["Regroup: add the two fractions first."],
                    solution=f"${k}m + \\left({_f(p)} + {_f(1 - p)}\\right) = {k}m + 1$",
                    skill="simplifying")


def regroup_a_variable_product(rng):
    a = rng.randint(2, 9)
    b = Fraction(1, a)
    return Exercise(f"Simplify: ${_f(b)}({a}x)$", Expression("x"),
                    hints=[f"Regroup: $\\left({_f(b)} \\cdot {a}\\right)x$."],
                    solution=f"$\\left({_f(b)} \\cdot {a}\\right)x = 1x = x$", skill="simplifying")
