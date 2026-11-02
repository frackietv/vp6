# Chapter 4 Review: Fractions

This review goes over the chapter a section at a time, then mixes them in problems. Each part links back to its lesson: if a Try It goes wrong, read that lesson again before going on. The Exercises tab has a mixture from every section.

## 4.1 Visualize Fractions

Mixed numbers, equivalent fractions and order: [4.1 Visualize Fractions](lesson:math/prealgebra-2e/4.1).

**1.** Write $\frac{37}{6}$ as a mixed number.

```answer
Number(Fraction(37, 6), form="mixed")
```

**2.** $\frac{4}{9} = \frac{?}{63}$. What is the numerator?

```answer
Number(28)
```

## 4.2 Multiply and Divide Fractions

Simplifying, multiplying, reciprocals and dividing: [4.2 Multiply and Divide Fractions](lesson:math/prealgebra-2e/4.2).

**3.** Simplify $\frac{54}{90}$.

```answer
Number(Fraction(3, 5), form="simplest")
```

**4.** Multiply $\frac{6}{25} \cdot \frac{10}{9}$.

```answer
Number(Fraction(4, 15), form="simplest")
```

**5.** Divide $-\frac{7}{8} \div \frac{21}{4}$.

```answer
Number(Fraction(-1, 6), form="simplest")
```

## 4.3 Multiply and Divide Mixed Numbers and Complex Fractions

[4.3 Multiply and Divide Mixed Numbers and Complex Fractions](lesson:math/prealgebra-2e/4.3).

**6.** Multiply $1\frac{3}{5} \cdot 3\frac{3}{4}$.

```answer
Number(6)
```

**7.** Simplify $\frac{\frac{5}{6}}{\frac{10}{3}}$.

```answer
Number(Fraction(1, 4), form="simplest")
```

## 4.4 Add and Subtract Fractions with Common Denominators

[4.4 Add and Subtract Fractions with Common Denominators](lesson:math/prealgebra-2e/4.4).

**8.** Add $\frac{5}{14} + \frac{11}{14}$.

```answer
Number(Fraction(8, 7), form="simplest")
```

## 4.5 Add and Subtract Fractions with Different Denominators

[4.5 Add and Subtract Fractions with Different Denominators](lesson:math/prealgebra-2e/4.5).

**9.** Add $\frac{5}{6} + \frac{4}{9}$.

```answer
Number(Fraction(23, 18), form="simplest")
```

**10.** Subtract $\frac{3}{10} - \frac{4}{15}$.

```answer
Number(Fraction(1, 30), form="simplest")
```

## 4.6 Add and Subtract Mixed Numbers

[4.6 Add and Subtract Mixed Numbers](lesson:math/prealgebra-2e/4.6).

**11.** Subtract $9\frac{1}{5} - 4\frac{3}{5}$.

```answer
Number(Fraction(23, 5), form="mixed")
```

**12.** Add $2\frac{5}{6} + 1\frac{3}{4}$.

```answer
Number(Fraction(55, 12), form="mixed")
```

## 4.7 Solve Equations with Fractions

[4.7 Solve Equations with Fractions](lesson:math/prealgebra-2e/4.7).

**13.** Solve $\frac{4}{7}x = 20$.

```answer
Solutions([35])
```

**14.** Solve $y - \frac{3}{4} = -\frac{1}{6}$.

```answer
Solutions([Fraction(7, 12)], variable="y")
```

## Mixed Problems

**Example.** A recipe needs $2\frac{1}{4}$ cups of flour. How much is needed for $\frac{2}{3}$ of the recipe?

*Solution.* $\frac{9}{4} \cdot \frac{2}{3} = \frac{18}{12} = 1\frac{1}{2}$ cups.

**15.** A rope $12\frac{1}{2}$ feet long is cut into pieces $1\frac{1}{4}$ feet long. How many pieces are there?

```answer
Number(10)
```

**16.** Evaluate $\frac{a + b}{a - b}$ when $a = \frac{1}{2}$ and $b = \frac{1}{3}$.

```answer
Number(5)
```

## Lab

The lab is a game, Fraction Sprint: one minute of fraction sums, differences, products and quotients, with your best score kept from game to game. **Run the lab** (F5), press **Start** and type each answer in simplest form (`3/4`, `-5/6`, `2 1/3` or a whole number), then Enter.

Then change the program:

1. Find `new_question` in `Form1`. Add mixed-number questions.
2. Keep a list of the questions missed, with their answers, and show it when the time is up.

---

Adapted from "Chapter 4: Review Exercises" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/4-review-exercises>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
