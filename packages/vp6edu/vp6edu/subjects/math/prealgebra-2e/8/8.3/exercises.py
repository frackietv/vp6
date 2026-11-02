"""Exercises for 8.3 Solve Equations with Variables and Constants on Both Sides:
constants on both sides, variables on both sides, both, the general strategy with
parentheses, and the special cases."""

from vp6edu.answers import Exercise, Solutions


def _signed(rng, low, high):
    return rng.choice([1, -1]) * rng.randint(low, high)


def _side(k, letter, c):
    """kx + c as text."""
    term = {1: letter, -1: f"-{letter}"}.get(k, f"{k}{letter}") if k else ""
    if not c:
        return term or "0"
    if not term:
        return str(c)
    return f"{term} {'+' if c > 0 else '-'} {abs(c)}"


def constants_on_both_sides(rng):
    a, x, b = _signed(rng, 2, 9), _signed(rng, 1, 10), _signed(rng, 1, 20)
    return Exercise(f"Solve: ${_side(a, 'y', b)} = {a * x + b}$", Solutions([x], variable="y"),
                    hints=["Move the constant first.", f"Then divide by ${a}$."],
                    solution=f"${a}y = {a * x}$, so $y = {x}$.", skill="constants on both sides")


def variables_on_both_sides(rng):
    a, c = rng.randint(2, 12), _signed(rng, 1, 12)
    while a == c:
        c -= 1
    x = _signed(rng, 1, 9)
    d = (a - c) * x
    return Exercise(f"Solve: ${a}n = {_side(c, 'n', d)}$", Solutions([x], variable="n"),
                    hints=[f"Subtract ${c}n$ from both sides." if c > 0 else
                           f"Add ${-c}n$ to both sides."],
                    solution=f"${a - c}n = {d}$, so $n = {x}$.", skill="variables on both sides")


def both_kinds_on_both_sides(rng):
    c = rng.randint(1, 8)
    a = c + rng.randint(1, 6)
    x, b = _signed(rng, 1, 10), _signed(rng, 1, 20)
    d = (a - c) * x + b
    return Exercise(f"Solve: ${_side(a, 'x', b)} = {_side(c, 'x', d)}$", Solutions([x]),
                    hints=[f"Subtract ${c}x$ from both sides.", "Then collect the constants.",
                           f"Then divide by ${a - c}$."],
                    solution=f"${_side(a - c, 'x', b)} = {d}$; ${a - c}x = {d - b}$; $x = {x}$.",
                    skill="variables and constants on both sides")


def larger_coefficient_on_the_right(rng):
    a = rng.randint(1, 6)
    c = a + rng.randint(1, 6)
    x, b = _signed(rng, 1, 10), _signed(rng, 1, 20)
    d = b - (c - a) * x
    return Exercise(f"Solve: ${_side(a, 'y', b)} = {_side(c, 'y', d)}$",
                    Solutions([x], variable="y"),
                    hints=[f"${c}y$ is larger: subtract ${a}y$ from both sides.",
                           "Then collect the constants on the left."],
                    solution=f"${b} = {_side(c - a, 'y', d)}$; ${b - d} = {c - a}y$; $y = {x}$.",
                    skill="variables and constants on both sides")


def with_parentheses(rng):
    a, p = rng.randint(2, 5), _signed(rng, 1, 6)
    c, q = rng.randint(1, a - 1) if a > 2 else 1, _signed(rng, 1, 6)
    x = _signed(rng, 1, 8)
    r = a * (x + p) - c * (x + q)  # (so that a(x + p) = c(x + q) + r)
    left, right = f"{a}(x {'+' if p > 0 else '-'} {abs(p)})", \
        f"{c}(x {'+' if q > 0 else '-'} {abs(q)})" if c > 1 else f"(x {'+' if q > 0 else '-'} {abs(q)})"
    tail = f" {'+' if r >= 0 else '-'} {abs(r)}" if r else ""
    return Exercise(f"Solve: ${left} = {right}{tail}$", Solutions([x]),
                    hints=["Distribute on both sides first.",
                           "Then collect the x terms on the left and the constants on the right."],
                    solution=f"${_side(a, 'x', a * p)} = {_side(c, 'x', c * q + r)}$; "
                             f"${a - c}x = {c * q + r - a * p}$; $x = {x}$.",
                    skill="the general strategy")


def no_solution(rng):
    a, b, c = rng.randint(2, 9), _signed(rng, 1, 15), _signed(rng, 1, 15)
    while b == c:
        c += 1
    return Exercise(f"Solve: ${_side(a, 'k', b)} = {_side(a, 'k', c)}$", Solutions("no solution"),
                    hints=[f"Subtract ${a}k$ from both sides: what is left?"],
                    solution=f"${b} = {c}$ is false: no solution.", skill="special cases")


def every_number(rng):
    a, b = rng.randint(2, 6), _signed(rng, 1, 8)
    return Exercise(f"Solve: ${a}(m {'+' if b > 0 else '-'} {abs(b)}) = {_side(a, 'm', a * b)}$",
                    Solutions("all real numbers"),
                    hints=["Distribute on the left: compare the two sides."],
                    solution=f"${_side(a, 'm', a * b)} = {_side(a, 'm', a * b)}$ is always true: every "
                             "number is a solution.", skill="special cases")


def fractions_on_both_sides(rng):
    a = rng.randint(2, 6)
    x = _signed(rng, 1, 9)
    b = _signed(rng, 1, 9)
    d = a * x + b - x
    return Exercise(f"Solve: ${_side(a, 'p', b)} = {_side(1, 'p', d)}$",
                    Solutions([x], variable="p"),
                    hints=["Subtract $p$ from both sides."],
                    solution=f"${_side(a - 1, 'p', b)} = {d}$; $p = {x}$.",
                    skill="variables and constants on both sides")


def gym_plans(rng):
    fee_a, monthly_a = rng.randint(0, 50), rng.randint(30, 50)
    monthly_b = monthly_a - rng.randint(5, 15)
    months = rng.randint(3, 12)
    fee_b = fee_a + (monthly_a - monthly_b) * months
    return Exercise(f"Gym A costs \\${fee_a} to join and \\${monthly_a} a month; gym B costs "
                    f"\\${fee_b} to join and \\${monthly_b} a month. After how many months do "
                    f"they cost the same? Solve ${monthly_a}m + {fee_a} = {monthly_b}m + {fee_b}$.",
                    Solutions([months], variable="m"),
                    hints=[f"Subtract ${monthly_b}m$ and ${fee_a}$ from both sides."],
                    solution=f"${monthly_a - monthly_b}m = {fee_b - fee_a}$, so $m = {months}$ "
                             "months.", skill="applications")


def two_numbers(rng):
    x = rng.randint(2, 20)
    k = rng.randint(2, 5)
    b = rng.randint(1, 15)
    return Exercise(f"{k} times a number, plus {b}, equals the number plus {(k - 1) * x + b}. "
                    "What is the number?", Solutions([x], variable="n"),
                    hints=[f"${k}n + {b} = n + {(k - 1) * x + b}$."],
                    solution=f"${k - 1}n = {(k - 1) * x}$, so $n = {x}$.",
                    skill="applications")
