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

# The Chinese Remainder Theorem and Generalized Bézout's Lemma

+++

## Overview

Two mathematical tools to speed up discrete logs when the order of the base is **not prime**:

- the *Chinese Remainder Theorem*;
- the *Generalized Extended Euclidean Algorithm*.

+++

(sec-crt)=
## The Chinese Remainder Theorem

- Faster DLP methods exist when $N = |g|$ is **not prime** (one reason to use elements of prime order in Diffie-Hellman and ElGamal!).
- Rough idea:
  1. factor $N = p_1^{r_1} p_2^{r_2} \cdots p_k^{r_k}$;
  2. solve discrete logs for elements of order $p_i^{r_i}$ (smaller, so faster);
  3. "patch" these together into $\log_g(h)$ in $\mathbb{Z}/N\mathbb{Z}$.
- Patching uses:

:::{prf:theorem} Chinese Remainder Theorem (CRT)
:label: th-crt


Let $m_1, m_2, \ldots, m_k$ be pairwise relatively prime moduli (i.e., $\gcd(m_i, m_j) = 1$ if $i \neq j$) and $a_1, a_2, \ldots, a_k$ be integers.  Then the system
```{math}
:name: eq-crt

\begin{align*}
  x &\equiv a_1 \pmod{m_1}, \\
  x &\equiv a_2 \pmod{m_2}, \\
  &\;\; \vdots \\
  x &\equiv a_k \pmod{m_k},
\end{align*}
```

has a *unique* solution modulo $m = m_1 m_2 \cdots m_k$, meaning that there is an integer $x=x_0$ simultaneously satisfying all these congruences, and that $x_1$ is also a common solution if and only if $x_1 \equiv x_0 \pmod{m}$.
:::

+++

### Proof: Two Congruences

:::{prf:proof} Proof of the CRT.

We start with the case when $k = 2$.  So, we want to find $x$ such that
```{math}
:label: eq-crt-2

\begin{align*}
  x &\equiv a_1 \pmod{m_1}, \\
  x &\equiv a_2 \pmod{m_2}.
\end{align*}
```

Using the Extended Euclidean Algorithm we find $u$ and $v$ integers such that $1 = \gcd(m_1, m_2) = um_1 + vm_2$.  Note that this means that:
```{math}
vm_2 = 1 - um_1 \equiv 1 \pmod{m_1}, \qquad um_1 = 1 - vm_2 \equiv 1 \pmod{m_2}.
```

Then, let $x_0 = a_1vm_2 + a_2um_1$.  Then we have:
```{math}
\begin{align*}
  x_0 = a_1vm_2 + a_2um_1 \equiv a_1 \cdot 1 + a_2 \cdot 0 = a_1 \pmod{m_1}, \\
  x_0 = a_1vm_2 + a_2um_1 \equiv a_1 \cdot 0 + a_2 \cdot 1 = a_2 \pmod{m_2},
\end{align*}
```
and so $x_0$ is a solution to the system [](#eq-crt-2).

Also, clearly, if $x_1 \equiv x_0 \pmod{m}$, where $m = m_1m_2$, i.e., $x_1 = x_0 + tm$ for some integer $t$, then $x_1 \equiv x_0 \pmod{m_1}$ and $x_1 \equiv x_0 \pmod{m_2}$, so $x_1$ is also a solution.

Now, suppose that $x_2$ is some other solution of [](#eq-crt-2).  Then
```{math}
x_2 - x_0 \equiv a_1 - a_1 = 0 \pmod{m_1}, \qquad x_2 - x_0 \equiv a_2 - a_2 = 0 \pmod{m_2}.
```
This means that $m_1$ and $m_2$ both divide $x_2 - x_0$.  *Since $m_1$ and $m_2$ are relatively prime*, this means that $m_1m_2 = m$ also divides $x_2 - x_0$, i.e., that $x_2 \equiv x_0 \pmod{m}$.

So the two congruences of system [](#eq-crt-2) are equivalent to the single congruence
```{math}
:label: eq-crt-2-sol

x \equiv x_0 \pmod{m_1m_2}.
```

So, when we have $k$ congruences, as in [](#eq-crt), we can reduce the number of equations by one by replacing the first two by [](#eq-crt-2-sol):
```{math}
:name: eq-crt-1

\begin{align*}
  x &\equiv x_0 \pmod{m_1m_2}, \\
  x &\equiv a_3 \pmod{m_3}, \\
  &\;\; \vdots \\
  x &\equiv a_k \pmod{m_k},
\end{align*}
```

Proceeding this way (next solving the first two, modulo $m_1m_2m_3$, and so on), we eventually get the single solution we needed:
```{math}
x \equiv x_{k-2} \pmod{m_1m_2 \cdots m_k}.
```
:::

+++

(crt-alg)=
### Algorithm

Two steps, repeated: **solve a pair** of congruences, and **replace** the pair by the solution.

#### Solution for a Pair of Congruences

To solve (with $\gcd(m_1, m_2) = 1$)

```{math}
x \equiv {\color{blue} a_1} \pmod{{\color{blue} m_1}}, \qquad
x \equiv {\color{red} a_2} \pmod{{\color{red} m_2}},
```

find $u$, $v$ (with `xgcd`!) such that $1 = {\color{blue} u \cdot m_1} + {\color{red} v \cdot m_2}$; the solution is

```{math}
x \equiv {\color{red} a_2} \cdot {\color{blue} u} \cdot {\color{blue} m_1} + {\color{blue} a_1} \cdot {\color{red} v} \cdot {\color{red} m_2} \pmod{{\color{blue} m_1} {\color{red} m_2}}.
```

:::{warning}
"Bookkeeping" is very important here! Don't mix up these variables!
:::

- Cost: one Extended Euclidean Algorithm, about $2 \log_2(m) + 2$ long divisions, $m = \min(m_1, m_2)$.

+++

#### Reducing Number of Congruences

```{math}
\begin{align*}
  x &\equiv a_1 \pmod{m_1} \\
  x &\equiv a_2 \pmod{m_2} & x &\equiv x_0 \pmod{m_1m_2}\\
  x &\equiv a_3 \pmod{m_3} & x &\equiv a_3 \pmod{m_3} & x &\equiv x_1 \pmod{m_1m_2m_3} \\
  x &\equiv a_4 \pmod{m_4}  \longrightarrow & x &\equiv a_4 \pmod{m_4} \quad \longrightarrow & x &\equiv a_4 \pmod{m_4}  \qquad \longrightarrow \cdots\\
  &\;\; \vdots & &\;\; \vdots & &\;\; \vdots  \\
  x &\equiv a_k \pmod{m_k} & x &\equiv a_k \pmod{m_k} & x &\equiv a_k \pmod{m_k}
\end{align*}
```

until we get $x \equiv x_{k-2} \pmod{m_1m_2 \cdots m_k}$.

+++

### Number of Operations

- $k-1$ Extended Euclidean Algorithms; roughly with $m_2$, $m_3$, ..., $m_k$ as the smaller moduli:

```{math}
\begin{align*}
(2 \log_2(m_2) + 2) &+ (2 \log_2(m_3) + 2) + \cdots + (2 \log_2(m_k) + 2) \\
&= 2 \log_2(m_2 m_3 \cdots m_k) + 2(k-1) \\
&\approx 2 \log_2(m_1 m_2 \cdots m_k) + 2(k-1)
\end{align*}
```

long divisions.

+++

(sec-crt-example)=
### Example

```{math}
x \equiv 1 \pmod{2}, \quad
x \equiv 0 \pmod{3}, \quad
x \equiv 3 \pmod{5}, \quad
x \equiv 1 \pmod{7}.
```

- (Distinct primes: pairwise relatively prime.)
- First pair: $x \equiv 1 \pmod{2}$, $x \equiv 0 \pmod{3}$. Find $2u + 3v = 1$:

```{code-cell} ipython3
_, u, v = xgcd(2, 3)
```

Solution $a_2 u m_1 + a_1 v m_2$:

```{code-cell} ipython3
sol = 0 * u * 2 + 1 * v * 3
sol
```

```{code-cell} ipython3
(Mod(sol, 2), Mod(sol, 3)) == (Mod(1, 2), Mod(0, 3))
```

+++

New system: $x \equiv 3 \pmod{6}$, $x \equiv 3 \pmod{5}$, $x \equiv 1 \pmod{7}$. First pair:

```{code-cell} ipython3
_, u, v = xgcd(6, 5)
sol = 3 * u * 6 + 3 * v * 5
sol
```

```{code-cell} ipython3
(Mod(sol, 6), Mod(sol, 5)) == (Mod(3, 6), Mod(3, 5))
```

New system: $x \equiv 3 \pmod{30}$, $x \equiv 1 \pmod{7}$:

```{code-cell} ipython3
_, u, v = xgcd(30, 7)
sol = 1 * u * 30 + 3 * v * 7
sol
```

- $x \equiv 183 \pmod{210}$ satisfies all four:

```{code-cell} ipython3
(Mod(sol, 2), Mod(sol, 3), Mod(sol, 5), Mod(sol, 7)) == (Mod(1,  2), Mod(0, 3), Mod(3, 5), Mod(1, 7))
```

+++

### CRT in Sage

:::{admonition} Homework
:class: note

You will implement this [algorithm to find solutions in the CRT](#crt-alg) in your homework.
:::

Sage's `crt`: list of right-hand sides $a_1, \ldots, a_k$ and list of moduli $m_1, \ldots, m_k$:

```{code-cell} ipython3
crt([1, 0, 3, 1], [2, 3, 5, 7])
```

+++

## Python/Sage Detour: Scope and Mutable Objects

- For the CRT (as with `crt`), we pass a list `a` of right-hand sides and a list `m` of moduli.
- Two congruences at a time: [pop](https://docs.python.org/3/tutorial/datastructures.html) elements, solve, and append the new right-hand side and modulus back.

### "Popping Elements"

`.pop` removes (and *returns*) the last element, **modifying** the list:

```{code-cell} ipython3
my_list = [1, 2, 3, 4]

# returns last element and REMOVE it from the list
last_element = my_list.pop()

last_element, my_list
```

+++

### Mutable Objects

Lists and dictionaries are [mutable objects](https://docs.python.org/3/library/stdtypes.html#mutable-sequence-types):

```{code-cell} ipython3
a = 2
b = a
a = 3
print(f"We have that {a = }, and {b = }.")
```

```{code-cell} ipython3
list_a = [1, 2, 3]
list_b = list_a
list_a.pop()  # remove last element of list_a
print(f"We have that {list_a = }, and {list_b = }.")
```

- Both lists are the **same**!
- `list_b = list_a` makes both names "point" to the same object.
  - `a = 3` *redefines* `a` (points elsewhere);
  - `list_a.pop()` *changes* (*mutates*) the shared object.

+++

Redefining (instead of changing) is fine:

```{code-cell} ipython3
list_a = [1, 2, 3]
list_b = list_a
list_a = [1, 2]
print(f"We have that {list_a = }, and {list_b = }.")
```

To keep a **copy** of the current state, use `.copy()`:

```{code-cell} ipython3
list_a = [1, 2, 3]
list_b = list_a.copy()  # NOTE THE .copy()
list_a.pop()  # remove last element of list_a
print(f"We have that {list_a = }, and {list_b = }.")
```

+++

Dictionaries are also mutable:

```{code-cell} ipython3
my_dict = {"A": 1, "B": 2, "C": 3}
# remove  key/value for key B, returning the value
# the dictionary is changed by this operation
popped_value = my_dict.pop("B")

popped_value, my_dict
```

- Sets are mutable; [tuples](https://docs.python.org/3/tutorial/datastructures.html#tuples-and-sequences) (parentheses) are **not**.

:::{warning}
Forgetting `.copy` when copying a list or dictionary is a common source of bugs!
:::

+++

(sec-scope-variables)=
### Scope of Variables

- [Scope of variables](https://docs.python.org/3/tutorial/classes.html#python-scopes-and-namespaces): variables defined inside a function are **local**.

```{code-cell} ipython3
a = 1

def my_function(x):
    a = x + 1
    return x^2 + a

my_function(2)
```

```{code-cell} ipython3
a
```

- The outside `a` did not change (input variables are local too).

+++

### But Mutable Inputs Can Change!

```{code-cell} ipython3
def find_list_minimum(input_list):
    input_list.sort()  # sort list
    return input_list[0]  # return first element
```

- (Silly: just use `min`!)

```{code-cell} ipython3
my_list = [5, 3, 1, 2, 4]
find_list_minimum(my_list)
```

```{code-cell} ipython3
my_list
```

- The original list was changed! (Bad if, e.g., the order meant months of the year.)

+++

A new name inside the function does not help:

```{code-cell} ipython3
def find_list_minimum(input_list):
    new_list = input_list
    new_list.sort()  # sort list
    return new_list[0]  # return first element
```

```{code-cell} ipython3
my_list = [5, 3, 1, 2, 4]
find_list_minimum(my_list)
```

```{code-cell} ipython3
my_list
```

+++

We need `.copy()`:

```{code-cell} ipython3
def find_list_minimum(input_list):
    new_list = input_list.copy()  # note the .copy()!
    new_list.sort()  # sort list
    return new_list[0]  # return first element
```

```{code-cell} ipython3
my_list = [5, 3, 1, 2, 4]
find_list_minimum(my_list)
```

```{code-cell} ipython3
my_list
```

- But a **tuple** input gives `AttributeError: 'tuple' object has no attribute 'copy'`.

+++

### The `list(...)` Trick

- `new_list = list(input_list)`: copies a list, and converts other types (like tuples) to a list.

```{code-cell} ipython3
def find_list_minimum(input_list):
    new_list = list(input_list)  # note the "list"!
    new_list.sort()  # sort list
    return new_list[0]  # return first element
```

```{code-cell} ipython3
my_list = [5, 3, 1, 2, 4]
find_list_minimum(my_list), my_list
```

```{code-cell} ipython3
my_tuple = (5, 3, 1, 2, 4)  # a tuple!
find_list_minimum(my_tuple), my_tuple
```

```{important}
If a function takes a list `my_list` and should not change it, use `local_list = list(my_list)` and work with `local_list`.
```

+++

(sec-gen-bezout)=
## Generalized Bézout's Lemma

Also used to improve discrete log computations (in specific cases):

:::{prf:lemma} Generalized Bézout's Lemma
:label: lm-gen_bezout


Let $a_1, a_2, \ldots, a_k$ be integers and $d = \gcd(a_1, a_2, \ldots, a_k)$.  Then, there are integers $r_1, r_2, \ldots, r_k$ such that
```{math}
d = r_1a_1 + r_2a_2 + \cdots + r_ka_k.
```
:::

+++

### Proof

:::{prf:proof} Proof of the Generalized Bézout's Lemma

The idea is to reduce the number of integers inside the GCD until we get only two and can use the Extended Euclidean Algorithm.  The key result is that
```{math}
\gcd(a_1, a_2, \ldots, a_k) = \gcd( a_{1}, a_{2}, \ldots , a_{k-2}, \gcd(a_{k-1}, a_k)),
```
which has $k-1$ integers inside the GCD, instead of $k$.  (Not too hard to prove: an exercise.)

We illustrate with $k=4$.  Let $d_3 = \gcd(a_3, a_4)$.  By Bézout's Lemma there are integers $u_3$ and $v_3$ such that
```{math}
\color{red} d_3 = u_3 a_3 + v_3 a_4.
```
So, $d = \gcd(a_1, \gcd(a_2, d_3))$.  Letting $d_2 = \gcd(a_2, d_3)$, Bézout's Lemma again gives $u_2$, $v_2$ with
```{math}
{\color{blue} d_2} = u_2 a_2 + v_2 {\color{red} d_3}
= u_2 a_2 + v_2 ({\color{red} u_3 a_3 + v_3 a_4})
= {\color{blue} u_2 a_2 + (v_2u_3) a_3 + (v_2 v_3) a_4}.
```

One last time, we get $u_1$ and $v_1$ such that
```{math}
\begin{align*}
d &= u_1 a_1 + v_1 {\color{blue} d_2} \\
&= u_1 a_1 + v_1 ({\color{blue} u_2 a_2 + (v_2u_3) a_3 + (v_2 v_3) a_4}) \\
&= u_1 a_1 + (v_1 u_2) a_2 + (v_1v_2u_3) a_3 + (v_1 v_2 v_3) a_4.
\end{align*}
```

So, we can take $r_1 = u_1$, $r_2 = v_1u_2$, $r_3 = v_1v_2u_3$, and $r_4 = v_1 v_2 v_3$.  The same process works for any number of integers.
:::

+++

### Algorithm: the Idea

- Keep track of the list of coefficients:
  - step 1: $(u_3, v_3)$;
  - step 2: $(u_2, v_2u_3, v_2v_3)$;
  - step 3: $(u_1, v_1 u_2, v_1v_2u_3, v_1v_2v_3)$.
- Each step: Bézout gives $(u, v)$; put $u$ at the *beginning*, multiply the old list by $v$.

:::{prf:definition} Assignment Notation
:label: not-assignment


We will use $\leftarrow$, as is customary, to denote *assignment* to a variable.  So, we may write, for instance,
```{math}
a \leftarrow a^2
```
to say that we assign to the variable $a$ the square of its *previous value*.  In Sage this is done simply with `a = a^2`, but in algebra we cannot use the equal sign, since it has a different meaning.  (If we have $a = a^2$, then that means that $a$ must be either $0$ or $1$.)
:::

+++

:::{prf:algorithm} Generalized Extended Euclidean Algorithm
:label: al-geea


Given a list $v = (a_1, a_2, \ldots, a_n)$ of integers, to find $w = ( r_{1}, r_{2}, \ldots , r_{n})$ such that
```{math}
\gcd( a_{1}, a_{2}, \ldots , a_{n}) = r_1 a_1 + r_2 a_2 + \cdots + r_n a_n,
```
we do:

1) Initialize $b \leftarrow a_n$ (the last element of $v$), $w \leftarrow (1)$ (a list with only $1$ in it), and remove the last element of $v$.
2) While $v$ is not empty:
   1) Remove the last element of $v$ and save it in the variable $a$.
   2) Use Bézout's Lemma to find $r$ and $s$ such that $\gcd(a, b) = ra + sb$.
   3) Replace $w$ to start with $r$, followed by the previous elements of $w$ multiplied by $s$.
   4) Set $b \leftarrow \gcd(a, b)$ (computed earlier).
3) Return the final value of $b$, which has $\gcd( a_{1}, a_{2}, \ldots , a_{n})$, and the list $w$, which has the desired coefficients $( r_{1}, r_{2}, \ldots , r_{n})$.
:::

+++

(sec-gen-bezout-example)=
### Example

Find $\gcd(123, 573, 942, 3105) = 123 r_1 + 573 r_2 + 942 r_3 + 3105 r_4$:

```{code-cell} ipython3
v = [123, 573, 942, 3105]
```

Work on a *copy*:

```{code-cell} ipython3
v_copy = list(v)  # or use v.copy()
```

Initialize:

```{code-cell} ipython3
b = v_copy.pop()  # remove last element of v and save it in b
w = [1]
```

```{code-cell} ipython3
v_copy
```

+++

Not empty: run the body of the loop:

```{code-cell} ipython3
a = v_copy.pop()  # remove last element of v and save it in a
```

```{code-cell} ipython3
d, r, s = xgcd(a, b)  # so d = gcd(a, b)
```

```{code-cell} ipython3
w = [r] + [s * x for x in w]
```

```{code-cell} ipython3
b = d
```

```{code-cell} ipython3
v_copy
```

+++

Repeat (body all at once):

```{code-cell} ipython3
a = v_copy.pop()
d, r, s = xgcd(a, b)
w = [r] + [s * x for x in w]
b = d
```

```{code-cell} ipython3
v_copy
```

```{code-cell} ipython3
a = v_copy.pop()
d, r, s = xgcd(a, b)
w = [r] + [s * x for x in w]
b = d
```

```{code-cell} ipython3
v_copy
```

+++

Empty: done!

```{code-cell} ipython3
b
```

```{code-cell} ipython3
gcd(v)
```

```{code-cell} ipython3
w
```

```{code-cell} ipython3
sum(x * y for (x, y) in zip(v, w))
```

+++

### With Sage

```{code-cell} ipython3
xgcd(v)
```

- Same GCD, different coefficients (also valid):

```{code-cell} ipython3
w_sage = list(xgcd(v))[1:]  # convert result to list, and slice the first element off
w_sage
```

```{code-cell} ipython3
sum(x * y for (x, y) in zip(v, w_sage))
```

+++

### Number of Operations

- $n-1$ Extended Euclidean Algorithms, each about $2 \log_2(b) + 2$ long divisions.
- *If the list is sorted in decreasing order*: about $2(n-1) \log_2(b) + 2(n-1)$ long divisions, $b$ the least element.

:::{admonition} Homework
:class: note

You will implement the {prf:ref}`Generalized Extended Euclidean Algorithm <al-geea>` in your homework.
:::
