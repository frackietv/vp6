"""Exercises for 10.1 Add and Subtract Polynomials: classifying, degrees, like
monomials, adding and subtracting polynomials, and evaluating them. Polynomials are
lists of coefficients, highest degree first."""

from vp6edu.answers import Choice, Exercise, Expression, Number


def _poly(coefficients, letter="x"):
    """A polynomial in standard form as text: [3, -5, 2] is 3x^2 - 5x + 2."""
    degree = len(coefficients) - 1
    parts = []
    for i, c in enumerate(coefficients):
        if not c:
            continue
        power = degree - i
        body = "" if power == 0 else letter if power == 1 else f"{letter}^{power}"
        size = str(abs(c)) if abs(c) != 1 or not body else ""
        sign = "-" if c < 0 else "+"
        parts.append((sign, size + body))
    if not parts:
        return "0"
    text = ("-" if parts[0][0] == "-" else "") + parts[0][1]
    return text + "".join(f" {sign} {body}" for sign, body in parts[1:])


def _random(rng, degree, low=-9, high=9):
    first = rng.choice([n for n in range(low, high + 1) if n])
    return [first] + [rng.randint(low, high) for _ in range(degree)]


def degree_of(rng):
    degree = rng.randint(1, 6)
    p = _random(rng, degree)
    return Exercise(f"What is the degree of ${_poly(p)}$?", Number(degree),
                    hints=["The highest exponent of its terms."],
                    solution=f"The highest power is ${degree}$.", skill="degree")


def degree_of_a_monomial_in_two_letters(rng):
    a, m, n = rng.randint(2, 12), rng.randint(1, 6), rng.randint(1, 6)
    return Exercise(f"What is the degree of the monomial ${a}x^{{{m}}}y^{{{n}}}$?",
                    Number(m + n), hints=["Add the exponents of the variables."],
                    solution=f"${m} + {n} = {m + n}$", skill="degree")


def classify(rng):
    terms = rng.randint(1, 3)
    degree = rng.randint(max(terms - 1, 1), 5)
    powers = [degree] + rng.sample(range(degree), terms - 1)  # (the highest power, and others)
    coefficients = [0] * (degree + 1)
    for power in powers:
        coefficients[degree - power] = rng.choice([n for n in range(-9, 10) if n])
    name = ["monomial", "binomial", "trinomial"][terms - 1]
    return Exercise(f"Is ${_poly(coefficients, 'a')}$ a monomial, a binomial or a trinomial?",
                    Choice("ABC"[terms - 1], ["monomial", "binomial", "trinomial"]),
                    hints=["Count the terms."],
                    solution=f"It has {terms} term{'s' if terms > 1 else ''}: a {name}.",
                    skill="classifying")


def add_like_monomials(rng):
    m = rng.randint(2, 6)
    a, b, c = rng.randint(2, 15), rng.randint(2, 15), rng.randint(1, 9)
    letter = rng.choice("xyn")
    return Exercise(f"Simplify: ${a}{letter}^{m} + {b}{letter}^{m} - {c}{letter}^{m}$",
                    Expression(f"{a + b - c}{letter}^{m}", form="simplified"),
                    hints=["Like terms: combine the coefficients, keep the power."],
                    solution=f"${_poly([a + b - c] + [0] * m, letter)}$", skill="like monomials")


def unlike_terms(rng):
    a, b = rng.randint(2, 9), rng.randint(2, 9)
    return Exercise(f"Can ${a}x^2 + {b}x$ be simplified further?", Choice("B", ["yes", "no"]),
                    hints=["$x^2$ and $x$ aren't like terms."],
                    solution="No: the powers differ, so they aren't like terms.",
                    skill="like monomials")


def add_polynomials(rng):
    p, q = _random(rng, 2), _random(rng, 2)
    total = [a + b for a, b in zip(p, q)]
    return Exercise(f"Add: $({_poly(p)}) + ({_poly(q)})$", Expression(_poly(total), form="simplified"),
                    hints=["Remove the parentheses and combine like terms."],
                    solution=f"${_poly(total)}$", skill="adding")


def subtract_polynomials(rng):
    p, q = _random(rng, 2), _random(rng, 2)
    difference = [a - b for a, b in zip(p, q)]
    wrong = [p[0] - q[0]] + [a + b for a, b in zip(p[1:], q[1:])]
    return Exercise(f"Subtract: $({_poly(p, 'm')}) - ({_poly(q, 'm')})$",
                    Expression(_poly(difference, "m"), form="simplified",
                               mistakes={_poly(wrong, "m"): "Change the sign of every term taken "
                                                            "away, not only the first."}),
                    hints=["Change the sign of every term of the second polynomial.",
                           "Then combine like terms."],
                    solution=f"${_poly(difference, 'm')}$", skill="subtracting")


def subtract_from(rng):
    p, q = _random(rng, 1), _random(rng, 2)
    p = [0] + p
    difference = [b - a for a, b in zip(p, q)]
    return Exercise(f"Subtract ${_poly(p[1:], 'y')}$ from ${_poly(q, 'y')}$.",
                    Expression(_poly(difference, "y"), form="simplified"),
                    hints=[f"*Subtract A from B* is $B - A$: $({_poly(q, 'y')}) - ({_poly(p[1:], 'y')})$."],
                    solution=f"${_poly(difference, 'y')}$", skill="subtracting")


def evaluate(rng):
    p = _random(rng, 2, -6, 6)
    x = rng.randint(-4, 4)
    value = p[0] * x * x + p[1] * x + p[2]
    return Exercise(f"Evaluate ${_poly(p)}$ when $x = {x}$.", Number(value),
                    hints=[f"Put $({x})$ in for every $x$; square first."],
                    solution=f"${p[0]}({x})^2 + ({p[1]})({x}) + ({p[2]}) = {value}$",
                    skill="evaluating")


def height_of_a_ball(rng):
    speed = rng.choice([32, 48, 64, 80, 96])
    t = rng.choice([1, 2, 0.5, 1.5])
    height = -16 * t * t + speed * t
    return Exercise(f"A ball's height after $t$ seconds is $-16t^2 + {speed}t$ feet. How high is it "
                    f"after {t:g} seconds, in feet?", Number(f"{height:g}"),
                    hints=[f"Put ${t:g}$ in for $t$."],
                    solution=f"$-16({t:g})^2 + {speed}({t:g}) = {height:g}$ feet.",
                    skill="evaluating")
