"""Exercises for 10.6 Introduction to Factoring Polynomials: the GCF of numbers and
of monomials, and factoring the GCF out of binomials and trinomials (a negative one
too)."""

import math

from vp6edu.answers import Exercise, Expression, Number


def _mono(c, letter, p):
    body = "" if p == 0 else letter if p == 1 else f"{letter}^{p}"
    if not body:
        return str(c)
    return ("-" if c == -1 else "" if c == 1 else str(c)) + body


def _tex(c, letter, p):
    body = "" if p == 0 else letter if p == 1 else f"{letter}^{{{p}}}"
    if not body:
        return str(c)
    return ("-" if c == -1 else "" if c == 1 else str(c)) + body


def _sum(terms):
    """Monomial texts with their signs, joined: ['3x', '-5'] is 3x - 5."""
    text = terms[0]
    for term in terms[1:]:
        text += f" - {term[1:]}" if term.startswith("-") else f" + {term}"
    return text


def gcf_of_numbers(rng):
    g = rng.randint(2, 15)
    a, b = rng.sample([n for n in range(2, 10)], 2)
    while math.gcd(a, b) != 1:
        b += 1
    return Exercise(f"Find the greatest common factor of ${g * a}$ and ${g * b}$.", Number(g),
                    hints=["Factor both into primes; multiply the primes they share."],
                    solution=f"${g * a} = {g} \\cdot {a}$ and ${g * b} = {g} \\cdot {b}$: the "
                             f"GCF is ${g}$.", skill="the GCF")


def gcf_of_three(rng):
    g = rng.choice([2, 3, 4, 5, 6, 8])
    parts = rng.sample([1, 2, 3, 5, 7], 3)
    numbers = [g * p for p in parts]
    found = math.gcd(math.gcd(numbers[0], numbers[1]), numbers[2])
    return Exercise(f"Find the greatest common factor of {', '.join(f'${n}$' for n in numbers)}.",
                    Number(found),
                    hints=["The largest number that divides all three."],
                    solution=f"The GCF is ${found}$.", skill="the GCF")


def gcf_of_monomials(rng):
    g = rng.randint(2, 9)
    a, b = rng.sample([1, 2, 3, 4, 5], 2)
    while math.gcd(a, b) != 1:
        b += 1
    m, n = rng.randint(1, 6), rng.randint(1, 6)
    return Exercise(f"Find the GCF of ${_tex(g * a, 'a', m)}$ and ${_tex(g * b, 'a', n)}$.",
                    Expression(_mono(g, "a", min(m, n)), form="simplified"),
                    hints=["The numbers' GCF, and the smaller power of $a$."],
                    solution=f"${_tex(g, 'a', min(m, n))}$", skill="the GCF")


def gcf_of_two_letter_monomials(rng):
    g = rng.randint(2, 8)
    x1, x2, y1, y2 = (rng.randint(1, 5) for _ in range(4))
    a, b = 2, 3
    return Exercise(f"Find the GCF of ${g * a}x^{{{x1}}}y^{{{y1}}}$ and ${g * b}x^{{{x2}}}y^{{{y2}}}$.",
                    Expression(f"{g}x^{min(x1, x2)}y^{min(y1, y2)}", form="simplified"),
                    hints=["The smaller power of each letter."],
                    solution=f"${g}x^{{{min(x1, x2)}}}y^{{{min(y1, y2)}}}$", skill="the GCF")


def factor_a_binomial(rng):
    g = rng.randint(2, 9)
    a, b = rng.randint(1, 9), rng.randint(1, 9)
    while math.gcd(a, b) != 1:
        b += 1
    letter = rng.choice("xym")
    sign = rng.choice(["+", "-"])
    inner = f"{_mono(a, letter, 1)} {sign} {b}"
    return Exercise(f"Factor: ${_tex(g * a, letter, 1)} {sign} {g * b}$",
                    Expression(f"{g}({inner})", form="factored"),
                    hints=[f"The GCF of ${g * a}$ and ${g * b}$ is ${g}$."],
                    solution=f"${g}({inner})$", skill="factoring")


def factor_with_a_variable_gcf(rng):
    g, p = rng.randint(2, 6), rng.randint(1, 3)
    a, b = rng.randint(1, 7), rng.randint(1, 7)
    while math.gcd(a, b) != 1:
        b += 1
    inner = f"{_mono(a, 'a', 1)} - {b}"
    return Exercise(f"Factor: ${_tex(g * a, 'a', p + 1)} - {_tex(g * b, 'a', p)}$",
                    Expression(f"{_mono(g, 'a', p)}({inner})", form="factored"),
                    hints=[f"The GCF is ${_tex(g, 'a', p)}$."],
                    solution=f"${_tex(g, 'a', p)}({_tex(a, 'a', 1)} - {b})$", skill="factoring")


def factor_a_trinomial(rng):
    g = rng.randint(2, 6)
    a, b, c = rng.randint(1, 6), rng.randint(1, 6), rng.randint(1, 9)

    def factors_further(c):  # (a rational root: b² − 4ac a perfect square)
        d = b * b - 4 * a * c
        return d >= 0 and math.isqrt(d) ** 2 == d

    while math.gcd(math.gcd(a, b), c) != 1 or factors_further(c):
        c += 1  # (c large enough makes b² − 4ac negative, so this ends)
    inner = _sum([_mono(a, "x", 2), _mono(-b, "x", 1), _mono(c, "x", 0)])
    whole = _sum([_mono(g * a, "x", 3), _mono(-g * b, "x", 2), _mono(g * c, "x", 1)])
    return Exercise(f"Factor: ${whole}$", Expression(f"{g}x({inner})", form="factored"),
                    hints=[f"Every term has ${g}$ and $x$ in it."],
                    solution=f"${g}x({inner})$", skill="factoring")


def factor_out_a_negative(rng):
    g, a = rng.randint(2, 8), rng.randint(2, 9)
    return Exercise(f"Factor $-{g}n^2 + {g * a}n$, taking out a negative GCF.",
                    Expression(f"-{g}n(n - {a})", form="factored"),
                    hints=[f"The GCF with its sign: $-{g}n$.", "Dividing by a negative changes the "
                           "signs inside."],
                    solution=f"$-{g}n(n - {a})$", skill="factoring")


def check_a_factoring(rng):
    g, a, b = rng.randint(2, 9), rng.randint(2, 9), rng.randint(1, 15)
    return Exercise(f"Multiply out ${g}({a}y + {b})$ to check a factoring.",
                    Expression(f"{g * a}y + {g * b}", form="expanded"),
                    hints=["Distribute."], solution=f"${g * a}y + {g * b}$", skill="checking")


def is_it_completely_factored(rng):
    g, k = rng.randint(2, 5), rng.randint(2, 3)
    a, b = rng.randint(1, 5), rng.randint(1, 5)
    return Exercise(f"Factor ${g * k * a}x + {g * k * b}$ completely (take out the greatest common "
                    "factor).", Expression(f"{g * k * math.gcd(a, b)}({a // math.gcd(a, b)}x + "
                                           f"{b // math.gcd(a, b)})", form="factored"),
                    hints=["Take out the *greatest* common factor: nothing must be left to take "
                           "out of the parentheses."],
                    solution=f"${g * k * math.gcd(a, b)}({_tex(a // math.gcd(a, b), 'x', 1)} + "
                             f"{b // math.gcd(a, b)})$", skill="factoring")
