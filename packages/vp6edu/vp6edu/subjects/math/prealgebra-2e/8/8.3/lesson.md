# 8.3 Solve Equations with Variables and Constants on Both Sides

## Learning Objectives

- Solve an equation with constants on both sides.
- Solve an equation with variables on both sides.
- Solve an equation with variables and constants on both sides.
- Solve equations using a general strategy.

## Be Prepared

**1.** Simplify $4y - 9 + 9$.

```answer
Expression("4y")
```

**2.** Solve $-5x = 35$.

```answer
Solutions([-7])
```

If you missed the first, go back to [7.4 Properties of Identity, Inverses, and Zero](lesson:math/prealgebra-2e/7.4); the second, [8.2 Solve Equations Using the Division and Multiplication Properties of Equality](lesson:math/prealgebra-2e/8.2).

## Constants on Both Sides

Collect the constants on the side without the variable, then undo the multiplication.

**Example 1.** Solve $4x + 7 = 31$.

*Solution.* Subtract $7$: $4x = 24$. Divide by $4$: $x = 6$.

**Try it.** Solve $-3y - 8 = 13$.

```answer
Solutions([-7], variable="y")
```

## Variables on Both Sides

Collect the variable terms on one side first: subtract a variable term from both sides, just as you would a number.

**Example 2.** Solve $7n = 4n + 27$.

*Solution.* Subtract $4n$: $3n = 27$, so $n = 9$.

**Try it.** Solve $5k = -3k - 40$.

```answer
Solutions([-5], variable="k")
```

## Variables and Constants on Both Sides

Put the variables on one side and the constants on the other. Choosing the side with the larger coefficient for the variables keeps the coefficient positive.

**Example 3.** Solve $6x - 5 = 2x + 19$.

*Solution.* Subtract $2x$: $4x - 5 = 19$. Add $5$: $4x = 24$. Divide: $x = 6$.

**Example 4.** Solve $3y + 10 = 8y - 15$.

*Solution.* $8y$ is larger: subtract $3y$, $10 = 5y - 15$. Add $15$: $25 = 5y$. So $y = 5$.

**Try it.** Solve $9a - 4 = 5a + 20$.

```answer
Solutions([6], variable="a")
```

**Try it.** Solve $2m + 13 = 7m - 7$.

```answer
Solutions([4], variable="m")
```

## A General Strategy

1. **Simplify each side** as much as possible: distribute, combine like terms.
2. **Collect the variable terms** on one side (addition or subtraction property).
3. **Collect the constants** on the other side.
4. **Make the coefficient 1** (division or multiplication property).
5. **Check** the solution in the original equation.

**Example 5.** Solve $3(2x - 1) = 4(x + 3) - 5$.

*Solution.* Simplify: $6x - 3 = 4x + 7$. Subtract $4x$: $2x - 3 = 7$. Add $3$: $2x = 10$. Divide: $x = 5$. Check: $3(9) = 27$ and $4(8) - 5 = 27$. ✓

**Try it.** Solve $2(n - 6) + 4 = 3n - 2$.

```answer
Solutions([-6], variable="n")
```

Sometimes the variable terms cancel. The equation that is left is then either false ($7 = -8$: **no solution**) or always true ($5 = 5$: **every number** is a solution, typed *all real numbers*).

**Try it.** Solve $5(y + 2) - 3 = 2(y - 4) + 3y$.

```answer
Solutions("no solution")
```

## Key Concepts

- Collect the variable terms on one side and the constants on the other.
- The general strategy: simplify, collect variables, collect constants, make the coefficient 1, check.
- If the variables cancel: a false statement means no solution; a true one means every number is a solution.

## Lab

The lab draws each side of $ax + b = cx + d$ as a line on a Graph: $y = ax + b$ and $y = cx + d$. **Run the lab** (F5) and type the four numbers: the solution is the $x$ where the two lines cross, and the steps of the general strategy are written beside it. Make $a = c$ and see the lines run parallel: no solution, or (when $b = d$ too) the same line, every number a solution.

Then change the program:

1. Find `strategy` in `Form1` and make it collect the variables on the side with the larger coefficient, as the lesson suggests.
2. Add a draggable point on the $x$ axis that shows both sides' values at that $x$.

---

Adapted from "8.3 Solve Equations with Variables and Constants on Both Sides" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/8-3-solve-equations-with-variables-and-constants-on-both-sides>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
