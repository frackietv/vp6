# 10.3 Multiply Polynomials

## Learning Objectives

- Multiply a polynomial by a monomial.
- Multiply a binomial by a binomial.
- Multiply a trinomial by a binomial.

## Be Prepared

**1.** Simplify $-3(6y - 4)$.

```answer
Expression("-18y + 12", form="expanded")
```

**2.** Simplify $x^3 \cdot x^5$.

```answer
Expression("x^8", form="simplified")
```

**3.** Combine like terms: $x^2 + 4x + 7x + 28$.

```answer
Expression("x^2 + 11x + 28", form="simplified")
```

If you missed the first, go back to [7.3 Distributive Property](lesson:math/prealgebra-2e/7.3); the second, [10.2 Use Multiplication Properties of Exponents](lesson:math/prealgebra-2e/10.2); the third, [10.1 Add and Subtract Polynomials](lesson:math/prealgebra-2e/10.1).

## A Polynomial by a Monomial

Distribute the monomial to every term, with the product property for the powers.

**Example 1.** Multiply $4x(2x^2 - 3x + 5)$.

*Solution.* $8x^3 - 12x^2 + 20x$.

**Try it.** Multiply $-2y^2(5y^3 + y - 6)$.

```answer
Expression("-10y^5 - 2y^3 + 12y^2", form="expanded")
```

## A Binomial by a Binomial

Distribute twice: each term of the first binomial times each term of the second, four products in all, then combine like terms.

**Example 2.** Multiply $(x + 4)(x + 7)$.

*Solution.* $x \cdot x + x \cdot 7 + 4 \cdot x + 4 \cdot 7 = x^2 + 7x + 4x + 28 = x^2 + 11x + 28$.

The four products are often remembered as **FOIL**: the **F**irst terms, the **O**uter, the **I**nner, the **L**ast. In $(2y - 3)(y + 5)$: F $2y^2$, O $10y$, I $-3y$, L $-15$: $2y^2 + 7y - 15$.

A **box** (an area model) keeps the four products in order: the first binomial down the side, the second across the top, a product in each cell.

**Try it.** Multiply $(n + 6)(n - 2)$.

```answer
Expression("n^2 + 4n - 12", form="standard", mistakes={"n^2 - 12": "Don't forget the outer and inner products: they give 4n."})
```

**Try it.** Multiply $(3a - 1)(2a - 5)$.

```answer
Expression("6a^2 - 17a + 5", form="standard")
```

## A Trinomial by a Binomial

FOIL is for two binomials only; with more terms, distribute each term of one polynomial to every term of the other.

**Example 3.** Multiply $(x + 2)(x^2 - 3x + 4)$.

*Solution.* $x^3 - 3x^2 + 4x + 2x^2 - 6x + 8 = x^3 - x^2 - 2x + 8$.

**Try it.** Multiply $(y - 1)(y^2 + 2y + 3)$.

```answer
Expression("y^3 + y^2 + y - 3", form="standard")
```

## Key Concepts

- Multiply every term of one polynomial by every term of the other, then combine like terms.
- Two binomials: **FOIL**, First, Outer, Inner, Last.
- A box (area model) lays out the products.

## Lab

The lab multiplies two binomials with a box. **Run the lab** (F5) and set $(ax + b)(cx + d)$ with the sliders: the rectangle is $ax + b$ tall and $cx + d$ wide, cut into four cells, $x^2$ tiles, $x$ bars and unit squares, whose areas are the four products. The like terms (the two $x$ cells) are combined in the answer.

Then change the program:

1. Find `box_products` in `Form1` and let the second polynomial have three terms, $cx^2 + dx + e$: a box of six cells.
2. Draw negative products in red, and let $b$ and $d$ be negative.

---

Adapted from "10.3 Multiply Polynomials" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/10-3-multiply-polynomials>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
