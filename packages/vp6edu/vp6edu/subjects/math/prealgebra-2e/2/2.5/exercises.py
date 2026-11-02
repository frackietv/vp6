"""Exercises for 2.5 Prime Factorization and the Least Common Multiple: factor trees
and ladders, exponents in factorizations, the LCM by listing and with primes, and
problems where things line up again."""

import math

from vp6edu.answers import Exercise, Number

_SMALL = (2, 3, 5, 7)


def _primes(n):
    found, p = [], 2
    while n > 1:
        while n % p == 0:
            found.append(p)
            n //= p
        p += 1
    return found


def _with_exponents(n):
    primes = _primes(n)
    return " \\cdot ".join(f"{p}^{primes.count(p)}" if primes.count(p) > 1 else str(p)
                           for p in sorted(set(primes)))


def _ladder(n):
    steps = []
    for p in _primes(n)[:-1]:
        steps.append(f"${n} \\div {p} = {n // p}$")
        n //= p
    return ", ".join(steps)


def _tex(n):
    return f"{n:,}".replace(",", "{,}")


def _lcm(a, b):
    return a * b // math.gcd(a, b)


def _made(rng, count):
    """A product of count primes drawn from 2, 3, 5 and 7, more 2s and 3s than others."""
    n = 1
    for _ in range(count):
        n *= rng.choice((2, 2, 3, 3, 5, 7))
    return n


def factor_a_number(rng):
    n = _made(rng, rng.randint(3, 4))
    while n < 12:
        n *= 2
    return Exercise(f"Find the prime factorization of ${n}$.", Number(n, form="primes"),
                    hints=["Split it into two factors, then split those that aren't prime.",
                           "Every branch ends in a prime."],
                    solution=f"{_ladder(n)}: ${n} = {_with_exponents(n)}$.",
                    skill="prime factorization")


def factor_a_three_digit_number(rng):
    n = _made(rng, rng.randint(4, 6))
    n = n if n >= 100 else n * rng.choice((5, 7, 11))
    return Exercise(f"Find the prime factorization of ${_tex(n)}$, with exponents.",
                    Number(n, form="primes"),
                    hints=["Divide by the smallest prime that goes in, again and again (a "
                           "ladder).", "Write repeated primes with exponents."],
                    solution=f"{_ladder(n)}: ${n} = {_with_exponents(n)}$.",
                    skill="prime factorization")


def factor_with_a_larger_prime(rng):
    big = rng.choice((11, 13, 17, 19, 23))
    n = big * rng.choice((2, 3, 4, 6, 8, 9, 10, 12))
    return Exercise(f"Find the prime factorization of ${n}$.", Number(n, form="primes"),
                    hints=["Take out the small primes first.",
                           f"What is left at the end may be a larger prime, such as ${big}$."],
                    solution=f"{_ladder(n)}: ${n} = {_with_exponents(n)}$.",
                    skill="prime factorization")


def value_of_a_factorization(rng):
    a, b, c = rng.randint(1, 4), rng.randint(0, 2), rng.randint(0, 1)
    n = 2 ** a * 3 ** b * 5 ** c
    shown = _with_exponents(n)
    return Exercise(f"Which number has the prime factorization ${shown}$?", Number(n),
                    hints=["Work out the powers, then multiply."],
                    solution=f"${shown} = {n}$", skill="prime factorization")


def how_many_twos(rng):
    a = rng.randint(2, 6)
    odd = rng.choice((1, 3, 5, 7, 9, 15))
    n = 2 ** a * odd
    return Exercise(f"How many times does $2$ appear in the prime factorization of ${n}$?",
                    Number(a), hints=["Keep halving until the number is odd."],
                    solution=f"${n} = {_with_exponents(n)}$: ${a}$ twos.",
                    skill="prime factorization")


def lcm_by_listing(rng):
    a, b = rng.sample((2, 3, 4, 5, 6, 8, 9, 10, 12), 2)
    lcm = _lcm(a, b)
    return Exercise(f"Find the least common multiple of ${a}$ and ${b}$.",
                    Number(lcm, mistakes={str(a * b): "That's a common multiple, but is it the "
                                          "least?"} if a * b != lcm else {}),
                    hints=[f"List the multiples of ${max(a, b)}$ and find the first that "
                           f"${min(a, b)}$ divides."],
                    solution=f"Multiples of ${max(a, b)}$: " + ", ".join(
                        f"${max(a, b) * k}$" for k in range(1, lcm // max(a, b) + 1)) +
                    f". The first that ${min(a, b)}$ divides: ${lcm}$.",
                    skill="the LCM by listing")


def lcm_with_primes(rng):
    a, b = _made(rng, rng.randint(2, 4)), _made(rng, rng.randint(2, 4))
    while a == b:
        b *= 3
    lcm = _lcm(a, b)
    return Exercise(f"Find the least common multiple of ${a}$ and ${b}$.",
                    Number(lcm, mistakes={str(a * b): "That's a common multiple, but not the "
                                          "least: don't count shared primes twice."}
                           if a * b != lcm else {}),
                    hints=[f"${a} = {_with_exponents(a)}$ and ${b} = {_with_exponents(b)}$.",
                           "Take each prime the greatest number of times it appears in either."],
                    solution=f"${a} = {_with_exponents(a)}$, ${b} = {_with_exponents(b)}$; "
                             f"LCM $= {_with_exponents(lcm)} = {lcm}$.",
                    skill="the LCM with primes")


def lcm_of_primes_apart(rng):
    a, b = rng.choice(((4, 9), (8, 15), (9, 10), (7, 12), (14, 15), (25, 6), (16, 21)))
    return Exercise(f"Find the least common multiple of ${a}$ and ${b}$.", Number(a * b),
                    hints=["Factor both: do they share any prime?",
                           "With no prime in common, the LCM is the product."],
                    solution=f"${a} = {_with_exponents(a)}$ and ${b} = {_with_exponents(b)}$ "
                             f"share no prime: LCM $= {a} \\cdot {b} = {a * b}$.",
                    skill="the LCM with primes")


def lcm_of_three(rng):
    a, b, c = rng.choice(((2, 3, 4), (3, 4, 6), (4, 6, 9), (2, 5, 6), (6, 8, 12), (4, 5, 10),
                          (3, 5, 9), (6, 10, 15)))
    lcm = _lcm(_lcm(a, b), c)
    return Exercise(f"Find the least common multiple of ${a}$, ${b}$ and ${c}$.", Number(lcm),
                    hints=["Take each prime the most times it appears in any of the three."],
                    solution=f"LCM $= {_with_exponents(lcm)} = {lcm}$.",
                    skill="the LCM with primes")


def buses_meet_again(rng):
    a, b = rng.sample((6, 8, 10, 12, 15, 18, 20), 2)
    lcm = _lcm(a, b)
    return Exercise(f"One bus leaves the station every {a} minutes, another every {b} minutes. "
                    "They both leave at 8:00. After how many minutes do they next leave "
                    "together?", Number(lcm),
                    hints=["They leave together at the multiples of both times: find the least."],
                    solution=f"The LCM of ${a}$ and ${b}$ is ${lcm}$: after {lcm} minutes.",
                    skill="word problems")


def packs_to_match(rng):
    a, b = rng.sample((6, 8, 10, 12, 16), 2)
    lcm = _lcm(a, b)
    return Exercise(f"Rolls come in packs of {a} and sausages in packs of {b}. What is the "
                    "smallest number of each to buy so that there are as many rolls as "
                    "sausages?", Number(lcm),
                    hints=["The number must be a multiple of both pack sizes."],
                    solution=f"The LCM of ${a}$ and ${b}$: ${lcm}$ "
                             f"({lcm // a} packs of rolls, {lcm // b} of sausages).",
                    skill="word problems")
