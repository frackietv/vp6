# 11.4 Understand Slope of a Line

## Learning Objectives

- Use geoboards to model slope.
- Find the slope of a line from its graph.
- Find the slope of horizontal and vertical lines.
- Use the slope formula to find the slope of a line between two points.
- Graph a line given a point and the slope.
- Solve slope applications.

## Be Prepared

**1.** Simplify $\frac{-12}{8}$.

```answer
Number(Fraction(-3, 2), form="simplest")
```

**2.** Subtract $-4 - 7$.

```answer
Number(-11)
```

If you missed the first, go back to [4.2 Multiply and Divide Fractions](lesson:math/prealgebra-2e/4.2); the second, [3.3 Subtract Integers](lesson:math/prealgebra-2e/3.3).

This lesson follows [11.3 Graphing with Intercepts](lesson:math/prealgebra-2e/11.3) on the learning path.

## Slope: Rise over Run

On a geoboard (a grid of pegs), stretch a band between two pegs: to get from the lower-left one to the other, go up some pegs (the **rise**) and across some (the **run**). The steepness of the band is the ratio

$$m = \frac{\text{rise}}{\text{run}}$$

the **slope**. A line going up from left to right has a positive slope; one going down, a negative slope (its rise is negative).

**Example 1.** A line goes up $3$ units for every $4$ units right. What is its slope?

*Solution.* $m = \frac{3}{4}$.

**Try it.** From one point on a line to another, you go $6$ units down and $2$ units right. What is the slope?

```answer
Number(-3)
```

## Slope from a Graph

Pick two points of the line where it crosses grid corners, count the rise and the run from one to the other, and divide.

## Horizontal and Vertical Lines

A **horizontal** line has no rise: its slope is $\frac{0}{\text{run}} = 0$. A **vertical** line has no run: $\frac{\text{rise}}{0}$ is undefined, so a vertical line's slope is **undefined**.

**Try it.** What is the slope of the line $y = -4$?

```answer
Number(0)
```

## The Slope Formula

Through the points $(x_1, y_1)$ and $(x_2, y_2)$, the rise is $y_2 - y_1$ and the run is $x_2 - x_1$:

$$m = \frac{y_2 - y_1}{x_2 - x_1}$$

Subtract in the same order on top and below.

**Example 2.** Find the slope through $(2, -1)$ and $(6, 7)$.

*Solution.* $m = \frac{7 - (-1)}{6 - 2} = \frac{8}{4} = 2$.

**Try it.** Find the slope through $(-3, 4)$ and $(5, -2)$.

```answer
Number(Fraction(-3, 4), form="simplest", mistakes={"-4/3": "Rise over run: the change in y goes on top."})
```

## Graphing from a Point and the Slope

Plot the point; from it, count the rise and the run of the slope to a second point; draw the line through both.

**Example 3.** Graph the line through $(1, 2)$ with slope $\frac{2}{3}$.

*Solution.* From $(1, 2)$ go $2$ up and $3$ right to $(4, 4)$, and draw the line.

**Try it.** A line goes through $(0, -3)$ with slope $2$. What point do you reach going $1$ unit right?

```answer
Point(1, -1)
```

## Applications

The **pitch** of a roof, the **grade** of a road and the **gradient** of a ramp are slopes. A road that rises $15$ feet over $300$ feet has grade $\frac{15}{300} = 0.05 = 5\%$.

**Try it.** A wheelchair ramp rises $2$ feet over a run of $24$ feet. What is its slope, as a fraction?

```answer
Number(Fraction(1, 12), form="simplest")
```

## Key Concepts

- **Slope:** $m = \frac{\text{rise}}{\text{run}} = \frac{y_2 - y_1}{x_2 - x_1}$.
- Rising left to right: positive; falling: negative; horizontal: $0$; vertical: undefined.
- To graph from a point and a slope, count the rise and the run from the point.

## Key Terms

**slope**: a line's steepness, rise over run. **rise**: the vertical change. **run**: the horizontal change.

## Lab

The lab is a geoboard. **Run the lab** (F5) and drag the two pegs the band is stretched between: the rise and the run are drawn as the legs of a right triangle, and the slope is worked out with the formula. Make it steeper, flatter, falling, horizontal and vertical, and watch the slope.

Then change the program:

1. Find `slope_of` in `Form1` and write the slope as a percent grade too.
2. Add a third peg, and say whether the three are on one line (do the two slopes agree?).

---

Adapted from "11.4 Understand Slope of a Line" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/11-4-understand-slope-of-a-line>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
