# 3.2 Add Integers

## Learning Objectives

- Model the addition of integers with counters.
- Add integers, with the same signs and with different signs.
- Evaluate expressions that add integers.
- Translate word phrases into sums of integers.
- Add integers in applications.

## Be Prepared

**1.** Which is greater, $-8$ or $-3$?

```answer
Number(-3)
```

**2.** Simplify $|-17|$.

```answer
Number(17)
```

If you missed either, go back to [3.1 Introduction to Integers](lesson:math/prealgebra-2e/3.1).

## Modelling with Counters

Use two colours of counters: a light one for $+1$ and a dark one for $-1$. A light and a dark counter together make $0$, a **neutral pair** (or zero pair): they cancel.

- $3 + 4$: three light and four light make seven light: $7$.
- $-3 + (-4)$: three dark and four dark: seven dark, $-7$.
- $-3 + 4$: three dark and four light. Three neutral pairs cancel, leaving one light: $1$.
- $3 + (-4)$: three neutral pairs again, leaving one dark: $-1$.

## Adding Integers

The counters show two rules:

- **Same signs:** add the absolute values and keep the common sign. $-9 + (-6) = -15$.
- **Different signs:** subtract the smaller absolute value from the larger, and take the sign of the number with the larger absolute value. $-9 + 6 = -3$; $9 + (-6) = 3$.

**Example 1.** Add $-24 + (-38)$.

*Solution.* Same signs: $24 + 38 = 62$, negative: $-62$.

**Example 2.** Add $-47 + 29$.

*Solution.* Different signs: $47 - 29 = 18$; $-47$ has the larger absolute value, so the sum is $-18$.

**Try it.** Add $-35 + (-17)$.

```answer
Number(-52)
```

**Try it.** Add $64 + (-81)$.

```answer
Number(-17, mistakes={"17": "81 has the larger absolute value, and it's negative."})
```

With more than two numbers, add from left to right, or add the positives and the negatives separately and then combine: $-5 + 12 + (-8) + 3 = (12 + 3) + (-5 + (-8)) = 15 + (-13) = 2$.

**Try it.** Add $-14 + 6 + (-9) + 20$.

```answer
Number(3)
```

## Evaluating Expressions

**Example 3.** Evaluate $x + 7$ when $x = -12$.

*Solution.* $-12 + 7 = -5$.

**Try it.** Evaluate $n + (-15)$ when $n = 8$.

```answer
Number(-7)
```

## Translating and Applications

*The sum of $-6$ and $10$, increased by $-3$* is $-6 + 10 + (-3) = 1$.

**Example 4.** The temperature at dawn is $-8$°F; by noon it has risen $21$ degrees. What is it at noon?

*Solution.* $-8 + 21 = 13$°F.

**Example 5.** A football team loses $7$ yards, gains $3$, then loses $12$. What is the total change?

*Solution.* $-7 + 3 + (-12) = -16$: a loss of $16$ yards.

**Try it.** Ana's account has a balance of $-40$ dollars (she owes the bank). She deposits \$95. What is the new balance, in dollars?

```answer
Number(55)
```

## Key Concepts

- A positive and a negative counter make a **neutral pair**: $1 + (-1) = 0$.
- **Same signs:** add the absolute values, keep the sign.
- **Different signs:** subtract the absolute values, take the sign of the larger.

## Lab

The lab models a sum with counters: yellow for $+1$, red for $-1$. **Run the lab** (F5), choose the two numbers with the sliders and press **Cancel Pairs**: neutral pairs (one yellow and one red) vanish one at a time, and what is left is the sum.

Then change the program:

1. Find `tmrCancel_Timer` in `Form1`: it takes the pairs away. Leave them on the mat instead, drawn faded and crossed out, so you can still see what cancelled.
2. Add a third slider so the lab adds three integers.

---

Adapted from "3.2 Add Integers" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/3-2-add-integers>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
