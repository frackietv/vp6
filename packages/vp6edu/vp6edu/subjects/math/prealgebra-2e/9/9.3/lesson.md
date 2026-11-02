# 9.3 Use Properties of Angles, Triangles, and the Pythagorean Theorem

## Learning Objectives

- Use the properties of angles.
- Use the properties of triangles.
- Use the Pythagorean theorem.

## Be Prepared

**1.** Solve $x + 3 + 6 = 11$.

```answer
Solutions([2])
```

**2.** Solve $\frac{a}{45} = \frac{4}{3}$.

```answer
Solutions([60], variable="a")
```

**3.** Simplify $\sqrt{36 + 64}$.

```answer
Number(10)
```

If you missed the first, go back to [8.1 Solve Equations Using the Subtraction and Addition Properties of Equality](lesson:math/prealgebra-2e/8.1); the second, [6.5 Solve Proportions and their Applications](lesson:math/prealgebra-2e/6.5); the third, [5.7 Simplify and Use Square Roots](lesson:math/prealgebra-2e/5.7).

This lesson follows [9.2 Solve Money Applications](lesson:math/prealgebra-2e/9.2) on the learning path.

## Angles

An **angle** is made by two rays from the same point, its **vertex**, and measured in degrees: a full turn is $360°$, a straight line $180°$, a right angle $90°$.

Two angles are **supplementary** if their measures add up to $180°$, **complementary** if they add up to $90°$.

**Example 1.** An angle measures $38°$. Find its supplement and its complement.

*Solution.* Supplement: $180 - 38 = 142°$. Complement: $90 - 38 = 52°$.

**Try it.** What is the supplement of a $107°$ angle, in degrees?

```answer
Number(73)
```

**Example 2.** Two angles are complementary; one is $12°$ more than the other. Find the smaller.

*Solution.* $a + (a + 12) = 90$, so $2a = 78$, $a = 39°$.

**Try it.** Two angles are supplementary, and one is three times the other. What is the smaller, in degrees?

```answer
Number(45)
```

## Triangles

The three angles of every triangle add up to $180°$. A **right triangle** has a right angle; its other two angles are complementary.

**Example 3.** A triangle has angles of $48°$ and $65°$. Find the third.

*Solution.* $180 - 48 - 65 = 67°$.

**Try it.** In a right triangle one angle is $29°$. What is the other acute angle, in degrees?

```answer
Number(61)
```

**Similar triangles** have the same shape: their angles are equal and their sides are in proportion. If $\triangle ABC$ is similar to $\triangle XYZ$, then $\frac{a}{x} = \frac{b}{y} = \frac{c}{z}$.

**Try it.** Two triangles are similar. The sides of the first are $6$, $8$ and $10$; the shortest side of the second is $15$. How long is its longest side?

```answer
Number(25)
```

## The Pythagorean Theorem

In a right triangle, the side opposite the right angle is the **hypotenuse**, $c$; the other two are its **legs**, $a$ and $b$. The **Pythagorean theorem**:

$$a^2 + b^2 = c^2$$

**Example 4.** A right triangle's legs are $5$ and $12$. Find the hypotenuse.

*Solution.* $c^2 = 25 + 144 = 169$, so $c = \sqrt{169} = 13$.

**Example 5.** A right triangle's hypotenuse is $17$ and one leg $8$. Find the other leg.

*Solution.* $8^2 + b^2 = 17^2$: $b^2 = 289 - 64 = 225$, so $b = 15$.

**Try it.** A ladder $10$ feet long leans against a wall with its foot $6$ feet from the wall. How high up the wall does it reach, in feet?

```answer
Number(8)
```

**Try it.** A right triangle's legs are $4$ and $7$. Find the hypotenuse, to the nearest tenth.

```answer
Number("sqrt(65)", places=1)
```

## Key Concepts

- **Supplementary** angles add to $180°$; **complementary** angles to $90°$.
- A triangle's angles add to $180°$.
- **Similar triangles:** equal angles, sides in proportion.
- **Pythagorean theorem:** $a^2 + b^2 = c^2$ in a right triangle, $c$ the hypotenuse.

## Key Terms

**supplementary angles**: angles whose measures add to 180°. **complementary angles**: angles whose measures add to 90°. **hypotenuse**: the side opposite a right angle. **Pythagorean theorem**: $a^2 + b^2 = c^2$.

## Lab

The lab is a triangle with corners you can drag. **Run the lab** (F5) and drag $A$, $B$ and $C$: the three angles are measured and always add up to $180°$. Make a right angle at $C$ and the lab draws a square on each side: the two smaller squares' areas add up to the big one's, $a^2 + b^2 = c^2$.

Then change the program:

1. Find `angle_at` in `Form1` and say whether the triangle is acute, right or obtuse.
2. Add the triangle's perimeter, and its area by Heron's formula, $\sqrt{s(s-a)(s-b)(s-c)}$ where $s$ is half the perimeter.

---

Adapted from "9.3 Use Properties of Angles, Triangles, and the Pythagorean Theorem" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/9-3-use-properties-of-angles-triangles-and-the-pythagorean-theorem>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
