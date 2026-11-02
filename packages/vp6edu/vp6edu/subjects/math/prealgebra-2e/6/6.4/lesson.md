# 6.4 Solve Simple Interest Applications

## Learning Objectives

- Use the simple interest formula.
- Solve simple interest applications.

## Be Prepared

**1.** Write $4.2\%$ as a decimal.

```answer
Number(Fraction("0.042"), form="decimal")
```

**2.** Multiply $5{,}000 \cdot 0.03 \cdot 4$.

```answer
Number(600)
```

If you missed the first, go back to [6.1 Understand Percent](lesson:math/prealgebra-2e/6.1); the second, [5.2 Decimal Operations](lesson:math/prealgebra-2e/5.2).

This lesson follows [6.3 Solve Sales Tax, Commission, and Discount Applications](lesson:math/prealgebra-2e/6.3) on the learning path.

## Interest

Money put in a savings account earns **interest**: the bank pays for using it. Money borrowed costs interest: the borrower pays for using it. The amount put in or borrowed is the **principal**, $P$; the **rate** $r$ is a percent per year; the **time** $t$ is in years.

**Simple interest** is paid on the principal alone, the same amount each year:

$$I = Prt$$

Write the rate as a decimal, and the time in years ($18$ months is $1.5$ years).

**Example 1.** \$2,500 is put in an account paying $3\%$ simple interest. How much interest does it earn in $4$ years?

*Solution.* $I = 2{,}500 \cdot 0.03 \cdot 4 = 300$: \$300.

**Try it.** How much simple interest do \$1,800 earn at $5\%$ for $3$ years, in dollars?

```answer
Number(270)
```

## The Total

After the time, the account holds the principal and the interest: $P + I$.

**Try it.** \$6,000 is borrowed at $4.5\%$ simple interest for $2$ years. How much is paid back in all, in dollars?

```answer
Number(6540, mistakes={"540": "That's the interest: the principal is paid back too."})
```

## Finding the Principal, the Rate or the Time

Put the numbers you know into $I = Prt$ and solve the equation for the one you don't.

**Example 2.** An account earned \$84 interest in $2$ years at $3.5\%$. What was the principal?

*Solution.* $84 = P(0.035)(2) = 0.07P$, so $P = 84 \div 0.07 = 1{,}200$: \$1,200.

**Try it.** A loan of \$4,000 cost \$480 interest over $3$ years. What was the rate?

```answer
Number(Fraction(4, 100), form="percent")
```

**Try it.** At $6\%$, how many years does it take \$500 to earn \$150 simple interest?

```answer
Number(5)
```

## Key Concepts

- **Simple interest:** $I = Prt$, with $r$ as a decimal and $t$ in years.
- The total after $t$ years is $P + I$.
- To find $P$, $r$ or $t$, put the others in the formula and solve.

## Key Terms

**principal**: the amount saved or borrowed. **interest**: what is paid for the use of money. **simple interest**: interest on the principal only, $I = Prt$.

## Lab

The lab draws an account's balance over the years on a Graph. **Run the lab** (F5) and set the principal, the rate and the time with the sliders: simple interest grows the balance by the same amount every year, a straight line. Tick **Compound** to add the other kind, where each year's interest earns interest too: the curve pulls away from the line.

Then change the program:

1. Find `balances` in `Form1` and show each year's interest in a list.
2. Add a second account with another rate, and find the year when one passes the other.

---

Adapted from "6.4 Solve Simple Interest Applications" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/6-4-solve-simple-interest-applications>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
