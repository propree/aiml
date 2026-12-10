# Python Lists — Quick Revision Notes

Assume:

```python
arr = [10, 20, 30, 40]
```

## 1. Adding elements

| Method | Purpose | Example | Result |
|---|---|---|---|
| `append(x)` | Add one element at the end | `arr.append(50)` | `[10, 20, 30, 40, 50]` |
| `insert(i, x)` | Insert an element at index `i` | `arr.insert(1, 15)` | `[10, 15, 20, 30, 40]` |
| `extend(iterable)` | Add all elements from an iterable | `arr.extend([50, 60])` | `[10, 20, 30, 40, 50, 60]` |

## 2. Removing elements

| Method / statement | Purpose | Example | Result |
|---|---|---|---|
| `pop()` | Remove and return the last element | `arr.pop()` | Returns `40` |
| `pop(i)` | Remove and return the element at index `i` | `arr.pop(1)` | Returns `20` |
| `remove(x)` | Remove the first occurrence of value `x` | `arr.remove(20)` | Removes `20` |
| `clear()` | Remove all elements | `arr.clear()` | `[]` |
| `del arr[i]` | Delete an element at an index | `del arr[1]` | Removes index `1` |
| `del arr[start:end]` | Delete a slice | `del arr[1:3]` | Removes indexes `1` and `2` |
| `del arr` | Delete the variable binding | `del arr` | `arr` is no longer defined |

**Remember:** `pop()` returns the removed value; `remove()` removes by value and returns `None`. `del` is a statement, not a list method.

## 3. Searching and counting

| Operation / method | Purpose | Example |
|---|---|---|
| `index(x)` | Find the first index of `x` | `arr.index(30)` → `2` |
| `count(x)` | Count occurrences of `x` | `arr.count(20)` → `1` |
| `x in arr` | Check whether `x` exists | `20 in arr` → `True` |
| `x not in arr` | Check whether `x` does not exist | `50 not in arr` → `True` |

`index(x)` raises `ValueError` if the value is not present.

## 4. Sorting and reversing

| Method / function | Purpose | Example |
|---|---|---|
| `sort()` | Sort the list in ascending order in place | `arr.sort()` |
| `sort(reverse=True)` | Sort descending in place | `arr.sort(reverse=True)` |
| `reverse()` | Reverse the list in place | `arr.reverse()` |
| `sorted(arr)` | Return a new sorted list | `new_arr = sorted(arr)` |
| `reversed(arr)` | Return a reverse iterator | `list(reversed(arr))` |

**Remember:** `sort()` and `reverse()` modify the original list and return `None`. `sorted()` creates a new list.

## 5. Copying lists

| Method / expression | Purpose | Example |
|---|---|---|
| `copy()` | Create a shallow copy | `new_arr = arr.copy()` |
| `list(arr)` | Create a shallow copy | `new_arr = list(arr)` |
| `arr[:]` | Create a shallow copy using slicing | `new_arr = arr[:]` |

A shallow copy creates a new outer list, but nested mutable objects are still shared.

## 6. Useful built-in functions

| Function | Purpose | Example |
|---|---|---|
| `len(arr)` | Number of elements | `len(arr)` → `4` |
| `max(arr)` | Largest element | `max(arr)` → `40` |
| `min(arr)` | Smallest element | `min(arr)` → `10` |
| `sum(arr)` | Sum of numeric elements | `sum(arr)` → `100` |
| `any(iterable)` | `True` if at least one element is truthy | `any([0, 1, 0])` → `True` |
| `all(iterable)` | `True` if every element is truthy | `all([1, 2, 3])` → `True` |

## 7. Using a list as a stack (LIFO)

```python
stack = []

stack.append(10)  # Push
stack.append(20)  # Push
stack.append(30)  # Push

top = stack[-1]   # Peek: 30 (does not remove it)
item = stack.pop()  # Pop: removes and returns 30
```

| Stack operation | Python list |
|---|---|
| Push | `stack.append(x)` |
| Pop | `stack.pop()` |
| Top / Peek | `stack[-1]` |
| Size | `len(stack)` |
| Is empty? | `not stack` |

Check that the stack is non-empty before using `stack[-1]` or `pop()`, otherwise Python raises `IndexError`.

## 8. C++ comparison

| Python | Similar C++ operation |
|---|---|
| `arr.append(x)` | `vector.push_back(x)` |
| `arr.pop()` | `vector.pop_back()` |
| `len(arr)` | `vector.size()` |
| `arr.insert(i, x)` | `vector.insert(...)` |
| `arr.clear()` | `vector.clear()` |
| `arr.sort()` | `sort(v.begin(), v.end())` |

Note: Python's `pop()` returns the removed element. C++ `vector::pop_back()` returns `void`.

---

## Quick practice

Given:

```python
numbers = [4, 2, 7, 2, 9]
```

1. Add `12` to the end.
2. Insert `5` at index `2`.
3. Remove the first occurrence of `2`.
4. Remove and capture the last element.
5. Find the index of `7`.
6. Count how many times `2` occurs.
7. Create a new sorted list without changing `numbers`.
8. Use the list as a stack: push `15`, then peek at the top.

## Key takeaways

- `append()` adds one element; `extend()` adds elements from an iterable.
- `insert(index, value)` inserts at a particular position.
- `pop(index)` removes by index and returns the removed element.
- `remove(value)` removes the first matching value.
- `del` deletes an item, slice, or variable binding.
- `sort()` changes the original list; `sorted()` returns a new sorted list.
- Lists are dynamic, ordered, mutable sequences and support indexing and slicing.
