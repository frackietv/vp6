# Chapter 2 Practice Test: The Language of Algebra

Try the test without looking back at the lessons, then check your answers here. Each question names the section it comes from. The Exercises tab has a new test every time: New Numbers changes each question.

**1.** Is $45 \le 54$ true or false? (2.1)

```answer
Choice("A", ["true", "false"])
```

**2.** Which of these is an equation? (2.1)

```answer
Choice("D", ["7x - 3", "4 · 9", "y + 12", "2n + 5 = 17"])
```

**3.** Simplify $4^3$. (2.1)

```answer
Number(64)
```

**4.** Simplify $40 - 3 \cdot 2^3 \div 4$. (2.1)

```answer
Number(34)
```

**5.** Evaluate $5m + 7$ when $m = 9$. (2.2)

```answer
Number(52)
```

**6.** Evaluate $x^2 - 2x$ when $x = 6$. (2.2)

```answer
Number(24)
```

**7.** Simplify $6a + 11 + 4a - 3 + a$. (2.2)

```answer
Expression("11a + 8", form="simplified")
```

**8.** Translate *the quotient of y and 8, increased by 2*. (2.2)

```answer
Expression("y/8 + 2")
```

**9.** Is $x = 6$ a solution of $7x - 15 = 27$? (2.3)

```answer
Choice("A", ["yes", "no"])
```

**10.** Solve $p + 29 = 74$. (2.3)

```answer
Solutions([45], variable="p")
```

**11.** After a $12$-degree drop, the temperature is $47$ degrees. What was it before? (2.3)

```answer
Number(59)
```

**12.** List the factors of $42$: how many are there? (2.4)

```answer
Number(8)
```

**13.** Find the prime factorization of $300$. (2.5)

```answer
Number(300, form="primes")
```

**14.** Find the LCM of $16$ and $24$. (2.5)

```answer
Number(48)
```

## After the Test

Missed a question? Each one names its section: [2.1](lesson:math/prealgebra-2e/2.1), [2.2](lesson:math/prealgebra-2e/2.2), [2.3](lesson:math/prealgebra-2e/2.3), [2.4](lesson:math/prealgebra-2e/2.4), [2.5](lesson:math/prealgebra-2e/2.5). The [chapter review](lesson:math/prealgebra-2e/2-review) has more of each kind.

## Lab

The lab is a number toolbox to check your work after the test (not during it!). **Run the lab** (F5), type a number and see its factors, whether it is prime and its prime factorization; type a second number for their least common multiple.

Then change the program:

1. Find `describe` in `Form1` and add the divisibility tests: which of $2$, $3$, $5$, $6$ and $10$ divide the number.
2. Add the greatest common factor of the two numbers under their LCM.

---

Adapted from "Chapter 2: Practice Test" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/2-practice-test>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
