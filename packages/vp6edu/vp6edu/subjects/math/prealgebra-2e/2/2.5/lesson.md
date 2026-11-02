# 2.5 Prime Factorization and the Least Common Multiple

## Learning Objectives

- Find the prime factorization of a composite number, with a factor tree or a ladder.
- Find the least common multiple of two numbers by listing multiples.
- Find the least common multiple with prime factors.

## Be Prepared

**1.** Is $57$ prime or composite?

```answer
Choice("B", ["prime", "composite"])
```

**2.** Simplify $2^3 \cdot 3^2$.

```answer
Number(72)
```

If you missed the first, go back to [2.4 Find Multiples and Factors](lesson:math/prealgebra-2e/2.4); the second, [2.1 Use the Language of Algebra](lesson:math/prealgebra-2e/2.1).

## Prime Factorization

Every composite number is a product of primes, in only one way (apart from the order). That product is its **prime factorization**: $60 = 2 \cdot 2 \cdot 3 \cdot 5 = 2^2 \cdot 3 \cdot 5$.

**The factor tree.** Write the number; split it into any two factors; split each factor that isn't prime again, until every branch ends in a prime. The primes at the ends of the branches, multiplied, are the factorization.

**Example 1.** Find the prime factorization of $84$.

*Solution.* $84 = 4 \cdot 21$, $4 = 2 \cdot 2$, $21 = 3 \cdot 7$. So $84 = 2 \cdot 2 \cdot 3 \cdot 7 = 2^2 \cdot 3 \cdot 7$.

Splitting $84$ as $2 \cdot 42$ or $6 \cdot 14$ instead ends at the same primes.

**The ladder.** Divide by the smallest prime that goes into the number, then the quotient by the smallest prime that goes into it, and so on, until the quotient is prime:

$$252 \div 2 = 126, \quad 126 \div 2 = 63, \quad 63 \div 3 = 21, \quad 21 \div 3 = 7$$

so $252 = 2^2 \cdot 3^2 \cdot 7$.

**Try it.** Find the prime factorization of $90$, with exponents for repeated primes.

```answer
Number(90, form="primes")
```

**Try it.** Find the prime factorization of $200$.

```answer
Number(200, form="primes")
```

## The Least Common Multiple by Listing

A **common multiple** of two numbers is a multiple of both; the smallest is their **least common multiple**, the **LCM**. One way to find it is to list multiples of each until one turns up in both lists.

**Example 2.** Find the LCM of $6$ and $8$.

*Solution.* Multiples of $6$: $6, 12, 18, 24, 30, \ldots$ Multiples of $8$: $8, 16, 24, \ldots$ The first in both is $24$.

**Try it.** Find the LCM of $10$ and $15$.

```answer
Number(30)
```

## The Least Common Multiple with Prime Factors

For bigger numbers, listing takes a long time. Instead, write each prime factorization, and take every prime the greatest number of times it appears in either:

**Example 3.** Find the LCM of $24$ and $36$.

*Solution.* $24 = 2^3 \cdot 3$ and $36 = 2^2 \cdot 3^2$. The most $2$s is three, the most $3$s two: LCM $= 2^3 \cdot 3^2 = 72$.

**Example 4.** Find the LCM of $45$ and $28$.

*Solution.* $45 = 3^2 \cdot 5$ and $28 = 2^2 \cdot 7$: they share no prime, so the LCM is $2^2 \cdot 3^2 \cdot 5 \cdot 7 = 1{,}260$, their product.

**Try it.** Find the LCM of $18$ and $30$.

```answer
Number(90)
```

## Key Concepts

- A **prime factorization** writes a number as a product of primes: a factor tree or a ladder finds it.
- The **LCM** is the smallest number that is a multiple of each.
- **LCM by primes:** each prime, as many times as it appears in the number that has the most of it.

## Key Terms

**prime factorization**: a number written as a product of primes. **least common multiple (LCM)**: the smallest number that is a multiple of each of two or more numbers.

## Lab

The lab draws factor trees. **Run the lab** (F5), type a number and press **Tree**: the number splits into two factors, and each composite factor splits again until every branch ends in a prime (drawn green). The prime factorization is written underneath. Type a second number and **LCM** lines up the two factorizations, taking each prime as many times as the number with more of it has.

Then change the program:

1. Find `split` in `Form1`: it splits a number into its smallest prime and the rest, so the tree leans to one side. Make it split into the two factors closest to each other instead ($84 = 7 \cdot 12$): does the factorization change?
2. Add a **GCF** button for the *greatest common factor*: each prime the smaller number of times it appears in both.

---

Adapted from "2.5 Prime Factorization and the Least Common Multiple" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/2-5-prime-factorization-and-the-least-common-multiple>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
