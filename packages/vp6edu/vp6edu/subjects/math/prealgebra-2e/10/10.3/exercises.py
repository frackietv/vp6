"""Exercises for 10.3 Multiply Polynomials: a polynomial by a monomial, two binomials
(FOIL), squares of binomials, and a trinomial by a binomial. Polynomials are lists of
coefficients, highest degree first."""

from vp6edu.answers import Exercise, Expression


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
        parts.append(("-" if c < 0 else "+", size + body))
    if not parts:
        return "0"
    text = ("-" if parts[0][0] == "-" else "") + parts[0][1]
    return text + "".join(f" {sign} {body}" for sign, body in parts[1:])


def _times(p, q):
    result = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            result[i + j] += a * b
    return result


def _nonzero(rng, low, high):
    return rng.choice([n for n in range(low, high + 1) if n])


def monomial_times_a_binomial(rng):
    c, m = _nonzero(rng, -6, 6), rng.randint(1, 3)
    p = [_nonzero(rng, -9, 9), _nonzero(rng, -9, 9)]
    monomial = [c] + [0] * m
    return Exercise(f"Multiply: ${_poly(monomial)}({_poly(p)})$",
                    Expression(_poly(_times(monomial, p)), form="expanded"),
                    hints=["Distribute the monomial to both terms; add the exponents."],
                    solution=f"${_poly(_times(monomial, p))}$", skill="by a monomial")


def monomial_times_a_trinomial(rng):
    c, m = _nonzero(rng, -5, 5), rng.randint(1, 2)
    p = [_nonzero(rng, -6, 6), _nonzero(rng, -6, 6), _nonzero(rng, -9, 9)]
    monomial = [c] + [0] * m
    return Exercise(f"Multiply: ${_poly(monomial, 'y')}({_poly(p, 'y')})$",
                    Expression(_poly(_times(monomial, p), "y"), form="expanded"),
                    hints=["Distribute to all three terms."],
                    solution=f"${_poly(_times(monomial, p), 'y')}$", skill="by a monomial")


def simple_binomials(rng):
    a, b = _nonzero(rng, -9, 9), _nonzero(rng, -9, 9)
    product = _times([1, a], [1, b])
    wrong = [1, 0, a * b]
    return Exercise(f"Multiply: $({_poly([1, a])})({_poly([1, b])})$",
                    Expression(_poly(product), form="expanded",
                               mistakes={_poly(wrong): "Don't forget the outer and inner products."}
                               if a + b else {}),
                    hints=["First, Outer, Inner, Last.", "Then combine the two x terms."],
                    solution=f"$x^2 + {b}x + {a}x + {a * b} = {_poly(product)}$".replace("+ -", "- "),
                    skill="two binomials")


def binomials_with_coefficients(rng):
    p = [rng.randint(2, 5), _nonzero(rng, -7, 7)]
    q = [rng.randint(1, 4), _nonzero(rng, -7, 7)]
    product = _times(p, q)
    return Exercise(f"Multiply: $({_poly(p, 'a')})({_poly(q, 'a')})$",
                    Expression(_poly(product, "a"), form="expanded"),
                    hints=["FOIL: four products.", "Combine the like terms."],
                    solution=f"${_poly(product, 'a')}$", skill="two binomials")


def square_of_a_binomial(rng):
    a = _nonzero(rng, -9, 9)
    product = _times([1, a], [1, a])
    return Exercise(f"Multiply: $({_poly([1, a], 'n')})^2$",
                    Expression(_poly(product, "n"), form="expanded",
                               mistakes={_poly([1, 0, a * a], "n"): "The square of a sum isn't the "
                                                                    "sum of the squares: there is "
                                                                    "a middle term."}),
                    hints=[f"$({_poly([1, a], 'n')})({_poly([1, a], 'n')})$."],
                    solution=f"${_poly(product, 'n')}$", skill="two binomials")


def sum_and_difference(rng):
    a = rng.randint(1, 12)
    return Exercise(f"Multiply: $(x + {a})(x - {a})$", Expression(f"x^2 - {a * a}", form="expanded"),
                    hints=["The outer and inner products cancel."],
                    solution=f"$x^2 - {a}x + {a}x - {a * a} = x^2 - {a * a}$",
                    skill="two binomials")


def binomial_times_a_trinomial(rng):
    p = [1, _nonzero(rng, -5, 5)]
    q = [1, _nonzero(rng, -6, 6), _nonzero(rng, -9, 9)]
    product = _times(p, q)
    return Exercise(f"Multiply: $({_poly(p, 'y')})({_poly(q, 'y')})$",
                    Expression(_poly(product, "y"), form="expanded"),
                    hints=["Distribute each term of the binomial to every term of the trinomial.",
                           "Then combine like terms."],
                    solution=f"${_poly(product, 'y')}$", skill="trinomial by binomial")


def area_of_a_rectangle(rng):
    p, q = [1, rng.randint(1, 9)], [rng.randint(1, 3), rng.randint(1, 9)]
    return Exercise(f"A rectangle is ${_poly(p)}$ long and ${_poly(q)}$ wide. Write its area as a "
                    "polynomial.", Expression(_poly(_times(p, q)), form="expanded"),
                    hints=["Area is length times width."],
                    solution=f"${_poly(_times(p, q))}$", skill="two binomials")


def monomial_with_two_letters(rng):
    c = rng.randint(2, 6)
    a, b = rng.randint(1, 9), rng.randint(1, 9)
    return Exercise(f"Multiply: ${c}x(x + {a}y - {b})$",
                    Expression(f"{c}x^2 + {c * a}xy - {c * b}x", form="expanded"),
                    hints=["Distribute to each term."],
                    solution=f"${c}x^2 + {c * a}xy - {c * b}x$", skill="by a monomial")


def two_binomials_minus(rng):
    a, b = rng.randint(1, 8), rng.randint(1, 8)
    product = _times([2, -a], [1, -b])
    return Exercise(f"Multiply: $(2m - {a})(m - {b})$", Expression(_poly(product, "m"), form="expanded"),
                    hints=["A negative times a negative is positive: the last term."],
                    solution=f"${_poly(product, 'm')}$", skill="two binomials")
