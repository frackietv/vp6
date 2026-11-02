# 7.5 Systems of Measurement

## Learning Objectives

- Make unit conversions in the US system.
- Use mixed units of measurement in the US system.
- Make unit conversions in the metric system.
- Use mixed units of measurement in the metric system.
- Convert between the US and the metric systems of measurement.
- Convert between Fahrenheit and Celsius temperatures.

## Be Prepared

**1.** Multiply $\frac{3}{4} \cdot 16$.

```answer
Number(12)
```

**2.** Multiply $2.35 \times 1{,}000$.

```answer
Number(2350)
```

If you missed the first, go back to [4.2 Multiply and Divide Fractions](lesson:math/prealgebra-2e/4.2); the second, [5.2 Decimal Operations](lesson:math/prealgebra-2e/5.2).

This lesson follows [7.4 Properties of Identity, Inverses, and Zero](lesson:math/prealgebra-2e/7.4) on the learning path.

## Converting in the US System

The US system's units are related by numbers to remember:

| Length | Weight | Volume | Time |
|---|---|---|---|
| $1$ foot $= 12$ inches | $1$ pound $= 16$ ounces | $1$ cup $= 8$ fluid ounces | $1$ minute $= 60$ seconds |
| $1$ yard $= 3$ feet | $1$ ton $= 2{,}000$ pounds | $1$ pint $= 2$ cups | $1$ hour $= 60$ minutes |
| $1$ mile $= 5{,}280$ feet | | $1$ quart $= 2$ pints | $1$ day $= 24$ hours |
| | | $1$ gallon $= 4$ quarts | $1$ week $= 7$ days |

To convert, multiply by a **unit conversion factor**: a fraction equal to $1$, such as $\frac{12 \text{ inches}}{1 \text{ foot}}$, with the unit you want on top and the unit you have below, so it cancels.

**Example 1.** Convert $7$ feet to inches.

*Solution.* $7 \text{ ft} \cdot \frac{12 \text{ in}}{1 \text{ ft}} = 84$ inches.

**Example 2.** Convert $90$ minutes to hours.

*Solution.* $90 \text{ min} \cdot \frac{1 \text{ h}}{60 \text{ min}} = 1.5$ hours.

**Try it.** Convert $5$ yards to feet.

```answer
Number(15)
```

**Try it.** Convert $56$ ounces to pounds.

```answer
Number(Fraction(7, 2), form="any")
```

## Mixed Units

Measurements such as $5$ feet $8$ inches use two units. To add or subtract them, work with each unit, then carry or borrow: $8$ in $+ 7$ in $= 15$ in $= 1$ ft $3$ in.

**Try it.** A board $6$ ft $4$ in long has $2$ ft $9$ in cut off. How many inches are left?

```answer
Number(43)
```

## The Metric System

Metric units grow by tens. The base units are the **metre** (length), the **gram** (mass) and the **litre** (volume); prefixes multiply them:

| kilo- | hecto- | deka- | (base) | deci- | centi- | milli- |
|---|---|---|---|---|---|---|
| $1{,}000$ | $100$ | $10$ | $1$ | $0.1$ | $0.01$ | $0.001$ |

So converting moves the decimal point: $3.2$ km $= 3{,}200$ m; $450$ mg $= 0.45$ g; $75$ cm $= 0.75$ m.

**Try it.** Convert $2.6$ kilograms to grams.

```answer
Number(2600)
```

**Try it.** Convert $380$ millilitres to litres.

```answer
Number(Fraction("0.38"), form="decimal")
```

## Between the Systems

Some conversions between the systems (all approximate except the inch):

| | |
|---|---|
| $1$ inch $= 2.54$ cm | $1$ kilogram $\approx 2.2$ pounds |
| $1$ mile $\approx 1.61$ km | $1$ litre $\approx 1.06$ quarts |
| $1$ metre $\approx 3.28$ feet | $1$ ounce $\approx 28.35$ grams |

**Try it.** Convert $12$ inches to centimetres.

```answer
Number(Fraction("30.48"), form="decimal")
```

## Temperature

Fahrenheit and Celsius are related by formulas:

$$C = \frac{5}{9}(F - 32) \qquad F = \frac{9}{5}C + 32$$

**Example 3.** Convert $77$°F to Celsius.

*Solution.* $\frac{5}{9}(77 - 32) = \frac{5}{9} \cdot 45 = 25$°C.

**Try it.** Convert $35$°C to Fahrenheit.

```answer
Number(95)
```

## Key Concepts

- To convert, multiply by a unit conversion factor equal to $1$, the unit you want on top.
- Mixed units: work with each unit, then carry or borrow.
- Metric units go by powers of ten: move the decimal point.
- $C = \frac{5}{9}(F - 32)$; $F = \frac{9}{5}C + 32$.

## Key Terms

**unit conversion factor**: a ratio of equal measures in different units, equal to 1. **metric system**: the system of units built on the metre, gram and litre, by powers of ten.

## Lab

The lab is a unit converter that shows its work. **Run the lab** (F5), type an amount, choose its unit and the unit to convert to: the lab chains the conversion factors that take it there (feet to inches to centimetres, say) and multiplies, with the units cancelling. Temperature uses the formulas instead.

Then change the program:

1. Find `FACTORS` in `Form1` and add more units: tons, pints, millimetres.
2. Show the answer in mixed units too, such as $5$ ft $8$ in.

---

Adapted from "7.5 Systems of Measurement" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/7-5-systems-of-measurement>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
