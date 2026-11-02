# 4.5 Add and Subtract Fractions with Different Denominators

## Learning Objectives

- Find the least common denominator (LCD).
- Convert fractions to equivalent fractions with the LCD.
- Add and subtract fractions with different denominators.
- Identify and use fraction operations.
- Use the order of operations to simplify complex fractions.
- Evaluate variable expressions with fractions.

## Be Prepared

**1.** Find the LCM of $8$ and $12$.

```answer
Number(24)
```

**2.** $\frac{5}{6} = \frac{?}{42}$. What is the numerator?

```answer
Number(35)
```

**3.** Add $\frac{7}{18} + \frac{5}{18}$.

```answer
Number(Fraction(2, 3), form="simplest")
```

If you missed the first, go back to [2.5 Prime Factorization and the Least Common Multiple](lesson:math/prealgebra-2e/2.5); the second, [4.1 Visualize Fractions](lesson:math/prealgebra-2e/4.1); the third, [4.4 Add and Subtract Fractions with Common Denominators](lesson:math/prealgebra-2e/4.4).

## The Least Common Denominator

Halves and thirds can't be counted together: the slices are different sizes. Cut both into sixths and they can: $\frac{1}{2} = \frac{3}{6}$ and $\frac{1}{3} = \frac{2}{6}$, so $\frac{1}{2} + \frac{1}{3} = \frac{5}{6}$.

The **least common denominator** (LCD) of two fractions is the LCM of their denominators: the smallest size of piece both can be cut into.

**Example 1.** Find the LCD of $\frac{7}{12}$ and $\frac{5}{18}$.

*Solution.* $12 = 2^2 \cdot 3$, $18 = 2 \cdot 3^2$: the LCD is $2^2 \cdot 3^2 = 36$.

**Try it.** Find the LCD of $\frac{3}{10}$ and $\frac{7}{15}$.

```answer
Number(30)
```

## Equivalent Fractions with the LCD

Multiply each fraction's numerator and denominator by what its denominator lacks of the LCD: $\frac{7}{12} = \frac{7 \cdot 3}{12 \cdot 3} = \frac{21}{36}$ and $\frac{5}{18} = \frac{5 \cdot 2}{18 \cdot 2} = \frac{10}{36}$.

## Adding and Subtracting

1. Find the LCD.
2. Rewrite each fraction with the LCD.
3. Add or subtract the numerators; keep the LCD.
4. Simplify.

**Example 2.** Add $\frac{7}{12} + \frac{5}{18}$.

*Solution.* $\frac{21}{36} + \frac{10}{36} = \frac{31}{36}$.

**Example 3.** Subtract $\frac{3}{4} - \frac{5}{6}$.

*Solution.* LCD $12$: $\frac{9}{12} - \frac{10}{12} = -\frac{1}{12}$.

**Try it.** Add $\frac{2}{5} + \frac{3}{8}$.

```answer
Number(Fraction(31, 40), form="simplest", mistakes={"5/13": "Don't add the denominators: rewrite both with the LCD, 40."})
```

**Try it.** Subtract $\frac{5}{9} - \frac{7}{12}$.

```answer
Number(Fraction(-1, 36), form="simplest")
```

**Try it.** Add $\frac{x}{4} + \frac{2}{3}$, as one fraction.

```answer
Expression("(3x + 8)/12")
```

## Which Operation?

To **multiply** or **divide** fractions, no common denominator is needed; to **add** or **subtract** them, it is. Read the sign before you start.

## The Order of Operations with Fractions

**Example 4.** Simplify $\frac{\frac{1}{2} + \frac{2}{3}}{\frac{3}{4} - \frac{1}{6}}$.

*Solution.* Top: $\frac{3}{6} + \frac{4}{6} = \frac{7}{6}$. Bottom: $\frac{9}{12} - \frac{2}{12} = \frac{7}{12}$. Divide: $\frac{7}{6} \cdot \frac{12}{7} = 2$.

**Try it.** Simplify $\left(\frac{1}{2}\right)^2 + \frac{2}{3} \cdot \frac{3}{8}$.

```answer
Number(Fraction(1, 2), form="simplest")
```

## Evaluating Expressions

**Example 5.** Evaluate $x + \frac{5}{6}$ when $x = -\frac{1}{4}$.

*Solution.* $-\frac{3}{12} + \frac{10}{12} = \frac{7}{12}$.

**Try it.** Evaluate $y - \frac{2}{5}$ when $y = \frac{1}{3}$.

```answer
Number(Fraction(-1, 15), form="simplest")
```

## Key Concepts

- The **LCD** of fractions is the LCM of their denominators.
- To add or subtract, rewrite the fractions with the LCD first.
- To multiply or divide, no common denominator is needed.

## Key Terms

**least common denominator (LCD)**: the least common multiple of the denominators.

## Lab

The lab lines up two fraction bars. **Run the lab** (F5) and set the two fractions: their bars are drawn one above the other, then both are cut again into the LCD's pieces, so they can be counted together. The sum (or difference) is the third bar.

Then change the program:

1. Find `lcd` in `Form1` and make it use any common denominator, the product of the denominators. Does the answer change? What changes?
2. Show the steps: each fraction rewritten with the LCD.

---

Adapted from "4.5 Add and Subtract Fractions with Different Denominators" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/4-5-add-and-subtract-fractions-with-different-denominators>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
