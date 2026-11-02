# 5.2 Decimal Operations

## Learning Objectives

- Add and subtract decimals.
- Multiply decimals.
- Divide decimals.
- Use decimals in money applications.

## Be Prepared

**1.** Add $\frac{3}{10} + \frac{7}{100}$, as a fraction.

```answer
Number(Fraction(37, 100), form="simplest")
```

**2.** Multiply $\frac{4}{10} \cdot \frac{3}{100}$.

```answer
Number(Fraction(3, 250), form="simplest")
```

**3.** Round $0.4562$ to the nearest hundredth.

```answer
Number(Fraction("0.46"), form="decimal")
```

If you missed the first two, go back to [4.5 Add and Subtract Fractions with Different Denominators](lesson:math/prealgebra-2e/4.5) and [4.2 Multiply and Divide Fractions](lesson:math/prealgebra-2e/4.2); the third, [5.1 Decimals](lesson:math/prealgebra-2e/5.1).

## Adding and Subtracting Decimals

Write the numbers one above the other with their **decimal points lined up**, so that each place lines up with its own kind (tenths with tenths). Fill in zeros to give them the same number of places, then add or subtract as with whole numbers, and put the point in the answer straight below.

**Example 1.** Add $23.5 + 4.087$.

*Solution.* $23.500 + 4.087 = 27.587$.

**Example 2.** Subtract $12 - 3.46$.

*Solution.* $12.00 - 3.46 = 8.54$.

**Try it.** Add $6.25 + 13.9 + 0.875$.

```answer
Number(Fraction("21.025"), form="decimal")
```

**Try it.** Subtract $5.3 - 7.86$.

```answer
Number(Fraction("-2.56"), form="decimal")
```

## Multiplying Decimals

Multiply as if there were no decimal points; then count the decimal places in both factors together, and give the product that many. $0.4 \times 0.03$: $4 \times 3 = 12$, with $1 + 2 = 3$ places: $0.012$. (As fractions, $\frac{4}{10} \cdot \frac{3}{100} = \frac{12}{1000}$.)

Multiplying by $10$, $100$ or $1{,}000$ moves the point $1$, $2$ or $3$ places right: $3.142 \times 100 = 314.2$.

**Example 3.** Multiply $2.7 \times 1.35$.

*Solution.* $27 \times 135 = 3{,}645$, with $1 + 2 = 3$ places: $3.645$.

**Try it.** Multiply $(-0.6)(4.25)$.

```answer
Number(Fraction("-2.55"), form="decimal")
```

**Try it.** Multiply $0.0581 \times 1{,}000$.

```answer
Number(Fraction("58.1"), form="decimal")
```

## Dividing Decimals

To divide by a whole number, divide as usual and put the point in the quotient straight above the point in the dividend: $8.52 \div 4 = 2.13$.

To divide by a decimal, move the divisor's point right until it is a whole number, and move the dividend's point the same number of places (that multiplies both by the same power of ten, so the quotient doesn't change). Write zeros as needed.

**Example 4.** Divide $4.68 \div 0.12$.

*Solution.* Move both points two places: $468 \div 12 = 39$.

**Example 5.** Divide $7 \div 0.25$.

*Solution.* $700 \div 25 = 28$.

**Try it.** Divide $9.36 \div 0.4$.

```answer
Number(Fraction("23.4"), form="decimal")
```

Dividing by $10$, $100$ or $1{,}000$ moves the point left: $47.5 \div 100 = 0.475$.

## Money

**Example 6.** Eli buys $3$ notebooks at \$2.49 each and pays with a \$10 bill. What is the change?

*Solution.* $3 \times 2.49 = 7.47$; $10 - 7.47 = 2.53$: \$2.53.

**Try it.** Petrol costs \$1.89 a litre. What do $42$ litres cost, in dollars?

```answer
Number(Fraction("79.38"), places=2)
```

## Key Concepts

- Add and subtract with the decimal points lined up.
- Multiply as whole numbers, then give the product as many decimal places as the factors have together.
- To divide by a decimal, move both points right until the divisor is whole.
- $\times 10^n$ moves the point $n$ places right; $\div 10^n$, $n$ places left.

## Lab

The lab works with decimals in columns. **Run the lab** (F5), type two decimals and choose an operation: for addition and subtraction they are drawn with the points lined up and zeros filled in; for multiplication the places are counted; for division both points move until the divisor is whole. The **×10** and **÷10** buttons move the first number's point.

Then change the program:

1. Find `work` in `Form1`. For a division that doesn't come out exactly (such as $1 \div 0.3$), round the quotient to the nearest hundredth and say so.
2. Add a **Round** box: round the answer to the place chosen.

---

Adapted from "5.2 Decimal Operations" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/5-2-decimal-operations>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
