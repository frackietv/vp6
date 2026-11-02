# 5.3 Decimals and Fractions

## Learning Objectives

- Convert fractions to decimals.
- Order decimals and fractions.
- Simplify expressions using the order of operations.
- Find the circumference and area of circles.

## Be Prepared

**1.** Divide $0.24 \div 8$.

```answer
Number(Fraction("0.03"), form="decimal")
```

**2.** Order $0.64$ and $0.6$: which is greater?

```answer
Number(Fraction("0.64"), form="decimal")
```

If you missed either, go back to [5.2 Decimal Operations](lesson:math/prealgebra-2e/5.2) or [5.1 Decimals](lesson:math/prealgebra-2e/5.1).

## Fractions to Decimals

A fraction bar means divide: $\frac{a}{b} = a \div b$. Divide the numerator by the denominator, writing zeros after the decimal point as needed.

**Example 1.** Write $\frac{7}{8}$ as a decimal.

*Solution.* $7.000 \div 8 = 0.875$.

Some divisions never end: the remainders start to repeat, and so do the digits. $\frac{5}{11} = 0.454545\ldots$ is written $0.\overline{45}$: the bar covers the digits that repeat. A fraction in simplest form gives a decimal that ends exactly when its denominator has no prime factors but $2$ and $5$.

**Example 2.** Write $\frac{2}{3}$ and $\frac{5}{6}$ as decimals.

*Solution.* $0.666\ldots = 0.\overline{6}$ and $0.8333\ldots = 0.8\overline{3}$.

**Try it.** Write $\frac{9}{16}$ as a decimal.

```answer
Number(Fraction(9, 16), form="decimal")
```

**Try it.** Write $\frac{4}{9}$ as a decimal, rounded to the nearest thousandth.

```answer
Number(Fraction(4, 9), places=3)
```

## Ordering Fractions and Decimals

To compare a fraction and a decimal, write the fraction as a decimal.

**Example 3.** Which is greater, $\frac{3}{8}$ or $0.4$?

*Solution.* $\frac{3}{8} = 0.375 < 0.4$: $0.4$ is greater.

**Try it.** Which is the least: $\frac{3}{5}$, $0.58$, $\frac{5}{8}$?

```answer
Number(Fraction("0.58"), form="decimal")
```

## The Order of Operations

Expressions can mix fractions and decimals: write them all one way first (usually as decimals) and use the order of operations.

**Example 4.** Simplify $\frac{1}{4} \cdot 8.4 + 0.3^2$.

*Solution.* $0.25 \cdot 8.4 + 0.09 = 2.1 + 0.09 = 2.19$.

**Try it.** Simplify $\frac{1}{2}(6.4) - 1.2^2$.

```answer
Number(Fraction("1.76"), form="decimal")
```

## Circles

A circle's **radius** $r$ goes from the centre to the circle; its **diameter** $d = 2r$ goes across through the centre. Every circle's **circumference** (the distance round it) is a little more than three diameters: $C = \pi d = 2\pi r$, where $\pi \approx 3.14$ (or $\frac{22}{7}$). Its **area** is $A = \pi r^2$.

**Example 5.** A circle has radius $5$ cm. Find its circumference and area, with $\pi \approx 3.14$.

*Solution.* $C = 2(3.14)(5) = 31.4$ cm; $A = 3.14 \cdot 5^2 = 78.5$ square cm.

**Try it.** A round table has diameter $1.2$ metres. What is its circumference, in metres, with $\pi \approx 3.14$?

```answer
Number(Fraction("3.768"), form="decimal")
```

**Try it.** What is the area of a circle with radius $3$ feet, in square feet, with $\pi \approx 3.14$?

```answer
Number(Fraction("28.26"), form="decimal")
```

## Key Concepts

- $\frac{a}{b} = a \div b$: a fraction's decimal ends or repeats.
- Compare fractions and decimals by writing them all as decimals.
- **Circles:** $d = 2r$, $C = \pi d = 2\pi r$, $A = \pi r^2$, with $\pi \approx 3.14$.

## Key Terms

**repeating decimal**: a decimal whose digits repeat without end, written with a bar. **circumference**: the distance round a circle. **π**: the ratio of a circle's circumference to its diameter, about 3.14.

## Lab

The lab divides a fraction's numerator by its denominator, digit by digit, the way long division does. **Run the lab** (F5), set the fraction and press **Divide**: each step brings down a zero and writes a remainder. When a remainder comes back that was seen before, the digits from then on repeat: the lab marks them with the bar.

Then change the program:

1. Find `decimal_digits` in `Form1` and make it say how long the repeating part is. Which denominators below $20$ give the longest?
2. Add a second picture: a circle whose radius is the fraction, with its circumference and area.

---

Adapted from "5.3 Decimals and Fractions" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/5-3-decimals-and-fractions>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
