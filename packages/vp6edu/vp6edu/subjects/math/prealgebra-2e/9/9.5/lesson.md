# 9.5 Solve Geometry Applications: Circles and Irregular Figures

## Learning Objectives

- Use the properties of circles.
- Find the area of irregular figures.

## Be Prepared

**1.** Evaluate $3.14 \cdot 6^2$.

```answer
Number(Fraction("113.04"), form="decimal")
```

**2.** Find the area of a rectangle $12$ by $5$.

```answer
Number(60)
```

If you missed the first, go back to [5.3 Decimals and Fractions](lesson:math/prealgebra-2e/5.3); the second, [9.4 Use Properties of Rectangles, Triangles, and Trapezoids](lesson:math/prealgebra-2e/9.4).

## Circles

From [5.3](lesson:math/prealgebra-2e/5.3): a circle with radius $r$ has diameter $d = 2r$, circumference $C = 2\pi r = \pi d$ and area $A = \pi r^2$, with $\pi \approx 3.14$.

**Example 1.** A circular pond has diameter $14$ m. Find its circumference and area.

*Solution.* $C = 3.14 \cdot 14 = 43.96$ m. $r = 7$, so $A = 3.14 \cdot 49 = 153.86$ square metres.

**Try it.** A circular rug has radius $2.5$ feet. What is its area, in square feet, with $\pi \approx 3.14$?

```answer
Number(Fraction("19.625"), form="decimal")
```

Working backwards: a circle's diameter from its circumference is $d = \frac{C}{\pi}$.

**Try it.** A wheel's circumference is $94.2$ inches. What is its diameter, with $\pi \approx 3.14$?

```answer
Number(30)
```

## Irregular Figures

An **irregular figure** isn't a simple shape, but it can be cut into simple shapes (rectangles, triangles, trapezoids, circles and parts of them) or seen as a simple shape with a piece cut out. Find each part's area, then add (or subtract).

**Example 2.** A figure is a rectangle $10$ m by $6$ m with a half circle on one $6$ m end. Find its area.

*Solution.* Rectangle $10 \cdot 6 = 60$. The half circle has radius $3$: $\frac{1}{2} \cdot 3.14 \cdot 9 = 14.13$. Total $74.13$ square metres.

**Example 3.** A $12$ by $8$ rectangle has a $3$ by $3$ square cut out of a corner. Find the area left.

*Solution.* $96 - 9 = 87$ square units.

**Try it.** An L-shaped room is a $15$ ft by $10$ ft rectangle with a $5$ ft by $4$ ft rectangle missing from a corner. What is its area, in square feet?

```answer
Number(130)
```

**Try it.** A window is a $4$ ft by $3$ ft rectangle with a half circle on its $4$ ft top. What is its area, in square feet, with $\pi \approx 3.14$?

```answer
Number(Fraction("18.28"), form="decimal")
```

## Key Concepts

- **Circle:** $d = 2r$, $C = \pi d$, $A = \pi r^2$.
- **Irregular figures:** cut into simple shapes and add, or take a shape away and subtract.

## Key Terms

**irregular figure**: a figure that isn't one of the simple shapes.

## Lab

The lab builds an irregular figure: a rectangle with a half circle on one end, and maybe a triangle on the other or a square hole. **Run the lab** (F5) and set the rectangle's size and tick the parts: each part is drawn in its own colour, its area worked out, and the total found by adding (or subtracting the hole).

Then change the program:

1. Find `parts` in `Form1` and add the figure's perimeter: careful, the sides where two parts meet aren't on the outside.
2. Use more digits of $\pi$ (`math.pi`) and see how much the area changes.

---

Adapted from "9.5 Solve Geometry Applications: Circles and Irregular Figures" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/9-5-solve-geometry-applications-circles-and-irregular-figures>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
