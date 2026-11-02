# 9.6 Solve Geometry Applications: Volume and Surface Area

## Learning Objectives

- Find the volume and surface area of a rectangular solid.
- Find the volume and surface area of a sphere.
- Find the volume and surface area of a cylinder.
- Find the volume of a cone.

## Be Prepared

**1.** Evaluate $x^3$ when $x = 5$.

```answer
Number(125)
```

**2.** Evaluate $2x$ when $x = 4.5$.

```answer
Number(9)
```

**3.** Find the area of a circle with radius $4$, with $\pi \approx 3.14$.

```answer
Number(Fraction("50.24"), form="decimal")
```

If you missed the first, go back to [2.1 Use the Language of Algebra](lesson:math/prealgebra-2e/2.1); the second, [5.2 Decimal Operations](lesson:math/prealgebra-2e/5.2); the third, [9.5 Solve Geometry Applications: Circles and Irregular Figures](lesson:math/prealgebra-2e/9.5).

## Rectangular Solids

A **rectangular solid** (a box) has length $L$, width $W$ and height $H$. Its **volume** is the number of unit cubes that fill it; its **surface area** is the area of its six rectangular faces, two of each size:

$$V = LWH \qquad S = 2LH + 2LW + 2WH$$

A **cube** has all three the same, $s$: $V = s^3$ and $S = 6s^2$.

**Example 1.** A box is $8$ in long, $5$ in wide and $3$ in high. Find its volume and surface area.

*Solution.* $V = 8 \cdot 5 \cdot 3 = 120$ cubic inches. $S = 2(24) + 2(40) + 2(15) = 158$ square inches.

**Try it.** What is the volume of a cube with sides of $6$ cm, in cubic cm?

```answer
Number(216)
```

**Try it.** What is the surface area of a box $10$ by $4$ by $2$ feet, in square feet?

```answer
Number(136)
```

## Spheres

A **sphere** is a ball: every point on it is the radius $r$ from its centre.

$$V = \frac{4}{3}\pi r^3 \qquad S = 4\pi r^2$$

**Example 2.** A ball has radius $3$ inches. Find its volume and surface area, with $\pi \approx 3.14$.

*Solution.* $V = \frac{4}{3}(3.14)(27) = 113.04$ cubic inches. $S = 4(3.14)(9) = 113.04$ square inches (the same number, only for $r = 3$).

**Try it.** What is the surface area of a sphere with radius $5$ m, in square metres, with $\pi \approx 3.14$?

```answer
Number(314)
```

## Cylinders

A **cylinder** (a can) has a circle of radius $r$ at each end and height $h$. Its volume is its base's area times its height; its surface is the two circles and a rectangle that wraps round, as long as the circumference:

$$V = \pi r^2 h \qquad S = 2\pi r^2 + 2\pi r h$$

**Try it.** A can has radius $4$ cm and height $10$ cm. What is its volume, in cubic cm, with $\pi \approx 3.14$?

```answer
Number(Fraction("502.4"), form="decimal")
```

## Cones

A **cone** with the same base and height as a cylinder holds exactly a third as much:

$$V = \frac{1}{3}\pi r^2 h$$

**Try it.** An ice-cream cone has radius $3$ cm and height $10$ cm. What is its volume, in cubic cm, with $\pi \approx 3.14$?

```answer
Number(Fraction("94.2"), form="decimal")
```

## Key Concepts

- **Rectangular solid:** $V = LWH$, $S = 2LH + 2LW + 2WH$; a cube: $V = s^3$, $S = 6s^2$.
- **Sphere:** $V = \frac{4}{3}\pi r^3$, $S = 4\pi r^2$.
- **Cylinder:** $V = \pi r^2 h$, $S = 2\pi r^2 + 2\pi r h$.
- **Cone:** $V = \frac{1}{3}\pi r^2 h$.

## Key Terms

**volume**: the number of unit cubes that fill a solid. **surface area**: the total area of a solid's faces.

## Lab

The lab draws a box from its length, width and height, and fills it with unit cubes, a layer at a time. **Run the lab** (F5) and set the sizes: the volume is the number of cubes, $L \times W \times H$; the surface area counts the faces' squares, which **Unfold** lays out flat as the box's *net*, six rectangles.

Then change the program:

1. Find `box_numbers` in `Form1` and add a cylinder with the same height that fits just inside the box. How much of the box does it fill?
2. Find the box with the least surface area for a volume of $24$: try every whole-number $L$, $W$ and $H$.

---

Adapted from "9.6 Solve Geometry Applications: Volume and Surface Area" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/9-6-solve-geometry-applications-volume-and-surface-area>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
