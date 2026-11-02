# 9.2 Solve Money Applications

## Learning Objectives

- Solve coin word problems.
- Solve ticket and stamp word problems.

## Be Prepared

**1.** Multiply $14(0.25)$.

```answer
Number(Fraction("3.5"), form="decimal")
```

**2.** Simplify $0.1(n + 4) + 0.05n$.

```answer
Expression("0.15n + 0.4", form="simplified")
```

**3.** Solve $0.25q = 3.75$.

```answer
Solutions([15], variable="q")
```

If you missed the first, go back to [5.2 Decimal Operations](lesson:math/prealgebra-2e/5.2); the second, [7.3 Distributive Property](lesson:math/prealgebra-2e/7.3); the third, [8.4 Solve Equations with Fraction or Decimal Coefficients](lesson:math/prealgebra-2e/8.4).

This lesson follows [9.1 Use a Problem Solving Strategy](lesson:math/prealgebra-2e/9.1) on the learning path.

## Coins

The value of a pile of coins of one kind is the number of coins times the value of one:

$$\text{number} \cdot \text{value} = \text{total value}$$

$12$ dimes are worth $12(0.10) = 1.20$ dollars. With several kinds, add the total values: a table keeps them straight.

| Type | Number | Value (\$) | Total value (\$) |
|---|---|---|---|
| dimes | $d$ | $0.10$ | $0.10d$ |
| quarters | $d + 3$ | $0.25$ | $0.25(d + 3)$ |

**Example 1.** Yuki has \$3.55 in dimes and quarters. She has three more quarters than dimes. How many of each?

*Solution.* With the table: $0.10d + 0.25(d + 3) = 3.55$. Multiply by $100$: $10d + 25d + 75 = 355$, so $35d = 280$ and $d = 8$: $8$ dimes and $11$ quarters. Check: $0.80 + 2.75 = 3.55$ ✓. (A count of coins must come out whole: if it doesn't, recheck the equation.)

**Try it.** A jar holds \$4.20 in nickels and dimes, with twice as many nickels as dimes. How many dimes are there?

```answer
Number(21)
```

**Try it.** Raj has $15$ coins, all dimes and quarters, worth \$2.85. How many quarters has he?

```answer
Number(9)
```

## Tickets and Stamps

The same table works for anything sold at a fixed price.

**Example 2.** A school play sold \$1,470 of tickets: adult tickets at \$12 and child tickets at \$7. There were $20$ more child tickets than adult tickets. How many adult tickets were sold?

*Solution.* $12a + 7(a + 20) = 1{,}470$, so $19a + 140 = 1{,}470$, $19a = 1{,}330$ and $a = 70$: $70$ adult and $90$ child tickets.

**Try it.** Ana bought $30$ stamps, some at \$0.60 and the rest at \$0.45, for \$15.75. How many \$0.60 stamps did she buy?

```answer
Number(15)
```

## Key Concepts

- Number × value = total value, for each kind; add the total values.
- Write the numbers of each kind with one variable ($d$, $d + 3$, $15 - d$).
- Clear the decimals by multiplying by $100$ (cents).
- A count must come out a whole number: if it doesn't, recheck.

## Lab

The lab is a coin purse. **Run the lab** (F5) and press **New Puzzle**: it asks for a number of coins and a total value. Use the sliders to choose how many nickels, dimes and quarters to put in: the table of number × value is kept up to date, and turns green when the coins and the total both match.

Then change the program:

1. Find `new_puzzle` in `Form1` and add pennies.
2. Write the equation for the puzzle and solve it, for a puzzle with two kinds of coin.

---

Adapted from "9.2 Solve Money Applications" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/9-2-solve-money-applications>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
