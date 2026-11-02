# 5.1 Decimals

## Learning Objectives

- Name and write decimals.
- Convert decimals to fractions or mixed numbers.
- Locate decimals on the number line.
- Order decimals.
- Round decimals.

## Be Prepared

**1.** Name the number $4{,}027$ in words: which is it?

```answer
Choice("C", ["four thousand, two hundred seven", "forty thousand, twenty-seven", "four thousand, twenty-seven"])
```

**2.** Round $5{,}648$ to the nearest hundred.

```answer
Number(5600)
```

**3.** Simplify $\frac{35}{100}$.

```answer
Number(Fraction(7, 20), form="simplest")
```

If you missed the first two, go back to [1.1 Introduction to Whole Numbers](lesson:math/prealgebra-2e/1.1); the third, [4.2 Multiply and Divide Fractions](lesson:math/prealgebra-2e/4.2).

This lesson follows [4.7 Solve Equations with Fractions](lesson:math/prealgebra-2e/4.7) on the learning path.

## Naming Decimals

A **decimal** is another way to write a fraction whose denominator is a power of ten. The places right of the **decimal point** are tenths, hundredths, thousandths, and so on:

| Fraction | Decimal | Name |
|---|---|---|
| $\frac{3}{10}$ | $0.3$ | three tenths |
| $\frac{47}{100}$ | $0.47$ | forty-seven hundredths |
| $\frac{9}{1000}$ | $0.009$ | nine thousandths |
| $2\frac{58}{100}$ | $2.58$ | two and fifty-eight hundredths |

To name a decimal, name the whole-number part, say *and* for the point, then name the digits after it as a whole number, followed by the place of the last digit.

**Example 1.** Name $14.306$.

*Solution.* Fourteen *and* three hundred six thousandths.

**Try it.** Write *eight and forty-five thousandths* as a decimal.

```answer
Number(Fraction("8.045"), form="decimal", mistakes={"8.45": "Forty-five thousandths ends in the thousandths place: 0.045."})
```

## Decimals to Fractions

The last digit's place gives the denominator: $0.65 = \frac{65}{100} = \frac{13}{20}$, $3.2 = 3\frac{2}{10} = 3\frac{1}{5}$.

**Try it.** Write $0.84$ as a fraction in simplest form.

```answer
Number(Fraction(21, 25), form="simplest")
```

## Decimals on the Number Line

Between $0$ and $1$, the tenths cut the line into ten parts; between $0.4$ and $0.5$, the hundredths cut that part into ten more. So $0.47$ is seven hundredths past $0.4$.

## Ordering Decimals

Line up the decimal points and compare place by place, from the left; write zeros on the end to give both the same number of places ($0.5 = 0.50$). The first place where the digits differ decides.

**Example 2.** Order $0.3$ and $0.27$.

*Solution.* $0.30$ and $0.27$: the tenths, $3 > 2$, so $0.3 > 0.27$.

**Try it.** Which is the greatest: $0.6$, $0.58$, $0.605$?

```answer
Number(Fraction("0.605"), form="decimal")
```

For negatives it turns round: $-0.3 < -0.27$.

## Rounding Decimals

Round as with whole numbers: look at the digit just right of the place you round to. If it is $5$ or more, add one to the place; either way, drop every digit to the right.

**Example 3.** Round $18.3746$ to the nearest hundredth.

*Solution.* The hundredths digit is $7$; the next digit is $4$, less than $5$: $18.37$.

**Try it.** Round $6.0952$ to the nearest tenth.

```answer
Number(Fraction("6.1"), form="decimal")
```

**Try it.** Round $2.4685$ to the nearest thousandth.

```answer
Number(Fraction("2.469"), form="decimal")
```

## Key Concepts

- The places after the decimal point are tenths, hundredths, thousandths...
- A decimal's last place gives its denominator as a fraction.
- Compare decimals place by place after lining up the points.
- Round by the digit just right of the place.

## Key Terms

**decimal**: a number written with a decimal point, its places worth tenths, hundredths and so on.

## Lab

The lab zooms into the number line. **Run the lab** (F5) and type a decimal: the line shows it between two whole numbers; **Zoom In** shows the tenths around it, then the hundredths, then the thousandths, each time a tenth as wide. Below, the decimal is written in each place of a place-value chart, and rounded to each place.

Then change the program:

1. Find `rounded` in `Form1` and add rounding to the nearest ten and the nearest hundred.
2. Show the decimal's name in words (look at `name_of` in the lab of [1.1](lesson:math/prealgebra-2e/1.1)).

---

Adapted from "5.1 Decimals" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/5-1-decimals>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
