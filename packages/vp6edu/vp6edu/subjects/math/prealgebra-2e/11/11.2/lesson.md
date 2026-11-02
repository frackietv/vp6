# 11.2 Graphing Linear Equations

## Learning Objectives

- Recognize the relation between the solutions of an equation and its graph.
- Graph a linear equation by plotting points.
- Graph vertical and horizontal lines.

## Be Prepared

**1.** Evaluate $3x + 2$ when $x = -1$.

```answer
Number(-1)
```

**2.** Solve $3x + 2y = 12$ for $y$.

```answer
Equation("y = (12 - 3x)/2", solved_for="y")
```

If you missed the first, go back to [11.1 Use the Rectangular Coordinate System](lesson:math/prealgebra-2e/11.1); the second, [9.7 Solve a Formula for a Specific Variable](lesson:math/prealgebra-2e/9.7).

## Solutions and the Graph

Plot several solutions of $y = 2x - 1$, such as $(-1, -3)$, $(0, -1)$, $(1, 1)$, $(2, 3)$: they line up. Every solution lies on that line, and every point of the line is a solution. The line is the equation's **graph**.

An equation of the form $Ax + By = C$ (with $A$ and $B$ not both zero) is a **linear equation**: its graph is a straight line.

**Try it.** Is $(3, 5)$ on the graph of $y = 2x - 1$?

```answer
Choice("A", ["yes", "no"])
```

## Graphing by Plotting Points

1. Find three points whose coordinates are solutions (two fix the line; the third checks it).
2. Plot them.
3. Draw the line through them, with arrows at both ends: it goes on for ever.

If the three points don't line up, one of them is wrong: check the arithmetic.

**Example 1.** Graph $y = -\frac{1}{2}x + 3$.

*Solution.* Choose $x$ values that are multiples of $2$ to avoid fractions: $(-2, 4)$, $(0, 3)$, $(2, 2)$. Plot them and draw the line.

**Try it.** For $y = -\frac{1}{2}x + 3$, what is $y$ when $x = 6$?

```answer
Number(0)
```

**Try it.** Graph $y = x - 4$: type its equation, as you would place it.

```answer
Line("y = x - 4")
```

## Vertical and Horizontal Lines

An equation with only one variable is a line too. $x = a$ is a **vertical line**: every point on it has $x = a$, whatever $y$ is. $y = b$ is a **horizontal line**.

**Example 2.** Graph $x = -3$ and $y = 2$.

*Solution.* A vertical line through $(-3, 0)$; a horizontal line through $(0, 2)$.

**Try it.** Which line is horizontal?

```answer
Choice("B", ["x = 5", "y = 5", "y = 5x", "x + y = 5"])
```

## Key Concepts

- The graph of an equation is the set of its solutions; a **linear equation** $Ax + By = C$ has a straight line.
- Graph by plotting three solutions and drawing the line.
- $x = a$ is vertical; $y = b$ is horizontal.

## Key Terms

**linear equation**: an equation $Ax + By = C$. **graph of an equation**: all the points whose coordinates are solutions.

## Lab

The lab graphs an equation by plotting points. **Run the lab** (F5), type an equation such as `y = -1/2x + 3` or `2x + 3y = 6`, and press **Plot a Point** a few times: each press picks an $x$, works out $y$, adds the pair to the table and plots it. After three points the line is drawn through them. Vertical lines like `x = -3` are handled too.

Then change the program:

1. Find `y_for` in `Form1` and choose the $x$ values so that $y$ comes out whole when there is a fraction.
2. Draw a second equation in another colour, and find where the lines cross.

---

Adapted from "11.2 Graphing Linear Equations" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/11-2-graphing-linear-equations>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
