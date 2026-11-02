# 6.3 Solve Sales Tax, Commission, and Discount Applications

## Learning Objectives

- Solve sales tax applications.
- Solve commission applications.
- Solve discount applications.
- Solve mark-up applications.

## Be Prepared

**1.** What is $7\%$ of \$40, in dollars?

```answer
Number(Fraction("2.8"), places=2)
```

**2.** Round \$13.547 to the nearest cent.

```answer
Number(Fraction("13.55"), places=2)
```

If you missed the first, go back to [6.2 Solve General Applications of Percent](lesson:math/prealgebra-2e/6.2); the second, [5.1 Decimals](lesson:math/prealgebra-2e/5.1).

## Sales Tax

A **sales tax** is a percent of the price, the **tax rate**, added to it:

$$\text{sales tax} = \text{tax rate} \cdot \text{purchase price} \qquad \text{total cost} = \text{purchase price} + \text{sales tax}$$

**Example 1.** A bike costs \$260 and the tax rate is $8.5\%$. What is the total cost?

*Solution.* Tax $0.085 \cdot 260 = 22.10$; total $260 + 22.10 = 282.10$: \$282.10.

**Try it.** A lamp costs \$45 with a $6\%$ sales tax. What is the total cost, in dollars?

```answer
Number(Fraction("47.7"), places=2)
```

To find a tax rate, solve the percent equation for the percent: a \$3.60 tax on a \$48 purchase is $\frac{3.60}{48} = 0.075 = 7.5\%$.

## Commission

A salesperson's **commission** is a percent of what they sell, the **rate of commission**:

$$\text{commission} = \text{rate of commission} \cdot \text{original amount}$$

**Example 2.** An estate agent earns $3\%$ commission on a \$215,000 house. How much is it?

*Solution.* $0.03 \cdot 215{,}000 = 6{,}450$: \$6,450.

**Try it.** Ana earns a $12\%$ commission. Last week she sold \$3,400 of furniture. What was her commission, in dollars?

```answer
Number(408)
```

## Discount

A **discount** takes a percent off the **original price**:

$$\text{discount} = \text{discount rate} \cdot \text{original price} \qquad \text{sale price} = \text{original price} - \text{discount}$$

**Example 3.** Shoes priced at \$85 are $30\%$ off. What is the sale price?

*Solution.* Discount $0.3 \cdot 85 = 25.50$; sale price $85 - 25.50 = 59.50$. (Or: $70\%$ of $85$.)

**Try it.** A \$120 coat is on sale for $25\%$ off. What is the sale price, in dollars?

```answer
Number(90, mistakes={"30": "That's the discount: subtract it from the original price."})
```

**Try it.** A \$60 game is on sale for \$45. What is the discount rate?

```answer
Number(Fraction(1, 4), form="percent")
```

## Mark-Up

A shop buys goods at a **wholesale price** and **marks them up** to sell them:

$$\text{mark-up} = \text{mark-up rate} \cdot \text{wholesale price} \qquad \text{list price} = \text{wholesale price} + \text{mark-up}$$

**Try it.** A shop buys mugs at \$6 each and marks them up $65\%$. What is the list price, in dollars?

```answer
Number(Fraction("9.9"), places=2)
```

## Key Concepts

- **Sales tax** and **mark-up** are added; a **discount** is taken away.
- Each is a percent of the price it starts from: tax rate × price, mark-up rate × wholesale price, discount rate × original price.
- **Commission** = rate × the amount sold.

## Key Terms

**sales tax**: a percent of the price added to it. **commission**: a percent of sales paid to the seller. **discount**: a percent taken off the original price. **mark-up**: a percent added to the wholesale price.

## Lab

The lab is a shop's till. **Run the lab** (F5), type an item's price, its discount and the tax rate: the receipt shows the discount, the sale price, the tax on it and the total, each worked out. **Commission** shows what a salesperson on the rate chosen would earn on the sale.

Then change the program:

1. Find `receipt` in `Form1` and let it take several items, each with its own price.
2. Compare: is a $20\%$ discount and then $10\%$ more off the same as $30\%$ off? Make the lab show both.

---

Adapted from "6.3 Solve Sales Tax, Commission, and Discount Applications" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/6-3-solve-sales-tax-commission-and-discount-applications>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
