# Pandas --- Quick Study Notes

> These notes follow today's topics: what Pandas is, its data
> structures, loading and saving data, and basic DataFrame operations.

## 1. What is Pandas?

**Pandas** is a Python library used to load, organize, explore, clean
and analyze structured data. It is commonly used with datasets stored in
CSV files, Excel sheets, JSON files and dictionaries.

``` python
import pandas as pd
```

`pd` is the commonly used alias for Pandas.

## 2. Pandas Data Structures

Pandas mainly provides two data structures.

### A. Series

A **Series** is a one-dimensional labelled collection of values. Think
of it as one column of data.

``` python
marks = pd.Series([85, 90, 78, 92])
print(marks)
```

Each value has an index. By default, indexes start at `0`.

### B. DataFrame

A **DataFrame** is a two-dimensional labelled data structure with rows
and columns. Think of it as a table or spreadsheet.

``` python
data = {
    "Name": ["Asha", "Ravi", "Neha"],
    "Age": [21, 22, 20],
    "Marks": [85, 90, 78]
}

df = pd.DataFrame(data)
print(df)
```

  Structure     Dimensions Think of it as
  ----------- ------------ -------------------------------
  Series                1D One labelled column
  DataFrame             2D A table with rows and columns

**Remember:** A DataFrame can contain multiple Series as its columns.

## 3. Loading Data

Pandas provides functions to read data from different file formats.

### CSV

``` python
df = pd.read_csv("data.csv")
```

### Excel

``` python
df = pd.read_excel("data.xlsx")
```

### JSON

``` python
df = pd.read_json("data.json")
```

These `read_...()` functions load data into a Pandas object, usually a
DataFrame.

**Note:** Reading `.xlsx` files commonly requires the `openpyxl`
package:

``` bash
python -m pip install openpyxl
```

## 4. Saving Data

Use the DataFrame's `to_...()` methods to save data.

``` python
df.to_csv("output.csv", index=False)
df.to_excel("output.xlsx", index=False)
df.to_json("output.json")
```

`index=False` prevents the DataFrame's row index from being written as
an extra column.

  Task   CSV               Excel               JSON
  ------ ----------------- ------------------- ------------------
  Load   `pd.read_csv()`   `pd.read_excel()`   `pd.read_json()`
  Save   `df.to_csv()`     `df.to_excel()`     `df.to_json()`

## 5. Basic DataFrame Operations

Assume `df` is a DataFrame.

### A. Viewing data

  Method / Attribute   Purpose
  -------------------- ----------------------------------------------
  `df.head()`          First 5 rows by default
  `df.tail()`          Last 5 rows by default
  `df.info()`          Column names, data types and non-null counts
  `df.describe()`      Summary statistics for numeric columns
  `df.shape`           Number of rows and columns
  `df.columns`         Column names

``` python
df.head(10)  # First 10 rows
df.tail(3)   # Last 3 rows
```

### B. Selecting columns

Select one column:

``` python
names = df["Name"]
```

This returns a **Series**.

Select multiple columns:

``` python
subset = df[["Name", "Marks"]]
```

This returns a **DataFrame**.

### C. Filtering rows

Filtering selects rows that satisfy a condition.

``` python
# Students with marks greater than 80
high_marks = df[df["Marks"] > 80]
```

Multiple conditions:

``` python
# Marks greater than 80 AND age below 22
result = df[(df["Marks"] > 80) & (df["Age"] < 22)]
```

-   `&` means AND.
-   `|` means OR.
-   `~` means NOT.

Put each condition in parentheses when combining conditions.

### D. Selecting by position --- `iloc`

`iloc` selects rows and columns using integer positions (zero-based).

``` python
df.iloc[0]       # First row
df.iloc[0, 1]    # First row, second column
df.iloc[0:3]     # First three rows
df.iloc[:, 0]    # All rows, first column
```

### E. Selecting by label --- `loc`

`loc` selects rows and columns using index or column labels.

``` python
df.loc[0]                       # Row with index label 0
df.loc[0, "Name"]               # Value at index label 0, Name column
df.loc[:, "Name"]               # All rows from Name column
df.loc[0:2, ["Name", "Marks"]]  # Selected labels and columns
```

### `loc` vs `iloc`

  Method   Selects using       Example
  -------- ------------------- ---------------------
  `loc`    Labels              `df.loc[0, "Name"]`
  `iloc`   Integer positions   `df.iloc[0, 0]`

With `loc`, a label-based slice such as `0:2` includes the ending label
if it exists. With `iloc`, a positional slice such as `0:2` excludes the
ending position, like normal Python slicing.

## 6. Practice Exercise --- Load and Explore a Dataset

Create a file named `students.csv`:

``` csv
Name,Age,Marks
Asha,21,85
Ravi,22,90
Neha,20,78
Karan,21,95
```

Create `pandas_basics.py`:

``` python
import pandas as pd

# 1. Load the CSV file
df = pd.read_csv("students.csv")

# 2. Explore the dataset
print(df.head())
print(df.info())
print(df.describe())

# 3. Select one column
print(df["Name"])

# 4. Select multiple columns
print(df[["Name", "Marks"]])

# 5. Filter rows
print(df[df["Marks"] > 80])

# 6. Select by position
print(df.iloc[0])

# 7. Select by label
print(df.loc[0, "Name"])

# 8. Save the DataFrame
df.to_csv("students_output.csv", index=False)
```

Try changing the filter condition and selecting different rows and
columns.

## 7. Quick Revision

  Topic                     Remember
  ------------------------- ------------------------------------
  Pandas                    Python library for structured data
  `Series`                  One-dimensional labelled data
  `DataFrame`               Two-dimensional table
  `pd.read_csv()`           Load CSV
  `pd.read_excel()`         Load Excel
  `pd.read_json()`          Load JSON
  `to_csv()`                Save as CSV
  `to_excel()`              Save as Excel
  `head()` / `tail()`       View beginning / end
  `info()`                  Inspect columns and data types
  `describe()`              Summary statistics
  `df["Name"]`              Select one column
  `df[["Name", "Marks"]]`   Select multiple columns
  Boolean filtering         Select rows matching a condition
  `loc`                     Select by labels
  `iloc`                    Select by integer positions

## 8. Practice Questions

1.  What is the difference between a Series and a DataFrame?
2.  Which function loads a CSV file?
3.  How do you display the first 10 rows?
4.  How do you select only the `Name` and `Marks` columns?
5.  How do you filter rows where marks are greater than 85?
6.  What is the difference between `loc` and `iloc`?
7.  Why might you use `index=False` when saving a CSV?
