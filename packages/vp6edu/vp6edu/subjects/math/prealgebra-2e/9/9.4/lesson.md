# 9.4 Use Properties of Rectangles, Triangles, and Trapezoids

## Learning Objectives

- Understand linear, square and cubic measure.
- Use properties of rectangles.
- Use properties of triangles.
- Use properties of trapezoids.

## Be Prepared

**1.** Simplify $\frac{1}{2}(6 + 10)(4)$.

```answer
Number(32)
```

**2.** Solve $2l + 2(7) = 38$.

```answer
Solutions([12], variable="l")
```

If you missed the first, go back to [2.1 Use the Language of Algebra](lesson:math/prealgebra-2e/2.1); the second, [8.3 Solve Equations with Variables and Constants on Both Sides](lesson:math/prealgebra-2e/8.3).

This lesson follows [9.3 Use Properties of Angles, Triangles, and the Pythagorean Theorem](lesson:math/prealgebra-2e/9.3) on the learning path.

## Linear, Square and Cubic Measure

Lengths are measured in **linear** units (inches, metres), areas in **square** units (the number of unit squares that cover a shape: square feet, $\text{cm}^2$), volumes in **cubic** units (the number of unit cubes that fill a solid). A perimeter is a length; an area is never one.

## Rectangles

A rectangle with length $L$ and width $W$ has

$$P = 2L + 2W \qquad A = LW$$

**Example 1.** A rectangle is $14$ m long and $9$ m wide. Find its perimeter and area.

*Solution.* $P = 28 + 18 = 46$ m; $A = 14 \cdot 9 = 126$ square metres.

**Example 2.** A rectangle's perimeter is $50$ cm and its length is $3$ cm more than its width. Find the width.

*Solution.* $2(w + 3) + 2w = 50$, so $4w + 6 = 50$, $w = 11$ cm.

**Try it.** A rectangular garden has area $96$ square feet and width $8$ feet. How long is it?

```answer
Number(12)
```

**Try it.** A rectangle's length is twice its width, and its perimeter is $72$ inches. What is its width?

```answer
Number(12)
```

## Triangles

A triangle's perimeter is the sum of its sides; its area is half its **base** times its **height** (the perpendicular distance from the base to the opposite corner):

$$P = a + b + c \qquad A = \frac{1}{2}bh$$

**Example 3.** A triangle has base $11$ inches and height $8$ inches. Find its area.

*Solution.* $\frac{1}{2} \cdot 11 \cdot 8 = 44$ square inches.

**Try it.** A triangular sail has area $60$ square feet and base $8$ feet. How tall is it?

```answer
Number(15)
```

An **isosceles** triangle has two equal sides; an **equilateral** triangle has all three equal.

**Try it.** An equilateral triangle has perimeter $57$ cm. How long is each side?

```answer
Number(19)
```

## Trapezoids

A **trapezoid** has two parallel sides, its **bases** $b$ and $B$, a distance $h$ apart:

$$A = \frac{1}{2}h(b + B)$$

**Example 4.** A trapezoid's bases are $6$ and $14$ feet and its height is $5$ feet. Find its area.

*Solution.* $\frac{1}{2} \cdot 5 \cdot (6 + 14) = 50$ square feet.

**Try it.** Find the area of a trapezoid with bases $9$ m and $13$ m and height $4$ m.

```answer
Number(44)
```

## Key Concepts

- Perimeters are linear units, areas square units, volumes cubic units.
- **Rectangle:** $P = 2L + 2W$, $A = LW$.
- **Triangle:** $P = a + b + c$, $A = \frac{1}{2}bh$.
- **Trapezoid:** $A = \frac{1}{2}h(b + B)$.

## Key Terms

**perimeter**: the distance round a figure. **area**: the number of unit squares covering it. **trapezoid**: a four-sided figure with two parallel sides.

## Lab

The lab draws a shape on a grid with corners you can drag (they snap to whole units). **Run the lab** (F5), choose **Rectangle**, **Triangle** or **Trapezoid**, and drag the corners: the perimeter and the area are worked out two ways, with the shape's own formula and by counting the grid's squares (the shoelace formula).

Then change the program:

1. Find `shoelace` in `Form1` and use it for any polygon: add a fifth corner.
2. Show the height of the triangle as a dashed line from the top corner down to the base.

---

Adapted from "9.4 Use Properties of Rectangles, Triangles, and Trapezoids" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/9-4-use-properties-of-rectangles-triangles-and-trapezoids>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
