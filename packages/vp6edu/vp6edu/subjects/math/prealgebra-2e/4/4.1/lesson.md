# 4.1 Visualize Fractions

## Learning Objectives

- Understand the meaning of fractions.
- Model improper fractions and mixed numbers.
- Convert between improper fractions and mixed numbers.
- Model equivalent fractions and find them.
- Locate fractions and mixed numbers on the number line.
- Order fractions and mixed numbers.

## Be Prepared

**1.** Simplify $5 \cdot 2 + 1$.

```answer
Number(11)
```

**2.** Find the LCM of $4$ and $6$.

```answer
Number(12)
```

**3.** Which is true?

```answer
Choice("B", ["-5 > -2", "-5 < -2"])
```

If you missed the first, go back to [2.1 Use the Language of Algebra](lesson:math/prealgebra-2e/2.1); the second, [2.5 Prime Factorization and the Least Common Multiple](lesson:math/prealgebra-2e/2.5); the third, [3.1 Introduction to Integers](lesson:math/prealgebra-2e/3.1).

This lesson follows [3.5 Solve Equations Using Integers; The Division Property of Equality](lesson:math/prealgebra-2e/3.5) on the learning path.

## What a Fraction Means

A **fraction** $\frac{a}{b}$ is part of a whole: the whole is cut into $b$ equal parts and $a$ of them are taken. The bottom number $b$ is the **denominator** (how many parts make the whole), the top number $a$ the **numerator** (how many parts are taken). A pizza cut into $8$ slices with $3$ eaten: $\frac{3}{8}$ of it is gone, $\frac{5}{8}$ is left.

A denominator can't be $0$: a whole can't be cut into no parts.

**Try it.** A bar is cut into $7$ equal parts and $4$ are shaded. What fraction is shaded? Give it as $a/b$.

```answer
Number(Fraction(4, 7))
```

## Improper Fractions and Mixed Numbers

A fraction whose numerator is less than its denominator, such as $\frac{3}{8}$, is **proper**: less than one whole. One whose numerator is at least its denominator, such as $\frac{11}{4}$, is **improper**: one whole or more. $\frac{11}{4}$ is eleven quarters: two whole bars of four quarters and three quarters more, the **mixed number** $2\frac{3}{4}$.

**From improper to mixed:** divide. $11 \div 4 = 2$ R $3$, so $\frac{11}{4} = 2\frac{3}{4}$.

**From mixed to improper:** multiply the whole number by the denominator and add the numerator. $3\frac{2}{5} = \frac{3 \cdot 5 + 2}{5} = \frac{17}{5}$.

**Example 1.** Write $\frac{23}{6}$ as a mixed number.

*Solution.* $23 \div 6 = 3$ R $5$: $3\frac{5}{6}$.

**Try it.** Write $\frac{29}{8}$ as a mixed number (type it as `3 5/8`).

```answer
Number(Fraction(29, 8), form="mixed")
```

**Try it.** Write $4\frac{2}{7}$ as an improper fraction.

```answer
Number(Fraction(30, 7), form="fraction")
```

## Equivalent Fractions

Fractions with the same value are **equivalent**: $\frac{1}{2}$, $\frac{2}{4}$ and $\frac{3}{6}$ shade the same part of a bar. Multiplying the numerator and the denominator by the same number (not $0$) gives an equivalent fraction:

$$\frac{a}{b} = \frac{a \cdot c}{b \cdot c}$$

**Example 2.** Find a fraction equivalent to $\frac{3}{5}$ with denominator $20$.

*Solution.* $5 \cdot 4 = 20$, so multiply the top by $4$ too: $\frac{12}{20}$.

**Try it.** $\frac{2}{3} = \frac{?}{24}$. What is the numerator?

```answer
Number(16)
```

## Fractions on the Number Line

To place $\frac{a}{b}$, cut each unit of the number line into $b$ equal parts and count $a$ of them from $0$. A mixed number $2\frac{1}{3}$ is a third of the way from $2$ to $3$. A negative fraction is on the left of $0$: $-\frac{3}{4}$ is three quarters to the left.

## Ordering Fractions

The fraction further right on the number line is greater. With the same denominator, the one with the bigger numerator is greater: $\frac{5}{9} > \frac{2}{9}$. For negatives it turns round: $-\frac{5}{9} < -\frac{2}{9}$.

**Example 3.** Which is greater, $-\frac{1}{3}$ or $-\frac{1}{4}$?

*Solution.* $\frac{1}{3} > \frac{1}{4}$, so $-\frac{1}{3}$ is further left: $-\frac{1}{4}$ is greater.

**Try it.** Which is true?

```answer
Choice("A", ["-2/3 < -1/3", "-2/3 > -1/3"])
```

## Key Concepts

- In $\frac{a}{b}$, $b$ (the **denominator**) is how many equal parts make a whole; $a$ (the **numerator**) how many are taken.
- An **improper fraction** is one whole or more; it can be written as a **mixed number**, and back.
- $\frac{a}{b} = \frac{a \cdot c}{b \cdot c}$: **equivalent fractions**.
- On the number line, greater fractions are further right.

## Key Terms

**fraction**: part of a whole, $\frac{a}{b}$. **numerator**: the top number. **denominator**: the bottom number. **mixed number**: a whole number and a proper fraction. **equivalent fractions**: fractions with the same value.

## Lab

The lab draws fraction bars. **Run the lab** (F5) and choose a numerator and a denominator with the sliders: the bars are cut into that many parts and that many are shaded, as many whole bars as the fraction needs, with the mixed number and the fraction's place on a number line. Tick **Compare with** and choose another denominator: the lab finds the equivalent fraction with that denominator, if there is one.

Then change the program:

1. Find `mixed` in `Form1` and make it write the whole number and the fraction in words: *two and three quarters*.
2. Let the numerator go negative and draw the bars to the left of $0$.

---

Adapted from "4.1 Visualize Fractions" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/4-1-visualize-fractions>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
