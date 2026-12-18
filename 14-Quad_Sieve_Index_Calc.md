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

# Quadratic Sieve and Index Calculus

+++

## Overview

- Two of the most effective (and mathematically sophisticated) attacks on ElGamal and RSA:
  - the **Quadratic Sieve** (factorization);
  - **Index Calculus** (discrete logs).

+++

(sec-quad_sieve)=
## The Quadratic Sieve

- Factoring $N = pq$ by difference of squares (Chapter 12): the hard part is *Relation Building*:
  - find $a_1, a_2, \ldots , a_r > \sqrt{N}$ (many!) with $c_i$ = reduction modulo $N$ of $a_i^2$ $B$-smooth for small $B$.
- The [*Quadratic Sieve*](https://en.wikipedia.org/wiki/Quadratic_sieve): efficient relation building.
- With difference of squares: the best known algorithm to factor $N = pq$ with $N < 2^{350}$.

:::{note}

The number $2^{350}$ is huge!  The estimated number of atoms in the known universe is about $2^{272}$.  We would need to double this number $78$ times to get $2^{350}$.
:::

:::{note}

For $N > 2^{350}$, the [Number Field Sieve](https://en.wikipedia.org/wiki/General_number_field_sieve) is more efficient, but beyond the scope of these notes.
:::

+++

### Sieving $B$-Smooth Numbers

- First: find $B$-smooth numbers in a list of *consecutive* integers.

:::{prf:algorithm} Sieving $B$-Smooth Numbers
:label: al-sieve-b-smooth


Given a list of numbers $2, 3, 4, \ldots , n$ and some $B > 0$, the following procedure finds the $B$-smooth numbers in the list.  We refer to the "number in position $k$" in the list following Sage/Python's convention: $2$ is in position $0$, $3$ is in position $1$, etc.  So, initially, the number $k$ is in position $k-2$.

1) Initialize $p \leftarrow 2$ and a new list as a copy of the original.
2) While $p \leq B$:
   1) Set $i \leftarrow 1$.
   2) While $p^i \leq n$:
      1) Set $j \leftarrow p^i - 2$.
      2) While $j \leq n-2$:
         1) Divide the number in position $j$ of the *new list* by $p$.
         2) Set $j \leftarrow j + p^i$
      3) Set $i \leftarrow i + 1$.
   3) Set $p$ as the next element on the *new list* different from $1$.
3) Return the elements from the original list in the positions where we have $1$'s in the new list.
:::

+++

### Example: $3$-Smooth Numbers up to $19$

```{math}
\begin{array}{cccccccccccccccccc}
2 & 3 & 4 & 5 & 6 & 7 & 8 & 9 & 10 & 11 & 12 & 13 & 14 & 15 & 16 & 17 & 18 & 19
\end{array}
```

$p = 2$: divide all multiples of $2$ by $2$:

```{math}
\begin{array}{rrrrrrrrrrrrrrrrrr}
2 & 3 & 4 & 5 & 6 & 7 & 8 & 9 & 10 & 11 & 12 & 13 & 14 & 15 & 16 & 17 & 18 & 19 \\
{\color{red} 1} & 3 & {\color{red} 2} & 5 & {\color{red} 3} & 7 & {\color{red} 4} & 9 & {\color{red} 5} & 11 & {\color{red} 6} & 13 & {\color{red} 7} & 15 & {\color{red} 8} & 17 & {\color{red} 9} & 19 \\
\end{array}
```

+++

Multiples of $2^2$, divide by $2$:

```{math}
\begin{array}{rrrrrrrrrrrrrrrrrr}
2 & 3 & 4 & 5 & 6 & 7 & 8 & 9 & 10 & 11 & 12 & 13 & 14 & 15 & 16 & 17 & 18 & 19 \\
1 & 3 & 2 & 5 & 3 & 7 & 4 & 9 & 5 & 11 & 6 & 13 & 7 & 15 & 8 & 17 & 9 & 19 \\
1 & 3 & {\color{red} 1} & 5 & 3 & 7 & {\color{red} 2} & 9 & 5 & 11 & {\color{red} 3} & 13 & 7 & 15 & {\color{red} 4} & 17 & 9 & 19 \\
\end{array}
```

Multiples of $2^3$, divide by $2$:

```{math}
\begin{array}{rrrrrrrrrrrrrrrrrr}
2 & 3 & 4 & 5 & 6 & 7 & 8 & 9 & 10 & 11 & 12 & 13 & 14 & 15 & 16 & 17 & 18 & 19 \\
1 & 3 & 2 & 5 & 3 & 7 & 4 & 9 &  5 & 11 &  6 & 13 &  7 & 15 &  8 & 17 &  9 & 19 \\
1 & 3 & 1 & 5 & 3 & 7 & 2 & 9 &  5 & 11 &  3 & 13 &  7 & 15 &  4 & 17 &  9 & 19 \\
1 & 3 & 1 & 5 & 3 & 7 & {\color{red} 1} & 9 &  5 & 11 &  3 & 13 &  7 & 15 &  {\color{red} 2} & 17 &  9 & 19 \\
\end{array}
```

+++

Multiples of $2^4$, divide by $2$:

```{math}
\begin{array}{rrrrrrrrrrrrrrrrrr}
2 & 3 & 4 & 5 & 6 & 7 & 8 & 9 & 10 & 11 & 12 & 13 & 14 & 15 & 16 & 17 & 18 & 19 \\
1 & 3 & 2 & 5 & 3 & 7 & 4 & 9 &  5 & 11 &  6 & 13 &  7 & 15 &  8 & 17 &  9 & 19 \\
1 & 3 & 1 & 5 & 3 & 7 & 2 & 9 &  5 & 11 &  3 & 13 &  7 & 15 &  4 & 17 &  9 & 19 \\
1 & 3 & 1 & 5 & 3 & 7 & 1 & 9 &  5 & 11 &  3 & 13 &  7 & 15 &  2 & 17 &  9 & 19 \\
1 & 3 & 1 & 5 & 3 & 7 & 1 & 9 &  5 & 11 &  3 & 13 &  7 & 15 &  {\color{red} 1} & 17 &  9 & 19 \\
\end{array}
```

$2^5 = 32 > 19$: next $p$ is the next element different from $1$, i.e., $3$:

```{math}
\begin{array}{rrrrrrrrrrrrrrrrrr}
2 & 3 & 4 & 5 & 6 & 7 & 8 & 9 & 10 & 11 & 12 & 13 & 14 & 15 & 16 & 17 & 18 & 19 \\
1 & 3 & 2 & 5 & 3 & 7 & 4 & 9 &  5 & 11 &  6 & 13 &  7 & 15 &  8 & 17 &  9 & 19 \\
1 & 3 & 1 & 5 & 3 & 7 & 2 & 9 &  5 & 11 &  3 & 13 &  7 & 15 &  4 & 17 &  9 & 19 \\
1 & 3 & 1 & 5 & 3 & 7 & 1 & 9 &  5 & 11 &  3 & 13 &  7 & 15 &  2 & 17 &  9 & 19 \\
1 & {\color{blue} 3} & 1 & 5 & 3 & 7 & 1 & 9 &  5 & 11 &  3 & 13 &  7 & 15 &  1 & 17 &  9 & 19 \\
\end{array}
```

+++

$p=3$: multiples of $3$, then $3^2$, divide by $3$:

```{math}
\begin{array}{rrrrrrrrrrrrrrrrrr}
2 & 3 & 4 & 5 & 6 & 7 & 8 & 9 & 10 & 11 & 12 & 13 & 14 & 15 & 16 & 17 & 18 & 19 \\
1 & 3 & 2 & 5 & 3 & 7 & 4 & 9 &  5 & 11 &  6 & 13 &  7 & 15 &  8 & 17 &  9 & 19 \\
1 & 3 & 1 & 5 & 3 & 7 & 2 & 9 &  5 & 11 &  3 & 13 &  7 & 15 &  4 & 17 &  9 & 19 \\
1 & 3 & 1 & 5 & 3 & 7 & 1 & 9 &  5 & 11 &  3 & 13 &  7 & 15 &  2 & 17 &  9 & 19 \\
1 & 3 & 1 & 5 & 3 & 7 & 1 & 9 &  5 & 11 &  3 & 13 &  7 & 15 &  1 & 17 &  9 & 19 \\
1 & {\color{red} 1} & 1 & 5 & {\color{red} 1} & 7 & 1 & {\color{red} 3} &  5 & 11 &  {\color{red} 1} & 13 &  7 &  {\color{red} 5} &  1 & 17 &  {\color{red} 3} & 19 \\
1 & 1 & 1 & 5 & 1 & 7 & 1 & {\color{red} 1} &  5 & 11 &  1 & 13 &  7 &  5 &  1 & 17 & {\color{red} 1} & 19 \\
\end{array}
```

- Next $p$ would be $5 > B = 3$: stop. Take the columns ending in $1$:

```{math}
\begin{array}{rrrrrrrrrrrrrrrrrr}
{\color{green} 2} & {\color{green} 3} & {\color{green} 4} & 5 & {\color{green} 6} & 7 & {\color{green} 8} & {\color{green} 9} & 10 & 11 & {\color{green} 12} & 13 & 14 & 15 & {\color{green} 16} & 17 & {\color{green} 18} & 19 \\
1 & 3 & 2 & 5 & 3 & 7 & 4 & 9 &  5 & 11 &  6 & 13 &  7 & 15 &  8 & 17 &  9 & 19 \\
1 & 3 & 1 & 5 & 3 & 7 & 2 & 9 &  5 & 11 &  3 & 13 &  7 & 15 &  4 & 17 &  9 & 19 \\
1 & 3 & 1 & 5 & 3 & 7 & 1 & 9 &  5 & 11 &  3 & 13 &  7 & 15 &  2 & 17 &  9 & 19 \\
1 & 3 & 1 & 5 & 3 & 7 & 1 & 9 &  5 & 11 &  3 & 13 &  7 & 15 &  1 & 17 &  9 & 19 \\
1 & 1 & 1 & 5 & 1 & 7 & 1 & 3 &  5 & 11 &  1 & 13 &  7 &  5 &  1 & 17 &  3 & 19 \\
{\color{green} 1} & {\color{green} 1} & {\color{green} 1} & 5 & {\color{green} 1} & 7 & {\color{green} 1} & {\color{green} 1} &  5 & 11 &  {\color{green} 1} & 13 &  7 &  5 &  {\color{green} 1} & 17 & {\color{green} 1} & 19 \\
\end{array}
```

- $3$-smooth numbers up to $19$: $2, 3, 4, 6, 8, 9, 12, 16, 18$.

+++

#### Implementation

```{code-cell} ipython3
def b_smooth_sieve(n, B):
    """
    Given an upper bound n and some B, finds all B-smooth numbers between 2 and n.

    INPUTS:
    n: integer greater than one;  checks numbers from 2 to n for B-smoothness.
    B: positive integer (or float) used for smoothness.

    OUTPUT:
    A list containing all B-smooth numbers between 2 and n (inclusive).
    """
    numbers = list(range(2, n + 1))
    p = 2  # first prime
    index = 0  # position of current prime
    while p <= B:
        # divide entries by all possible powers of p
        i = 1
        while p^i <= n:
            for j in range(p^i - 2, n - 1, p^i):
                numbers[j] = numbers[j] // p
            i += 1
        # go to next prime (next element different from 1 in the list)
        index += 1
        while index < len(numbers) and numbers[index] == 1:
            index += 1
        if index == len(numbers):  # no primes left in the list
            break
        p = numbers[index]
    # select numbers where we obtained 1
    return [i for i in range(2, n + 1) if numbers[i - 2] == 1]
```

+++

```{code-cell} ipython3
b_smooth_sieve(19, 3)
```

$5$-smooth numbers up to $100$:

```{code-cell} ipython3
b_smooth_sieve(100, 5)
```

+++

(sec-relation_building)=
### Relation Building

- We need $a > \sqrt{N}$ with $a^2$ reduced modulo $N$ $B$-smooth: not consecutive numbers!
- Let $F(t) = t^2 - N$. If $\sqrt{N} < a < \sqrt{2N}$, then $0 < F(a) < N$: $F(a)$ *is* the reduction of $a^2$ (no long division, just subtract $N$!).
- Find the $B$-smooth numbers in $F(a), F(a+1), \ldots, F(b)$, with $a = \lfloor \sqrt{N} \rfloor + 1$ and $b < \sqrt{2N}$.
- Length up to $\sqrt{2N} - \sqrt{N} \approx 0.41 \sqrt{N}$: plenty of room.

:::{prf:definition} Factor Base
:label: def-factor-base

Given $B>0$, the *factor base of $B$* is the set of primes less than or equal to $B$.
:::

+++

### Sieving with $F(t)$

- For each $p$ in the factor base, find $t$ with
```{math}
F(t) \equiv 0 \pmod{p}, \quad \text{i.e.,} \quad t^2 \equiv N \pmod{p}.
```
- So $N$ must be a square modulo $p$ (check with Quadratic Reciprocity, Chapter 13). If not, next prime.
- ($p \mid N$: found a factor, done! Assume $p \nmid N$.)
- If $c^2 \equiv N \pmod{p}$: $F(c), F(c + p), F(c + 2p), \ldots$ are divisible by $p$. Sieve: starting at the first $c_p \equiv c \pmod p$ in the list, divide every $p$-th term by $p$.
- Higher powers of $p$: Hensel's Lemma (Chapter 13) to solve
```{math}
t^2 \equiv N \pmod{p^k}, \text{ for $k=1, 2, 3, \ldots $.}
```

+++

### Algorithm

:::{prf:algorithm} Relation Building
:label: al-rel-build


Given an integer $N$ (to be eventually factored), $B>0$, and an upper bound $b$ between $\sqrt{N}$ and $\sqrt{2N}$, we will produce two lists:

  - A list of integers between $\lfloor \sqrt{N} \rfloor + 1$ and $b$ such that their squares reduced modulo $N$ are $B$-smooth (the "$a_i$'s") and
  - the list of their squares reduced modulo $N$ (the "$c_i$'s").

We obtain these lists as follows:

1) Initialize:
   1) set `list_a` with elements from $\lfloor \sqrt{N} \rfloor + 1$ to the given $b$ (inclusive);
   2) set `list_c` with entries as $a^2 - N$ for $a$'s in `list_a`
   3) create a copy of `list_c`, say `sieve_list`.
2) Loop over primes $p$ less than or equal to the given $B$:
   1) If $N$ is not a square modulo $p$, skip the rest of this loop (and go to the next prime).
   2) Set $n \leftarrow 1$.
   3) Until we manually break out, do:
      1) Compute all square roots of $N$ modulo $p^n$.
      2) For each one of the roots:
         1) Find (if possible) the index, say $i$, in `sieve_list` for the first entry that is congruent to the root modulo $p^n$.
         2) While $i$ is less than the length of `sieve_list`, divide the entry of `sieve_list` at index $i$ by $p$ and set $i \leftarrow i + p^n$.
      3) If no root had a match in the list, break this loop (and go to the next prime).
      4) Set $n \leftarrow n + 1$.
3) Return the elements of `list_a` corresponding to entries in `sieve_list` with $1$'s and, similarly, the elements of `list_c` corresponding to entries in `sieve_list` with $1$'s.
:::

+++

:::{important}

We know how to find square roots modulo $p$ or verify if there is no such root.  But when finding square roots modulo $p^2$, $p^3$, etc., we should use *Hensel's Lemma*: when we have a square root modulo $p^k$ (from the previous step), we can use it to easily find a square root modulo $p^{k+1}$.  Also, remember that we only need one root, as the others are easy to find:
  - If $p$ is odd and $r$ is one square root modulo $p^n$, then the other is $p^n - r$.
  - If $p=2$:
    - There is a single square root modulo $2$.
    - If $r$ is a square root modulo $4$, then the other is $r + 2$.
    - If $r$ is a square root modulo $2^n$, for $n \geq 3$, then the others are $2^n - r$, $2^n - r - 2^{n-1}$, $r + 2^{n-1}$.
:::

+++

(sec-qs-example)=
### Example

$N = 1073$, $a = \lfloor \sqrt{1073} \rfloor + 1 = 33$, $b = 46 < \sqrt{2 \cdot 1073}$:

```{code-cell} ipython3
N = 1073
a  = floor(sqrt(N)) + 1
b = ceil(sqrt(2 * N)) - 1

def F(t):
    return t^2 - N

[F(x) for x in range(a, b + 1)]
```

- Tables: first row are the $a_i$'s, second the $F(a_i)$'s, last row the current state of the sieve (changes in red).
- Goal: the $19$-smooth numbers among $F(33), \ldots, F(46)$.

```{math}
\begin{array}{rrrrrrrrrrrrrr}
33 & 34 & 35 & 36 & 37 & 38 & 39 & 40 & 41 & 42 & 43 & 44 & 45 & 46 \\
\hline
16 & 83 & 152 & 223 & 296 & 371 & 448 & 527 & 608 & 691 & 776 & 863 & 952 & 1043
\end{array}
```

+++

#### Sieving with $p = 2$

- $N$ odd: the only square root of $N$ modulo $2$ is $1$, so divide $F(t)$ by $2$ for odd $t$:

```{math}
\begin{array}{rrrrrrrrrrrrrr}
33 & 34 & 35 & 36 & 37 & 38 & 39 & 40 & 41 & 42 & 43 & 44 & 45 & 46 \\
\hline
16 & 83 & 152 & 223 & 296 & 371 & 448 & 527 & 608 & 691 & 776 & 863 & 952 & 1043 \\
16 & 83 & 152 & 223 & 296 & 371 & 448 & 527 & 608 & 691 & 776 & 863 & 952 & 1043 \\
{\color{red} 8} & 83 & {\color{red} 76} & 223 & {\color{red} 148} & 371 & {\color{red} 224} & 527 & {\color{red} 304} & 691 & {\color{red} 388} & 863 & {\color{red} 476} & 1043
\end{array}
```

- $N \equiv 1 \pmod{4}$: roots $1, 3$ modulo $4$ (first matches: $33$ and $35$). Divide every other term again:

```{math}
\begin{array}{rrrrrrrrrrrrrr}
33 & 34 & 35 & 36 & 37 & 38 & 39 & 40 & 41 & 42 & 43 & 44 & 45 & 46 \\
\hline
16 & 83 & 152 & 223 & 296 & 371 & 448 & 527 & 608 & 691 & 776 & 863 & 952 & 1043 \\
8 & 83 & 76 & 223 & 148 & 371 & 224 & 527 & 304 & 691 & 388 & 863 & 476 & 1043 \\
{\color{red} 4} & 83 & {\color{red} 38} & 223 & {\color{red} 74} & 371 & {\color{red} 112} & 527 & {\color{red} 152} & 691 & {\color{red} 194} & 863 & {\color{red} 238} & 1043
\end{array}
```

+++

- $N \equiv 1 \pmod{8}$: four roots modulo $8$ ($1, 3, 5, 7$): every other term again:

```{math}
\begin{array}{rrrrrrrrrrrrrr}
33 & 34 & 35 & 36 & 37 & 38 & 39 & 40 & 41 & 42 & 43 & 44 & 45 & 46 \\
\hline
16 & 83 & 152 & 223 & 296 & 371 & 448 & 527 & 608 & 691 & 776 & 863 & 952 & 1043 \\
4 & 83 & 38 & 223 & 74 & 371 & 112 & 527 & 152 & 691 & 194 & 863 & 238 & 1043 \\
{\color{red} 2} & 83 & {\color{red} 19} & 223 & {\color{red} 37} & 371 & {\color{red} 56} & 527 & {\color{red} 76} & 691 & {\color{red} 97} & 863 & {\color{red} 119} & 1043
\end{array}
```

- Modulo $16$ (Hensel's Lemma): roots $1, 7, 9, 15$. Matches: $33$, $39$, $41$ (none for $15$):

```{math}
\begin{array}{rrrrrrrrrrrrrr}
33 & 34 & 35 & 36 & 37 & 38 & 39 & 40 & 41 & 42 & 43 & 44 & 45 & 46 \\
\hline
16 & 83 & 152 & 223 & 296 & 371 & 448 & 527 & 608 & 691 & 776 & 863 & 952 & 1043 \\
2 & 83 & 19 & 223 & 37 & 371 & 56 & 527 & 76 & 691 & 97 & 863 & 119 & 1043 \\
{\color{red} 1} & 83 & 19 & 223 & 37 & 371 & {\color{red} 28} & 527 & {\color{red} 38} & 691 & 97 & 863 & 119 & 1043
\end{array}
```

+++

- Modulo $32$: roots $7, 9, 23, 25$. Matches: $39$, $41$:

```{math}
\begin{array}{rrrrrrrrrrrrrr}
33 & 34 & 35 & 36 & 37 & 38 & 39 & 40 & 41 & 42 & 43 & 44 & 45 & 46 \\
\hline
16 & 83 & 152 & 223 & 296 & 371 & 448 & 527 & 608 & 691 & 776 & 863 & 952 & 1043 \\
1 & 83 & 19 & 223 & 37 & 371 & 28 & 527 & 38 & 691 & 97 & 863 & 119 & 1043 \\
1 & 83 & 19 & 223 & 37 & 371 & {\color{red} 14} & 527 & {\color{red} 19} & 691 & 97 & 863 & 119 & 1043
\end{array}
```

- Modulo $64$: roots $7, 25, 39, 57$. Match: $39$:

```{math}
\begin{array}{rrrrrrrrrrrrrr}
33 & 34 & 35 & 36 & 37 & 38 & 39 & 40 & 41 & 42 & 43 & 44 & 45 & 46 \\
\hline
16 & 83 & 152 & 223 & 296 & 371 & 448 & 527 & 608 & 691 & 776 & 863 & 952 & 1043 \\
1 & 83 & 19 & 223 & 37 & 371 & 14 & 527 & 19 & 691 & 97 & 863 & 119 & 1043 \\
1 & 83 & 19 & 223 & 37 & 371 & {\color{red} 7} & 527 & 19 & 691 & 97 & 863 & 119 & 1043
\end{array}
```

- Modulo $128$: roots $7, 57, 71, 121$: no matches. Next prime.

+++

#### Other Primes

- $N \equiv 2 \pmod 3$, $N \equiv 3 \pmod 5$: not squares.
- $N \equiv 2 \pmod 7$: square! Roots $3$, $4$. Matches: $38, 45$ and $39, 46$:

```{math}
\begin{array}{rrrrrrrrrrrrrr}
33 & 34 & 35 & 36 & 37 & 38 & 39 & 40 & 41 & 42 & 43 & 44 & 45 & 46 \\
\hline
16 & 83 & 152 & 223 & 296 & 371 & 448 & 527 & 608 & 691 & 776 & 863 & 952 & 1043 \\
1 & 83 & 19 & 223 & 37 & 371 & 7 & 527 & 19 & 691 & 97 & 863 & 119 & 1043 \\
1 & 83 & 19 & 223 & 37 & {\color{red} 53} & {\color{red} 1} & 527 & 19 & 691 & 97 & 863 & {\color{red} 17} & {\color{red} 149}
\end{array}
```

- Modulo $49$: roots $17$, $32$: no matches.
- $11$, $13$: not squares. $17$: roots $6$, $11$. Matches: $40$, $45$:

```{math}
\begin{array}{rrrrrrrrrrrrrr}
33 & 34 & 35 & 36 & 37 & 38 & 39 & 40 & 41 & 42 & 43 & 44 & 45 & 46 \\
\hline
16 & 83 & 152 & 223 & 296 & 371 & 448 & 527 & 608 & 691 & 776 & 863 & 952 & 1043 \\
1 & 83 & 19 & 223 & 37 & 53 & 1 & 527 & 19 & 691 & 97 & 863 & 17 & 149 \\
1 & 83 & 19 & 223 & 37 & 53 & 1 & {\color{red} 31} & 19 & 691 & 97 & 863 & {\color{red} 1} & 149
\end{array}
```

+++

- Modulo $17^2$: roots $28$, $261$: no matches.
- $19$: roots $3$, $16$. Matches: $41$, $35$:

```{math}
\begin{array}{rrrrrrrrrrrrrr}
33 & 34 & 35 & 36 & 37 & 38 & 39 & 40 & 41 & 42 & 43 & 44 & 45 & 46 \\
\hline
16 & 83 & 152 & 223 & 296 & 371 & 448 & 527 & 608 & 691 & 776 & 863 & 952 & 1043 \\
1 & 83 & 19 & 223 & 37 & 53 & 1 & 31 & 19 & 691 & 97 & 863 & 1 & 149 \\
1 & 83 & {\color{red} 1} & 223 & 37 & 53 & 1 & 31 & {\color{red} 1} & 691 & 97 & 863 & 1 & 149
\end{array}
```

- Modulo $19^2$: roots $60$, $301$: no matches. Done!

+++

#### Result

```{math}
\begin{array}{rrrrrrrrrrrrrr}
{\color{blue} 33} & 34 & {\color{blue} 35} & 36 & 37 & 38 & {\color{blue} 39} & 40 & {\color{blue} 41} & 42 & 43 & 44 & {\color{blue} 45} & 46 \\
\hline
{\color{blue} 16} & 83 & {\color{blue} 152} & 223 & 296 & 371 & {\color{blue} 448} & 527 & {\color{blue} 608} & 691 & 776 & 863 & {\color{blue} 952} & 1043 \\
{\color{blue} 1} & 83 & {\color{blue} 1} & 223 & 37 & 53 & {\color{blue} 1} & 31 & {\color{blue} 1} & 691 & 97 & 863 & {\color{blue} 1} & 149
\end{array}
```

- $a$'s: $33, 35, 39, 41, 45$, with $19$-smooth $c$'s:
```{math}
\begin{align*}
33^2 &\equiv 16 = 2^4 \pmod{1073}, \\
35^2 &\equiv 152 = 2^3 \cdot 19 \pmod{1073}, \\
39^2 &\equiv 448 = 2^6 \cdot 7 \pmod{1073}, \\
41^2 &\equiv 608 = 2^5 \cdot 19 \pmod{1073}, \\
45^2 &\equiv 952 = 2^3 \cdot 7 \cdot 17 \pmod{1073}.
\end{align*}
```

+++

- Elimination, e.g.:
```{math}
(35 \cdot 41)^2 \equiv (2^4 \cdot 19)^2 \pmod{1073}.
```
- GCD:
```{math}
\gcd(1073, 35 \cdot 41 - 2^4 \cdot 19) = 29.
```

```{code-cell} ipython3
divmod(1073, 29)
```

- $1073 = 29 \cdot 37$!

:::{admonition} Homework
:class: note

You will implement the algorithm in your homework.
:::

+++

(sec-index-calc)=
## Index Calculus

- The most efficient method (in our context) for:

:::{prf:definition} The Discrete Log Problem
:label: def-dlp-2


We call the (computationally intensive) problem of computing a discrete log $\log_g(a)$, i.e., finding a power $x$ (in $\mathbb{Z}/|g|\mathbb{Z}$) such that $g^x = a$ in $\mathbb{Z}/m\mathbb{Z}$, the *discrete log problem (DLP)*.
:::

- Modulus: a prime $p$ (as in ElGamal).
- Base: $g$ a *primitive root* of $\mathbb{F}_p$.
- Compute $x = \log_g(h) \in \mathbb{Z}/(p-1)\mathbb{Z}$.

+++

### General Computation

- $\ell_1, \ell_2, \ldots , \ell_n$: all primes $\leq B$. Compute (method below):
```{math}
\log_g(\ell_i), \quad \text{for $i=1, 2, \ldots, n$.}
```
- Compute $h \cdot g^{-k}$ for $k=0, 1, 2, \ldots$ until $B$-smooth (eventually happens: these run over all of $\mathbb{F}_p^{\times}$):
```{math}
h \cdot g^{-k} = \ell_1^{r_1} \cdot \ell_2^{r_2} \cdots \ell_n^{r_n}
```
- Take $\log_g$ of both sides:
```{math}
\log_g(h \cdot g^{-k}) = \log_g(h) + \log_{g}(g^{-k}) = \log_g(h) - k,
```
```{math}
\log_g(\ell_1^{r_1} \cdot \ell_2^{r_2} \cdots \ell_n^{r_n}) = \log_g(\ell_1^{r_1}) + \log_g(\ell_2^{r_2}) + \cdots + \log_g(\ell_n^{r_n}) = r_1 \log_g(\ell_1) + r_2\log_g(\ell_2) + \cdots + r_n \log_g(\ell_n).
```

+++

- Hence:
```{math}
:label: eq-index-calc1

\log_g(h) = k + r_1 \log_g(\ell_1) + r_2\log_g(\ell_2) + \cdots + r_n \log_g(\ell_n).
```
- Everything on the right is known!

+++

#### Example

```{code-cell} ipython3
p = 32051
is_prime(p)
```

$g = 10$ is a primitive element:

```{code-cell} ipython3
g = Mod(10, p)
g.multiplicative_order() == p - 1
```

Find $\log_g(h)$ for $h = 1205$:

```{code-cell} ipython3
h = Mod(1205, p)
```

$B = 19$:

```{code-cell} ipython3
B = 19
B_primes = prime_range(B + 1)
B_primes
```

+++

Logs of the small primes (here with Sage's `discrete_log`, as in your homework; efficient method later):

```{code-cell} ipython3
logs_B = [discrete_log(Mod(l, p), g) for l in B_primes]
logs_B
```

:::{important}

We should not use `factor` to check if a number `n` is $B$-smooth.  The proper way would be

```python
n == prod(p^valuation(n, p) for p in primes(B + 1))
```

On the other hand, in the present case, we not only need to determine if numbers are $B$-smooth, but also need the corresponding prime factorization.  Therefore, we save the exponents (i.e., the `valuation(n, p)`) in a list to obtain the corresponding factorization in the $B$-smooth case.
:::

+++

Is $h$ $B$-smooth?

```{code-cell} ipython3
element = ZZ(h)  # convert to an integer
exponents = [valuation(element, l) for l in B_primes]  # exponents
element == prod(l^r for l, r in zip(B_primes, exponents))  # is it B-smooth?
```

Try $h \cdot g^{-1}$:

```{code-cell} ipython3
g_inv = g^(-1)  # compute it only once!
element = ZZ(h * g_inv)
exponents = [valuation(element, l) for l in B_primes]
element == prod(l^r for l, r in zip(B_primes, exponents))
```

$h \cdot g^{-2}$:

```{code-cell} ipython3
element = ZZ(element * g_inv)
exponents = [valuation(element, l) for l in B_primes]
element == prod(l^r for l, r in zip(B_primes, exponents))
```

+++

Keep going:

```{code-cell} ipython3
element = ZZ(element * g_inv)  # k = 3
exponents = [valuation(element, l) for l in B_primes]
element == prod(l^r for l, r in zip(B_primes, exponents))
```

```{code-cell} ipython3
element = ZZ(element * g_inv)  # k = 4
exponents = [valuation(element, l) for l in B_primes]
element == prod(l^r for l, r in zip(B_primes, exponents))
```

```{code-cell} ipython3
element = ZZ(element * g_inv)  # k = 5
exponents = [valuation(element, l) for l in B_primes]
element == prod(l^r for l, r in zip(B_primes, exponents))
```

+++

$h \cdot g^{-5}$ is $B$-smooth! By [](#eq-index-calc1):

```{code-cell} ipython3
disc_log = (5 + sum(r * log_l for r, log_l in zip(exponents, logs_B))) % (p - 1)
disc_log
```

```{code-cell} ipython3
g^disc_log == h
```

:::{admonition} Homework
:class: note

You will implement this algorithm in your homework.
:::

+++

(sec-dl-small-primes)=
### Discrete Logs of Small Primes

- How to compute $\log_g(\ell_1), \ldots, \log_g(\ell_n)$ efficiently?
- Choose *random* $a \in \mathbb{Z}/(p-1)\mathbb{Z}$; keep $g^{a}$ if $B$-smooth. Need at least $n = \pi(B)$ of them:
```{math}
\begin{align*}
g^{a_1} &= \ell_1^{r_{1,1}} \cdot \ell_2^{r_{1,2}} \cdots \ell_n^{r_{1,n}} \\
g^{a_2} &= \ell_1^{r_{2,1}} \cdot \ell_2^{r_{2,2}} \cdots \ell_n^{r_{2,n}} \\
& \;\; \vdots \\
g^{a_m} &= \ell_1^{r_{m,1}} \cdot \ell_2^{r_{m,2}} \cdots \ell_n^{r_{m,n}}
\end{align*}
```
- Take $\log_g$:
```{math}
\begin{align*}
a_1 &= r_{1,1} \log_g(\ell_1) + r_{1,2} \log_g(\ell_2) + \cdots + r_{1,n} \log_g(\ell_n) \\
a_2 &= r_{2,1} \log_g(\ell_1) + r_{2,2} \log_g(\ell_2) + \cdots + r_{2,n} \log_g(\ell_n) \\
& \;\; \vdots \\
a_m &= r_{m,1} \log_g(\ell_1) + r_{m,2} \log_g(\ell_2) + \cdots + r_{m,n} \log_g(\ell_n)
\end{align*}
```

+++

- $a_i$'s and $r_{i,j}$'s known: solve the system
```{math}
\begin{align*}
a_1 &= r_{1,1} x_1 + r_{1,2} x_2 + \cdots + r_{1,n} x_n \\
a_2 &= r_{2,1} x_1 + r_{2,2} x_2 + \cdots + r_{2,n} x_n \\
& \;\; \vdots \\
a_m &= r_{m,1} x_1 + r_{m,2} x_2 + \cdots + r_{m,n} x_n
\end{align*}
```
with solutions $x_j = \log_g(\ell_j)$.

+++

(sec-dl-small-primes-example)=
#### Example

$p=331$ and a primitive root $g$:

```{code-cell} ipython3
p = 331
F = FiniteField(p)
g = F.primitive_element()
```

Primes less than $B = 30$:

```{code-cell} ipython3
list_l = prime_range(30)
list_l
```

```{code-cell} ipython3
pi_B = len(list_l)
```

- Need $\pi(B)$ different $a$'s with $g^a$ $B$-smooth; each gives a row (exponents of the primes in `list_l`).

```{code-cell} ipython3
used_as = set()  # set of used a's, to avoid repeating!
coef_matrix = []  # matrix of coefficients
va = []  # vector with the a's
```

+++

```{code-cell} ipython3
while len(va) < pi_B:  # need pi_B elements
    a = randint(1, p - 1)  # a to try

    # make sure it hasn't been used:
    while a in used_as:
        a = randint(1, p - 1)  # try another
    used_as.add(a)  # add this a to our set

    gi = ZZ(g^a)  # our power of g

    # we might need the valuations more than once:
    #  - to check if gi is B-smooth, and
    #  - if B-smooth, to get the row of the matrix
    # it gives the exponents of each prime in list_l in the factorization of gi
    valuations = [valuation(gi, l) for l in list_l]

    if gi == prod(l^val for l, val in zip(list_l, valuations)):  # is gi B-smooth?
        # if so
        va.append(a)
        coef_matrix.append([val % (p - 1) for val in valuations])
```

+++

Rows of the matrix:

```{code-cell} ipython3
coef_matrix
```

The vector:

```{code-cell} ipython3
va
```

Check, with the discrete logs computed by Sage:

```{code-cell} ipython3
list_dl = [discrete_log(F(l), g) for l in list_l]
list_dl
```

Matrix times vector of logs should give `va`:

```{code-cell} ipython3
MM = matrix(Zmod(p - 1), coef_matrix)
xx = vector(Zmod(p - 1), list_dl)
aa = vector(Zmod(p - 1), va)

MM * xx == aa
```

It works!

+++

:::{admonition} Homework
:class: note

In your homework you will write the code to obtain the *matrix of coefficients* of the system above.  This basically means a list containing the rows of the system (which is itself another list).  But you will not implement the solution of the system.

:::

+++

### Solving the System

- Coefficients in $\mathbb{Z}/(p-1)\mathbb{Z}$: **not a field**, so not so straightforward. (Vague) idea:

1) For each prime factor $q$ of $p-1$, we solve the system modulo $q$ (i.e., in the field $\mathbb{F}_q$, where our methods for solving systems work well).
2) If $q^s$ is the largest power of $q$ dividing $p-1$, then we "lift" the solution we've found (modulo $q$) to a solution modulo $q^s$.  (The method to do this is similar to Hensel's Lemma in Chapter 13.)
3) We use the Chinese Remainder Theorem (Chapter 8) to "patch" these solutions to a solution modulo $p-1$.  More precisely, if $p-1 = q_1^{s_1} q_2^{s_2} \cdots q_t^{s_t}$, and if we've obtained $x_i \equiv b_{i,j} \pmod{q_j^{s_j}}$ for $j = 1, 2, \ldots, t$, solving
```{math}
\begin{align*}
x_i &\equiv b_{i,1} \pmod{q_1^{s_1}} \\
x_i &\equiv b_{i,2} \pmod{q_2^{s_2}} \\
& \;\; \vdots \\
x_i &\equiv b_{i,t} \pmod{q_t^{s_t}}
\end{align*}
```
(with the Chinese Remainder Theorem) we obtain the solution $\log_g(\ell_i)$ (in $\mathbb{Z}/(p-1)\mathbb{Z}$).

:::{important}

A huge advantage of the index calculus over Shanks's algorithm is the memory usage.  Unlike the latter, the index calculus uses very little memory.
:::

+++

### Adapting it to Break the ElGamal Cryptosystem

- ElGamal: base $g_1$ of large prime order $q$, *not* a primitive root (the logs $\log_{g_1}(\ell_i)$ might not exist!).
- Ideal case: $g$ primitive root, $|g_1| = q = (p-1)/2$. Want $\log_{g_1}(h)$.
- Index calculus (base $g$) gives $x = \log_g (g_1)$ and $y = \log_g(h)$ (logs of small primes computed once!).
- $q \nmid x$: otherwise $x = q x_1$ and
```{math}
g_1^2 = g^{2x} = g^{2q x_1} = \left({g^{(p-1)}}\right)^{x_1} = 1^{x_1} = 1,
```
so $q \mid 2$: impossible.
- $x$, $y$ even: $g_1^q = h^q = 1$, and $(g^r)^q = 1$ means $2q = p - 1 \mid rq$, so $2 \mid r$.

+++

- $x'$ with $x'x = 1 + kq$ (inverse modulo $q$). Since $y$ is even, $p - 1 \mid qy$:
```{math}

g_1^{x'y} = g^{xx' y} = \left({g^{xx'}}\right)^y = \left({g^{1+kq}}\right)^y =g^{y + kqy} = g^y \cdot \left({g^{qy}}\right)^k = h \cdot 1^k = h.
```
- So $\log_{g_1} (h) = x'y$: index calculus *twice* breaks it!

:::{note}

One can generalize the discrete log and ElGamal cryptosystem by replacing $\mathbb{F}_p^{\times}$ with an arbitrary [group](https://en.wikipedia.org/wiki/Group_(mathematics)).  (We will do this in a later chapter, Chapter 16.)  While our previous methods for computing the discrete log (e.g., *Shanks's Baby-Step/Giant-Step*, Chapter 7, and *Pohlig-Hellman*, Chapter 9) generalize for arbitrary groups, this index calculus algorithm (introduced here) does *not*.  Since it is faster than the previous methods, to make ElGamal more secure, one can use different groups instead of $\mathbb{F}_p^{\times}$.
:::
