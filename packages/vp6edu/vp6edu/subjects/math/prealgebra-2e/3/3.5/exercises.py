"""Exercises for 3.5 Solve Equations Using Integers; The Division Property of
Equality: checking integer solutions, adding and subtracting, dividing both sides,
translating and solving, and problems in words."""

from vp6edu.answers import Choice, Exercise, Solutions


def _p(n):
    return f"({n})" if n < 0 else str(n)


def _signed(rng, low, high):
    return rng.choice([1, -1]) * rng.randint(low, high)


def is_it_a_solution(rng):
    a, x, b = _signed(rng, 2, 6), _signed(rng, 1, 9), _signed(rng, 1, 15)
    candidate = x + rng.choice([0, 0, 1, -1])
    right = candidate == x
    sign = "+" if b > 0 else "-"
    return Exercise(f"Is ${candidate}$ a solution of ${a}x {sign} {abs(b)} = {a * x + b}$?",
                    Choice("A" if right else "B", ["yes", "no"]),
                    hints=[f"Put ${_p(candidate)}$ in for $x$ and simplify."],
                    solution=f"${a}{_p(candidate)} {sign} {abs(b)} = {a * candidate + b}$: "
                             f"{'yes' if right else 'no'}.", skill="checking solutions")


def subtract_to_solve(rng):
    a, x = rng.randint(2, 30), _signed(rng, 2, 40)
    return Exercise(f"Solve: $y + {a} = {x + a}$", Solutions([x], variable="y"),
                    hints=[f"Subtract ${a}$ from both sides."],
                    solution=f"$y = {x + a} - {a} = {x}$", skill="adding and subtracting")


def add_to_solve(rng):
    a, x = rng.randint(2, 30), _signed(rng, 2, 40)
    return Exercise(f"Solve: $a - {a} = {x - a}$", Solutions([x], variable="a"),
                    hints=[f"Add ${a}$ to both sides."],
                    solution=f"$a = {x - a} + {a} = {x}$", skill="adding and subtracting")


def minus_a_negative(rng):
    a, x = rng.randint(2, 20), _signed(rng, 2, 30)
    return Exercise(f"Solve: $m - (-{a}) = {x + a}$", Solutions([x], variable="m"),
                    hints=[f"Simplify first: $m - (-{a})$ is $m + {a}$."],
                    solution=f"$m + {a} = {x + a}$, so $m = {x}$.", skill="adding and subtracting")


def divide_to_solve(rng):
    a, x = _signed(rng, 2, 12), _signed(rng, 2, 12)
    return Exercise(f"Solve: ${a}x = {a * x}$", Solutions([x], mistakes={f"x = {-x}": f"Divide "
                                                                       f"by {a}, sign and all."}),
                    hints=[f"Divide both sides by ${a}$."],
                    solution=f"$x = \\frac{{{a * x}}}{{{a}}} = {x}$. Check: ${a}{_p(x)} = "
                             f"{a * x}$.", skill="the division property")


def opposite_of_the_variable(rng):
    n = _signed(rng, 2, 60)
    return Exercise(f"Solve: $-y = {n}$", Solutions([-n], variable="y"),
                    hints=["$-y$ is $-1 \\cdot y$: divide both sides by $-1$."],
                    solution=f"$y = {-n}$", skill="the division property")


def simplify_then_divide(rng):
    a, b, x = rng.randint(2, 6), rng.randint(2, 6), _signed(rng, 2, 9)
    return Exercise(f"Solve: ${a}n + {b}n = {(a + b) * x}$", Solutions([x], variable="n"),
                    hints=[f"Combine the like terms: ${a + b}n$.", f"Then divide by ${a + b}$."],
                    solution=f"${a + b}n = {(a + b) * x}$, so $n = {x}$.",
                    skill="simplifying first")


def translate_a_product(rng):
    a, x = -rng.randint(2, 9), _signed(rng, 2, 12)
    return Exercise(f"Translate and solve: *the product of {a} and x is {a * x}*.",
                    Solutions([x]),
                    hints=[f"${a}x = {a * x}$.", f"Divide both sides by ${a}$."],
                    solution=f"${a}x = {a * x}$, so $x = {x}$.", skill="translating and solving")


def translate_more_than(rng):
    a, x = -rng.randint(2, 20), _signed(rng, 2, 20)
    return Exercise(f"Translate and solve: *{a} more than y is {x + a}*.",
                    Solutions([x], variable="y"),
                    hints=[f"$y + {_p(a)} = {x + a}$."],
                    solution=f"$y + {_p(a)} = {x + a}$, so $y = {x + a} - {_p(a)} = {x}$.",
                    skill="translating and solving")


def translate_a_quotient(rng):
    b, x = -rng.randint(2, 9), _signed(rng, 2, 12)
    return Exercise(f"Translate and solve: *{b} times a number is {b * x}*. What is the number?",
                    Solutions([x], variable="n"),
                    hints=[f"Let the number be $n$: ${b}n = {b * x}$."],
                    solution=f"$n = \\frac{{{b * x}}}{{{b}}} = {x}$", skill="translating and solving")


def steady_descent(rng):
    minutes, rate = rng.randint(3, 9), rng.randint(2, 15)
    return Exercise(f"A diver goes down at a steady rate for {minutes} minutes and ends "
                    f"{minutes * rate} feet below the surface. Solve ${minutes}x = "
                    f"{-minutes * rate}$ for the change in depth each minute, $x$.",
                    Solutions([-rate]),
                    hints=[f"Divide both sides by ${minutes}$."],
                    solution=f"$x = {-minutes * rate} \\div {minutes} = {-rate}$ feet a minute.",
                    skill="applications")


def shared_loss(rng):
    people, each = rng.randint(2, 8), rng.randint(5, 40)
    return Exercise(f"{people} partners share a loss of \\${people * each} equally. Solve "
                    f"${people}x = {-people * each}$ for each partner's change in dollars, $x$.",
                    Solutions([-each]),
                    hints=[f"Divide both sides by ${people}$."],
                    solution=f"$x = {-people * each} \\div {people} = {-each}$ dollars.",
                    skill="applications")
