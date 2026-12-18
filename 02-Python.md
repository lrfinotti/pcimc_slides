---
jupytext:
  formats: ipynb,md:myst
  text_representation:
    extension: .md
    format_name: myst
    format_version: 0.13
    jupytext_version: 1.19.7
kernelspec:
  name: sagemath
  display_name: passagemath 10.8.15
  language: sage
---

# Introduction to Python, Sage, and Jupyter Notebooks

+++

## Our Tools

- Main software: [Sage](https://www.sagemath.org/).
- Sage is built on top of [Python](https://www.python.org/) (and other math software) and shares its syntax.
  - Virtually any Python tool can be used within Sage.
- We work in [Jupyter Notebooks](https://jupyter.org/): classes, computations, and homework.

+++

## Jupyter Notebooks

- Formatted text, math formulas, images, and code together in a single document.
- A notebook is made of **cells**:
  - **code cells**: run code (language given by the [kernel](https://docs.jupyter.org/en/latest/install/kernels.html); here a [Sage kernel](https://doc.sagemath.org/html/en/installation/launching.html#setting-up-sagemath-as-a-jupyter-kernel-in-an-existing-jupyter-notebook-or-jupyterlab-installation));
  - **text cells**: formatted with [Markdown](https://daringfireball.net/projects/markdown/) (see the [Markdown Guide](https://www.markdownguide.org/)).
- Run a cell with `Shift + Enter/Return`.

```{code-cell} ipython3
print("Hello world!")
```

+++

### Cells

- **Code cells:** click inside to edit.
- **Text cells:** double-click to edit; run to format.
- Our notebooks use [MyST](https://mystmd.org/) (extended Markdown). To read them properly, install [jupyterlab_myst](https://github.com/jupyter-book/jupyterlab-myst):
  ```
  pip install jupyterlab_myst
  ```
  or, in Sage (in a terminal):
  ```
  sage --pip install jupyterlab_myst
  ```
- **Switching cell types:** *Code* drop-down menu, or (in command mode) `m` $\to$ Markdown, `y` $\to$ code.

+++

### Edit and Command Modes

- Selected cell: blue mark on its left.
- **Edit mode**: cursor inside the cell (click a code cell, double-click a text cell).
- **Command mode**: click on the left of the cell.
- **Keyboard shortcuts** (command mode) — see this [cheatsheet](https://cheatography.com/weidadeyue/cheat-sheets/jupyter-notebook/):
  - `a`/`b`: add cell above/below;
  - `x`, `c`, `v`: cut, copy, paste a cell;
  - drag and drop cells by clicking and holding on their left.

+++

### LaTeX

- Math via [LaTeX](https://www.latex-project.org/) (e.g., Overleaf's [Learn LaTeX in 30 minutes](https://www.overleaf.com/learn/latex/Learn_LaTeX_in_30_minutes), [mathematical expressions](https://www.overleaf.com/learn/latex/Mathematical_expressions)).

**Example:** $f(x)$ is *differentiable* at $x=a$ if the limit

```{math}
\lim_{x \to a} \frac{f(x) - f(a)}{x-a} = \lim_{\Delta x \to 0} \frac{f(a + \Delta x) -f(a)}{\Delta x}
```

exists. Its value is the *derivative* $f'(a)$.

+++

## Basic Python/Sage

- This notebook runs the **Sage kernel**.
- Unless said otherwise, what follows applies to both Sage and Python.
- Sage $\approx$ Python + many math libraries loaded, with extra functions and data types for math.

+++

## Simple Computations

```{code-cell} ipython3
3 * 4
```

$3 + \left( \frac{2}{3} - 5 \cdot 7\right)$:

```{code-cell} ipython3
3 + (2 / 3 - 5 * 7)
```

```{warning} Sage versus Python
Sage gives a **fraction** (exact); Python gives a decimal (a *float*).
```

Use (plain) Python in a cell with `%%python`:

```{code-cell} python
%%python

print(3 + (2 / 3 - 5 * 7))
```

+++

### Fractions and Decimals in Sage

- Sage works with [rational numbers](https://en.wikipedia.org/wiki/Rational_number) and always gives *reduced* fractions:

```{code-cell} ipython3
4 / 6
```

Getting decimals:

```{code-cell} ipython3
4.0 / 6
```

```{code-cell} ipython3
numerical_approx(4 / 6)
```

```{code-cell} ipython3
(4 / 6).numerical_approx()
```

+++

- Optional argument `digits=`:

```{code-cell} ipython3
numerical_approx(4 / 6, digits=30)
```

```{code-cell} ipython3
(4 / 6).numerical_approx(digits=30)
```

- `n` is a shortcut for `numerical_approx`:

```{code-cell} ipython3
n(4 / 6, digits=30)
```

```{code-cell} ipython3
(4 / 6).n(digits=30)
```

- Careful: `n` is often used as a variable name, which overwrites the *function* `n`! (The *method* `.n` is safe.)

+++

### Powers

```{warning} Sage versus Python
- Python uses `**` for powers; Sage accepts both `^` and `**`.
- In Python, `^` is the bitwise *XOR* ([*"exclusive or"*](https://en.wikipedia.org/wiki/Exclusive_or)): **no error, wrong result!**
```

```{code-cell} ipython3
3 ^ 4
```

```{code-cell} python
%%python
print(3 ^ 4)
```

```{code-cell} ipython3
3 ** 4
```

```{code-cell} python
%%python
print(3 ** 4)
```

+++

### Common Operators

```{table} Common Mathematical Operations
:align: center
:name: tb-operations

| Expression Type         | Operator | Example    | Value     |
|-------------------------|----------|------------|-----------|
| Addition                | `+`      | `2 + 3`    | `5`       |
| Subtraction             | `-`      | `2 - 3`    | `-1`      |
| Multiplication          | `*`      | `2 * 3`    | `6`       |
| Division (Python)       | `/`      | `7 / 3`    | `2.66667` |
| Division (Sage)         | `/`      | `7 / 3`    | `7 / 3`   |
| Integer Division        | `//`     | `7 // 3`   | `2`       |
| Remainder               | `%`      | `7 % 3`    | `1`       |
| Exponentiation (Python) | `**`     | `2 ** 0.5` | `1.41421` |
| Exponentiation (Sage)   | `^`      | `2 ^ 0.5`  | `1.41421` |
```

+++

### Precedence

- Usual algebra rules: multiplication/division before addition/subtraction; parentheses group.

```{code-cell} ipython3
1 + 2 * 3 * 4 * 5 / 6^3 + 7 + 8 - 9 + 10
```

$1 + \left(2 \cdot 3 \cdot 4 \cdot \frac{5}{6^3}\right) + 7 + 8 - 9 + 10 = \frac{158}{9} = 17.5555\ldots$

```{code-cell} ipython3
1 + 2 * (3 * 4 * 5 / 6)^3 + 7 + 8 - 9 + 10
```

$1 + 2 \cdot {\left(3 \cdot 4 \cdot \frac{5}{6}\right)}^3 + 7 + 8 - 9 + 10 = 2017$

Python gives `2017.0`:

```{code-cell} python
%%python
print(1 + 2 * (3 * 4 * 5 / 6) ** 3 + 7 + 8 - 9 + 10)
```

+++

### Some Builtin Functions

Also in plain Python:

```{code-cell} ipython3
abs(-12)
```

```{code-cell} ipython3
round(5 - 1.3)
```

```{code-cell} ipython3
max(2, 2 + 3, 4)
```

- `max` is *called* on three *arguments* and *returns* the maximum (any number of arguments).

+++

Sage-only, e.g., `log`:

```{code-cell} ipython3
log(2)
```

```{warning} Sage versus Python
Sage does not evaluate functions to decimals automatically; it only *simplifies* when possible, so no precision is lost.
```

```{code-cell} ipython3
numerical_approx(log(2))
```

```{code-cell} ipython3
log(2).numerical_approx()
```

+++

### Getting Help

- `function?`, `help(function)`, or `Shift-TAB` after the name:

```{code-cell} ipython3
log?
```

```{code-cell} ipython3
help(log)
```

```{code-cell} ipython3
log
```

+++

- `log` is the [*natural log*](https://en.wikipedia.org/wiki/Natural_logarithm) (base `e`), but other bases are possible:

```{code-cell} ipython3
log(16).numerical_approx()
```

```{code-cell} ipython3
log(16, 2)
```

```{code-cell} ipython3
log(16, 4)
```

- Results are **exact**: Sage simplifies, not approximates.
- See the [source code](https://en.wikipedia.org/wiki/Source_code) with `??`:

```{code-cell} ipython3
is_prime??
```

+++

### Math Constants

- $\pi$ is `pi`, $e$ is `e`:

```{code-cell} ipython3
cos(pi / 2)
```

```{code-cell} ipython3
numerical_approx(pi, digits=100)
```

```{code-cell} ipython3
log(e)
```

```{code-cell} ipython3
numerical_approx(e, digits=100)
```

+++

## Variables

Store values for later use:

```{code-cell} ipython3
subtotal = 30.17
tax_rate = 0.0925
tip_percentage = 0.2

tax = subtotal * tax_rate
tip = (subtotal + tax) * tip_percentage

total = subtotal + tax + tip

round(total, 2)
```

- Descriptive names make the code clear and reusable.

+++

### Variable Names

- Only letters, digits, and underscore `_`.
- *Cannot* start with a digit; *should not* start with `_` (see [naming conventions](https://peps.python.org/pep-0008/#naming-conventions)).
- Use **descriptive** names.
- Avoid names already used (`print`, `int`, `abs`, `round`, ...): it overrides them!
  - In Jupyter, taken names show up in green.

+++

### Tab Completion

- Type the beginning of a name and press `TAB` to see completions.

```{code-cell} ipython3
# tax  # press TAB
```

```{code-cell} ipython3
# log  # press tab
```

+++

## Comments

- Text ignored when running: starts with `#` and goes to the end of the line.
- Convention: two spaces before `#`, one after.

```{code-cell} ipython3
# compute restaurant bill

subtotal = 25.63  # meal cost in dollars
tax_rate = 0.0925  # tax rate
tip_percentage = 0.2  # percentage for the tip

tax = subtotal * tax_rate  # tax amount
tip = (subtotal + tax) * tip_percentage  # tip amount

# compute the total:
total = subtotal + tax + tip

# round to two decimal places
round(total, 2)
```

- Too many comments is better than too few!

+++

## Strings (Text)

- Surround by single `' '` or double `" "` quotes:

```{code-cell} ipython3
'This is some text.'
```

```{code-cell} ipython3
"This is also some text!"
```

- Quotes inside: use the other kind to delimit:

```{code-cell} ipython3
"There's always time to learn something new."
```

```{code-cell} ipython3
'Descartes said: "I think, therefore I am."'
```

+++

### Escaping Quotes

Both kinds of quotes? **Escape** with `\`:

```{code-cell} ipython3
"It's well known that Descartes said: \"I think, therefore I am.\""
```

```{code-cell} ipython3
'It\'s well known that Descartes said: "I think, therefore I am."'
```

Escaping when not necessary does no harm:

```{code-cell} ipython3
"It\'s well known that Descartes said: \"I think, therefore I am.\""
```

+++

### Triple Quotes

- `''' '''` or `""" """`: no escaping needed.

```{code-cell} ipython3
'''It's well known that Descartes said: "I think, therefore I am."'''
```

- `"""` fails if the string *ends* with `"`; add a space:

```{code-cell} ipython3
"""It's well known that Descartes said: "I think, therefore I am." """
```

- Triple-quoted strings can have **multiple lines**:

```{code-cell} ipython3
"""First line.
Second line.

Third line (after a blank line)."""
```

```{code-cell} ipython3
multi_line_text = """First line.
Second line.

Third line (after a blank line)."""

print(multi_line_text)
```

+++

### Special Characters

- Backslash `\` (not `/`!) gives special characters: `\'`, `\"`, `\n` (new line), `\t` (tab), `\\` (backslash).

```{code-cell} ipython3
multi_line_text = "First line.\nSecond line.\n\nThird line (after a blank line)."

print(multi_line_text)
```

- [*Tabs*](https://en.wikipedia.org/wiki/Tab_key#Tab_characters) `\t`: "stretchable space" to align text:

```{code-cell} ipython3
aligned_text = "1\tA\n22\tBB\n333\tCCC\n4444\tDDDD"

print(aligned_text)
```

```{code-cell} ipython3
aligned_text = """
1 \t A
22 \t BB
333 \t CCC
4444 \t DDDD"""

print(aligned_text)
```

```{code-cell} ipython3
backslash_test = "The backslash \\ is used for special characters in Python.\nTo use it in a string, we need double backslashes: \\\\."

print(backslash_test)
```

+++

### f-Strings

- [f-strings](https://docs.python.org/3/reference/lexical_analysis.html#f-strings) (*formatted string literals*): prefix with `f`, put expressions in `{ }`.

```{code-cell} ipython3
birth_year = 2008
current_year = 2025

print(f"I was born in {birth_year}, so I am {current_year - birth_year} years old.")
```

- Can also *format* the expressions (see the [documentation](https://docs.python.org/3/reference/lexical_analysis.html#f-strings)).

+++

### String Manipulation

Concatenate with `+` (or use an f-string):

```{code-cell} ipython3
name = "Alice"
eye_color = "brown"

name + " has " + eye_color + " eyes."
```

```{code-cell} ipython3
f"{name} has {eye_color} eyes."
```

- **Methods**: functions belonging to an object type; syntax `object.method(arguments)`.

```{code-cell} ipython3
test_string = "abc XYZ 123"
test_string.upper()
```

```{code-cell} ipython3
test_string.lower()
```

+++

`split`: string $\to$ list of strings (on whitespace by default, or on a given separator):

```{code-cell} ipython3
test_string.split()
```

```{code-cell} ipython3
"abc-XYZ-123".split("-")
```

```{code-cell} ipython3
"abaccaaddd".split("a")
```

+++

## Lists

- (Ordered) sequences of objects: square brackets `[ ]`, commas `,`.

```{code-cell} ipython3
list_of_numbers = [5, 7, 3, 2]

list_of_numbers
```

- Elements can be of any type:

```{code-cell} ipython3
mixed_list = [0, 1.2, "some string", [1, 2, 3]]

mixed_list
```

```{code-cell} ipython3
empty_list = []

empty_list
```

+++

### Ranges

```{code-cell} ipython3
list(range(6))
```

- (`range` gives a list-like object; `list` converts it, though often not needed.)

```{warning}
`list(range(n))` is `[0, 1, 2, ..., n - 1]`: starts at `0`, and `n` is **not** included!
```

```{code-cell} ipython3
list(range(3, 10))
```

- Third argument: **step size**:

```{code-cell} ipython3
list(range(4, 20, 3))
```

+++

### Sage Ranges

```{warning} Sage versus Python
`range` gives *Python* integers. For *Sage* integers use `srange` (a list) or `xsrange` (an iterator).
```

```{code-cell} ipython3
srange(10, 20)
```

```{code-cell} ipython3
list(xsrange(10, 20))
```

```{code-cell} ipython3
type(list(range(10, 20))[0])  # data type of first element
```

```{code-cell} ipython3
type(srange(10, 20)[0])  # data type of first element
```

- Sage integers for **computations**; Python integers (less memory) for indexing/counting.

+++

### Extracting Elements

```{attention}
Python/Sage count **from 0** and not 1.
```

```{code-cell} ipython3
list_of_numbers
```

```{code-cell} ipython3
list_of_numbers[0]
```

```{code-cell} ipython3
list_of_numbers[1]
```

- **Negative indices** count from the end:

```{code-cell} ipython3
mixed_list[-1]
```

```{code-cell} ipython3
mixed_list[-2]
```

- Nested: the `2` in `[1, 2, 3]` (index `3` of `mixed_list`, then index `1`):

```{code-cell} ipython3
mixed_list[3][1]
```

+++

### Slicing

```{code-cell} ipython3
list_example = list(range(5, 40, 4))

list_example
```

From index 3 to index 6:

```{code-cell} ipython3
list_example[3:7]
```

```{warning}
We used **7**, not 6: like ranges, we stop *before* the second number.
```

```{code-cell} ipython3
list_example[0:5]  # first 5 elements -- does not include index 5
```

```{code-cell} ipython3
list_example[:5]  # same as above
```

```{code-cell} ipython3
list_example[-3:]
```

+++

- Length with `len`:

```{code-cell} ipython3
len(list_example)
```

```{code-cell} ipython3
list_example[4:len(list_example)]  # all elements from index 4 until the end
```

```{note}
The last valid index is `len(list_example) - 1`.
```

- Step size as third argument:

```{code-cell} ipython3
new_list = list(range(31))

new_list
```

```{code-cell} ipython3
new_list[4:25:3]  # from index 4 to (at most) 24, with step size of 3
```

+++

### Changing a List

```{code-cell} ipython3
list_of_numbers
```

```{code-cell} ipython3
list_of_numbers[2] = 10

list_of_numbers
```

Add to the end with `append`:

```{code-cell} ipython3
list_of_numbers.append(-1)

list_of_numbers
```

```{warning}
`append` *changes the original list* and *returns no output*!
```

```{code-cell} ipython3
new_list = list_of_numbers.append(100)
new_list
```

```{code-cell} ipython3
list_of_numbers
```

+++

### Sorting and Reversing

`sort` (also changes the list and returns nothing):

```{code-cell} ipython3
list_of_numbers.sort()

list_of_numbers
```

```{code-cell} ipython3
list_of_numbers.sort(reverse=True)

list_of_numbers
```

`reverse` (no sorting, just reverses the order):

```{code-cell} ipython3
mixed_list
```

```{code-cell} ipython3
mixed_list.reverse()

mixed_list
```

+++

### Removing Elements: `pop`

- Removes the last element (or the one at a given index).
- Changes the list **and** returns the removed element.

```{code-cell} ipython3
list_of_numbers
```

```{code-cell} ipython3
removed_element = list_of_numbers.pop()  # remove last element

removed_element
```

```{code-cell} ipython3
list_of_numbers  # the list was changed!
```

```{code-cell} ipython3
removed_element = list_of_numbers.pop(1)  # remove element at index 1

removed_element
```

```{code-cell} ipython3
list_of_numbers  # again, list has changed!
```

+++

### Lists and Strings

- Strings $\approx$ lists of characters: `len`, indexing, slicing work.

```{code-cell} ipython3
quote = "I think, therefore I am."

len(quote)
```

```{code-cell} ipython3
quote[3]  # 4th character
```

```{code-cell} ipython3
quote[2:20:3]
```

- `+` concatenates lists too:

```{code-cell} ipython3
[1, 2, 3] + [4, 5, 6, 7]
```

```{note}
Crucial difference: **we cannot change a string**. `quote[3] = "X"` gives an error.
```

+++

### Joining Strings

- *String* method `join`: the string is the **separator**.

```{code-cell} ipython3
list_of_strings = ["all", "you", "need", "is", "love"]

" ".join(list_of_strings)
```

```{code-cell} ipython3
"---".join(list_of_strings)
```

```{code-cell} ipython3
"".join(list_of_strings)
```

+++

### Multiple Assignments

```{code-cell} ipython3
a, b, c = [1, 2, 3]
print(f"{a = }")  # shortcut for print(f"a = {a}")
print(f"{b = }")
print(f"{c = }")
```

```{code-cell} ipython3
a, b, c = 1, 2, 3
print(f"{a = }")
print(f"{b = }")
print(f"{c = }")
```

+++

**Swapping values.** The usual way needs a temporary variable:

```{code-cell} ipython3
print(f"{a = }")
print(f"{b = }")

print("\nNow, switch!\n")

# perform the switch
old_a = a  # store original value of a
a = b  # set a to the value of b
b = old_a  # set b to the original value of a

print(f"{a = }")
print(f"{b = }")
```

In Python/Sage:

```{code-cell} ipython3
print(f"{a = }")
print(f"{b = }")

print("\nNow, switch!\n")

# perform the switch
a, b = b, a  # values on the *right* are the old/original!

print(f"{a = }")
print(f"{b = }")
```

+++

## Dictionaries

- Data retrieved by **key** (unique), not position: *key* $\to$ *value*.
- Like a real dictionary: word $\to$ definition.
- Syntax: `{key1: value1, key2: value2, ...}`.

```{code-cell} ipython3
french_days = {
    "Sunday": "dimanche",
    "Monday": "lundi",
    "Tuesday": "mardi",
    "Wednesday": "mercredi",
    "Thursday": "jeudi",
    "Friday": "vendredi",
    "Saturday": "samedi",
}

french_days
```

```{code-cell} ipython3
french_days["Thursday"]
```

+++

Values can be anything, e.g., lists of grades:

```{code-cell} ipython3
grades = {"Alice": [89, 100, 93], "Bob": [78, 83, 80], "Carl": [85, 92, 100]}

grades
```

```{code-cell} ipython3
grades["Bob"]
```

```{code-cell} ipython3
grades["Carl"][1]  # note index 1 gives the second element!
```

+++

### Adding/Changing Entries

```{code-cell} ipython3
grades["Denise"] = [98, 93, 100]

grades
```

```{code-cell} ipython3
grades["Bob"] = [80, 85, 77]

grades
```

```{code-cell} ipython3
grades["Alice"][2] = 95  # make Alice's 3rd grade a 95

grades
```

`pop` removes a key (and returns its value):

```{code-cell} ipython3
bobs_grades = grades.pop("Bob")

bobs_grades
```

```{code-cell} ipython3
grades
```

+++

### Membership

`in` checks **keys**:

```{code-cell} ipython3
"Monday" in french_days
```

```{code-cell} ipython3
"lundi" in french_days
```

For values, use `.values()`:

```{warning}
Checking keys is really fast; checking values is (relatively) slow.
```

```{code-cell} ipython3
"lundi" in french_days.values()
```

+++

`in` also works with lists and strings (substrings must appear in the exact sequence):

```{code-cell} ipython3
some_list = [1, 2, 3, 4]

1 in some_list, 5 in some_list  # should return True, False
```

```{code-cell} ipython3
some_string = "ABCD"

"BC" in some_string, "c" in some_string  # should return True, False
```

```{code-cell} ipython3
"AC" in some_string
```

+++

## Sets

- Collections with **no order**; characterized by their elements (repetitions don't matter):

```{math}
\{1, 1, 2, 2, 2 \} = \{2, 1\}.
```

- Trick to remove repetitions from a list (order may be lost):

```{code-cell} ipython3
my_list = [1, 1, 2, 2, 2]
my_list
```

```{code-cell} ipython3
set(my_list)
```

```{code-cell} ipython3
list(set(my_list))
```

+++

- Delimited by curly braces:

```{code-cell} ipython3
my_set = {1, 2, 3}
my_set
```

```{code-cell} ipython3
my_set == {2, 1, 3, 1, 3, 2, 2}
```

- `{}` is an empty **dictionary**! The empty set $\varnothing$ is `set()`:

```{code-cell} ipython3
type({})
```

```{code-cell} ipython3
set()
```

+++

### Membership

```{code-cell} ipython3
my_set = {1, 2, 3}
1 in my_set
```

```{code-cell} ipython3
5 in my_set
```

```{note}
Membership in a **set** is *a lot* faster than in a list! To keep track of elements and check membership, use sets.
```

+++

### Set Operations

```{code-cell} ipython3
set_A = {1, 2, 3, 4}
set_B = {3, 4, 5, 6, 7, 8}
```

Union $A \cup B$:

```{code-cell} ipython3
set_A.union(set_B)
```

```{code-cell} ipython3
set_A | set_B  # same as set_A.union(set_B)
```

Intersection $A \cap B$:

```{code-cell} ipython3
set_A.intersection(set_B)
```

```{code-cell} ipython3
set_A & set_B  # same as set_A.intersection(set_B)
```

Difference $A \setminus B$:

```{code-cell} ipython3
set_A.difference(set_B)
```

```{code-cell} ipython3
set_A - set_B  # same as set_A.difference(set_B)
```

+++

Containment with `<`, `<=`, `>`, `>=`:

```{code-cell} ipython3
{1, 2} < {1, 2, 3}
```

```{code-cell} ipython3
{1, 2, 3} <= {1, 2, 4}
```

Adding (no output, changes the set) and clearing:

```{code-cell} ipython3
set_A.add(100)
```

```{code-cell} ipython3
set_A
```

```{code-cell} ipython3
set_A.clear()
set_A
```

+++

## Conditionals

### Booleans

- `True` and `False`.

```{attention}
They *must* be capitalized: `true` and `false` do not work!
```

```{code-cell} ipython3
2 < 3
```

```{code-cell} ipython3
2 > 3
```

+++

#### Boolean Operations

`not`:

```{code-cell} ipython3
not (2 < 3)
```

```{code-cell} ipython3
not True
```

`and` and `or`:

```{code-cell} ipython3
(2 < 3) and (4 < 5)
```

```{code-cell} ipython3
(2 < 3) and (4 > 5)
```

```{code-cell} ipython3
(2 < 3) or (4 > 5)
```

```{code-cell} ipython3
(2 > 3) or (4 > 5)
```

```{warning}
`or` is **not exclusive** ("soup or salad" in a restaurant is exclusive; in math/CS both can be true):
```

```{code-cell} ipython3
(2 < 3) or (4 < 5)
```

+++

### Comparisons

```{table} Comparison Operators
:align: center
:name: tb-bool_op

| **Operator** | **Description**                   |
|--------------|-----------------------------------|
| `==`         | Equality ($=$)                    |
| `!=`         | Not equal ($\neq$)                |
| `<`          | Less than ($<$)                   |
| `<=`         | Less than or equal to ($\leq$)    |
| `>`          | Greater than ($>$)                |
| `>=`         | Greater than or equal to ($\geq$) |
```

```{warning}
`=` assigns; `==` compares. *A common mistake!*
```

- Chaining: `2 < 3 <= 4` is a shortcut for `(2 < 3) and (3 <= 4)`.

```{code-cell} ipython3
2 < 3 <= 4
```

```{code-cell} ipython3
2 < 5 <= 4
```

+++

#### String Comparisons

- Case sensitive; inequalities follow *dictionary order*.

```{code-cell} ipython3
"alice" == "alice", "alice" == "bob", "alice" == "Alice"
```

```{code-cell} ipython3
"aardvark" < "zebra", "giraffe" < "elephant", "car" < "care"
```

- **Capital letters come before all lower case letters**:

```{code-cell} ipython3
"Z" < "a"
```

```{code-cell} ipython3
"aardvark" < "Zebra"
```

```{tip}
To ignore case, compare `.lower()` versions.
```

```{code-cell} ipython3
string_1 = "aardvark"
string_2 = "Zebra"

string_1 < string_2  # capitalization has effect!
```

```{code-cell} ipython3
string_1.lower() < string_2.lower()  # capitalization has no effect!
```

+++

### Methods that Return Booleans

```{code-cell} ipython3
test_string = "abc"

test_string.islower()
```

```{code-cell} ipython3
test_string = "aBc"

test_string.islower()
```

```{code-cell} ipython3
test_string = "abc1"

test_string.islower()
```

```{table} String Methods
:align: center
:name: tb-string_methods

| **Method**   | **Description**                                  |
|--------------|--------------------------------------------------|
| `islower`    | Checks if all letters are lower case             |
| `isupper`    | Checks if all letters are upper case             |
| `isalnum`    | Checks if all characters are letters or digits   |
| `isalpha`    | Checks if all characters are letters             |
| `isnumeric`  | Checks if all characters are numbers             |
```

+++

### Membership

```{code-cell} ipython3
2 in [1, 2, 3]
```

```{code-cell} ipython3
5 in [1, 2, 3]
```

```{code-cell} ipython3
1 in [0, [1, 2, 3], 4]
```

```{code-cell} ipython3
[1, 2, 3] in [0, [1, 2, 3], 4]
```

Strings (characters must appear together):

```{code-cell} ipython3
"vi" in "evil", "vim" in "evil", "abc" in "axbxc"
```

`not in`: `"vim" not in "evil"` is the same as `not ("vim" in "evil")`:

```{code-cell} ipython3
"vim" not in "evil"
```

+++

## if-Statements

Run code depending on a condition:

```
if <condition>:
    <code to run if condition is true>
```

```{code-cell} ipython3
water_temp = 110  # in Celsius

if water_temp >= 100:
    print("Water will boil.")
```

```{code-cell} ipython3
water_temp = 80  # in Celsius

if water_temp >= 100:
    print("Water will boil.")
```

+++

```{note}
**Indentation:** all indented code runs when the condition is true!
```

```{code-cell} ipython3
water_temp = 110  # in Celsius

if water_temp >= 100:
    print("Water will boil.")
    print("(Temperature above 100.)")
```

```{code-cell} ipython3
water_temp = 80  # in Celsius

if water_temp >= 100:
    print("Water will boil.")
print("Non-indented code does not depend on the condition!")
```

+++

### else

Code that runs *only when the condition is false*:

```{code-cell} ipython3
water_temp = 110  # in Celsius

if water_temp >= 100:
    print("Water will boil.")
else:
    print("Water will not boil.")

print("This will always be printed.")
```

```{code-cell} ipython3
water_temp = 80  # in Celsius

if water_temp >= 100:
    print("Water will boil.")
else:
    print("Water will not boil.")

print("This will always be printed.")
```

+++

### elif

More conditions with `elif` (*else if*):

```{code-cell} ipython3
water_temp = -5  # in Celsius

if water_temp >= 100:
    print("Water will boil.")
elif water_temp <= 0:
    print("Water will freeze.")
```

```{code-cell} ipython3
water_temp = 50  # in Celsius

if water_temp >= 100:
    print("Water will boil.")
elif water_temp <= 0:
    print("Water will freeze.")
```

- Same as nesting `if`/`else` (but much better to write and read!):

```python
if water_temp >= 100:
    print("Water will boil.")
else:
    if water_temp <= 0:
        print("Water will freeze.")
```

+++

### Overlapping Conditions

```{warning}
With overlapping conditions, only the **first** to be met runs!
```

```{code-cell} ipython3
number = 70

if number > 50:
    print("First condition met.")
elif number > 30:
    print("Second condition met, but not first")
```

```{code-cell} ipython3
number = 40

if number > 50:
    print("First condition met.")
elif number > 30:
    print("Second condition met, but not first")
```

```{code-cell} ipython3
number = 20

if number > 50:
    print("First condition met.")
elif number > 30:
    print("Second condition met, but not first")
```

+++

### if/elif/else

A final `else` runs when **all** previous conditions are false:

```{code-cell} ipython3
water_temp = 40  # in Celsius

if water_temp >= 100:
    print("Water will boil.")
elif water_temp <= 0:
    print("Water will freeze.")
else:
    print("Water will neither boil, nor freeze.")
```

As many `elif`'s as needed (try different values!):

```{code-cell} ipython3
water_temp = 3  # in Celsius

if water_temp >= 100:
    print("Water will boil.")
elif water_temp >= 90:
    print("Water is close to boiling!")
elif 0 < water_temp <= 10:
    print("Water is close to freezing!")
elif water_temp <= 0:
    print("Water will freeze.")
else:
    print("Water will neither boil, nor freeze, nor is it close to either.")
```

+++

### Order Matters

This would also work:

```python
if water_temp >= 100:
    print("Water will boil.")
elif water_temp >= 90:
    print("Water is close to boiling!")
elif water_temp <= 0:
    print("Water will freeze.")
elif water_temp <= 10:
    print("Water is close to freezing!")
else:
    print("Water will neither boil, nor freeze, nor is it close to either.")
```

But **not** this (`<= 10` is checked before `<= 0`):

```{code-cell} ipython3
water_temp = -5  # should say it is freezing!

if water_temp >= 100:
    print("Water will boil.")
elif water_temp >= 90:
    print("Water is close to boiling!")
elif water_temp <= 10:
    print("Water is close to freezing!")
elif water_temp <=0:
    print("Water will freeze.")
else:
    print("Water will neither boil, nor freeze, nor is it close to either.")
```

+++

## for Loops

### Loops with `range`

Repeat tasks:

```{code-cell} ipython3
for i in range(3):
    print("Beetlejuice")
```

- `3`: number of repetitions; indented block: code repeated.
- `i`: **loop variable**, receives the values of `range(3)` $\approx$ `[0, 1, 2]` *in order*.

```{code-cell} ipython3
for i in range(3):
    print(f"The value of i is {i}")  # print the value of i
```

+++

The loop above is equivalent to:

```{code-cell} ipython3
# first iteration
i = 0
print(f"The value of i is {i}")

# second iteration
i = 1
print(f"The value of i is {i}")

# third iteration
i = 2
print(f"The value of i is {i}")
```

+++

### Accumulating Results

Sum of even numbers from $2$ to $200$:

```{code-cell} ipython3
total = 0  # start with 0 as total

for i in range(2, 201, 2):  # note the 201 instead of 200!
    total = total + i  # replace total by its current value plus the value of i

print(total)  # print the result
```

```{hint}
`total += i` is a shortcut for `total = total + i`.
```

```{code-cell} ipython3
total = 0  # start with 0 as total

for i in range(2, 201, 2):  # note the 201 instead of 200!
    total += i  # replace total by its current value plus the value of i

print(total)  # print the result
```

First $10$ perfect squares:

```{code-cell} ipython3
squares = []  # start with an empty list

for i in range(10):  # i = 0, 1, 2, ... 9
    squares.append(i^2)  # add i^2 to the end of squares

squares
```

+++

### Loops with Lists

```{code-cell} ipython3
languages = ["Python", "Java", "C", "Rust", "Julia"]

for language in languages:
    print(f"{language} is a programming language.")
```

- Equivalent to setting `language = "Python"`, running the block, then `language = "Java"`, etc.

+++

### Loops with Dictionaries

- The loop variable receives the **keys**:

```{code-cell} ipython3
for day in french_days:
    print(f"{day} in French is {french_days[day]}.")
```

- `.items()` gives **both** key and value:

```{code-cell} ipython3
for day, french_day in french_days.items():
    print(f"{day} in French is {french_day}.")
```

```{warning}
Do not count on the ordering when looping through dictionaries.
```

+++

### Looping over Sets

- Works, but the order is not known a priori:

```{code-cell} ipython3
set_B
```

```{code-cell} ipython3
for element in set_B:
    print(f"{element} is in the set")
```

+++

### Loops with Sage Integers

```{code-cell} ipython3
for x in xsrange(11, 31, 2):
    smallest_prime_factor = prime_divisors(x)[0]
    print(f"The smallest prime factor of {x} is {smallest_prime_factor}.")
```

- `prime_divisors`: ordered list of prime divisors.

```{important}
In loops, use `xsrange` (on-demand) instead of `srange` (creates a list in memory).
```

+++

## while Loops

```python
while <condition>:
    <code to be repeated>
```

First integer $\geq 1{,}000{,}000$ divisible by $2{,}776$ (not very smart way):

```{code-cell} ipython3
res = 10^6  # start with 10^6
while (res % 2776) != 0:  # % is for remainder!
    res += 1  # if it is not divisible, try next one
print(res)
```

"Until loop" style, with `break`:

```{code-cell} ipython3
res = 10^6
while True:  # runs until we manually stop it
    if res % 2776 == 0:  # test
        break  # found it!  stop the loop
    res += 1  # did not find it.  try the next one
print(res)
```

+++

### Using Math Instead

```{code-cell} ipython3
# remember that // is the quotient, so the fraction rounded down
2776 * (1000000 // 2776 + 1)
```

- Fails if the division is exact! Better (multiple *greater than or equal to*):

```{code-cell} ipython3
2776 * ceil(1000000 / 2776)
```

+++

### Another while Example

Sum of the first $100$ composite numbers $\geq 20$:

```{code-cell} ipython3
total = 0  # result
count = 0  # number of composites so far
number = 20  # number to be added if composite
while count < 100:
    if not is_prime(number):  # using Sage's is_prime function!
        total += number
        count += 1
    number += 1  # move to next number
print(total)
```

+++

### List Comprehensions

Shortcut for creating lists usually created with loops. First ten positive cubes:

```{code-cell} ipython3
# empty list
cubes = []

for i in xsrange(1, 11):
    cubes.append(i^3)

cubes
```

```{code-cell} ipython3
cubes = [i^3 for i in xsrange(1, 11)]

cubes
```

+++

Nested loops:

```{code-cell} ipython3
nested_lists = []

for i in range(1, 6):
    inner_list = []
    for j in range(1, i + 1):
        inner_list.append(j)
    nested_lists.append(inner_list)

nested_lists
```

```{code-cell} ipython3
nested_lists = [[j for j in range(1, i + 1)] for i in range(1, 6)]

nested_lists
```

+++

With **conditions**:

```{code-cell} ipython3
[x for x in xsrange(1, 31) if is_prime(x)]
```

Same as:

```{code-cell} ipython3
res = []
for x in xsrange(1, 31):
    if is_prime(x):
        res.append(x)
res
```

Similar to set notation in math:

```{math}
:label: eq:set
\{ x \in \{1, 2, \ldots, 30\} \; : \; \text{$x$ is prime} \} = \{2, 3, 5, 7, 11, 13, 17, 19, 23, 29\}.
```

```{note}
$\in$: "*in*"/"*belongs to*"; $:$ "*such that*".
```

+++

## More on Loops

- Most languages: `for i in range(len(my_list)): ... my_list[i] ...`
- Python/Sage: loop over the list directly: `for element in my_list: ...`
- One (almost) **never** should use `for i in range(len(my_list))`: there's usually a better way.

+++

### Loop with Two Variables

```{code-cell} ipython3
double_list = [[1, 2], [3, 4], [5, 6]]

for x, y in double_list:
    print(f"x = {x}, y = {y}")
```

### Loop over Multiple Lists: `zip`

```{code-cell} ipython3
list_a = [1, 2, 3]
list_b = ["a", "b", "c"]

for x, y in zip(list_a, list_b):
    print(f"x = {x}, y = {y}")
```

### Loop over Element and Index: `enumerate`

```{code-cell} ipython3
primes_list = [2, 3, 5, 7]

for i, prime in enumerate(primes_list):
    # i: index
    # prime: element
    print(f"The prime {prime} is at index {i}.")
```

+++

## Functions

Math: $f(x) = x^2$ takes an *input* $x$ and returns the *output* $x^2$:

```{math}
f(1) = 1, \quad f(2) = 4, \quad f(3) = 9, \quad f(4) = 16.
```

```{code-cell} ipython3
def square(x):
    return x^2
```

- `def`: *defining* a function;
- `square`: its name (same rules as variable names);
- `(x)`: parameter(s), i.e., the inputs;
- indented block: code run when called;
- `return`: the output.

```{code-cell} ipython3
square(1), square(2), square(3), square(4)
```

+++

### Docstrings

- *Strongly recommended*: a [*docstring*](https://en.wikipedia.org/wiki/Docstring) right below the `def` line.

```{code-cell} ipython3
def square(x):
    """
    Given a value x, returns its square x ** 2.

    INPUT:
    x: a number.

    OUTPUT:
    The square of the input.
    """
    return x^2
```

```{code-cell} ipython3
square(3)
```

- Helps whoever reads the code (maybe *you*, a few days later!) and gives help:

```{code-cell} ipython3
help(square)
```

+++

### Functions as Mini-Programs

```{code-cell} ipython3
def restaurant_bill(subtotal, tax_rate, tip_percentage):
    """
    Given the subtotal of a meal, tax rate, and tip percentage, returns
    the total for the bill.

    INPUTS:
    subtotal: total cost of the meal (before tips and taxes);
    tax_rate: the tax rate to be used;
    tip_percentage: percentage of subtotal to be used for the tip.

    OUTPUT:
    Total price of the meal with taxes and tip.
    """
    tax = subtotal * tax_rate  # tax amount
    tip = (subtotal + tax) * tip_percentage  # tip amount

    # compute the total:
    total = subtotal + tax + tip

    # return total rounded to two decimal places
    return round(total, 2)
```

```{code-cell} ipython3
restaurant_bill(25.63, 0.0925, 0.2)
```

```{code-cell} ipython3
restaurant_bill(30, 0.0875, 0.18)
```

+++

(sec-default-values)=
### Default Values

```{code-cell} ipython3
def restaurant_bill(subtotal, tax_rate=0.0925, tip_percentage=0.2):
    """
    Given the subtotal of a meal, tax rate, and tip percentage, returns
    the total for the bill.

    INPUTS:
    subtotal: total cost of the meal (before tips and taxes);
    tax_rate: the tax rate to be used;
              default value: 0.0925 (9.25%);
    tip_percentage: percentage of subtotal to be used for the tip;
                    default value: 0.2 (20%).

    OUTPUT:
    Total price of the meal with taxes and tip.
    """
    tax = subtotal * tax_rate  # tax amount
    tip = (subtotal + tax) * tip_percentage  # tip amount

    # compute the total:
    total = subtotal + tax + tip

    # return total rounded to two decimal places
    return round(total, 2)
```

+++

Default values can be omitted, or changed by name:

```{code-cell} ipython3
restaurant_bill(25.63)
```

```{code-cell} ipython3
restaurant_bill(25.63, tip_percentage=0.22)
```

```{code-cell} ipython3
restaurant_bill(25.63, tax_rate=0.0875)
```

```{code-cell} ipython3
restaurant_bill(30, tax_rate=0.0875, tip_percentage=0.18)
```

+++

### Lambda (or Nameless) Functions

One-line functions with `lambda`:

```{code-cell} ipython3
square = lambda x: x ** 2
```

- before `:`: the arguments;
- after `:`: the returned value (a single *expression*);
- no docstring possible.

```{code-cell} ipython3
square(3), square(4)
```

```{code-cell} ipython3
average_of_two = lambda x, y: (x + y) / 2
```

```{code-cell} ipython3
average_of_two(3, 7), average_of_two(5, 6)
```

+++

### Lambda Functions as Arguments

```{note}
Most common use: functions passed *as arguments to other functions/methods* (no need to name them).
```

```{code-cell} ipython3
words = ["Luis", "is", "the", "best", "teacher"]
```

```{code-cell} ipython3
words.sort()
words
```

- `Luis` comes first (capital `L`). The `key=` argument: sort by the *output* of a function.

```{code-cell} ipython3
def lower_case(word):
    return word.lower()

words.sort(key=lower_case)  # no parentheses!
words
```

- Elements are not changed: the function is only used for *comparisons* (e.g., `lower_case("best") < lower_case("Luis")`).

+++

The function is only used for sorting, so use a **lambda function** instead:

```{code-cell} ipython3
words = ["Luis", "is", "the", "best", "teacher"]  # reset the list
words.sort(key=lambda word: word.lower())
words
```

Sort by the *last letter*:

```{code-cell} ipython3
words = ["Luis", "is", "the", "best", "teacher"]  # reset the list
words.sort(key=lambda word: word[-1])
words
```

Sort students by their score in the second exam:

```{code-cell} ipython3
grades
```

```{code-cell} ipython3
names = list(grades.keys())
names.sort(key=lambda name: grades[name][1])
names
```

+++

### Typing (Type Annotations)

- Python/Sage does not enforce types, but we can *annotate* them:
  - helps readers know the expected types;
  - editors with a [Language Server Protocol](https://en.wikipedia.org/wiki/Language_Server_Protocol) can flag wrong types.

```{code-cell} ipython3
def repeat_string(string, n_repetitions):
    return n_repetitions * string

repeat_string("nom", 3)
```

```{code-cell} ipython3
def repeat_string(string: str, n_repetitions: int) -> str:
    return n_repetitions * string
```

- Not enforced!

```{code-cell} ipython3
repeat_string(10, 2)
```

- We probably won't use it (more complicated for Sage), but you will see it in Python code.

+++

## Some Useful Number Theory Functions

```{code-cell} ipython3
is_prime(7)
```

```{code-cell} ipython3
factor(79462756279465971297294612)
```

```{code-cell} ipython3
next_prime(1_000_000)
```

```{hint}
`_` between digits is ignored: use it as a thousands separator.
```

```{code-cell} ipython3
next_prime(7)  # the *next* one, even if the number is prime
```

+++

### Lists of Primes

Primes in $[10, 100)$ (creates a *list*):

```{code-cell} ipython3
prime_range(10, 100)
```

`primes`: like `range` (better for iterations):

```{code-cell} ipython3
primes(100)
```

```{code-cell} ipython3
list(primes(100))
```

```{code-cell} ipython3
for p in primes(100):
    print(f"{p} is prime")
```

The *first* $100$ primes: `Primes()` (the "ordered set" of all primes):

```{code-cell} ipython3
Primes()[0:100]
```

+++

### Examples

Sum of primes less than $100$ with remainder $1$ when divided by $4$:

```{code-cell} ipython3
res = 0
for p in primes(100):
    if p % 4 == 1:
        res += p
print(res)
```

Better:

```{code-cell} ipython3
sum([p for p in primes(100) if p % 4 == 1])
```

- Like $\{ p \in P \; : \; p \equiv 1 \pmod{4} \}$, with $P$ the set of primes between $2$ and $99$.
- Brackets can be dropped:

```{code-cell} ipython3
sum(p for p in primes(100) if p % 4 == 1)
```

+++

Sum of the *first* $100$ primes with remainder $1$ when divided by $4$:

```{code-cell} ipython3
res = 0  # result
count = 0  # number of primes
p = 2  # current prime
while count < 100:
    if p % 4 == 1:
        res += p  # add prime to result
        count += 1  # increase the count
    p = next_prime(p)  # go to next prime
print(res)
```

+++

### Divisors and Factorization

```{code-cell} ipython3
a = 2781276
divisors(a)
```

```{code-cell} ipython3
prime_divisors(a)
```

```{code-cell} ipython3
factor(a)
```

- `factor` gives a "list" of pairs (prime, power):

```{code-cell} ipython3
for p, n in factor(100430):  # note the double loop variables!
    print(f"{p}^{n}")
```

```{code-cell} ipython3
factor(100430)
```

+++

### Counting Primes (and Timing)

Number of primes less than `a`, timed with `%%time`:

```{code-cell} ipython3
a = 10_000_000
```

System information (Linux only, if `inxi` is installed):

```{code-cell} ipython3
!inxi --system --cpu --memory
```

```{code-cell} ipython3
%%time
count = 0
for n in xsrange(a):
    if is_prime(n):
        count += 1
print(count)
```

+++

Faster, but stores a long list (lots of memory, little CPU):

```{code-cell} ipython3
%%time
len(prime_range(a))
```

Faster than the first, little memory:

```{code-cell} ipython3
%%time
p = 2
count = 0
while p < a:
    count += 1
    p = next_prime(p)
print(count)
```

```{code-cell} ipython3
%%time
count = 0
for p in Primes():
    if p >= a:
        break
    count += 1
print(count)
```

+++

Best: Sage's own `prime_pi`:

```{code-cell} ipython3
prime_pi?
```

```{code-cell} ipython3
%%time
prime_pi(a)
```

*So much faster!*

$\pi(x)$ = number of primes $\leq x$:

```{code-cell} ipython3
p1 = plot(prime_pi, 0, 100)
show(p1)
```

+++

## Data Types and Parents

- `type`: the Python data type.
- `parent`: better for mathematical objects.

```{code-cell} ipython3
type(1), type(1.0), type("1")
```

```{code-cell} ipython3
parent(1), parent(1.0), parent(1/2)
```

+++

## Integers

- Sage integers (parent `ZZ`, the *ring* of integers) have useful math properties.
- But Sage sometimes uses Python integers:

```{code-cell} ipython3
parent(1)
```

```{code-cell} ipython3
for i in range(1):
    print(parent(i))
```

- Fine for indices/counters, but they lack methods:
  ```python
  [x for x in range(101) if x.is_square()]
  ```
  gives `AttributeError: 'int' object has no attribute 'is_square'`.

+++

Solutions: convert with `ZZ`, or use `xsrange`/`srange`:

```{code-cell} ipython3
ZZ  # a shortcut for the ring of Sage integers
```

```{code-cell} ipython3
for i in range(1):
    print(parent(ZZ(i)))
```

```{code-cell} ipython3
[x for x in xsrange(101) if x.is_square()]
```

- (This is $\{x \in \{0, 1, \ldots, 100\} \; : \; x \text{ is a square}\}$.)

+++

## Random

Sage already has `random` and `randint` (no need to import Python's `random`):

```{code-cell} ipython3
a = random()  # a float between 0 and 1
a
```

```{code-cell} ipython3
a = randint(2, 20)
a
```

```{warning}
`randint(x, y)` is from `x` to `y` **inclusive**; `randrange(x, y)` goes to `y - 1` (like `range`).
```

```{code-cell} ipython3
randrange(2, 20)
```

+++

`choice`: a random element of a list:

```{code-cell} ipython3
v = [1, 10, 11, 14, 17, 23]
a = choice(v)
a
```

- `choices` is not in Sage (`NameError`), but can be imported. It is *with replacement*:

```{code-cell} ipython3
from random import choices
w = choices(v, k=2)  # choose two random elements
w
```

- *Without replacement*: `sample` (already in Sage):

```{code-cell} ipython3
sample(list(range(20)), k=3)
```

+++

## More Math with Sage

### Graphing

$y = \sin(x)$, $x \in [0, 3\pi]$:

```{code-cell} ipython3
x = var("x")  # we would not need this if we hadn't assigned x a value before
plot(sin(x), (x, 0, 3 * pi))
```

$z = \cos(x^2y)$, $x \in [0, \pi]$, $y \in [0, 2\pi]$:

```{code-cell} ipython3
y = var("y")
plot3d(cos(x^2 * y), (x, 0, pi), (y, 0, 2*pi))
```

+++

### Calculus

$\displaystyle \lim_{x \to 0} \frac{\sin(2x)}{\tan(3x)}$:

```{code-cell} ipython3
limit(sin(2*x)/tan(3*x), x=0)
```

$\displaystyle \frac{\mathrm{d}}{\mathrm{d}x} \frac{\ln(x^2)}{x+1}$:

```{code-cell} ipython3
derivative(ln(x^2)/(x + 1), x)
```

$\displaystyle \int \ln(x) \cdot x \; \mathrm{d}x$ and $\displaystyle \int_{2}^{10} \ln(x) \cdot x \; \mathrm{d}x$:

```{code-cell} ipython3
integral(ln(x)*x, x)
```

```{code-cell} ipython3
integral(ln(x)*x, (x, 2, 10))
```

```{code-cell} ipython3
numerical_approx(_)  # _ uses the last output!
```

+++

No elementary anti-derivative? `numerical_integral`, e.g., $\displaystyle \int_1^2 \mathrm{e}^{x^2} \mathrm{d} x$:

```{code-cell} ipython3
numerical_integral(exp(x^2), 1, 2)
```

- Output: (estimate, estimated error); here correct to about $12$ decimal places.

+++

### Linear Algebra

```{code-cell} ipython3
matrix_a = matrix(
    QQ,  # entries in QQ, the rationals
    3,  # 3 by 3
    [-1, 2, 2, 2, 2, -1, 2, -1, 2]  # entries
)

matrix_a
```

```{code-cell} ipython3
parent(matrix_a)
```

```{code-cell} ipython3
show(matrix_a)
```

```{code-cell} ipython3
latex(matrix_a)
```

+++

```{code-cell} ipython3
matrix_b = matrix(
    QQ,  # entries in QQ, the rationals
    3,  # 3  rows
    4,  # 4 columns
    [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]  # entries
)
matrix_b
```

Products, determinants, inverses:

```{code-cell} ipython3
matrix_a * matrix_b
```

```{code-cell} ipython3
matrix_a.determinant()
```

```{code-cell} ipython3
matrix_a^(-1)
```

+++

Characteristic polynomial, eigenvalues, eigenspaces:

```{code-cell} ipython3
matrix_a.characteristic_polynomial()
```

```{code-cell} ipython3
matrix_a.eigenvalues()
```

```{code-cell} ipython3
matrix_a.eigenspaces_left()
```

Diagonalization (diagonal form and change-of-basis matrix):

```{code-cell} ipython3
matrix_a.is_diagonalizable()
```

```{code-cell} ipython3
matrix_a.diagonalization()
```

Rank and nullity:

```{code-cell} ipython3
matrix_b.rank(), matrix_b.nullity()
```

+++

### Differential Equations

Solve $y' + y = 1$ ($y = y(x)$):

```{code-cell} ipython3
x = var("x")  # x is the variable
y = function("y")(x)  # y is a function of x
desolve(diff(y, x) + y - 1, y)  # find solution(s) y
```

- `_C`: arbitrary constant. Initial condition $y(10) = 2$ with `ics`:

```{code-cell} ipython3
desolve(diff(y, x) + y - 1, y, ics=[10, 2])
```

- Simplifies to $y(x) = \mathrm{e}^{10-x} + 1$.

+++

Second order: $y'' - y = x$:

```{code-cell} ipython3
x = var("x")
y = function("y")(x)
de = diff(y, x, 2) - y == x  # the differential equation
desolve(de, y)  # solve it!
```

- `_K1`, `_K2`: arbitrary constants. With $y(10) = 2$, $y'(10) = 1$:

```{code-cell} ipython3
desolve(de, y, ics=[10, 2, 1])
```

```{code-cell} ipython3
f = desolve(de, y, ics=[10, 2, 1])
f(x=10), derivative(f, x)(x=10)
```

+++

## Calling other Programs

Use "magic commands". [GP/Pari](https://pari.math.u-bordeaux.fr/) (comes with Sage; `1`/`0` for true/false):

```{code-cell} ipython3
%%gp
isprime(101)
```

[Magma](https://magma-maths.org/) (**if installed**; excellent but expensive):

```{code-cell} ipython3
%%magma
IsPrime(101)
```

HTML:

```{code-cell} html
%%html
We <b>can</b> use <em>HTML</em> to print text!
```

+++

Pure Python:

```{code-cell} python3
%%python3
print(2/3)
```

Shell commands:

```{code-cell} ipython3
%%!
ls  *.ipynb
```

- Many other [builtin magics](https://ipython.readthedocs.io/en/stable/interactive/magics.html).
