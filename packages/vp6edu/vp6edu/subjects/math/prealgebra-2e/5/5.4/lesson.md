# 5.4 Solve Equations with Decimals

## Learning Objectives

- Decide whether a decimal is a solution of an equation.
- Solve equations with decimals.
- Translate to an equation and solve.

## Be Prepared

**1.** Evaluate $16 - 3.8$.

```answer
Number(Fraction("12.2"), form="decimal")
```

**2.** Solve $\frac{2}{5}x = 12$.

```answer
Solutions([30])
```

If you missed the first, go back to [5.2 Decimal Operations](lesson:math/prealgebra-2e/5.2); the second, [4.7 Solve Equations with Fractions](lesson:math/prealgebra-2e/4.7).

This lesson follows [5.3 Decimals and Fractions](lesson:math/prealgebra-2e/5.3) on the learning path.

## Is It a Solution?

**Example 1.** Is $x = 1.6$ a solution of $3x - 2.5 = 2.3$?

*Solution.* $3(1.6) - 2.5 = 4.8 - 2.5 = 2.3$: yes.

**Try it.** Is $y = -0.4$ a solution of $5y + 3 = 1$?

```answer
Choice("A", ["yes", "no"])
```

## Solving Equations with Decimals

The properties of equality don't change: add, subtract, multiply or divide both sides by the same number, with the decimal operations of [5.2](lesson:math/prealgebra-2e/5.2).

**Example 2.** Solve $n + 2.7 = 5.15$.

*Solution.* Subtract $2.7$: $n = 5.15 - 2.7 = 2.45$.

**Example 3.** Solve $-0.6y = 4.5$.

*Solution.* Divide by $-0.6$: $y = 4.5 \div (-0.6) = -7.5$.

**Example 4.** Solve $\frac{a}{0.4} = -12$.

*Solution.* Multiply by $0.4$: $a = -12(0.4) = -4.8$.

**Try it.** Solve $m - 3.86 = -1.2$.

```answer
Solutions([Fraction("2.66")], variable="m")
```

**Try it.** Solve $1.5x = 0.27$.

```answer
Solutions([Fraction("0.18")])
```

**Try it.** Solve $\frac{p}{-2.5} = 1.6$.

```answer
Solutions([-4], variable="p")
```

## Translating and Solving

**Example 5.** Translate and solve: *the difference of n and 4.3 is 2.08*.

*Solution.* $n - 4.3 = 2.08$, so $n = 6.38$.

**Try it.** Translate and solve: *the product of −3.2 and y is 8*.

```answer
Solutions([Fraction("-2.5")], variable="y")
```

**Try it.** After a \$4.75 discount, a shirt costs \$18.50. What was its price before, in dollars?

```answer
Number(Fraction("23.25"), places=2)
```

## Key Concepts

- Equations with decimals are solved with the same properties of equality.
- Use the decimal operations: line up points to add and subtract; move points to divide.

## Lab

The lab solves $a \cdot x + b = c$ with decimals and draws it on a number line. **Run the lab** (F5) and set $a$, $b$ and $c$ with the boxes: the two steps (subtract $b$, divide by $a$) are written out, and $x$ is shown as a point. Drag the point to try other values of $x$: the left side is worked out, and turns green when it equals $c$.

Then change the program:

1. Find `steps_for` in `Form1` and add the check: $a$ times the solution, plus $b$.
2. Round the solution to the nearest hundredth when it doesn't end, and say so.

---

Adapted from "5.4 Solve Equations with Decimals" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/5-4-solve-equations-with-decimals>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
