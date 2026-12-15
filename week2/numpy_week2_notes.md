# NumPy --- Week 2 Notes

> These notes cover the topics from the handwritten notes: NumPy
> introduction, why it is used, array creation, array manipulation,
> basic operations, mathematical operations, indexing, slicing and
> reshaping.

## 1. What is NumPy?

**NumPy** stands for **Numerical Python**. It is a Python library used
for numerical and scientific computing.

Its main data structure is the **`ndarray` (N-dimensional array)**,
which stores numerical data and supports efficient mathematical
operations.

``` python
import numpy as np

arr = np.array([10, 20, 30])
print(arr * 2)
# [20 40 60]
```

Here, NumPy multiplies every element by `2` without writing a loop.

## 2. Why use NumPy?

### A. Performance

-   Python lists are flexible, but they are not designed for heavy
    numerical calculations.
-   NumPy performs many numerical operations using optimized, compiled
    code, much of it implemented in C.
-   This makes NumPy generally faster than equivalent Python loops for
    large numerical workloads.

### B. Ease of use

NumPy lets us perform operations on an entire array directly.

``` python
arr = np.array([10, 20, 30])
print(arr * 2)
# [20 40 60]
```

Without NumPy, we would typically use a loop or list comprehension to
multiply every list element.

### C. Integration

NumPy is a foundation for many libraries used in Data Science and AI.

  Library                Main use
  ---------------------- ----------------------
  Pandas                 Data analysis
  SciPy                  Scientific computing
  Scikit-learn           Machine learning
  TensorFlow / PyTorch   Deep learning

These libraries work with numerical data and commonly interoperate with
NumPy arrays.

### D. Mathematical operations

AI and Machine Learning involve many mathematical calculations. NumPy
provides ready-made functions for common numerical operations, such as
square root, sum, mean, maximum and minimum.

------------------------------------------------------------------------

## 3. Creating NumPy arrays

The `np.array()` function converts a Python sequence, such as a list,
into a NumPy array.

``` python
arr = np.array([10, 20, 30])
print(arr)
# [10 20 30]
```

### Common array-creation functions

  -----------------------------------------------------------------------------------
  Function                          What it does            Example
  --------------------------------- ----------------------- -------------------------
  `np.zeros(shape)`                 Creates an array filled `np.zeros((3, 3))`
                                    with zeros              

  `np.ones(shape)`                  Creates an array filled `np.ones((2, 3))`
                                    with ones               

  `np.arange(start, stop, step)`    Creates values using a  `np.arange(1, 10, 2)`
                                    step size               

  `np.linspace(start, stop, num)`   Creates a specified     `np.linspace(0, 10, 5)`
                                    number of evenly spaced 
                                    values                  
  -----------------------------------------------------------------------------------

Examples:

``` python
print(np.zeros((3, 3)))
# 3 rows and 3 columns filled with 0

print(np.ones((2, 3)))
# 2 rows and 3 columns filled with 1

print(np.arange(1, 10, 2))
# [1 3 5 7 9]

print(np.linspace(0, 10, 5))
# [ 0.   2.5  5.   7.5 10. ]
```

**`arange()` vs `linspace()`**

-   `arange()` uses a step size to decide the gap between values.
-   `linspace()` uses the number of values you request and spaces them
    evenly between the endpoints.

------------------------------------------------------------------------

## 4. Manipulating arrays

Array manipulation means changing the structure or dimensions of an
array.

### A. Reshaping an array --- `reshape()`

`reshape()` changes the shape of an array without changing its data.

``` python
arr = np.array([1, 2, 3, 4, 5, 6])

new_arr = arr.reshape(2, 3)
print(new_arr)
```

Output:

``` text
[[1 2 3]
 [4 5 6]]
```

The original array has 6 elements. The new shape `(2, 3)` also has 6
positions.

**Remember:** The new shape must be compatible with the total number of
elements.

### B. Adding a dimension --- `np.newaxis`

`np.newaxis` adds a new dimension to an array. It is commonly used to
turn a 1D array into a row or column-shaped 2D array.

``` python
arr = np.array([1, 2, 3])

row = arr[np.newaxis, :]
column = arr[:, np.newaxis]

print(row.shape)     # (1, 3)
print(column.shape)  # (3, 1)
```

-   `arr[np.newaxis, :]` adds a dimension as a row.
-   `arr[:, np.newaxis]` adds a dimension as a column.

------------------------------------------------------------------------

## 5. Basic operations on arrays

NumPy supports **element-wise operations**. This means the operation is
performed on corresponding elements of the arrays.

``` python
a = np.array([1, 2, 3])
b = np.array([2, 4, 6])

print(a + b)
# [3 6 9]

print(a * b)
# [2 8 18]
```

  Operation   Meaning                             Example result
  ----------- ----------------------------------- -------------------
  `a + b`     Adds corresponding elements         `[3, 6, 9]`
  `a - b`     Subtracts corresponding elements    `[-1, -2, -3]`
  `a * b`     Multiplies corresponding elements   `[2, 8, 18]`
  `a / b`     Divides corresponding elements      `[0.5, 0.5, 0.5]`

For these examples, the arrays have the same shape.

------------------------------------------------------------------------

## 6. Mathematical operations

NumPy provides built-in functions to perform common mathematical
calculations on arrays.

``` python
arr = np.array([4, 16, 25])

print(np.sqrt(arr))
# [2. 4. 5.]

print(np.sum(arr))
# 45

print(np.mean(arr))
# 15.0

print(np.max(arr))
# 25

print(np.min(arr))
# 4
```

  Function         Meaning
  ---------------- -----------------------------
  `np.sqrt(arr)`   Square root of each element
  `np.sum(arr)`    Sum of all elements
  `np.mean(arr)`   Average of the elements
  `np.max(arr)`    Largest element
  `np.min(arr)`    Smallest element

------------------------------------------------------------------------

## 7. Array indexing, slicing and reshaping

These are ways to access elements and work with parts or structures of
an array.

### A. Indexing

**Indexing** means accessing a particular element by its position. NumPy
uses zero-based indexing.

``` python
arr = np.array([10, 20, 30, 40])

print(arr[0])   # 10
print(arr[2])   # 30
print(arr[-1])  # 40
```

For a 2D array, use `[row, column]`:

``` python
arr = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

print(arr[1, 2])  # 60
```

### B. Slicing

**Slicing** means accessing a range or part of an array.

Syntax: `array[start:stop:step]`

The `stop` position is excluded.

``` python
arr = np.array([10, 20, 30, 40, 50])

print(arr[1:4])
# [20 30 40]

print(arr[::2])
# [10 30 50]
```

### C. Reshaping

Reshaping changes the arrangement of elements into a different shape
while keeping the same total number of elements.

``` python
arr = np.array([1, 2, 3, 4, 5, 6])
print(arr.reshape(3, 2))
```

Output:

``` text
[[1 2]
 [3 4]
 [5 6]]
```

------------------------------------------------------------------------

## 8. Quick revision

  -----------------------------------------------------------------------
  Topic                               Remember
  ----------------------------------- -----------------------------------
  NumPy                               Numerical Python; library for
                                      numerical and scientific computing

  `ndarray`                           NumPy's N-dimensional array

  Performance                         Optimized numerical operations

  Ease of use                         Operations on arrays without
                                      writing explicit loops

  Integration                         Used across the Python Data Science
                                      and AI ecosystem

  `np.zeros()`                        Creates an array filled with zeros

  `np.ones()`                         Creates an array filled with ones

  `np.arange()`                       Generates values using a step

  `np.linspace()`                     Generates a fixed number of evenly
                                      spaced values

  `reshape()`                         Changes array shape

  `np.newaxis`                        Adds a dimension

  Element-wise operation              Applies an operation to
                                      corresponding elements

  `np.sqrt()`                         Square root

  `np.sum()`                          Sum

  `np.mean()`                         Average

  `np.max()` / `np.min()`             Maximum / minimum

  Indexing                            Accesses an element by position

  Slicing                             Accesses a part or range of an
                                      array
  -----------------------------------------------------------------------

## 9. Practice

Try these using only the concepts covered in these notes:

1.  Create a NumPy array containing `[5, 10, 15, 20, 25]`.
2.  Create a 3 × 3 array filled with zeros and another filled with ones.
3.  Generate numbers from 2 to 20 with a step of 2 using `np.arange()`.
4.  Generate 5 evenly spaced numbers between 0 and 1 using
    `np.linspace()`.
5.  Reshape `[1, 2, 3, 4, 5, 6]` into 2 rows and 3 columns.
6.  Add and multiply two arrays: `[1, 2, 3]` and `[4, 5, 6]`.
7.  Find the square root, sum, mean, maximum and minimum of
    `[4, 9, 16, 25]`.
8.  From `[10, 20, 30, 40, 50]`, access `30` using indexing and
    `[20, 30, 40]` using slicing.
