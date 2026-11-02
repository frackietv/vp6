# 2.4 Find Multiples and Factors

## Learning Objectives

- Find the multiples of a number.
- Use the divisibility tests for 2, 3, 5, 6 and 10.
- Find all the factors of a number.
- Tell prime numbers from composite numbers.

## Be Prepared

**1.** Multiply $8 \times 7$.

```answer
Number(56)
```

**2.** Divide $96 \div 6$.

```answer
Number(16)
```

If you missed either, go back to [1.4 Multiply Whole Numbers](lesson:math/prealgebra-2e/1.4) or [1.5 Divide Whole Numbers](lesson:math/prealgebra-2e/1.5).

This lesson follows [2.3 Solving Equations Using the Subtraction and Addition Properties of Equality](lesson:math/prealgebra-2e/2.3) on the learning path.

## Multiples

A **multiple** of a number is the number times a counting number: the multiples of $4$ are $4, 8, 12, 16, 20, \ldots$ Counting by fours lands on them.

On a chart of the numbers $1$ to $100$, the multiples of $2$ all end in $0$, $2$, $4$, $6$ or $8$; the multiples of $5$ end in $0$ or $5$; those of $10$ end in $0$. The multiples of $3$ have a secret: the sum of their digits is always a multiple of $3$ ($87$: $8 + 7 = 15$).

**Example 1.** Which of $45$, $72$ and $100$ are multiples of $3$?

*Solution.* Digit sums: $4 + 5 = 9$, $7 + 2 = 9$, $1 + 0 + 0 = 1$. $45$ and $72$ are; $100$ isn't.

## Divisibility

If a number is a multiple of $n$, it is **divisible** by $n$: dividing by $n$ leaves no remainder. The tests:

| Divisible by | when |
|---|---|
| $2$ | the last digit is $0$, $2$, $4$, $6$ or $8$ |
| $3$ | the sum of the digits is divisible by $3$ |
| $5$ | the last digit is $0$ or $5$ |
| $6$ | it is divisible by both $2$ and $3$ |
| $10$ | the last digit is $0$ |

**Example 2.** Is $5{,}832$ divisible by $2$, $3$, $5$, $6$ and $10$?

*Solution.* It ends in $2$: divisible by $2$, not by $5$ or $10$. Its digits add up to $5 + 8 + 3 + 2 = 18$: divisible by $3$. By $2$ and $3$, so by $6$ too.

**Try it.** Which of these numbers divide $1{,}470$? Check every one that does.

```answer
Choice(["A", "B", "C", "D", "E"], ["2", "3", "5", "6", "10"])
```

**Try it.** Which of these numbers divide $2{,}735$? Check every one that does.

```answer
Choice(["C"], ["2", "3", "5", "6", "10"])
```

## Factors

If $a \cdot b = m$, then $a$ and $b$ are **factors** of $m$, and $m$ is a multiple of each. To find *all* the factors of a number, divide it by $1, 2, 3, \ldots$ in turn; each one that divides gives a pair. Stop when the quotient gets smaller than the divisor: the pairs then repeat.

**Example 3.** Find all the factors of $60$.

*Solution.* $1 \cdot 60$, $2 \cdot 30$, $3 \cdot 20$, $4 \cdot 15$, $5 \cdot 12$, $6 \cdot 10$. ($7$, $8$ and $9$ don't divide; at $10$ the pairs repeat.) The factors: $1, 2, 3, 4, 5, 6, 10, 12, 15, 20, 30, 60$.

**Try it.** How many factors has $36$?

```answer
Number(9)
```

## Prime and Composite Numbers

A counting number greater than $1$ whose only factors are $1$ and itself is **prime**: $2, 3, 5, 7, 11, 13, \ldots$ One with other factors too is **composite**: $4, 6, 8, 9, 10, \ldots$ The number $1$ is neither.

To see whether a number is prime, divide it by the primes $2, 3, 5, 7, \ldots$ in turn. If none divides it before the quotient gets smaller than the prime, it is prime.

**Example 4.** Is $91$ prime or composite?

*Solution.* Not by $2$, $3$ or $5$; $91 \div 7 = 13$. So $91 = 7 \cdot 13$: composite.

**Try it.** Is $83$ prime or composite?

```answer
Choice("A", ["prime", "composite"])
```

## Key Concepts

- The **multiples** of $n$ are $n, 2n, 3n, \ldots$; a multiple of $n$ is **divisible** by $n$.
- Divisibility tests: $2$ and $10$ and $5$ by the last digit, $3$ by the sum of the digits, $6$ by $2$ and $3$.
- **Factors** come in pairs that multiply to the number.
- A **prime** has exactly two factors; a **composite** number has more; $1$ is neither.

## Key Terms

**multiple**: a number times a counting number. **divisible**: divided with no remainder. **factor**: a number that divides another exactly. **prime number**: a counting number above 1 whose only factors are 1 and itself. **composite number**: a counting number above 1 that isn't prime.

## Lab

The lab is a hundred chart. **Run the lab** (F5) and pick a number with the slider: its multiples light up. Click any square to see its factors listed in pairs, and whether it is prime. **Sieve** crosses out the multiples of each prime in turn, as the Greek mathematician Eratosthenes did: what is left are the primes.

Then change the program:

1. Find `factor_pairs` in `Form1` and make the chart show how many factors the clicked number has. Which numbers below $100$ have an odd number of factors? (Look at the pairs.)
2. Make the chart go up to $200$: change `SIZE` and the number of rows.

---

Adapted from "2.4 Find Multiples and Factors" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/2-4-find-multiples-and-factors>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
