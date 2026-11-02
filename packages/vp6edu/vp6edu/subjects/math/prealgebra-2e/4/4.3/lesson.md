# 4.3 Multiply and Divide Mixed Numbers and Complex Fractions

## Learning Objectives

- Multiply and divide mixed numbers.
- Translate phrases into expressions with fractions.
- Simplify complex fractions.
- Simplify expressions written with a fraction bar.

## Be Prepared

**1.** Write $3\frac{1}{4}$ as an improper fraction.

```answer
Number(Fraction(13, 4), form="fraction")
```

**2.** Divide $\frac{3}{8} \div \frac{9}{16}$.

```answer
Number(Fraction(2, 3), form="simplest")
```

If you missed the first, go back to [4.1 Visualize Fractions](lesson:math/prealgebra-2e/4.1); the second, [4.2 Multiply and Divide Fractions](lesson:math/prealgebra-2e/4.2).

## Multiplying and Dividing Mixed Numbers

Write each mixed number as an improper fraction first, then multiply or divide as with any fractions. Write the answer as a mixed number if it is improper.

**Example 1.** Multiply $2\frac{2}{3} \cdot 1\frac{1}{8}$.

*Solution.* $\frac{8}{3} \cdot \frac{9}{8} = \frac{72}{24} = 3$.

**Example 2.** Divide $4\frac{1}{2} \div 1\frac{1}{5}$.

*Solution.* $\frac{9}{2} \div \frac{6}{5} = \frac{9}{2} \cdot \frac{5}{6} = \frac{45}{12} = \frac{15}{4} = 3\frac{3}{4}$.

**Try it.** Multiply $3\frac{1}{3} \cdot 2\frac{1}{4}$.

```answer
Number(Fraction(15, 2), form="simplest", mistakes={"6 1/12": "Don't multiply the whole numbers and the fractions apart: make improper fractions first."})
```

**Try it.** Divide $5\frac{1}{4} \div 2\frac{1}{3}$.

```answer
Number(Fraction(9, 4), form="simplest")
```

## Translating Phrases

*The product of $\frac{2}{3}$ and $x$* is $\frac{2}{3}x$; *the quotient of $a$ and $\frac{1}{4}$* is $\frac{a}{\frac{1}{4}}$, or $a \div \frac{1}{4}$.

**Example 3.** Translate and simplify: *the quotient of $-\frac{5}{6}$ and $\frac{10}{3}$*.

*Solution.* $-\frac{5}{6} \div \frac{10}{3} = -\frac{5}{6} \cdot \frac{3}{10} = -\frac{1}{4}$.

## Complex Fractions

A **complex fraction** has a fraction in its numerator, its denominator or both: $\frac{\frac{3}{4}}{\frac{5}{8}}$. Its main bar means *divide*: rewrite it as a division and simplify.

**Example 4.** Simplify $\frac{\frac{3}{4}}{\frac{5}{8}}$.

*Solution.* $\frac{3}{4} \div \frac{5}{8} = \frac{3}{4} \cdot \frac{8}{5} = \frac{6}{5}$.

**Try it.** Simplify $\frac{-\frac{2}{9}}{\frac{4}{3}}$.

```answer
Number(Fraction(-1, 6), form="simplest")
```

## The Fraction Bar Groups

A fraction bar is a grouping symbol: simplify the numerator and the denominator first, then divide.

**Example 5.** Simplify $\frac{4 + 3 \cdot 6}{2^2 - 15}$.

*Solution.* The top: $4 + 18 = 22$; the bottom: $4 - 15 = -11$. $\frac{22}{-11} = -2$.

**Try it.** Simplify $\frac{9 - 3^2 + 12}{6 \cdot 4}$.

```answer
Number(Fraction(1, 2), form="simplest")
```

A negative sign can go in front of the fraction, on the numerator or on the denominator: $-\frac{a}{b} = \frac{-a}{b} = \frac{a}{-b}$.

## Key Concepts

- Mixed numbers are multiplied and divided as improper fractions.
- A **complex fraction** is a division: $\frac{\frac{a}{b}}{\frac{c}{d}} = \frac{a}{b} \div \frac{c}{d}$.
- A fraction bar groups: simplify above and below it first.

## Key Terms

**complex fraction**: a fraction with a fraction in its numerator or denominator.

## Lab

The lab divides by fitting pieces. **Run the lab** (F5) and set the two mixed numbers: the first is drawn as bars, and copies of the second are laid along them, one after another, as many as fit. The number of copies, with the part of one that is left over, is the quotient.

Then change the program:

1. Find `quotient_text` in `Form1` and show the work: both mixed numbers as improper fractions and the multiplication by the reciprocal.
2. Add a **Multiply** mode that draws the first number that many times (whole copies and a part).

---

Adapted from "4.3 Multiply and Divide Mixed Numbers and Complex Fractions" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/4-3-multiply-and-divide-mixed-numbers-and-complex-fractions>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
