# 6.5 Solve Proportions and their Applications

## Learning Objectives

- Use the definition of proportion.
- Solve proportions.
- Solve applications using proportions.
- Write percent equations as proportions.
- Translate and solve percent proportions.

## Be Prepared

**1.** Simplify $\frac{1}{3} \div \frac{5}{6}$.

```answer
Number(Fraction(2, 5), form="simplest")
```

**2.** Solve $\frac{x}{4} = 9$.

```answer
Solutions([36])
```

If you missed the first, go back to [4.2 Multiply and Divide Fractions](lesson:math/prealgebra-2e/4.2); the second, [4.7 Solve Equations with Fractions](lesson:math/prealgebra-2e/4.7).

This lesson follows [6.4 Solve Simple Interest Applications](lesson:math/prealgebra-2e/6.4) on the learning path.

## Proportions

A **proportion** is an equation saying two ratios (or rates) are equal: $\frac{1}{3} = \frac{4}{12}$, read *1 is to 3 as 4 is to 12*. In $\frac{a}{b} = \frac{c}{d}$, the **cross products** $ad$ and $bc$ are equal, and that is how to test one: $\frac{1}{3} = \frac{4}{12}$ because $1 \cdot 12 = 3 \cdot 4$.

**Example 1.** Is $\frac{6}{14} = \frac{9}{21}$ a proportion?

*Solution.* $6 \cdot 21 = 126$ and $14 \cdot 9 = 126$: yes.

**Try it.** Is $\frac{5}{8} = \frac{15}{25}$ a proportion?

```answer
Choice("B", ["yes", "no"])
```

## Solving Proportions

To solve a proportion with a variable, multiply both sides by the variable's denominator, or set the cross products equal and divide.

**Example 2.** Solve $\frac{x}{63} = \frac{4}{7}$.

*Solution.* Multiply both sides by $63$: $x = 63 \cdot \frac{4}{7} = 36$.

**Example 3.** Solve $\frac{144}{a} = \frac{9}{4}$.

*Solution.* Cross products: $9a = 576$, so $a = 64$.

**Try it.** Solve $\frac{n}{15} = \frac{8}{6}$.

```answer
Solutions([20], variable="n")
```

**Try it.** Solve $\frac{12}{y} = \frac{3}{11}$.

```answer
Solutions([44], variable="y")
```

## Applications

Write the two rates with the same units in the same places (*miles over hours* on both sides), then solve.

**Example 4.** A car uses $5$ gallons of fuel to go $160$ miles. How much does it need for $416$ miles?

*Solution.* $\frac{5}{160} = \frac{g}{416}$; $g = 416 \cdot \frac{5}{160} = 13$ gallons.

**Try it.** A recipe uses $3$ cups of flour for $24$ cookies. How many cups for $60$ cookies?

```answer
Number(Fraction(15, 2), form="simplest")
```

## Percent Proportions

A percent is a ratio out of $100$, so a percent problem is a proportion:

$$\frac{\text{amount}}{\text{base}} = \frac{\text{percent}}{100}$$

**Example 5.** What number is $45\%$ of $80$?

*Solution.* $\frac{n}{80} = \frac{45}{100}$, so $n = 80 \cdot \frac{45}{100} = 36$.

**Try it.** $27$ is $36\%$ of what number?

```answer
Number(75)
```

**Try it.** What percent of $48$ is $18$?

```answer
Number(Fraction(375, 1000), form="percent")
```

## Key Concepts

- A **proportion** says two ratios are equal: $\frac{a}{b} = \frac{c}{d}$ exactly when $ad = bc$.
- Solve a proportion with cross products, or by multiplying by the variable's denominator.
- Keep the units in the same places on both sides.
- **Percent proportion:** $\frac{\text{amount}}{\text{base}} = \frac{\text{percent}}{100}$.

## Key Terms

**proportion**: an equation of two equal ratios. **cross products**: in $\frac{a}{b} = \frac{c}{d}$, the products $ad$ and $bc$.

## Lab

The lab is a ratio table and a scale. **Run the lab** (F5) and type a rate, such as $5$ gallons for $160$ miles: the table lists equal rates, and the two number lines (one per quantity) are lined up so that matching values sit one above the other. Type one value of a new pair and the lab finds the other, with the cross products.

Then change the program:

1. Find `solve_for` in `Form1` and check its answer with the cross products.
2. Turn the lab into a map scale: centimetres on the map, kilometres on the ground.

---

Adapted from "6.5 Solve Proportions and their Applications" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/6-5-solve-proportions-and-their-applications>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
