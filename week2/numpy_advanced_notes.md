# Advanced NumPy --- Quick Notes

## 1. Broadcasting

**What:** Broadcasting lets NumPy perform operations on arrays with
compatible, different shapes without manually copying values.

``` python
import numpy as np

arr = np.array([10, 20, 30])
print(arr + 5)
# [15 25 35]

a = np.array([[1, 2, 3],
              [4, 5, 6]])
b = np.array([10, 20, 30])
print(a + b)
# [[11 22 33]
#  [14 25 36]]
```

Here, `b` is applied to each row of `a`.

**Basic rule:** Compare shapes from right to left. Each pair of
dimensions must be equal or one of them must be `1`. Missing leading
dimensions are treated as `1`. Otherwise, broadcasting fails.

## 2. Aggregation Functions

**What:** Aggregations summarize values into results such as sum,
average, minimum or maximum.

  Function           Purpose
  ------------------ --------------------
  `np.sum(arr)`      Sum of values
  `np.mean(arr)`     Average
  `np.min(arr)`      Smallest value
  `np.max(arr)`      Largest value
  `np.std(arr)`      Standard deviation
  `np.var(arr)`      Variance
  `np.median(arr)`   Median

``` python
arr = np.array([10, 20, 30, 40])
print(np.sum(arr))   # 100
print(np.mean(arr))  # 25.0
print(np.max(arr))   # 40
print(np.min(arr))   # 10
```

### Aggregations along an axis

``` python
arr = np.array([[1, 2, 3],
                [4, 5, 6]])

print(np.sum(arr, axis=0))
# [5 7 9]

print(np.sum(arr, axis=1))
# [ 6 15]
```

-   `axis=0`: aggregates down the rows, giving one result per column.
-   `axis=1`: aggregates across the columns, giving one result per row.
-   No `axis`: aggregates all elements.

**Tip:** An axis is the dimension being collapsed/removed by the
operation.

## 3. Common NumPy Functions

  Function             Purpose                     Example
  -------------------- --------------------------- ------------------------
  `np.abs(arr)`        Absolute values             `np.abs([-2, 3])`
  `np.sqrt(arr)`       Square root                 `np.sqrt([4, 9])`
  `np.round(arr, 2)`   Round to 2 decimal places   `np.round(arr, 2)`
  `np.floor(arr)`      Round down                  `np.floor([2.8, 3.2])`
  `np.ceil(arr)`       Round up                    `np.ceil([2.1, 3.2])`
  `np.argmax(arr)`     Index of maximum value      `np.argmax(arr)`
  `np.argmin(arr)`     Index of minimum value      `np.argmin(arr)`
  `np.sort(arr)`       Return sorted values        `np.sort(arr)`

## 4. Boolean Indexing

**What:** Selects array elements using a condition. The condition
creates a Boolean array of `True` and `False`.

``` python
arr = np.array([10, 25, 30, 5, 40])

mask = arr > 20
print(mask)
# [False  True  True False  True]

print(arr[mask])
# [25 30 40]

# The condition can also be used directly:
print(arr[arr > 20])
# [25 30 40]
```

Only elements where the condition is `True` are selected.

## 5. Filtering Arrays

Filtering selects values that satisfy one or more conditions.

``` python
arr = np.array([10, 15, 20, 25, 30, 35])

filtered = arr[(arr > 15) & (arr < 30)]
print(filtered)
# [20 25]
```

  Operator      Meaning
  ------------- ------------------------------------
  `>` / `<`     Greater than / less than
  `>=` / `<=`   Greater/less than or equal to
  `==` / `!=`   Equal / not equal
  `&`           AND --- both conditions true
  `\|`          OR --- at least one condition true
  `~`           NOT --- reverses Boolean values

**Important:** Use `&`, `|`, and `~` for element-wise array conditions.
Put each comparison in parentheses. Do not use Python's `and` or `or`
for element-wise NumPy conditions.

## 6. Conditional Replacement --- `np.where()`

**What:** Chooses values depending on whether a condition is true or
false.

Syntax:

``` python
np.where(condition, value_if_true, value_if_false)
```

Example:

``` python
arr = np.array([10, 25, 30, 5, 40])
result = np.where(arr > 20, 1, 0)

print(result)
# [0 1 1 0 1]
```

Values greater than `20` become `1`; all others become `0`.

## 7. Random Number Generation

NumPy provides random number generation through `np.random`.

### Random floats

``` python
rng = np.random.default_rng()
values = rng.random(5)
print(values)
```

Generates 5 random floats in the interval `[0, 1)`.

### Random integers

``` python
rng = np.random.default_rng()
values = rng.integers(1, 10, size=5)
print(values)
```

Generates 5 integers from `1` (inclusive) to `10` (exclusive).

### Random array

``` python
rng = np.random.default_rng()
arr = rng.random((2, 3))
print(arr)
```

Creates a 2 × 3 array of random floats.

## 8. Setting a Random Seed

**What:** A seed initializes the random number generator so that results
can be reproduced.

**Why:** Useful for testing, debugging and repeatable experiments.

``` python
rng1 = np.random.default_rng(42)
rng2 = np.random.default_rng(42)

print(rng1.random(3))
print(rng2.random(3))
```

Both generators produce the same sequence because they use the same
seed.

**Remember:** A seed makes pseudo-random results reproducible.

------------------------------------------------------------------------

# Practice Programs

## 1. Create a 3D random array and calculate statistics along specific axes

``` python
import numpy as np

rng = np.random.default_rng(42)
arr = rng.random((2, 3, 4))

print("Shape:", arr.shape)
print("Overall mean:", np.mean(arr))
print("Mean along axis 0:\\n", np.mean(arr, axis=0))
print("Mean along axis 1:\\n", np.mean(arr, axis=1))
print("Mean along axis 2:\\n", np.mean(arr, axis=2))
```

**Understand the shape:** `(2, 3, 4)` means 2 blocks, each with 3 rows
and 4 columns.

-   `axis=0` removes the first dimension; output shape `(3, 4)`.
-   `axis=1` removes the second dimension; output shape `(2, 4)`.
-   `axis=2` removes the third dimension; output shape `(2, 3)`.

You can also use `np.sum()`, `np.min()` and `np.max()` along these axes.

## 2. Generate random floats and normalize values between 0 and 1

**Min-max normalization** scales values using:

\[ x\_{`\text{normalized}`{=tex}} =
`\frac{x - x_{\min}}{x_{\max} - x_{\min}}`{=tex} \]

``` python
import numpy as np

rng = np.random.default_rng(42)
data = rng.uniform(10, 100, size=10)

minimum = np.min(data)
maximum = np.max(data)

normalized = (data - minimum) / (maximum - minimum)

print("Original:", data)
print("Normalized:", normalized)
print("Minimum:", np.min(normalized))
print("Maximum:", np.max(normalized))
```

The smallest value becomes `0` and the largest becomes `1`.

**Important:** If all values are identical, `maximum - minimum` is zero.
Handle that case before dividing.

## 3. Create a binary mask using conditional replacement

A **binary mask** contains `1` where a condition is true and `0` where
it is false.

``` python
import numpy as np

rng = np.random.default_rng(42)
data = rng.integers(1, 100, size=10)
threshold = 50

mask = np.where(data > threshold, 1, 0)

print("Data:", data)
print("Binary mask:", mask)
```

-   Values greater than `50` become `1`.
-   Values less than or equal to `50` become `0`.

A Boolean mask can also be created directly:

``` python
boolean_mask = data > threshold
print(boolean_mask)  # True / False values
```

The Boolean mask contains `True` and `False`; the binary mask contains
`1` and `0`.

------------------------------------------------------------------------

## Quick Revision

  Topic                 Remember
  --------------------- ---------------------------------------------------
  Broadcasting          Operations between compatible array shapes
  Aggregation           Summarizes values using sum, mean, min, max, etc.
  `axis=0`              Collapses the first dimension
  `axis=1`              Collapses the second dimension
  Boolean indexing      Selects values where a condition is true
  Filtering             Selects values satisfying conditions
  `np.where()`          Chooses values based on a condition
  `rng.random()`        Random floats in `[0, 1)`
  `rng.integers()`      Random integers
  `default_rng(seed)`   Reproducible random generator
  Normalization         Scales values using the min-max formula
  Binary mask           Represents a condition using `1` and `0`
