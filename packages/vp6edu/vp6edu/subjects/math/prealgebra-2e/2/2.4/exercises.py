"""Exercises for 2.4 Find Multiples and Factors: multiples, the divisibility tests for
2, 3, 5, 6 and 10, all the factors of a number, primes and composites."""

from vp6edu.answers import Choice, Exercise, Number

_PRIMES = [p for p in range(2, 200) if all(p % d for d in range(2, p))]
_TESTS = (2, 3, 5, 6, 10)


def _tex(n):
    return f"{n:,}".replace(",", "{,}")


def _factors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def nth_multiple(rng):
    n, k = rng.randint(3, 15), rng.randint(4, 12)
    return Exercise(f"Counting by ${n}$s from ${n}$, what is the {k}th multiple of ${n}$?",
                    Number(n * k), hints=[f"The {k}th multiple is ${k} \\cdot {n}$."],
                    solution=f"${k} \\cdot {n} = {n * k}$", skill="multiples")


def is_it_a_multiple(rng):
    n = rng.choice([3, 4, 6, 7, 8, 9])
    m = n * rng.randint(4, 15) + rng.choice([0, 0, 1, 2])
    right = m % n == 0
    return Exercise(f"Is ${m}$ a multiple of ${n}$?",
                    Choice("A" if right else "B", ["yes", "no"]),
                    hints=[f"Divide ${m}$ by ${n}$: is there a remainder?"],
                    solution=f"${m} \\div {n} = {m // n}$" + ("" if right else
                             f" R ${m % n}$") + f": {'yes' if right else 'no'}.",
                    skill="multiples")


def divisible_by_three(rng):
    m = rng.randint(100, 9999)
    digits = sum(int(d) for d in str(m))
    right = m % 3 == 0
    return Exercise(f"Is ${_tex(m)}$ divisible by $3$?",
                    Choice("A" if right else "B", ["yes", "no"]),
                    hints=["Add the digits: is the sum divisible by 3?"],
                    solution=f"${' + '.join(str(m))} = {digits}$, which "
                             f"{'is' if right else 'is not'} divisible by $3$.",
                    skill="divisibility tests")


def divisibility_tests(rng):
    m = rng.choice([rng.randint(100, 9999), 30 * rng.randint(4, 300), 5 * rng.randint(21, 1999)])
    right = [letter for letter, d in zip("ABCDE", _TESTS) if m % d == 0]
    return Exercise(f"Which of these numbers divide ${_tex(m)}$? Check every one that does "
                    "(or none).", Choice(right, [str(d) for d in _TESTS]),
                    hints=["2, 5 and 10: look at the last digit. 3: add the digits.",
                           "6: divisible by both 2 and 3."],
                    solution=f"${_tex(m)}$ is divisible by " + (", ".join(
                        f"${d}$" for d in _TESTS if m % d == 0) or "none of them") + ".",
                    skill="divisibility tests")


def all_the_factors(rng):
    n = rng.choice([12, 18, 20, 24, 28, 30, 32, 36, 40, 42, 45, 48, 50, 54, 56, 60, 63, 64,
                    72, 75, 80, 84, 90, 96, 100])
    factors = _factors(n)
    pairs = ", ".join(f"${d} \\cdot {n // d}$" for d in factors if d * d <= n)
    return Exercise(f"How many factors does ${n}$ have?", Number(len(factors)),
                    hints=[f"Divide ${n}$ by $1, 2, 3, \\ldots$ and write down the pairs.",
                           "Stop when the pairs start to repeat; don't forget 1 and the number."],
                    solution=f"The pairs: {pairs}. The factors: "
                             f"${', '.join(map(str, factors))}$: {len(factors)} of them.",
                    skill="factors")


def largest_factor_below(rng):
    n = rng.choice([24, 30, 36, 40, 48, 60, 72, 84, 90])
    factors = _factors(n)
    second = factors[-2]
    return Exercise(f"What is the largest factor of ${n}$ that is less than ${n}$?",
                    Number(second),
                    hints=["The smallest factor after 1 is paired with it."],
                    solution=f"${factors[1]} \\cdot {second} = {n}$: ${second}$.",
                    skill="factors")


def is_it_a_factor(rng):
    n = rng.choice([48, 54, 60, 72, 84, 90, 96, 120, 144])
    d = rng.choice([7, 8, 9, 11, 12, 14, 15, 16, 18])
    right = n % d == 0
    return Exercise(f"Is ${d}$ a factor of ${n}$?", Choice("A" if right else "B", ["yes", "no"]),
                    hints=[f"Does ${d}$ divide ${n}$ with no remainder?"],
                    solution=f"${n} \\div {d} = {n // d}$" + ("" if right else
                             f" R ${n % d}$") + f": {'yes' if right else 'no'}.",
                    skill="factors")


def prime_or_composite(rng):
    n = rng.choice([rng.choice(_PRIMES[10:40]), rng.choice([51, 57, 69, 77, 87, 91, 93, 119,
                                                           121, 133, 143, 161, 169])])
    prime = n in _PRIMES
    divisor = next((p for p in _PRIMES if n % p == 0 and p < n), None)
    return Exercise(f"Is ${n}$ prime or composite?",
                    Choice("A" if prime else "B", ["prime", "composite"]),
                    hints=["Try dividing by the primes 2, 3, 5, 7, 11, 13 in turn.",
                           "If none divides it before the quotient is smaller than the prime, "
                           "it is prime."],
                    solution=f"${n}$ is prime: only $1$ and ${n}$ divide it." if prime else
                    f"${n} = {divisor} \\cdot {n // divisor}$: composite.",
                    skill="primes and composites")


def pick_the_primes(rng):
    chosen = rng.sample(_PRIMES[3:25], 2) + rng.sample([1, 27, 39, 49, 51, 57, 63, 81, 87, 91],
                                                       3)
    rng.shuffle(chosen)
    right = [letter for letter, n in zip("ABCDE", chosen) if n in _PRIMES]
    return Exercise("Which of these numbers are prime? Check every one that is.",
                    Choice(right, [str(n) for n in chosen]),
                    hints=["1 isn't prime.", "Look for a small factor in each: 3? 7?"],
                    solution="Prime: " + ", ".join(f"${n}$" for n in chosen if n in _PRIMES) +
                             ".", skill="primes and composites")


def primes_between(rng):
    low = rng.choice([10, 20, 30, 40, 50, 60, 70, 80])
    found = [p for p in _PRIMES if low < p < low + 10]
    return Exercise(f"How many prime numbers are there between ${low}$ and ${low + 10}$?",
                    Number(len(found)),
                    hints=["Even numbers and numbers ending in 5 aren't prime here.",
                           "Check the rest for 3 and 7."],
                    solution=f"{', '.join(f'${p}$' for p in found)}: {len(found)}.",
                    skill="primes and composites")


def equal_rows(rng):
    n = rng.choice([24, 30, 36, 40, 48])
    rows = [d for d in _factors(n) if 1 < d < n]
    return Exercise(f"${n}$ chairs are set out in equal rows, at least two rows and at least "
                    "two chairs in each. How many different numbers of rows are possible?",
                    Number(len(rows)),
                    hints=["The number of rows must be a factor of the number of chairs.",
                           "Leave out 1 and the number itself."],
                    solution=f"Rows: {', '.join(map(str, rows))}: {len(rows)} ways.",
                    skill="factors")
