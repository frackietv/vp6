# 11.3 Graphing with Intercepts

## Learning Objectives

- Identify the intercepts on a graph.
- Find the intercepts from an equation of a line.
- Graph a line using the intercepts.
- Choose the most convenient method to graph a line.

## Be Prepared

**1.** Solve $3x + 4y = -12$ when $y = 0$.

```answer
Solutions([-4])
```

**2.** Is the point $(0, -5)$ on the $x$-axis or the $y$-axis?

```answer
Choice("B", ["the x-axis", "the y-axis"])
```

If you missed the first, go back to [8.2 Solve Equations Using the Division and Multiplication Properties of Equality](lesson:math/prealgebra-2e/8.2); the second, [11.1 Use the Rectangular Coordinate System](lesson:math/prealgebra-2e/11.1).

This lesson follows [11.2 Graphing Linear Equations](lesson:math/prealgebra-2e/11.2) on the learning path.

## Intercepts on a Graph

A line's **x-intercept** is where it crosses the $x$-axis, a point $(a, 0)$; its **y-intercept** is where it crosses the $y$-axis, $(0, b)$.

**Try it.** A line crosses the axes at $(6, 0)$ and $(0, -2)$. What is its $y$-intercept? Give the point.

```answer
Point(0, -2)
```

## Intercepts from an Equation

Every point on the $x$-axis has $y = 0$, and every point on the $y$-axis has $x = 0$. So:

- to find the **x-intercept**, let $y = 0$ and solve for $x$;
- to find the **y-intercept**, let $x = 0$ and solve for $y$.

**Example 1.** Find the intercepts of $2x + 5y = 10$.

*Solution.* $y = 0$: $2x = 10$, $x = 5$: the $x$-intercept is $(5, 0)$. $x = 0$: $5y = 10$, $y = 2$: the $y$-intercept is $(0, 2)$.

**Try it.** Find the $x$-intercept of $3x - 4y = 12$.

```answer
Point(4, 0)
```

**Try it.** Find the $y$-intercept of $y = 5x - 7$.

```answer
Point(0, -7)
```

## Graphing with Intercepts

1. Find the two intercepts, and a third point to check.
2. Plot the three points.
3. Draw the line through them.

**Example 2.** Graph $x - 2y = 6$.

*Solution.* Intercepts $(6, 0)$ and $(0, -3)$; check with $x = 2$: $2 - 2y = 6$, $y = -2$, so $(2, -2)$. Plot and draw.

A line through the origin has both its intercepts at $(0, 0)$: find another point to draw it.

## The Most Convenient Method

- $x = a$ or $y = b$: vertical or horizontal; draw it straight away.
- Solved for $y$ ($y = mx + b$): plot points.
- In the form $Ax + By = C$: find the intercepts.

**Try it.** Which method is most convenient for $4x + 3y = 24$?

```answer
Choice("B", ["plotting points", "the intercepts", "it is vertical or horizontal"])
```

## Key Concepts

- The **x-intercept** $(a, 0)$: let $y = 0$. The **y-intercept** $(0, b)$: let $x = 0$.
- Graph with the two intercepts and a third point to check.
- Pick the method by the equation's form.

## Key Terms

**x-intercept**: where a line crosses the $x$-axis. **y-intercept**: where it crosses the $y$-axis.

## Lab

The lab finds intercepts and draws them. **Run the lab** (F5) and type an equation in the form $Ax + By = C$: the two intercepts are worked out (with $y = 0$, then $x = 0$), plotted and joined by the line. Or drag the two intercept points along the axes: the lab writes the equation of the line through them.

Then change the program:

1. Find `intercepts` in `Form1` and add a third point, halfway between the intercepts, as the check.
2. Show the triangle the line makes with the axes, and its area.

---

Adapted from "11.3 Graphing with Intercepts" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/11-3-graphing-with-intercepts>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
