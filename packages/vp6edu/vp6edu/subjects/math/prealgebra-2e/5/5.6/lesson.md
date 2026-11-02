# 5.6 Ratios and Rate

## Learning Objectives

- Write a ratio as a fraction.
- Write a rate as a fraction.
- Find unit rates.
- Find unit prices.
- Translate phrases into expressions with fractions.

## Be Prepared

**1.** Simplify $\frac{16}{24}$.

```answer
Number(Fraction(2, 3), form="simplest")
```

**2.** Divide $2.76 \div 12$.

```answer
Number(Fraction("0.23"), form="decimal")
```

If you missed the first, go back to [4.2 Multiply and Divide Fractions](lesson:math/prealgebra-2e/4.2); the second, [5.2 Decimal Operations](lesson:math/prealgebra-2e/5.2).

This lesson follows [5.5 Averages and Probability](lesson:math/prealgebra-2e/5.5) on the learning path.

## Ratios

A **ratio** compares two numbers of the same kind by division. The ratio of $a$ to $b$ is written $\frac{a}{b}$, or $a : b$, and simplified like a fraction. A ratio stays a fraction: an improper one isn't written as a mixed number, because it compares two quantities.

**Example 1.** A class has $12$ girls and $18$ boys. What is the ratio of girls to boys?

*Solution.* $\frac{12}{18} = \frac{2}{3}$: two girls for every three boys.

With units, both must be the same: the ratio of $9$ inches to $2$ feet is $\frac{9}{24} = \frac{3}{8}$, after writing $2$ feet as $24$ inches.

**Try it.** Write the ratio of $45$ to $60$ as a fraction in simplest form.

```answer
Number(Fraction(3, 4), form="fraction")
```

**Try it.** Write the ratio of $20$ minutes to $1$ hour as a fraction in simplest form.

```answer
Number(Fraction(1, 3), form="fraction")
```

## Rates

A **rate** compares two quantities of different kinds: $120$ miles in $3$ hours is the rate $\frac{120 \text{ miles}}{3 \text{ hours}}$. Rates keep their units.

## Unit Rates

A **unit rate** is a rate per one unit: divide the first quantity by the second. $\frac{120 \text{ miles}}{3 \text{ hours}} = 40$ miles per hour. *Per* means *for each*.

**Example 2.** Ana earns \$182 for $14$ hours of work. What is her unit rate of pay?

*Solution.* $182 \div 14 = 13$: \$13 per hour.

**Try it.** A car goes $372$ miles on $12$ gallons of fuel. How many miles per gallon is that?

```answer
Number(31)
```

## Unit Prices

A **unit price** is the price of one unit: price ÷ quantity. It shows which size is the better buy.

**Example 3.** A $24$-ounce jar of jam costs \$4.32 and a $16$-ounce jar \$3.04. Which is the better buy?

*Solution.* $4.32 \div 24 = 0.18$ and $3.04 \div 16 = 0.19$ dollars per ounce: the $24$-ounce jar.

**Try it.** A pack of $6$ batteries costs \$7.14. What is the unit price, in dollars per battery?

```answer
Number(Fraction("1.19"), places=2)
```

## Translating Phrases

*Per*, *for each* and *for every* mean a fraction: *$x$ heartbeats per minute* is $\frac{x \text{ beats}}{1 \text{ minute}}$; *$n$ dollars for $3$ hours* is $\frac{n}{3}$ dollars per hour.

**Try it.** Translate *the ratio of 9 more than n to 4* into an expression.

```answer
Expression("(n + 9)/4")
```

## Key Concepts

- A **ratio** compares like quantities: $\frac{a}{b}$, simplified, never a mixed number.
- A **rate** compares different quantities, with units.
- A **unit rate** (and a **unit price**) is per one unit: divide.

## Key Terms

**ratio**: a comparison of two numbers by division. **rate**: a ratio of quantities with different units. **unit rate**: a rate with a denominator of 1 unit. **unit price**: the price of one unit.

## Lab

The lab compares two offers of the same thing. **Run the lab** (F5), type the price and the size of each, and see their unit prices and which is the better buy, drawn as two bars of the cost of one unit. **Same Amount** works out what each would cost for the same quantity.

Then change the program:

1. Find `unit_price` in `Form1` and add a third offer.
2. Add a speed calculator: distance and time in, miles per hour (a unit rate) out.

---

Adapted from "5.6 Ratios and Rate" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/5-6-ratios-and-rate>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
