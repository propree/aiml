# Python Strings --- Quick Notes

## 1. `split()`

**What:** Splits a string into a list of smaller strings. **Why:**
Useful for separating words, CSV values, or user input.

``` python
text = "Python is easy to learn"
result = text.split()
print(result)
# ['Python', 'is', 'easy', 'to', 'learn']
```

  Syntax            Meaning
  ----------------- ----------------------
  `split()`         Splits by whitespace
  `split(" ")`      Splits using spaces
  `split(",")`      Splits using commas
  `split("-", 1)`   Splits at most once

## 2. `join()`

**What:** Combines multiple strings into one string using a separator.
**Why:** Useful for converting a list of words into a sentence.

``` python
words = ["Python", "is", "easy"]
result = " ".join(words)
print(result)
# Python is easy
```

  Syntax              Output
  ------------------- ------------------
  `" ".join(words)`   `Python is easy`
  `"-".join(words)`   `Python-is-easy`
  `",".join(words)`   `Python,is,easy`
  `"".join(words)`    `Pythoniseasy`

**Remember:** `join()` is called on the separator, not the list. All
items must be strings.

## 3. `replace()`

**What:** Replaces occurrences of one substring with another. **Why:**
Useful for modifying or cleaning text.

``` python
text = "I like Java"
result = text.replace("Java", "Python")
print(result)
# I like Python
```

  Syntax                   Meaning
  ------------------------ --------------------------------
  `replace("a", "b")`      Replaces all occurrences
  `replace("a", "b", 2)`   Replaces at most 2 occurrences

``` python
text = "banana"
print(text.replace("a", "o", 2))
# bonona
```

## 4. `strip()`

**What:** Removes specified characters from the beginning and end of a
string. **Why:** Useful for cleaning user input and removing extra
whitespace.

``` python
text = "   Hello Python   "
print(text.strip())
# Hello Python
```

  Method       Meaning
  ------------ ------------------------
  `strip()`    Removes from both ends
  `lstrip()`   Removes from left
  `rstrip()`   Removes from right

``` python
text = "***Python***"
print(text.strip("*"))
# Python
```

**Important:** `strip()` removes matching characters from the ends, not
an exact substring.

------------------------------------------------------------------------

## 5. Regular Expressions --- `re` Module

**What:** Regular expressions (Regex) are patterns used to search,
match, extract, and replace text.

**Why:** Useful for finding email addresses, validating phone numbers,
extracting numbers, finding patterns, and replacing unwanted text.

``` python
import re
```

## 6. Common Regex Functions

### A. `re.search()`

**What:** Finds the first occurrence of a pattern anywhere in a string.

``` python
text = "My age is 24 and my brother is 28"
result = re.search(r"\d+", text)

if result:
    print(result.group())
# 24
```

  Method       Meaning
  ------------ --------------------------------------
  `search()`   Returns first match object or `None`
  `.group()`   Returns matched text
  `.start()`   Starting index
  `.end()`     Ending index

### B. `re.findall()`

**What:** Finds all non-overlapping occurrences of a pattern and returns
them as a list.

``` python
text = "My age is 24 and my brother is 28"
result = re.findall(r"\d+", text)
print(result)
# ['24', '28']
```

**Remember:** `search()` returns the first match, whereas `findall()`
returns all matches.

### C. `re.sub()`

**What:** Replaces matched patterns with another string. **Why:** Useful
for cleaning text or replacing specific patterns.

``` python
text = "My phone number is 9876543210"
result = re.sub(r"\d", "*", text)
print(result)
# My phone number is **********
```

Syntax:

``` python
re.sub(pattern, replacement, string)
```

Limit the number of replacements:

``` python
text = "apple apple apple"
print(re.sub("apple", "mango", text, count=2))
# mango mango apple
```

## 7. Common Regex Patterns

  Pattern   Meaning                                   Example
  --------- ----------------------------------------- ---------------
  `\d`      Any digit (0--9)                          `123`
  `\D`      Any non-digit                             `abc`
  `\w`      Letter, digit or underscore               `abc_123`
  `\W`      Non-word character                        `@ # !`
  `\s`      Whitespace                                Space, tab
  `\S`      Non-whitespace                            `abc`
  `.`       Any character except newline by default   `a`, `1`, `@`
  `+`       One or more repetitions                   `a+`
  `*`       Zero or more repetitions                  `a*`
  `?`       Zero or one repetition                    `colou?r`
  `^`       Start of string                           `^Hello`
  `$`       End of string                             `world$`
  `[abc]`   Any one of a, b, c                        `a`
  `[0-9]`   Any digit                                 `5`
  `{3}`     Exactly 3 repetitions                     `\d{3}`

Example: Find all 10-digit numbers.

``` python
text = "Call me at 9876543210 or 8765432109"
numbers = re.findall(r"\b\d{10}\b", text)
print(numbers)
# ['9876543210', '8765432109']
```

## 8. Quick Comparison --- Regex Functions

  Function         Returns                  Purpose
  ---------------- ------------------------ ----------------------
  `re.search()`    Match object or `None`   First match anywhere
  `re.findall()`   List                     All matches
  `re.sub()`       String                   Replace matches

## 9. Quick Revision

  Method           One-line definition
  ---------------- -----------------------------------
  `split()`        String → List
  `join()`         List of strings → String
  `replace()`      Replaces a substring
  `strip()`        Removes characters from both ends
  `re.search()`    Finds first pattern match
  `re.findall()`   Finds all pattern matches
  `re.sub()`       Replaces pattern matches

## 10. Practice Problems

1.  Count the number of words in a sentence using `split()`.
2.  Remove extra spaces from a sentence and join its words using
    `join()`.
3.  Extract all numbers from a paragraph using `re.findall()`.
4.  Replace every digit in a string with `*` using `re.sub()`.
5.  Check whether a sentence contains the word `"Python"` using
    `re.search()`.
