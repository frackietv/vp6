# 5.5 Averages and Probability

## Learning Objectives

- Find the mean of a set of numbers.
- Find the median of a set of numbers.
- Find the mode of a set of numbers.
- Apply the basic definition of probability.

## Be Prepared

**1.** Simplify $\frac{4 + 9 + 11}{3}$.

```answer
Number(8)
```

**2.** Write $\frac{3}{8}$ as a decimal.

```answer
Number(Fraction(3, 8), form="decimal")
```

If you missed the first, go back to [4.3 Multiply and Divide Mixed Numbers and Complex Fractions](lesson:math/prealgebra-2e/4.3); the second, [5.3 Decimals and Fractions](lesson:math/prealgebra-2e/5.3).

This lesson follows [5.4 Solve Equations with Decimals](lesson:math/prealgebra-2e/5.4) on the learning path.

## The Mean

The **mean** of a set of numbers, the everyday *average*, is their sum divided by how many there are:

$$\text{mean} = \frac{\text{sum of the values}}{\text{number of values}}$$

**Example 1.** A student's quiz scores are $78$, $85$, $92$, $70$ and $95$. Find the mean.

*Solution.* $\frac{78 + 85 + 92 + 70 + 95}{5} = \frac{420}{5} = 84$.

**Try it.** Find the mean of $3.2$, $4.5$, $2.9$ and $5.4$.

```answer
Number(Fraction(4), form="decimal")
```

## The Median

The **median** is the middle value once the numbers are in order. With an even number of values there are two in the middle: the median is their mean.

**Example 2.** Find the median of $14$, $9$, $21$, $9$, $17$, $12$.

*Solution.* In order: $9, 9, 12, 14, 17, 21$. The middle two are $12$ and $14$: the median is $13$.

**Try it.** Find the median of $41$, $36$, $52$, $38$, $47$.

```answer
Number(41)
```

Unlike the mean, the median isn't pulled far by one extreme value: the median of $1, 2, 3, 4, 100$ is $3$, its mean $22$.

## The Mode

The **mode** is the value that appears most often. A set can have more than one mode, or none (when every value appears once).

**Try it.** Find the mode of $6, 3, 8, 6, 2, 8, 6, 5$.

```answer
Number(6)
```

## Probability

The **probability** of an event is how likely it is: a number from $0$ (impossible) to $1$ (certain). When every outcome is equally likely,

$$\text{probability of an event} = \frac{\text{number of outcomes in the event}}{\text{total number of outcomes}}$$

**Example 3.** A bag holds $3$ red, $5$ blue and $2$ green marbles. One is picked without looking. What is the probability it is blue?

*Solution.* $\frac{5}{10} = \frac{1}{2} = 0.5$.

**Try it.** A fair die is rolled. What is the probability of a number greater than $4$? Give a fraction.

```answer
Number(Fraction(1, 3), form="simplest")
```

**Try it.** A spinner has $8$ equal sections, $3$ of them yellow. What is the probability of *not* landing on yellow, as a decimal?

```answer
Number(Fraction(5, 8), form="decimal")
```

## Key Concepts

- **Mean:** the sum divided by the count.
- **Median:** the middle value in order (the mean of the middle two for an even count).
- **Mode:** the most frequent value.
- **Probability:** favourable outcomes over all outcomes, from $0$ to $1$.

## Key Terms

**mean**: the sum of the values divided by how many there are. **median**: the middle value. **mode**: the most frequent value. **probability**: how likely an event is, from 0 to 1.

## Lab

The lab has two parts. **Run the lab** (F5). In **Data**, type numbers separated by commas: they are drawn as a dot plot with the mean, median and mode marked. In **Dice**, roll a die many times: the bars show how often each face came up, and the fraction of sixes gets closer to $\frac{1}{6}$ the more you roll.

Then change the program:

1. Find `summary` in `Form1` and add the *range*: the largest value minus the smallest.
2. Roll two dice and count their totals: which total is most likely? Why?

---

Adapted from "5.5 Averages and Probability" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/5-5-averages-and-probability>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
