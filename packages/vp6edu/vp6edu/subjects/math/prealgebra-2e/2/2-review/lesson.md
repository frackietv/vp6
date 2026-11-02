# Chapter 2 Review: The Language of Algebra

This review goes over the chapter a section at a time, then mixes them in problems. Each part links back to its lesson: if a Try It goes wrong, read that lesson again before going on. The Exercises tab has a mixture from every section.

## 2.1 Use the Language of Algebra

Symbols, expressions and equations, exponents and the order of operations: [2.1 Use the Language of Algebra](lesson:math/prealgebra-2e/2.1).

**1.** Is $38 > 83$ true or false?

```answer
Choice("B", ["true", "false"])
```

**2.** Simplify $2^5$.

```answer
Number(32)
```

**3.** Simplify $6 + 3[14 - (2 + 5)]$.

```answer
Number(27)
```

## 2.2 Evaluate, Simplify, and Translate Expressions

Evaluating, like terms and translating phrases: [2.2 Evaluate, Simplify, and Translate Expressions](lesson:math/prealgebra-2e/2.2).

**4.** Evaluate $3x^2 - 5$ when $x = 4$.

```answer
Number(43)
```

**5.** Simplify $8y + 3 + 5y + 9$.

```answer
Expression("13y + 12", form="simplified")
```

**6.** Translate *9 less than the product of 4 and n*.

```answer
Expression("4n - 9")
```

## 2.3 Solving Equations Using the Subtraction and Addition Properties of Equality

Checking solutions and solving with addition and subtraction: [2.3 Solving Equations Using the Subtraction and Addition Properties of Equality](lesson:math/prealgebra-2e/2.3).

**7.** Solve $x + 47 = 106$.

```answer
Solutions([59])
```

**8.** Solve $y - 18 = 35$.

```answer
Solutions([53], variable="y")
```

## 2.4 Find Multiples and Factors

Multiples, divisibility, factors and primes: [2.4 Find Multiples and Factors](lesson:math/prealgebra-2e/2.4).

**9.** Which of these numbers divide $4{,}380$? Check every one that does.

```answer
Choice(["A", "B", "C", "D", "E"], ["2", "3", "5", "6", "10"])
```

**10.** Is $119$ prime or composite?

```answer
Choice("B", ["prime", "composite"])
```

## 2.5 Prime Factorization and the Least Common Multiple

Factor trees and the LCM: [2.5 Prime Factorization and the Least Common Multiple](lesson:math/prealgebra-2e/2.5).

**11.** Find the prime factorization of $168$.

```answer
Number(168, form="primes")
```

**12.** Find the LCM of $12$ and $20$.

```answer
Number(60)
```

## Mixed Problems

**Example.** Ama's age is $7$ more than twice her nephew's. Her nephew is $16$. How old is Ama?

*Solution.* Twice $16$ is $32$; $7$ more is $32 + 7 = 39$. Ama is $39$.

**13.** Translate into an equation and solve: *the sum of n and 26 is the LCM of 8 and 10*.

```answer
Solutions([14], variable="n")
```

**14.** Evaluate $2a + 3b$ when $a$ is the smallest prime greater than $10$ and $b = 2^3$.

```answer
Number(46)
```

## Lab

The lab is a game, Solve It: one minute of equations to solve, expressions to evaluate, powers and orders of operations, with your best score kept from game to game. **Run the lab** (F5), press **Start** and type each answer, then Enter. An equation's answer is the number $x$ stands for.

Then change the program:

1. Find `new_question` in `Form1`. Add a kind of question: the LCM of two numbers.
2. Count which kind of question you miss most and show it at the end of the game.

---

Adapted from "Chapter 2: Review Exercises" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/2-review-exercises>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
