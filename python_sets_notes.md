# Python Sets --- Quick Notes

## 1. What is a Set?

-   A **set** is a collection of **unique** elements.
-   Sets are **unordered**, so items do not have fixed positions.
-   Duplicate values are automatically removed.
-   Sets are mutable, so you can add or remove elements.

``` python
numbers = {1, 2, 3, 3}
print(numbers)  # {1, 2, 3}
```

## 2. Creating Sets

``` python
a = {1, 2, 3}       # Create a set
empty = set()       # Create an empty set
```

> `{}` creates an empty dictionary, not an empty set. Use `set()` for an
> empty set.

You can also create a set from another collection:

``` python
values = set([1, 2, 2, 3])
# {1, 2, 3}
```

## 3. Adding Elements

  Method               What it does             Example
  -------------------- ------------------------ --------------------
  `add(x)`             Adds one element         `s.add(4)`
  `update(iterable)`   Adds multiple elements   `s.update([4, 5])`

``` python
s = {1, 2}
s.add(3)          # {1, 2, 3}
s.update([4, 5])  # {1, 2, 3, 4, 5}
```

## 4. Removing Elements

  -----------------------------------------------------------------------
  Method                  What it does            If element is missing
  ----------------------- ----------------------- -----------------------
  `remove(x)`             Removes `x`             Raises `KeyError`

  `discard(x)`            Removes `x`             Does nothing

  `pop()`                 Removes and returns an  Raises `KeyError` if
                          arbitrary element       empty

  `clear()`               Removes all elements    Set becomes `set()`
  -----------------------------------------------------------------------

``` python
s = {1, 2, 3}
s.remove(2)   # {1, 3}
s.discard(5)  # No error; set unchanged
s.pop()       # Removes an arbitrary element
s.clear()     # set()
```

**Remember:** Sets are unordered, so `pop()` does not remove a
predictable first or last element.

## 5. Set Operations

Let:

``` python
a = {1, 2, 3}
b = {3, 4, 5}
```

  -------------------------------------------------------------------------------------
  Operation         Meaning           Syntax                        Result
  ----------------- ----------------- ----------------------------- -------------------
  Union             All elements from `a \| b` or `a.union(b)`      `{1, 2, 3, 4, 5}`
                    both sets                                       

  Intersection      Elements common   `a & b` or                    `{3}`
                    to both           `a.intersection(b)`           

  Difference        Elements in `a`   `a - b` or `a.difference(b)`  `{1, 2}`
                    but not in `b`                                  

  Symmetric         Elements in       `a ^ b` or                    `{1, 2, 4, 5}`
  difference        either set, but   `a.symmetric_difference(b)`   
                    not both                                        
  -------------------------------------------------------------------------------------

**Important:** Difference depends on order: - `a - b` gives `{1, 2}` -
`b - a` gives `{4, 5}`

## 6. Useful Checks

  -----------------------------------------------------------------------
  Syntax                              Meaning
  ----------------------------------- -----------------------------------
  `x in s`                            Checks whether `x` exists in `s`

  `len(s)`                            Number of unique elements

  `s.issubset(t)` or `s <= t`         Checks whether every element of `s`
                                      is in `t`

  `s.issuperset(t)` or `s >= t`       Checks whether `s` contains every
                                      element of `t`

  `s.isdisjoint(t)`                   Checks whether the sets have no
                                      common elements
  -----------------------------------------------------------------------

``` python
s = {1, 2, 3}
print(2 in s)       # True
print(len(s))       # 3
print({1, 2} <= s)  # True
```

## Quick Revision

-   **Set:** Unique, unordered collection.
-   **Create empty set:** `set()`
-   **Add one:** `add()`
-   **Add many:** `update()`
-   **Remove safely:** `discard()`
-   **Remove with error if missing:** `remove()`
-   **Union:** `|`
-   **Intersection:** `&`
-   **Difference:** `-`
-   **Symmetric difference:** `^`
