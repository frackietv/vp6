# Chapter 5 Review: Decimals

This review goes over the chapter a section at a time, then mixes them in problems. Each part links back to its lesson: if a Try It goes wrong, read that lesson again before going on. The Exercises tab has a mixture from every section.

## 5.1 Decimals

Names, fractions, order and rounding: [5.1 Decimals](lesson:math/prealgebra-2e/5.1).

**1.** Write $0.075$ as a fraction in simplest form.

```answer
Number(Fraction(3, 40), form="simplest")
```

**2.** Round $12.6849$ to the nearest hundredth.

```answer
Number(Fraction("12.68"), form="decimal")
```

## 5.2 Decimal Operations

[5.2 Decimal Operations](lesson:math/prealgebra-2e/5.2).

**3.** Subtract $20 - 7.36$.

```answer
Number(Fraction("12.64"), form="decimal")
```

**4.** Multiply $3.4 \times 0.25$.

```answer
Number(Fraction("0.85"), form="decimal")
```

**5.** Divide $5.13 \div 0.9$.

```answer
Number(Fraction("5.7"), form="decimal")
```

## 5.3 Decimals and Fractions

[5.3 Decimals and Fractions](lesson:math/prealgebra-2e/5.3).

**6.** Write $\frac{7}{20}$ as a decimal.

```answer
Number(Fraction(7, 20), form="decimal")
```

**7.** A circle has radius $4$ inches. What is its area, in square inches, with $\pi \approx 3.14$?

```answer
Number(Fraction("50.24"), form="decimal")
```

## 5.4 Solve Equations with Decimals

[5.4 Solve Equations with Decimals](lesson:math/prealgebra-2e/5.4).

**8.** Solve $0.8x = 5.6$.

```answer
Solutions([7])
```

**9.** Solve $y + 4.25 = 1.7$.

```answer
Solutions([Fraction("-2.55")], variable="y")
```

## 5.5 Averages and Probability

[5.5 Averages and Probability](lesson:math/prealgebra-2e/5.5).

**10.** Find the mean of $12$, $15$, $9$, $20$ and $14$.

```answer
Number(14)
```

**11.** Find the median of $7$, $3$, $12$, $5$, $9$, $10$.

```answer
Number(8)
```

## 5.6 Ratios and Rate

[5.6 Ratios and Rate](lesson:math/prealgebra-2e/5.6).

**12.** Write the ratio of $28$ to $63$ as a fraction in simplest form.

```answer
Number(Fraction(4, 9), form="fraction")
```

**13.** A $12$-pack of juice costs \$5.40. What is the price per bottle, in dollars?

```answer
Number(Fraction("0.45"), places=2)
```

## 5.7 Simplify and Use Square Roots

[5.7 Simplify and Use Square Roots](lesson:math/prealgebra-2e/5.7).

**14.** Simplify $\sqrt{121} - \sqrt{25}$.

```answer
Number(6)
```

**15.** Approximate $\sqrt{40}$ to the nearest tenth.

```answer
Number("sqrt(40)", places=1)
```

## Mixed Problems

**16.** Sam bought $3.5$ pounds of apples at \$1.80 a pound and a melon for \$2.95. What did he spend, in dollars?

```answer
Number(Fraction("9.25"), places=2)
```

**17.** The mean of four numbers is $6.5$. Three of them are $5$, $7.2$ and $8.3$. What is the fourth?

```answer
Number(Fraction("5.5"), form="decimal")
```

## Lab

The lab is a game, Decimal Darts: a decimal is named, and you click where it is on a number line. The closer the click, the more points; ten throws make a game, and your best score is kept. **Run the lab** (F5), press **Start** and click on the line.

Then change the program:

1. Find `new_target` in `Form1`. Make the targets fractions sometimes (*click on 3/8*).
2. Zoom the line in after five throws, so the last five need hundredths.

---

Adapted from "Chapter 5: Review Exercises" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/5-review-exercises>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
