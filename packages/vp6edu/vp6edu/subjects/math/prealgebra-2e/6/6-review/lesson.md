# Chapter 6 Review: Percents

This review goes over the chapter a section at a time, then mixes them in problems. Each part links back to its lesson: if a Try It goes wrong, read that lesson again before going on. The Exercises tab has a mixture from every section.

## 6.1 Understand Percent

[6.1 Understand Percent](lesson:math/prealgebra-2e/6.1).

**1.** Write $64\%$ as a fraction in simplest form.

```answer
Number(Fraction(16, 25), form="simplest")
```

**2.** Write $\frac{7}{8}$ as a percent.

```answer
Number(Fraction(7, 8), form="percent")
```

**3.** Write $0.035$ as a percent.

```answer
Number(Fraction(35, 1000), form="percent")
```

## 6.2 Solve General Applications of Percent

[6.2 Solve General Applications of Percent](lesson:math/prealgebra-2e/6.2).

**4.** What is $85\%$ of $240$?

```answer
Number(204)
```

**5.** A town's population grew from $8{,}000$ to $9{,}200$. What was the percent increase?

```answer
Number(Fraction(15, 100), form="percent")
```

## 6.3 Solve Sales Tax, Commission, and Discount Applications

[6.3 Solve Sales Tax, Commission, and Discount Applications](lesson:math/prealgebra-2e/6.3).

**6.** A \$350 sofa is on sale for $20\%$ off. What is the sale price, in dollars?

```answer
Number(280)
```

**7.** A \$24 book has a $7.5\%$ sales tax. What is the total cost, in dollars?

```answer
Number(Fraction("25.8"), places=2)
```

## 6.4 Solve Simple Interest Applications

[6.4 Solve Simple Interest Applications](lesson:math/prealgebra-2e/6.4).

**8.** How much simple interest do \$3,200 earn at $4\%$ in $5$ years, in dollars?

```answer
Number(640)
```

**9.** A \$900 loan cost \$162 simple interest over $3$ years. What was the rate?

```answer
Number(Fraction(6, 100), form="percent")
```

## 6.5 Solve Proportions and their Applications

[6.5 Solve Proportions and their Applications](lesson:math/prealgebra-2e/6.5).

**10.** Solve $\frac{x}{42} = \frac{5}{7}$.

```answer
Solutions([30])
```

**11.** A printer prints $18$ pages in $4$ minutes. How many pages does it print in $10$ minutes?

```answer
Number(45)
```

## Mixed Problems

**Example.** A \$80 pair of boots is $25\%$ off, and then a $6\%$ sales tax is added. What is the final price?

*Solution.* Sale price $0.75 \cdot 80 = 60$; tax $0.06 \cdot 60 = 3.60$; total \$63.60.

**12.** A \$150 jacket is $30\%$ off, and then an $8\%$ sales tax is added. What is the final price, in dollars?

```answer
Number(Fraction("113.4"), places=2)
```

**13.** Lin earns a $5\%$ commission and wants to earn \$1,200 this month. How many dollars of sales does she need?

```answer
Number(24000)
```

## Lab

The lab is a game, Percent Sprint: one minute of percent questions (a percent of a number, a fraction as a percent, a percent as a decimal, a sale price), with your best score kept from game to game. **Run the lab** (F5), press **Start**, and type each answer, then Enter. A percent may be typed with or without the `%`.

Then change the program:

1. Find `new_question` in `Form1`. Add simple-interest questions.
2. Make the numbers friendlier at first and harder after ten right answers.

---

Adapted from "Chapter 6: Review Exercises" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/6-review-exercises>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
