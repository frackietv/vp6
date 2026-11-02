# 10.1 Add and Subtract Polynomials

## Learning Objectives

- Identify polynomials, monomials, binomials and trinomials.
- Determine the degree of a polynomial.
- Add and subtract monomials.
- Add and subtract polynomials.
- Evaluate a polynomial for a given value.

## Be Prepared

**1.** Simplify $8x + 3x - 5x$.

```answer
Expression("6x", form="simplified")
```

**2.** Simplify $-(4y - 7)$.

```answer
Expression("-4y + 7", form="expanded")
```

**3.** Evaluate $3a^2 - 2a$ when $a = -2$.

```answer
Number(16)
```

If you missed the first, go back to [2.2 Evaluate, Simplify, and Translate Expressions](lesson:math/prealgebra-2e/2.2); the second, [7.3 Distributive Property](lesson:math/prealgebra-2e/7.3); the third, [3.4 Multiply and Divide Integers](lesson:math/prealgebra-2e/3.4).

This lesson follows [9.7 Solve a Formula for a Specific Variable](lesson:math/prealgebra-2e/9.7) on the learning path.

## Polynomials

A **monomial** is a term of the form $ax^m$: a number times a variable to a whole-number power ($7x^3$, $-2y$, $5$). A **polynomial** is a monomial or a sum of monomials. One with two terms is a **binomial** ($x + 4$), with three a **trinomial** ($x^2 - 3x + 2$).

The **degree of a term** is its exponent (the sum of the exponents, with several variables: $4x^2y^3$ has degree $5$); a constant has degree $0$. The **degree of a polynomial** is that of its highest-degree term. A polynomial is in **standard form** with its terms in descending order of degree.

**Example 1.** Classify $5y^3 - 2y + 9$ and find its degree.

*Solution.* Three terms: a trinomial. Its highest power is $3$: degree $3$.

**Try it.** What is the degree of $6x^4 - 3x^2 + x - 8$?

```answer
Number(4)
```

**Try it.** Is $12a^2b$ a monomial, a binomial or a trinomial?

```answer
Choice("A", ["monomial", "binomial", "trinomial"])
```

## Adding and Subtracting Monomials

Like terms (same variables, same exponents) add by their coefficients: $4x^2 + 9x^2 = 13x^2$. Unlike terms stay apart: $4x^2 + 9x$ can't be simplified.

## Adding and Subtracting Polynomials

To **add**, remove the parentheses and combine like terms. To **subtract**, change the sign of every term of the polynomial taken away (distribute $-1$), then combine.

**Example 2.** Add $(3x^2 - 5x + 2) + (x^2 + 7x - 9)$.

*Solution.* $3x^2 + x^2 - 5x + 7x + 2 - 9 = 4x^2 + 2x - 7$.

**Example 3.** Subtract $(6y^2 + 2y - 1) - (2y^2 - 4y + 5)$.

*Solution.* $6y^2 + 2y - 1 - 2y^2 + 4y - 5 = 4y^2 + 6y - 6$.

**Try it.** Add $(5n^2 - 3n + 4) + (-2n^2 + 8n - 1)$.

```answer
Expression("3n^2 + 5n + 3", form="standard")
```

**Try it.** Subtract $(7m^2 - m + 3) - (4m^2 + 5m - 2)$.

```answer
Expression("3m^2 - 6m + 5", form="standard", mistakes={"3m^2 + 4m + 1": "Change the sign of every term taken away, not only the first."})
```

## Evaluating a Polynomial

Put the value in for the variable and use the order of operations.

**Example 4.** Evaluate $2x^2 - 3x + 4$ when $x = -3$.

*Solution.* $2(9) - 3(-3) + 4 = 18 + 9 + 4 = 31$.

**Try it.** A ball's height after $t$ seconds is $-16t^2 + 64t$ feet. How high is it after $1.5$ seconds?

```answer
Number(60)
```

## Key Concepts

- A **polynomial** is a sum of monomials; with two terms a **binomial**, three a **trinomial**.
- Its **degree** is the highest degree of its terms.
- **Add:** combine like terms. **Subtract:** change every sign of the second, then combine.

## Key Terms

**monomial**: a term $ax^m$, with $m$ a whole number. **polynomial**: a monomial or a sum of monomials. **degree**: the highest exponent. **standard form**: terms in descending order of degree.

## Lab

The lab adds and subtracts polynomials in columns. **Run the lab** (F5) and type two polynomials such as `3x^2 - 5x + 2` and `x^2 + 7x - 9`: they are lined up with like terms in the same column, one degree per column, and added or subtracted column by column. Below, both and the result are graphed, and evaluated at the $x$ on the slider.

Then change the program:

1. Find `terms_of` in `Form1` and make it say the polynomial's degree and whether it is a monomial, binomial or trinomial.
2. Add a third polynomial row to the sum.

---

Adapted from "10.1 Add and Subtract Polynomials" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/10-1-add-and-subtract-polynomials>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
