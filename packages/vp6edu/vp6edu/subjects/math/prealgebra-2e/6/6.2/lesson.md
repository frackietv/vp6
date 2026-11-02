# 6.2 Solve General Applications of Percent

## Learning Objectives

- Translate and solve basic percent equations.
- Solve percent applications.
- Find percent increase and percent decrease.

## Be Prepared

**1.** Write $6.5\%$ as a decimal.

```answer
Number(Fraction("0.065"), form="decimal")
```

**2.** Solve $0.4n = 26$.

```answer
Solutions([65], variable="n")
```

If you missed the first, go back to [6.1 Understand Percent](lesson:math/prealgebra-2e/6.1); the second, [5.4 Solve Equations with Decimals](lesson:math/prealgebra-2e/5.4).

## The Percent Equation

Every basic percent problem says the same thing:

$$\text{amount} = \text{percent} \cdot \text{base}$$

The **base** is the whole, the number the percent is *of*; the **amount** is the part. *Is* translates to $=$, *of* to $\times$, and *what* to a variable. Write the percent as a decimal (or a fraction) before working with it.

There are three questions, depending on which is unknown:

**Example 1.** What is $35\%$ of $80$?

*Solution.* $n = 0.35 \cdot 80 = 28$.

**Example 2.** $18$ is $40\%$ of what number?

*Solution.* $18 = 0.4n$, so $n = 18 \div 0.4 = 45$.

**Example 3.** What percent of $64$ is $16$?

*Solution.* $16 = p \cdot 64$, so $p = \frac{16}{64} = 0.25 = 25\%$.

**Try it.** What is $15\%$ of $260$?

```answer
Number(39)
```

**Try it.** $42$ is $60\%$ of what number?

```answer
Number(70, mistakes={"25.2": "That's 60% of 42: here 42 is the part, and the whole is unknown."})
```

**Try it.** What percent of $250$ is $90$?

```answer
Number(Fraction(36, 100), form="percent")
```

## Applications

Name what you're asked for, find the base and the amount in the words, and solve the percent equation.

**Example 4.** A recipe's $2{,}400$ calories are $30\%$ fat calories. How many calories come from fat?

*Solution.* $0.3 \cdot 2{,}400 = 720$ calories.

**Try it.** A school has $840$ students, and $35\%$ of them take the bus. How many take the bus?

```answer
Number(294)
```

## Percent Increase and Decrease

The **percent increase** (or **decrease**) compares a change to the original amount:

$$\text{percent change} = \frac{\text{amount of change}}{\text{original amount}}$$

**Example 5.** A town grew from $12{,}000$ to $15{,}000$ people. What was the percent increase?

*Solution.* The change is $3{,}000$; $\frac{3{,}000}{12{,}000} = 0.25 = 25\%$.

**Try it.** A jacket's price fell from \$80 to \$62. What was the percent decrease?

```answer
Number(Fraction(225, 1000), form="percent", mistakes={"29%": "Divide by the original price, $80, not the new one."})
```

## Key Concepts

- **The percent equation:** amount = percent · base.
- *Is* means $=$; *of* means $\times$.
- **Percent change** = change ÷ original.

## Key Terms

**base**: the whole a percent is taken of. **amount**: the part. **percent increase** and **percent decrease**: a change as a percent of the original.

## Lab

The lab is a percent bar: the whole bar is the base ($100\%$) and the shaded part the amount. **Run the lab** (F5), choose what to find (the amount, the percent or the base), type the other two, and see the bar and the equation that solves it. Tick **Change** to compare an original and a new value as a percent increase or decrease.

Then change the program:

1. Find `solve` in `Form1` and make it round its answer to the nearest hundredth, saying when it did.
2. Mark the bar every $10\%$, with the percents written under it.

---

Adapted from "6.2 Solve General Applications of Percent" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/6-2-solve-general-applications-of-percent>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
