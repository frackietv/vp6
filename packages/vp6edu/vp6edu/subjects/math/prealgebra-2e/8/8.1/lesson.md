# 8.1 Solve Equations Using the Subtraction and Addition Properties of Equality

## Learning Objectives

- Solve equations using the subtraction and addition properties of equality.
- Solve equations that need to be simplified first.
- Translate an equation and solve.
- Translate and solve applications.

## Be Prepared

**1.** Solve $y + 12 = 5$.

```answer
Solutions([-7], variable="y")
```

**2.** Simplify $3(2x - 1) - 5x$.

```answer
Expression("x - 3", form="simplified")
```

If you missed the first, go back to [3.5 Solve Equations Using Integers; The Division Property of Equality](lesson:math/prealgebra-2e/3.5); the second, [7.3 Distributive Property](lesson:math/prealgebra-2e/7.3).

This lesson follows [7.5 Systems of Measurement](lesson:math/prealgebra-2e/7.5) on the learning path.

## The Two Properties Again

From [2.3](lesson:math/prealgebra-2e/2.3): an equation stays true when the same number is added to, or subtracted from, both sides. To **solve**, get the variable alone, using the inverse operation of what is done to it. This works for any numbers: integers, fractions and decimals.

**Example 1.** Solve $x - \frac{3}{8} = \frac{1}{4}$.

*Solution.* Add $\frac{3}{8}$ to both sides: $x = \frac{2}{8} + \frac{3}{8} = \frac{5}{8}$.

**Example 2.** Solve $n + 4.6 = 1.2$.

*Solution.* Subtract $4.6$: $n = 1.2 - 4.6 = -3.4$.

**Try it.** Solve $p - 17 = -45$.

```answer
Solutions([-28], variable="p")
```

**Try it.** Solve $y + \frac{5}{6} = \frac{1}{3}$.

```answer
Solutions([Fraction(-1, 2)], variable="y")
```

## Simplify First

When a side has like terms, parentheses or several constants, simplify each side as much as possible, then use the properties.

**Example 3.** Solve $8y - 3 - 7y + 10 = 2$.

*Solution.* The left simplifies to $y + 7$: $y + 7 = 2$, so $y = -5$.

**Example 4.** Solve $3(a - 4) - 2a = 9$.

*Solution.* $3a - 12 - 2a = 9$, so $a - 12 = 9$ and $a = 21$.

**Try it.** Solve $6m + 5 - 5m - 9 = 11$.

```answer
Solutions([15], variable="m")
```

**Try it.** Solve $4(x + 2) - 3x = -6$.

```answer
Solutions([-14])
```

## Translating

*The difference of $5n$ and $4n$ is $17$* is $5n - 4n = 17$, so $n = 17$.

**Try it.** Translate and solve: *the sum of −8 and y is −30*.

```answer
Solutions([-22], variable="y")
```

## Applications

Read the problem; name the unknown with a letter; translate it into an equation; solve; check; answer in a sentence.

**Example 5.** Ines paid \$32.50 for a book and a bookmark. The book cost \$29.75. What did the bookmark cost?

*Solution.* $b + 29.75 = 32.50$, so $b = 2.75$: \$2.75.

**Try it.** A recipe needs $3\frac{1}{2}$ cups of milk. Ana has $1\frac{3}{4}$ cups. How many more cups does she need? (A mixed number.)

```answer
Number(Fraction(7, 4), form="mixed")
```

## Key Concepts

- Subtract (or add) the same number on both sides to undo an addition (or subtraction).
- Simplify each side first: distribute, combine like terms.
- A problem in words: name, translate, solve, check, answer.

## Lab

The lab is a balance with algebra tiles on both pans: green $x$ tiles, yellow $+1$ tiles and red $-1$ tiles. **Run the lab** (F5), make an equation with **New Equation** and use the buttons to add or take away tiles on *both* pans at once: neutral pairs (a yellow and a red) vanish. When an $x$ tile is alone, the other pan shows the solution.

Then change the program:

1. Find `new_equation` in `Form1` and put an $x$ tile on the right pan too, with one more on the left. Does the same plan still work?
2. Make each step write itself in a list, so the solution can be read back afterwards.

---

Adapted from "8.1 Solve Equations Using the Subtraction and Addition Properties of Equality" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/8-1-solve-equations-using-the-subtraction-and-addition-properties-of-equality>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
