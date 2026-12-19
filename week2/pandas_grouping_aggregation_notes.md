# Pandas --- Data Aggregation and Grouping

> Notes covering grouping categorical data, `groupby()`, aggregation,
> custom functions, summary statistics and pivot tables.

## 1. Why Group Data?

Grouping divides a dataset into categories so that each category can be
analysed separately.

For example, grouping sales by region helps answer: - What are the total
sales in each region? - What is the average sale in each product
category? - Which region has the highest sales?

## 2. Grouping with `groupby()`

`groupby()` splits a DataFrame into groups based on one or more columns.

``` python
import pandas as pd

data = {
    "Class": ["A", "B", "A", "B", "C", "C"],
    "Score": [85, 83, 85, 89, 87, 98],
    "Age": [15, 34, 31, 21, 23, 24]
}

df = pd.DataFrame(data)

# Average score for each class
result = df.groupby("Class")["Score"].mean()
print(result)
```

Output:

``` text
Class
A    85.0
B    86.0
C    92.5
Name: Score, dtype: float64
```

### Grouping by multiple columns

``` python
result = df.groupby(["Class", "Age"])["Score"].mean()
```

This groups rows by each unique combination of class and age.

## 3. How `groupby()` Works

The **split--apply--combine** process:

1.  **Split:** Divide rows into groups based on selected column(s).
2.  **Apply:** Perform an operation such as mean, sum or max on each
    group.
3.  **Combine:** Combine the results into a Series or DataFrame.

## 4. Common Aggregation Functions

Aggregation reduces multiple values into summary values.

  Function      Purpose
  ------------- ------------------------------
  `.sum()`      Total
  `.mean()`     Average
  `.median()`   Middle value
  `.min()`      Minimum
  `.max()`      Maximum
  `.count()`    Number of non-null values
  `.size()`     Number of rows in each group
  `.std()`      Standard deviation
  `.var()`      Variance

``` python
grouped = df.groupby("Class")

print(grouped["Score"].sum())
print(grouped["Score"].mean())
print(grouped["Score"].max())
print(grouped.size())
```

## 5. Multiple Aggregations with `agg()`

Use `agg()` to calculate multiple statistics in one operation.

``` python
result = df.groupby("Class")["Score"].agg(
    ["mean", "min", "max", "sum", "count"]
)
print(result)
```

You can aggregate different columns with different functions:

``` python
result = df.groupby("Class").agg({
    "Score": ["mean", "min", "max"],
    "Age": ["mean", "max"]
})
print(result)
```

## 6. Custom Aggregation Functions

You can define your own function and pass it to `agg()`.

Example: calculate the range of scores (maximum minus minimum) in each
class.

``` python
def score_range(values):
    return values.max() - values.min()

result = df.groupby("Class")["Score"].agg(score_range)
print(result)
```

Named aggregation gives the output columns readable names:

``` python
result = df.groupby("Class").agg(
    average_score=("Score", "mean"),
    highest_score=("Score", "max"),
    age_range=("Age", lambda x: x.max() - x.min())
)
print(result)
```

**Remember:** - `agg()` produces summary values from groups. - `apply()`
is more general and can run a function on each group for more complex
tasks. - Prefer built-in aggregations such as `"mean"` and `"sum"` when
possible.

## 7. Iterating Over Groups

You can loop through the groups created by `groupby()`.

``` python
for class_name, group in df.groupby("Class"):
    print("Class:", class_name)
    print(group)
```

-   `class_name` is the group key, such as `"A"`.
-   `group` is a DataFrame containing that group's rows.

Use iteration when you need to inspect or process each group
individually. For ordinary summaries, prefer aggregation.

## 8. Pivot Tables

A **pivot table** summarizes data by placing one category in rows and
another category in columns. It is useful for comparing values across
two categories, similar to an Excel pivot table.

Syntax:

``` python
pd.pivot_table(
    df,
    values="column_to_summarize",
    index="row_category",
    columns="column_category",
    aggfunc="sum"
)
```

Example:

``` python
sales = pd.DataFrame({
    "Region": ["North", "North", "South", "South", "North", "South"],
    "Year": [2024, 2025, 2024, 2025, 2024, 2025],
    "Sales": [100, 150, 200, 250, 50, 100]
})

table = pd.pivot_table(
    sales,
    values="Sales",
    index="Region",
    columns="Year",
    aggfunc="sum",
    fill_value=0
)

print(table)
```

Output:

``` text
Year    2024  2025
Region
North    150   150
South    200   350
```

-   Rows represent regions.
-   Columns represent years.
-   Each cell contains total sales for that region and year.
-   `fill_value=0` replaces missing combinations with zero.

### Useful pivot table arguments

  Argument       Purpose
  -------------- --------------------------------------
  `values`       Column to summarize
  `index`        Category displayed as rows
  `columns`      Category displayed as columns
  `aggfunc`      Function such as `"sum"` or `"mean"`
  `fill_value`   Value used for missing combinations

## 9. `groupby()` vs `pivot_table()`

  -----------------------------------------------------------------------
  `groupby()`                         `pivot_table()`
  ----------------------------------- -----------------------------------
  Groups data by one or more columns  Summarizes data across row and
                                      column categories

  Good for category-wise calculations Good for cross-category comparisons

  Commonly returns a Series or        Returns a table with categories as
  DataFrame                           rows and columns
  -----------------------------------------------------------------------

Use `groupby()` for "total sales per region".

Use `pivot_table()` for "total sales per region for each year".

------------------------------------------------------------------------

# Practice Exercises

Use this sales dataset:

``` python
import pandas as pd

sales = pd.DataFrame({
    "Region": ["North", "South", "East", "North", "South", "East"],
    "Category": ["Electronics", "Furniture", "Electronics",
                 "Furniture", "Electronics", "Furniture"],
    "Year": [2024, 2024, 2025, 2025, 2025, 2024],
    "Sales": [1200, 800, 1500, 1000, 1800, 700]
})

print(sales)
```

### Exercise 1 --- Group by a categorical column

Group by `Region` and calculate total sales for each region.

Hint: `groupby("Region")["Sales"].sum()`

### Exercise 2 --- Calculate summary statistics

Group by `Category` and calculate the mean, minimum, maximum and total
sales.

Hint: Use `.agg()`.

### Exercise 3 --- Sales by region and product category

Group by both `Region` and `Category`. Calculate total sales for each
combination.

Hint: `groupby(["Region", "Category"])`.

### Exercise 4 --- Pivot table: sales per region and year

Create a pivot table with: - `Region` as rows - `Year` as columns -
Total `Sales` as values

Hint: Use `pd.pivot_table()` with `aggfunc="sum"`.

------------------------------------------------------------------------

## Quick Revision

  Topic                   Remember
  ----------------------- ----------------------------------------------
  Grouping                Dividing rows into categories
  `groupby()`             Creates groups based on columns
  Split--apply--combine   Split data, apply operation, combine results
  `.mean()`               Average per group
  `.sum()`                Total per group
  `.min()` / `.max()`     Lowest / highest value per group
  `.agg()`                Apply one or more aggregation functions
  Custom aggregation      Pass your own function to `agg()`
  Iteration               Loop through each group
  `pivot_table()`         Summarize across row and column categories
  `fill_value=0`          Replace missing pivot combinations with zero
