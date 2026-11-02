# 8.2 Solve Equations Using the Division and Multiplication Properties of Equality

## Learning Objectives

- Solve equations using the division and multiplication properties of equality.
- Solve equations that need to be simplified first.

## Be Prepared

**1.** Simplify $-8\left(-\frac{1}{8}\right)$.

```answer
Number(1)
```

**2.** What is the reciprocal of $-\frac{2}{5}$?

```answer
Number(Fraction(-5, 2))
```

**3.** Simplify $\frac{7}{3} \cdot \frac{3}{7}y$.

```answer
Expression("y")
```

If you missed the first two, go back to [4.2 Multiply and Divide Fractions](lesson:math/prealgebra-2e/4.2); the third, [7.4 Properties of Identity, Inverses, and Zero](lesson:math/prealgebra-2e/7.4).

This lesson follows [8.1 Solve Equations Using the Subtraction and Addition Properties of Equality](lesson:math/prealgebra-2e/8.1) on the learning path.

## Dividing and Multiplying Both Sides

**The division property of equality:** if $a = b$ and $c \ne 0$, then $\frac{a}{c} = \frac{b}{c}$. **The multiplication property of equality:** if $a = b$, then $ac = bc$.

Undo a multiplication by dividing; undo a division by multiplying; undo multiplying by a fraction by multiplying by its reciprocal.

**Example 1.** Solve $-9y = 54$.

*Solution.* Divide by $-9$: $y = -6$.

**Example 2.** Solve $\frac{a}{-4} = 11$.

*Solution.* Multiply by $-4$: $a = -44$.

**Example 3.** Solve $\frac{3}{5}n = -21$.

*Solution.* Multiply by $\frac{5}{3}$: $n = -21 \cdot \frac{5}{3} = -35$.

**Example 4.** Solve $-x = 8$.

*Solution.* $-x$ is $-1 \cdot x$: divide by $-1$, $x = -8$.

**Try it.** Solve $12k = -84$.

```answer
Solutions([-7], variable="k")
```

**Try it.** Solve $\frac{m}{7} = -5$.

```answer
Solutions([-35], variable="m")
```

**Try it.** Solve $-\frac{4}{9}x = 16$.

```answer
Solutions([-36], mistakes={"x = -64/9": "Multiply by the reciprocal, −9/4, not by −4/9."})
```

**Try it.** Solve $1.6p = 4$.

```answer
Solutions([Fraction(5, 2)], variable="p")
```

## Simplify First

**Example 5.** Solve $8m - 3m = -45$.

*Solution.* $5m = -45$, so $m = -9$.

**Example 6.** Solve $-36 = 2(3y) - 2y$.

*Solution.* The right side simplifies: $6y - 2y = 4y$. So $-36 = 4y$, and $y = -9$.

**Try it.** Solve $7n - 10n = 27$.

```answer
Solutions([-9], variable="n")
```

## Key Concepts

- **Division property:** divide both sides by the same nonzero number. **Multiplication property:** multiply both sides by the same number.
- To solve $ax = b$, divide by $a$ (or multiply by $\frac{1}{a}$); to solve $\frac{x}{a} = b$, multiply by $a$; to solve $\frac{p}{q}x = b$, multiply by $\frac{q}{p}$.
- Simplify each side before you start.

## Lab

The lab is an *undo machine*. An equation like $3x + 4 = 19$ says: start with $x$, multiply by $3$, add $4$, and get $19$. **Run the lab** (F5) and set the machine's two steps: the top row runs a value of $x$ forwards through them; the bottom row runs the answer backwards through the *inverse* steps (subtract $4$, then divide by $3$), in the opposite order, and finds $x$.

Then change the program:

1. Find `inverse_of` in `Form1` and add a third kind of step: dividing.
2. Add a third step to the machine, and check that undoing still goes in the opposite order.

---

Adapted from "8.2 Solve Equations Using the Division and Multiplication Properties of Equality" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/8-2-solve-equations-using-the-division-and-multiplication-properties-of-equality>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
