# 6.1 Understand Percent

## Learning Objectives

- Use the definition of percent.
- Convert percents to fractions and decimals.
- Convert decimals and fractions to percents.

## Be Prepared

**1.** Simplify $\frac{45}{100}$.

```answer
Number(Fraction(9, 20), form="simplest")
```

**2.** Multiply $0.38 \times 100$.

```answer
Number(38)
```

**3.** Write $\frac{3}{8}$ as a decimal.

```answer
Number(Fraction(3, 8), form="decimal")
```

If you missed the first, go back to [4.2 Multiply and Divide Fractions](lesson:math/prealgebra-2e/4.2); the second, [5.2 Decimal Operations](lesson:math/prealgebra-2e/5.2); the third, [5.3 Decimals and Fractions](lesson:math/prealgebra-2e/5.3).

This lesson follows [5.7 Simplify and Use Square Roots](lesson:math/prealgebra-2e/5.7) on the learning path.

## What Percent Means

**Percent** means *per hundred*: $37\%$ is $37$ out of every $100$, the ratio $\frac{37}{100}$. On a grid of $100$ squares, $37\%$ is $37$ squares shaded. $100\%$ is the whole; more than $100\%$ is more than the whole.

**Example 1.** In a survey of $100$ people, $64$ prefer tea. What percent prefer tea, and what percent don't?

*Solution.* $64\%$ prefer tea; the other $100 - 64 = 36$, $36\%$, don't.

**Try it.** $23$ of $100$ students walk to school. What percent walk?

```answer
Number(Fraction(23, 100), form="percent")
```

## Percents to Fractions and Decimals

A percent is a fraction over $100$: write it so, then simplify. $45\% = \frac{45}{100} = \frac{9}{20}$; $150\% = \frac{150}{100} = \frac{3}{2}$; $8.5\% = \frac{8.5}{100} = \frac{85}{1000} = \frac{17}{200}$.

For a decimal, divide by $100$: move the point two places left. $45\% = 0.45$, $7\% = 0.07$, $150\% = 1.5$.

**Try it.** Write $36\%$ as a fraction in simplest form.

```answer
Number(Fraction(9, 25), form="simplest")
```

**Try it.** Write $4.5\%$ as a decimal.

```answer
Number(Fraction("0.045"), form="decimal", mistakes={"0.45": "Move the point two places left: 4.5 → 0.045."})
```

## Decimals and Fractions to Percents

To write a decimal as a percent, multiply by $100$: move the point two places right and write $\%$. $0.62 = 62\%$; $0.4 = 40\%$; $1.25 = 125\%$.

To write a fraction as a percent, write it as a decimal first: $\frac{3}{8} = 0.375 = 37.5\%$.

**Example 2.** Write $\frac{7}{20}$ as a percent.

*Solution.* $\frac{7}{20} = 0.35 = 35\%$. (Or: $\frac{7}{20} = \frac{35}{100}$.)

**Try it.** Write $0.08$ as a percent.

```answer
Number(Fraction(8, 100), form="percent")
```

**Try it.** Write $\frac{5}{16}$ as a percent.

```answer
Number(Fraction(5, 16), form="percent")
```

## Key Concepts

- Percent means *per hundred*: $a\% = \frac{a}{100}$.
- Percent to decimal: move the point two places left. Decimal to percent: two places right.
- Fraction to percent: through the decimal.

## Key Terms

**percent**: a ratio whose denominator is 100.

## Lab

The lab is a hundred grid and a percent bar. **Run the lab** (F5) and drag the slider: that percent of the grid's squares is shaded, and the percent is written as a fraction in simplest form and as a decimal. Past $100\%$ a second grid starts. Type a fraction instead, and the lab finds its percent.

Then change the program:

1. Find `forms_of` in `Form1` and let the slider go in tenths of a percent, shading part of a square.
2. Draw a bar instead of a grid, cut into ten parts (each $10\%$).

---

Adapted from "6.1 Understand Percent" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/6-1-understand-percent>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
