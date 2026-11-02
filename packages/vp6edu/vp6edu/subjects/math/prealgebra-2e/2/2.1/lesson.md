# 2.1 Use the Language of Algebra

## Learning Objectives

- Tell variables from constants.
- Read and write the symbols of algebra: operations, equality and inequality, grouping.
- Tell expressions from equations.
- Write and simplify exponents.
- Simplify an expression with the order of operations.

## Be Prepared

**1.** Add $259 + 486$.

```answer
Number(745)
```

**2.** Multiply $37 \times 24$.

```answer
Number(888)
```

**3.** Divide $1{,}128 \div 47$.

```answer
Number(24)
```

If you missed the first, go back to [1.2 Add Whole Numbers](lesson:math/prealgebra-2e/1.2); the second, [1.4 Multiply Whole Numbers](lesson:math/prealgebra-2e/1.4); the third, [1.5 Divide Whole Numbers](lesson:math/prealgebra-2e/1.5).

## Variables and Constants

A **variable** is a letter standing for a number that can change; a **constant** is a number that doesn't. If Maya is $4$ years older than her brother, and her brother is $b$ years old, Maya is $b + 4$: $b$ is a variable (it grows every year), $4$ a constant (it never changes).

Any letter will do for a variable, but $x$, $y$, $a$, $b$ and $n$ are the usual ones.

**Example 1.** In $3n + 7$, which is the variable and which are constants?

*Solution.* $n$ is the variable; $3$ and $7$ are constants.

## The Symbols of Algebra

The four operations are written as in arithmetic, with one change: the $\times$ sign looks too much like an $x$, so algebra multiplies with a dot, parentheses or nothing at all.

| Operation | Written | Read as | The result is |
|---|---|---|---|
| addition | $a + b$ | $a$ plus $b$ | the sum of $a$ and $b$ |
| subtraction | $a - b$ | $a$ minus $b$ | the difference of $a$ and $b$ |
| multiplication | $a \cdot b$, $ab$, $(a)(b)$, $a(b)$ | $a$ times $b$ | the product of $a$ and $b$ |
| division | $a \div b$, $a / b$, $\frac{a}{b}$ | $a$ divided by $b$ | the quotient of $a$ and $b$ |

To compare two numbers, write $=$ (is equal to), $\ne$ (is not equal to), $<$ (is less than), $>$ (is greater than), $\le$ (is less than or equal to) or $\ge$ (is greater than or equal to). On a number line, the smaller number is the one further left: $3 < 8$ and $8 > 3$ say the same thing.

**Example 2.** Is $17 < 29$ true or false?

*Solution.* $17$ is to the left of $29$ on the number line, so $17 < 29$ is true.

**Try it.** Which is true?

```answer
Choice("B", ["14 > 41", "14 < 41", "14 = 41", "41 < 14"])
```

**Grouping symbols** (parentheses $(\,)$, brackets $[\,]$ and braces $\{\,\}$) hold things together: what is inside is worked out first.

## Expressions and Equations

An **expression** is a number, a variable, or numbers and variables joined by operations: $5 + 9$, $4x$, $2y - 3$. It is like a phrase in English: it doesn't make a statement.

An **equation** is two expressions joined by an equal sign: $x + 6 = 11$. It is like a sentence: it says something, true or false.

**Example 3.** Is $8 \cdot 3 = 24$ an expression or an equation? And $7y - 2$?

*Solution.* $8 \cdot 3 = 24$ has an equal sign: an equation. $7y - 2$ has none: an expression.

**Try it.** Which of these is an equation?

```answer
Choice("C", ["12 - 5", "3x + 1", "y + 4 = 10", "6 · 7"])
```

## Exponents

Multiplying the same number again and again is written with an **exponent**: $2 \cdot 2 \cdot 2 \cdot 2 \cdot 2 = 2^5$. The $2$ is the **base**, the $5$ the exponent, and $2^5$ is read *2 to the fifth power*. A second power is a **square** ($7^2$, *seven squared*), a third a **cube** ($4^3$, *four cubed*).

**Example 4.** Simplify $3^4$.

*Solution.* $3^4 = 3 \cdot 3 \cdot 3 \cdot 3 = 81$.

**Try it.** Simplify $5^3$.

```answer
Number(125)
```

## The Order of Operations

Without an agreement, $2 + 3 \cdot 4$ could be $20$ or $14$. Mathematicians agree on this order:

1. **Parentheses** and other grouping symbols first, from the innermost.
2. **Exponents.**
3. **Multiplication and division**, from left to right.
4. **Addition and subtraction**, from left to right.

So $2 + 3 \cdot 4 = 2 + 12 = 14$. A way to remember it: *Please Excuse My Dear Aunt Sally*.

**Example 5.** Simplify $18 \div 6 \cdot 3 - 2^2$.

*Solution.*

- Exponents: $18 \div 6 \cdot 3 - 4$.
- Multiplication and division from left to right: $3 \cdot 3 - 4$, then $9 - 4$.
- Subtraction: $5$.

**Example 6.** Simplify $5 + 2[12 - (4 + 3)]$.

*Solution.* The innermost parentheses first: $4 + 3 = 7$, so $5 + 2[12 - 7] = 5 + 2[5] = 5 + 10 = 15$.

**Try it.** Simplify $30 - 4 \cdot 6 \div 3$.

```answer
Number(22, mistakes={"52": "Multiply and divide before you subtract.", "6": "Work left to right: 4 · 6 first, then divide by 3."})
```

**Try it.** Simplify $(9 - 3)^2 + 4 \cdot 2$.

```answer
Number(44)
```

## Key Concepts

- A **variable** stands for a number that can change; a **constant** doesn't change.
- In algebra, $ab$, $a \cdot b$ and $a(b)$ all mean multiplication.
- An **expression** is a phrase; an **equation** is a sentence with an equal sign.
- $a^n$ means $n$ factors of $a$.
- **Order of operations:** grouping, exponents, multiplication and division (left to right), addition and subtraction (left to right).

## Key Terms

**variable**: a letter standing for a number that can change. **constant**: a number that doesn't change. **expression**: numbers, variables and operations. **equation**: two expressions joined by an equal sign. **exponent**: how many times the base is a factor.

## Lab

The lab works out an expression one operation at a time, in the order of operations. **Run the lab** (F5), type an expression such as `18 / 6 * 3 - 2^2` and press **Step**: the operation about to be done is shown, then done. **All** finishes it at once.

Then change the program:

1. Find `next_step` in `Form1`: it finds the operation done next. Make it count the steps and show the count when the expression is a single number.
2. Change the order to *add before multiplying* (swap the precedences in `PRECEDENCE`) and see how $2 + 3 \cdot 4$ comes out. Why does everyone need to agree on one order?

---

Adapted from "2.1 Use the Language of Algebra" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/2-1-use-the-language-of-algebra>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
