# 9.7 Solve a Formula for a Specific Variable

## Learning Objectives

- Use the distance, rate, and time formula.
- Solve a formula for a specific variable.

## Be Prepared

**1.** Solve $15t = 120$.

```answer
Solutions([8], variable="t")
```

**2.** Solve $6x + 24 = 96$.

```answer
Solutions([12])
```

If you missed either, go back to [8.2 Solve Equations Using the Division and Multiplication Properties of Equality](lesson:math/prealgebra-2e/8.2) or [8.3 Solve Equations with Variables and Constants on Both Sides](lesson:math/prealgebra-2e/8.3).

This lesson follows [9.6 Solve Geometry Applications: Volume and Surface Area](lesson:math/prealgebra-2e/9.6) on the learning path.

## Distance, Rate and Time

When something moves at a steady **rate** $r$ for a **time** $t$, the **distance** $d$ it goes is

$$d = rt$$

The units must agree: miles per hour with hours give miles.

**Example 1.** A train travels at $80$ miles per hour for $3.5$ hours. How far does it go?

*Solution.* $d = 80 \cdot 3.5 = 280$ miles.

**Example 2.** Ravi cycles $36$ miles in $2.4$ hours. What is his rate?

*Solution.* $36 = r(2.4)$, so $r = 15$ miles per hour.

**Try it.** A car goes $255$ miles at $60$ miles per hour. How many hours does it take?

```answer
Number(Fraction(17, 4), form="any")
```

## Solving a Formula for a Variable

A formula can be solved for any of its letters, using the same properties of equality as an equation: treat the other letters as if they were numbers. Solving $d = rt$ for $t$, divide both sides by $r$:

$$t = \frac{d}{r}$$

**Example 3.** Solve $A = \frac{1}{2}bh$ for $h$.

*Solution.* Multiply both sides by $2$: $2A = bh$. Divide by $b$: $h = \frac{2A}{b}$.

**Example 4.** Solve $P = 2L + 2W$ for $L$.

*Solution.* Subtract $2W$: $P - 2W = 2L$. Divide by $2$: $L = \frac{P - 2W}{2}$.

**Try it.** Solve $I = Prt$ for $r$.

```answer
Equation("r = I/(P*t)", solved_for="r")
```

**Try it.** Solve $3x + 2y = 12$ for $y$.

```answer
Equation("y = (12 - 3x)/2", solved_for="y")
```

**Try it.** Solve $V = LWH$ for $W$.

```answer
Equation("W = V/(L*H)", solved_for="W")
```

## Key Concepts

- **Distance:** $d = rt$, with matching units.
- To solve a formula for a letter, isolate that letter with the properties of equality, treating the other letters as numbers.

## Lab

The lab rearranges formulas. **Run the lab** (F5), choose a formula ($d = rt$, $A = \frac{1}{2}bh$, $P = 2L + 2W$, $I = Prt$, $V = LWH$) and the letter to solve for: the steps are shown, and the rearranged formula is checked by putting in numbers for every letter.

Then change the program:

1. Find `FORMULAS` in `Form1` and add $C = 2\pi r$ and the temperature formula $F = \frac{9}{5}C + 32$.
2. Let the user type the values and work out the chosen letter.

---

Adapted from "9.7 Solve a Formula for a Specific Variable" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/9-7-solve-a-formula-for-a-specific-variable>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
