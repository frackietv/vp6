# 2.2 Evaluate, Simplify, and Translate Expressions

## Learning Objectives

- Evaluate an expression for a value of its variable.
- Find the terms, coefficients and like terms of an expression.
- Simplify an expression by combining like terms.
- Translate word phrases into algebraic expressions.

## Be Prepared

**1.** Simplify $14 + 3 \cdot 5$.

```answer
Number(29)
```

**2.** Simplify $(2 + 4)^2 - 10$.

```answer
Number(26)
```

If you missed either, go back to [2.1 Use the Language of Algebra](lesson:math/prealgebra-2e/2.1).

## Evaluating Expressions

To **evaluate** an expression is to find its value when the variable is a given number: put the number in place of the variable, then simplify with the order of operations.

**Example 1.** Evaluate $3x + 8$ when $x = 6$.

*Solution.* $3 \cdot 6 + 8 = 18 + 8 = 26$.

**Example 2.** Evaluate $2y^2 - y$ when $y = 5$.

*Solution.* $2 \cdot 5^2 - 5 = 2 \cdot 25 - 5 = 50 - 5 = 45$. The exponent belongs to $y$ alone, so square $5$ before multiplying by $2$.

**Try it.** Evaluate $4n - 9$ when $n = 7$.

```answer
Number(19)
```

**Try it.** Evaluate $a^2 + 3a$ when $a = 4$.

```answer
Number(28)
```

## Terms, Coefficients and Like Terms

The parts of an expression that are added are its **terms**: $5x^2 + 3x + 7$ has three terms, $5x^2$, $3x$ and $7$. A term's number in front is its **coefficient**: $5$ in $5x^2$, $3$ in $3x$. A term with no number in front, such as $x$, has coefficient $1$; a term that is just a number is a **constant**.

**Like terms** have the same variables with the same exponents: $4y$ and $9y$ are like terms; $4y$ and $4y^2$ are not; constants are like terms of each other.

**Example 3.** In $6m + 2m^2 - m + 11$, which terms are like terms?

*Solution.* $6m$ and $-m$ (both $m$ to the first power). $2m^2$ and $11$ have no like terms here.

**Try it.** What is the coefficient of $x$ in $8x^2 + x + 3$?

```answer
Number(1)
```

## Simplifying by Combining Like Terms

To **combine** like terms, add their coefficients and keep the variable: $4y + 9y = 13y$, because four $y$'s and nine $y$'s are thirteen $y$'s. Terms that aren't alike stay apart.

**Example 4.** Simplify $7x + 5 + 3x + 2$.

*Solution.* Gather the like terms: $7x + 3x + 5 + 2 = 10x + 7$.

**Example 5.** Simplify $3a^2 + 8a + a^2 + 2a$.

*Solution.* $3a^2 + a^2 + 8a + 2a = 4a^2 + 10a$.

**Try it.** Simplify $9n + 4 + 2n + 6$.

```answer
Expression("11n + 10", form="simplified")
```

## Translating Phrases into Expressions

The words of arithmetic work with variables too:

| Words | Expression |
|---|---|
| $7$ more than $x$, $x$ plus $7$, the sum of $x$ and $7$, $x$ increased by $7$ | $x + 7$ |
| $7$ less than $x$, $x$ minus $7$, $x$ decreased by $7$ | $x - 7$ |
| the difference of $x$ and $7$ | $x - 7$ |
| $7$ times $x$, the product of $7$ and $x$ | $7x$ |
| the quotient of $x$ and $7$, $x$ divided by $7$ | $\frac{x}{7}$ |
| twice $x$ | $2x$ |

Watch *less than*: $7$ less than $x$ is $x - 7$, the $7$ taken away from $x$.

**Example 6.** Translate *the product of 5 and y, increased by 3*.

*Solution.* The product is $5y$; increased by $3$: $5y + 3$.

**Example 7.** A rope is cut into two pieces; one is $4$ feet longer than the other. If the shorter is $s$ feet, how long is the longer?

*Solution.* $s + 4$ feet.

**Try it.** Translate *12 less than twice n*.

```answer
Expression("2n - 12", mistakes={"12 - 2n": "Less than takes the 12 away from twice n: 2n − 12."})
```

## Key Concepts

- **Evaluate:** put the value in for the variable, then use the order of operations.
- A **term** is a constant or a product of a coefficient and variables; **like terms** have the same variables with the same exponents.
- **Combine like terms** by adding their coefficients.
- *$a$ less than $b$* is $b - a$; *the quotient of $a$ and $b$* is $\frac{a}{b}$.

## Key Terms

**evaluate**: find an expression's value for a value of its variable. **term**: a constant, or a coefficient times variables. **coefficient**: the number in front of a term's variables. **like terms**: terms with the same variables and exponents.

## Lab

The lab draws an expression's terms as tiles: an $x$ term as long bars, an $x^2$ term as big squares, a constant as small squares, each kind in its own colour. **Run the lab** (F5), type an expression such as `3x + 2 + 2x^2 + x + 5` and see like terms gathered and combined. Drag the slider to choose a value of $x$: the bars and squares take that size, and the expression's value is worked out.

Then change the program:

1. Find `terms_of` in `Form1`: it reads the terms. Make it accept subtraction too, so `5x - 2x` gives `3x` (a negative coefficient).
2. Draw a term's tiles in rows of five, so a coefficient such as $12$ is easier to count.

---

Adapted from "2.2 Evaluate, Simplify, and Translate Expressions" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/2-2-evaluate-simplify-and-translate-expressions>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
