# 11.1 Use the Rectangular Coordinate System

## Learning Objectives

- Plot points on a rectangular coordinate system.
- Identify points on a graph.
- Verify solutions to an equation in two variables.
- Complete a table of solutions to a linear equation in two variables.
- Find solutions to a linear equation in two variables.

## Be Prepared

**1.** Evaluate $x + 3y$ when $x = 4$ and $y = -2$.

```answer
Number(-2)
```

**2.** Solve $2x + 5 = -7$.

```answer
Solutions([-6])
```

If you missed the first, go back to [3.4 Multiply and Divide Integers](lesson:math/prealgebra-2e/3.4); the second, [8.3 Solve Equations with Variables and Constants on Both Sides](lesson:math/prealgebra-2e/8.3).

This lesson follows [10.6 Introduction to Factoring Polynomials](lesson:math/prealgebra-2e/10.6) on the learning path.

## Plotting Points

The **rectangular coordinate system** is two number lines crossing at right angles: the horizontal **x-axis** and the vertical **y-axis**, meeting at the **origin** $(0, 0)$. They cut the plane into four **quadrants**, numbered I to IV counterclockwise from the upper right.

Every point is named by an **ordered pair** $(x, y)$: start at the origin, go $x$ units across (right if positive, left if negative), then $y$ units up or down. The order matters: $(2, 5)$ and $(5, 2)$ are different points.

**Example 1.** Plot $(3, -4)$. Which quadrant is it in?

*Solution.* $3$ right, $4$ down: quadrant IV.

A point on an axis is in no quadrant: $(0, 6)$ is on the $y$-axis, $(-2, 0)$ on the $x$-axis.

**Try it.** In which quadrant is $(-5, -1)$?

```answer
Choice("C", ["I", "II", "III", "IV", "on an axis"])
```

## Identifying Points

To read a point's coordinates, go straight down (or up) to the $x$-axis for $x$, and across to the $y$-axis for $y$.

**Try it.** A point is $4$ units left of the $y$-axis and $3$ units above the $x$-axis. What are its coordinates? (Type them like `(2, -1)`.)

```answer
Point(-4, 3)
```

## Solutions of an Equation in Two Variables

An equation such as $2x + y = 7$ has two variables. A **solution** is an ordered pair $(x, y)$ that makes it true: $(3, 1)$ is one, since $2(3) + 1 = 7$.

**Example 2.** Is $(-1, 9)$ a solution of $2x + y = 7$?

*Solution.* $2(-1) + 9 = 7$: yes.

**Try it.** Is $(4, -2)$ a solution of $y = 3x - 10$?

```answer
Choice("B", ["yes", "no"])
```

## Tables of Solutions

Such an equation has infinitely many solutions: choose any $x$, and work out the $y$ that goes with it. A **table** lists some of them.

**Example 3.** Complete the table for $y = 2x - 3$ at $x = -1, 0, 2$.

*Solution.* $y = -5$, $-3$ and $1$: the pairs $(-1, -5)$, $(0, -3)$, $(2, 1)$.

**Try it.** For $y = -x + 4$, what is $y$ when $x = -3$?

```answer
Number(7)
```

## Finding Solutions

To find a solution, choose a value for one variable and solve for the other. Zero is often easiest.

**Try it.** Find the solution of $3x + 2y = 12$ with $x = 0$. Give the ordered pair.

```answer
Point(0, 6)
```

## Key Concepts

- A point is an **ordered pair** $(x, y)$: across, then up or down from the origin.
- Quadrants I to IV go counterclockwise from the upper right; points on the axes are in none.
- A **solution** of an equation in $x$ and $y$ is an ordered pair that makes it true.
- To find one, choose a value for one variable and solve for the other.

## Key Terms

**ordered pair**: a pair $(x, y)$ naming a point. **origin**: $(0, 0)$. **quadrant**: one of the four parts the axes cut the plane into. **solution of an equation in two variables**: an ordered pair that makes it true.

## Lab

The lab is a target game on the coordinate plane. **Run the lab** (F5): a point's coordinates are given, and you click where it is (the graph snaps to whole numbers). Then, with **Solutions**, type an equation in $x$ and $y$: every point you click is tested, green if it is a solution, red if not; find five that work.

Then change the program:

1. Find `new_target` in `Form1` and ask which quadrant the point is in before it is shown.
2. In Solutions mode, draw the line through the solutions found: what do you notice?

---

Adapted from "11.1 Use the Rectangular Coordinate System" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/11-1-use-the-rectangular-coordinate-system>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
