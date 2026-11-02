# Chapter 10 Review: Polynomials

This review goes over the chapter a section at a time, then mixes them in problems. Each part links back to its lesson: if a Try It goes wrong, read that lesson again before going on. The Exercises tab has a mixture from every section.

## 10.1 Add and Subtract Polynomials

[10.1 Add and Subtract Polynomials](lesson:math/prealgebra-2e/10.1).

**1.** Subtract $(4x^2 - 3x + 7) - (x^2 + 5x - 2)$.

```answer
Expression("3x^2 - 8x + 9", form="standard")
```

**2.** Evaluate $x^2 - 4x + 1$ when $x = -2$.

```answer
Number(13)
```

## 10.2 Use Multiplication Properties of Exponents

[10.2 Use Multiplication Properties of Exponents](lesson:math/prealgebra-2e/10.2).

**3.** Simplify $(2y^3)^4$.

```answer
Expression("16y^12", form="simplified")
```

**4.** Multiply $(5a^2b)(-3ab^4)$.

```answer
Expression("-15a^3 b^5", form="simplified")
```

## 10.3 Multiply Polynomials

[10.3 Multiply Polynomials](lesson:math/prealgebra-2e/10.3).

**5.** Multiply $(x - 6)(x + 4)$.

```answer
Expression("x^2 - 2x - 24", form="standard")
```

**6.** Multiply $(2m + 3)^2$.

```answer
Expression("4m^2 + 12m + 9", form="standard")
```

## 10.4 Divide Monomials

[10.4 Divide Monomials](lesson:math/prealgebra-2e/10.4).

**7.** Divide $\frac{48k^9}{6k^3}$.

```answer
Expression("8k^6", form="simplified")
```

**8.** Simplify $(9n)^0$.

```answer
Number(1)
```

## 10.5 Integer Exponents and Scientific Notation

[10.5 Integer Exponents and Scientific Notation](lesson:math/prealgebra-2e/10.5).

**9.** Simplify $3^{-3}$.

```answer
Number(Fraction(1, 27), form="simplest")
```

**10.** Write $0.000058$ in scientific notation.

```answer
Number(Fraction("0.000058"), form="scientific")
```

## 10.6 Introduction to Factoring Polynomials

[10.6 Introduction to Factoring Polynomials](lesson:math/prealgebra-2e/10.6).

**11.** Factor $14y^2 + 21y$.

```answer
Expression("7y(2y + 3)", form="factored")
```

## Mixed Problems

**12.** A rectangle is $(x + 5)$ long and $(x + 2)$ wide. A square of side $x$ is cut out of it. Write the area left as a polynomial.

```answer
Expression("7x + 10", form="simplified")
```

**13.** Light travels about $3 \times 10^8$ metres a second. How far does it go in $5 \times 10^2$ seconds, in scientific notation?

```answer
Number(150000000000, form="scientific")
```

## Lab

The lab is a game, Exponent Sprint: one minute of exponent rules (products, powers, quotients, zero and negative exponents), each answered with the exponent of $x$. Your best score is kept. **Run the lab** (F5), press **Start**, and type each exponent, then Enter.

Then change the program:

1. Find `new_question` in `Form1`. Add products to a power, $(x^a y^b)^n$, asking for the exponent of $y$.
2. Show the rule after each answer.

---

Adapted from "Chapter 10: Review Exercises" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/10-review-exercises>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
