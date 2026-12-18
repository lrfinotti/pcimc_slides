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

(ch-sqrt_zm)=
# Square Roots Modulo m

+++

## Overview

- Before returning to factorization and discrete logs, we need **square roots in $\mathbb{Z}/m\mathbb{Z}$**.

+++

(sec:sqrt_mod_p)=
## Squares Modulo Odd Primes

### Review (Chapter 5)

:::{prf:theorem} Fermat's Little Theorem
:label: th-flt-3

If $p$ is prime and $p \nmid a$, then $a^{p-1} = 1$ in $\mathbb{Z}/p\mathbb{Z}$ (i.e., $a^{p-1} \equiv 1 \pmod{p}$).
:::

- If $p$ is prime and $x^2 = 1$ in $\mathbb{F}_p$, then $x = \pm 1$.

:::{prf:theorem} Primitive Root Theorem
:label: th-prim_root-2

Let $p$ be a prime.  (Remember then that $\mathbb{F}_p$ is just another way to write $\mathbb{Z}/p\mathbb{Z}$.)  Then, there is an element $g \in \mathbb{F}_p^{\times}$ such that every element of $\mathbb{F}_p^{\times}$ is a power of $g$.  In other words:
```{math}
\mathbb{F}_p^{\times} = \{1, g, g^2, g^3, \ldots, g^{p-2}\}.
```
:::

:::{prf:definition} Primitive Root
:label: def-prim2

A $g$ as above is called a *primitive root* of $\mathbb{F}_p$ or a *generator* of $\mathbb{F}_p^{\times}$.
:::

+++

:::{prf:definition} Order of an Element
:label: def-ord2

If $a$ is a unit of $\mathbb{Z}/m\mathbb{Z}$, then the *order of $a$*, usually denoted by $|a|$, is the smallest positive power $k$ such that $a^k = 1$.
:::

- A primitive root of $\mathbb{F}_p$ has order $p-1$.

:::{prf:proposition}
:label: pr_power_one-2

Let $a$ be a unit of $\mathbb{Z}/m\mathbb{Z}$. If $a^k = 1$, for some integer $k$, then $|a| \mid k$.  In particular, by Euler's Theorem, we always have that $|a| \mid \varphi(m)$.
:::

:::{prf:proposition} Order of a Power
:label: pr-order_power-2

Let $a \in (\mathbb{Z}/m\mathbb{Z})^{\times}$ with $|a| = n$.  Then, we have that
```{math}
|a^k| = \frac{n}{\gcd(n, k)}.
```
:::

+++

### Squares in $\mathbb{F}_p$

:::{prf:proposition} Squares in $\mathbb{F}_p$
:label: pr-squares-fp

Let $p$ be an odd prime and $a \in \mathbb{F}_p$, with $a \neq 0$.  Then, we have that $a^{(p-1)/2}$ is either $1$ or $-1$.  The former occurs when $a$ is a square in $\mathbb{F}_p$ (i.e., when there is some $b \in \mathbb{F}_p$ such that $a = b^2$) and the latter when $a$ is *not* a square in $\mathbb{F}_p$.
:::

+++

:::{prf:proof}

First, by Fermat's Little Theorem, we have that
```{math}
\left( a^{(p-1)/2} \right)^2 = a^{p-1} = 1,
```
and, as observed above, this means that $a^{(p-1)/2}$ must be either $1$ or $-1$.

If $a = b^2$, for some $b \in \mathbb{F}_p$ (and $b \neq 0$, since $a \neq 0$), then, by Fermat's Little Theorem again, we have that
```{math}
a^{(p-1)/2} = \left( b^2 \right)^{(p-1)/2} = b^{p-1} = 1.
```
Hence, if $a$ is a square, then $a^{(p-1)/2} = 1$.

Now, let $g$ be a primitive root of $\mathbb{F}_p$.  If $a = g^k$, where $k$ is *even* (and so $k/2$ is an integer), then $a$ is a square, namely $a = \left( g^{k/2} \right)^2$.  So, if $a$ is *not* a square, then $k$ must be *odd*.

So, let $k = 2m + 1$, for some integer $m$.  Since $(p-1)/2 \mid (p-1)$ and remembering that for any integers $x$, $y$, and $n$ we have $\gcd(x, y) = \gcd(x - ny, y)$ (as used for the Euclidean Algorithm), we have:
```{math}
\begin{align*}
\gcd \left(k \cdot \frac{p-1}{2}, p-1 \right)
&= \gcd\left((2m + 1) \cdot \frac{p-1}{2}, p-1 \right) \\[3ex]
&= \gcd\left(m \cdot (p-1) + \frac{p-1}{2}, p-1 \right) \\[3ex]
&= \gcd\left(m \cdot (p-1) + \frac{p-1}{2} - m(p-1), p-1 \right)\\[3ex]
&= \gcd\left(\frac{p-1}{2}, p-1 \right) \\[3ex]
&= \frac{p-1}{2}.
\end{align*}
```

Then, by {prf:ref}`pr-order_power-2`, we have
```{math}
\begin{align*}
|a^{(p-1)/2}|
&= | g^{k \cdot (p-1)/2} | \\[3ex]
&= \frac{|g|}{\gcd \left(k \cdot \frac{p-1}{2}, |g| \right)} \\[3ex]
&= \frac{p-1}{\gcd \left(k \cdot \frac{p-1}{2}, p-1 \right)} \\[3ex]
&= \frac{p-1}{(p-1)/2} \\[3ex]
&= 2.
\end{align*}
```
Since the order is not $1$, it means that $a^{(p-1)/2} \neq 1$, and hence it must be $-1$.
:::

+++

:::{note}

With fast powering (Chapter 5), one can use {prf:ref}`pr-squares-fp` to relatively quickly decide if an element in $\mathbb{F}_p^{\times}$ is a square.  But we will see a better method below, using [Quadratic Reciprocity](#sec-quad_rec).
:::

The proof also shows:

:::{prf:proposition}
:label: pr-squares_gen


If $g$ is a primitive root in $\mathbb{F}_p$ and $a \in \mathbb{F}_p^{\times}$, then $a$ is a square if and only if $a = g^k$ with $k$ *even*.  In particular, a random element in $\mathbb{F}_p^{\times}$ has a $50\%$ chance of being a square.
:::

+++

(sec-quad_rec)=
## Quadratic Reciprocity

### Legendre Symbol

- A more efficient way to decide if $a \in \mathbb{F}_p^{\times}$ is a square.

:::{prf:definition} Legendre Symbol
:label: def-legendre


Let $p$ be a prime and $a$ be an integer.  Then, the *Legendre symbol* of $a$ modulo $p$ is given by
```{math}
\left(\frac{a}{p}\right) = \begin{cases}
\phantom{-}0, & \text{if $p$ divides $a$}; \\
\phantom{-}1, & \text{if $p$ does not divide $a$ and $a$ is a square in $\mathbb{F}_p$};\\
-1, & \text{if $p$ does not divide $a$ and $a$ is not a square in $\mathbb{F}_p$.}
\end{cases}
```
:::

:::{note}

If $p$ is an *odd* prime, then, by {prf:ref}`pr-squares-fp`, we could have defined
```{math}
\left(\frac{a}{p}\right) = a^{(p-1)/2} \quad \text{(computed in $\mathbb{F}_p$).}
```
:::

+++

:::{prf:proposition} Basic Properties of the Legendre Symbol
:label: pr-basic_prop_legendre

We have:

1) If $a \equiv a' \pmod{p}$, then clearly $\left(\dfrac{a}{p}\right) = \left(\dfrac{a'}{p}\right)$.  So, we *can assume that $a$ is in $\mathbb{F}_p$.*
2) If $k$ is an *odd* integer, then ${\left(\dfrac{a}{p}\right)}^k = \left(\dfrac{a}{p}\right)$.
3) If $p$ does not divide $a$ and $k$ is an even integer, then ${\left(\dfrac{a}{p}\right)}^k = 1$.
:::

:::{prf:proposition} Multiplicativity of the Legendre Symbol
:label: pr-legendre-mult

Let $a, b \in \mathbb{F}_p^{\times}$.  Then $ab$ is a square in $\mathbb{F}_p^{\times}$ if and only if either both $a$ and $b$ are squares in $\mathbb{F}_p^{\times}$ or neither is.  Therefore, we have
```{math}
\left(\frac{ab}{p}\right) = \left(\frac{a}{p}\right) \cdot \left(\frac{b}{p}\right).
```
:::

:::{prf:proof}

This follows from {prf:ref}`pr-squares_gen`.  Let $g$ be a primitive root of $\mathbb{F}_p^{\times}$ and write $a = g^r$, $b = g^s$.  Then, $ab = g^{r+s}$ is a square if and only if $r + s$ is even.  But this happens if and only if either $r$ and $s$ are both even or both odd, i.e., if and only if $a$ and $b$ are both squares or neither is.
:::

+++

### Quadratic Reciprocity

- [Quadratic Reciprocity](https://en.wikipedia.org/wiki/Quadratic_reciprocity): proved by [C.F. Gauss](https://en.wikipedia.org/wiki/Carl_Friedrich_Gauss) in 1796 (published in *Disquisitiones Arithmeticae*, 1801).

:::{prf:theorem} Quadratic Reciprocity
:label: th-qr


Let $p$ and $q$ be *odd* primes.  Then:

1)
```{math}
\left(\frac{-1}{q}\right) = (-1)^{(q-1)/2} = \begin{cases}
\phantom{-}1, & \text{if $q \equiv 1 \pmod{4}$};\\
-1, & \text{if $q \equiv 3 \pmod{4}$}.
\end{cases}
```

2)
```{math}
\left(\frac{2}{q}\right) = (-1)^{(q^2-1)/8} = \begin{cases}
\phantom{-}1, & \text{if $q \equiv 1, 7 \pmod{8}$};\\
-1, & \text{if $q \equiv 3, 5 \pmod{8}$}.
\end{cases}
```

3)
```{math}
\left(\frac{p}{q}\right) = (-1)^{\frac{p-1}{2} \frac{q-1}{2}} \left(\frac{q}{p}\right) = \begin{cases}
\phantom{-}\left(\dfrac{q}{p}\right), & \text{if $p \equiv 1 \pmod{4}$ or $q \equiv 1 \pmod{4}$};\\[3ex]
-\left(\dfrac{q}{p}\right), & \text{if $p \equiv 3 \pmod{4}$ and $q \equiv 3 \pmod{4}$}.
\end{cases}
```
:::

- Many proofs, beyond our scope. Let's check it numerically with `.is_square`.

+++

First case:

```{code-cell} ipython3
number_of_tries = 1000
min_prime = 3
max_prime = next_prime(10^6)
for _ in range(number_of_tries):
    q = random_prime(max_prime, lbound=min_prime)
    if Mod(-1, q).is_square():
        if (q % 4) == 3:
            print(f"For {q = }, we have that (-1/q) = 1, but the formula gave -1.")
            break
    else:
        if (q % 4) == 1:
            print(f"For {q = }, we have that (-1/q) = -1, but the formula gave 1.")
            break
else:  # no break
    print("It seems to work!")
```

+++

Second case:

```{code-cell} ipython3
number_of_tries = 1000
min_prime = 3
max_prime = next_prime(10^6)
for _ in range(number_of_tries):
    q = random_prime(max_prime, lbound=min_prime)
    if Mod(2, q).is_square():
        if (q % 8) in [3, 5]:
            print(f"For {q = }, we have that (2/q) = 1, but the formula gave -1.")
            break
    else:
        if (q % 8) in [1, 7]:
            print(f"For {q = }, we have that (2/q) = -1, but the formula gave 1.")
            break
else:  # no break
    print("It seems to work!")
```

+++

Third case:

```{code-cell} ipython3
number_of_tries = 1000
min_prime = 3
max_prime = next_prime(10^6)
for _ in range(number_of_tries):
    q = random_prime(max_prime, lbound=min_prime)
    while True:
        p = random_prime(max_prime, lbound=min_prime)
        if p != q:
            break
    if Mod(p, q).is_square() == Mod(q, p).is_square():
        if (p % 4) == 3 and (q % 4) == 3:
            print(f"For {p = } and {q = }, should have (p/q) = (q/p), but the formula gave (p/q) = -(q/p)")
            break
    else:
        if (p % 4) == 1 or (q % 4) == 1:
            print(f"For {p = } and {q = }, should have (p/q) = -(q/p), but the formula gave (p/q) = (q/p)")
            break
else:  # no break
    print("It seems to work!")
```

+++

### Example

:::{prf:example}
:label: ex-qr-1

Is $-250{,}192$ a square modulo the prime $91{,}139$?
:::

```{math}
\begin{align*}
\left(\frac{-250192}{91139}\right) &= \left(\frac{-67914}{91139}\right) & &\text{(reduce the top modulo the bottom)}\\
&= \left(\frac{-1}{91139}\right) \cdot \left(\frac{67914}{91139}\right) & &\text{(multiplicativity of the Legendre symbol)} \\
&= (-1) \cdot \left(\frac{2 \cdot 3^2 \cdot 7^3 \cdot 11}{91139}\right) && \text{(as $91139 \equiv 3 \pmod{4}$)} \\
&= (-1) \cdot \left(\frac{2}{91139}\right) \cdot \left(\frac{3}{91139}\right)^2 \cdot  \left(\frac{7}{91139}\right)^3 \cdot \left(\frac{11}{91139}\right)  & &\text{(multiplicativity of the Legendre symbol)} \\
&= (-1) \cdot (-1) \cdot 1 \cdot \left(\frac{7}{91139}\right) \cdot \left(\frac{11}{91139}\right)  & &\text{(as $91139 \equiv 3 \pmod{8}$ and $(\pm 1)^2 = 1$)} \\
&= -\left(\frac{91139}{7}\right) \cdot -\left(\frac{91139}{11}\right)  & &\text{(as $7, 11, 91139 \equiv 3 \pmod{4}$)} \\
&= \left(\frac{6}{7}\right) \cdot \left(\frac{4}{11}\right)  & &\text{(reduce top modulo bottom)} \\
&= \left(\frac{-1}{7}\right) \cdot \left(\frac{2^2}{11}\right) \\
&= (-1) \cdot \left(\frac{2}{11}\right)^2 \\
&= (-1) \cdot 1 = \boxed{-1},
\end{align*}
```

- *Not* a square.

:::{warning}

Note we had to factor a number, and this can be hard!
:::

+++

In Sage:

```{code-cell} ipython3
legendre_symbol(-250192, 91139)
```

```{code-cell} ipython3
Mod(-250192, 91139).is_square()
```

+++

### Jacobi Symbol

- Avoid factoring the top number! A generalization of the Legendre symbol:

:::{prf:definition} Jacobi Symbol
:label: def-js

Let $a$ and $b$ be integers with $b \geq 3$ and *odd*.  Suppose that the prime factorization of $b$ is given by
```{math}
b = p_1^{r_1} p_2^{r_2} \cdots p_k^{r_k}.
```
Then, we define the Jacobi symbol
```{math}
\left(\frac{a}{b}\right) = {\left(\frac{a}{p_1}\right)}^{r_1} {\left(\frac{a}{p_2}\right)}^{r_2} \cdots {\left(\frac{a}{p_k}\right)}^{r_k}.
```
(Note that the $\left(\frac{a}{p_i}\right)$ on the right are *Legendre symbols*.)
:::

- The bottom number might be composite.

:::{caution}

If the Jacobi symbol $\left(\frac{a}{b}\right) = 1$, it is *not necessarily the case* that $a$ is a square modulo $b$!
:::

+++

- E.g.:
```{math}
\left(\frac{2}{15}\right) = \left(\frac{2}{3}\right) \cdot \left(\frac{2}{5}\right) = (-1) \cdot (-1) = 1,
```
but:

```{code-cell} ipython3
Mod(2, 15).is_square()
```

- But $-1$ *does* mean "not a square", and it is still useful for *prime* moduli.

:::{prf:proposition} Basic Properties of the Jacobi Symbol
:label: pr-js-prop


Let $a$, $a_1$, $a_2$, $b$, $b_1$, and $b_2$ be integers, with $b$, $b_1$, and $b_2$ odd and greater than $1$.  We then have:

1) If $\left(\dfrac{a}{b}\right) = -1$, then $a$ is not a square modulo $b$.

2) If $a_1 \equiv a_2 \pmod{b}$, then $\left(\dfrac{a_1}{b}\right) = \left(\dfrac{a_2}{b}\right)$.

3) $\left(\dfrac{a_1a_2}{b}\right) = \left(\dfrac{a_1}{b}\right) \cdot \left(\dfrac{a_2}{b}\right)$.

4) $\left(\dfrac{a}{b_1b_2}\right) = \left(\dfrac{a}{b_1}\right) \cdot \left(\dfrac{a}{b_2}\right)$.
:::

- (Straightforward proofs: exercise.)

+++

:::{prf:theorem} Quadratic Reciprocity for Jacobi Symbol
:label: th-qr-jacobi

Let $a$ and $b$ be *odd* integers greater than one.  Then:

1)
```{math}
\left(\frac{-1}{b}\right) = (-1)^{(b-1)/2} = \begin{cases}
\phantom{-}1, & \text{if $b \equiv 1 \pmod{4}$};\\
-1, & \text{if $b \equiv 3 \pmod{4}$}.
\end{cases}
```

2)
```{math}
\left(\frac{2}{b}\right) = (-1)^{(b^2-1)/8} = \begin{cases}
\phantom{-}1, & \text{if $b \equiv 1, 7 \pmod{8}$};\\
-1, & \text{if $b \equiv 3, 5 \pmod{8}$}.
\end{cases}
```

3)
```{math}
\left(\frac{a}{b}\right) = (-1)^{\frac{a-1}{2} \frac{b-1}{2}} \left(\frac{b}{a}\right) = \begin{cases}
\phantom{-}\left(\dfrac{b}{a}\right), & \text{if $a \equiv 1 \pmod{4}$ or $b \equiv 1 \pmod{4}$};\\[3ex]
-\left(\dfrac{b}{a}\right), & \text{if $a \equiv 3 \pmod{4}$ and $b \equiv 3 \pmod{4}$}.
\end{cases}
```
:::

:::{note}

Note that {prf:ref}`th-qr-jacobi` is exactly the same as {prf:ref}`th-qr` with all instances of $p$ replaced by $a$ and all instances of $q$ replaced by $b$.
:::

- Proof: {prf:ref}`def-js` and repeated use of {prf:ref}`th-qr` (exercise).

+++

### Example

Is $a = 195960$ a square modulo the prime $p = 789473$?

```{code-cell} ipython3
p = 789473
```

```{code-cell} ipython3
a = 195960
```

- Use *Jacobi* symbols: no factoring!
- $p$ prime: Jacobi $\left(\dfrac{a}{p}\right)$ = Legendre, so $1$ means square, $-1$ not a square.

+++

Remove factors of $2$:

```{code-cell} ipython3
valuation(a, 2)
```

```{code-cell} ipython3
a // 2^3
```

```{math}
\left(\frac{a}{p}\right) = \left(\frac{2^3 \cdot 24495}{p}\right) = \left(\frac{2}{p}\right)^3 \cdot \left(\frac{24495}{p}\right).
```

```{code-cell} ipython3
p % 8
```

```{math}
\left(\frac{a}{p}\right) = 1 \cdot \left(\frac{24495}{p}\right) = \left(\frac{24495}{p}\right).
```

+++

"Flip" ({prf:ref}`th-qr-jacobi`): need residues modulo $4$ ($p \equiv 1 \pmod 8$, so $p \equiv 1 \pmod 4$):

```{code-cell} ipython3
p % 4
```

:::{tip}

One can easily reduce *positive* numbers modulo $4$: we simply reduce the last two digits!  This is true since $100$ is divisible by $4$, and hence we have
```{math}
789473 = 789400 + 73 =  7894 \cdot 100 + 73 \equiv 7894 \cdot 0 + 73 =  73 \pmod{4}.
```
:::

```{code-cell} ipython3
p % 24495
```

```{math}
\left(\frac{a}{p}\right) = \left(\frac{p}{24495}\right) = \left(\frac{5633}{24495}\right).
```

:::{important}

Note that at this point we are dealing with Jacobi symbols, as we do not know if the bottom number is prime!
:::

+++

New top is odd: flip again.

```{code-cell} ipython3
5633 % 4
```

```{code-cell} ipython3
24495 % 5633
```

```{math}
\left(\frac{a}{p}\right) = \left(\frac{24495}{5633}\right) = \left(\frac{1963}{5633}\right).
```

$5633 \equiv 1 \pmod{4}$: flip (no sign change) and reduce:

```{code-cell} ipython3
5633 % 1963
```

```{math}
\left(\frac{a}{p}\right) = \left(\frac{5633}{1963}\right) = \left(\frac{1707}{1963}\right).
```

+++

```{code-cell} ipython3
1707 % 4
```

```{code-cell} ipython3
1963 % 4
```

Both $3$ modulo $4$: sign flips!

```{code-cell} ipython3
1963 % 1707
```

```{math}
\left(\frac{a}{p}\right) = (-1) \cdot \left(\frac{1963}{1707}\right) = (-1) \cdot \left(\frac{256}{1707}\right).
```

- $256 = 2^8$ and $(\pm 1)^8 = 1$:
```{math}
\left(\frac{a}{p}\right) = (-1) \cdot \left(\frac{2^8}{1707}\right) = (-1) \cdot {\left(\frac{2}{1707}\right)}^8 = (-1) \cdot 1 = \boxed{-1}.
```
- *Not* a square:

```{code-cell} ipython3
Mod(195960, 789473).is_square()
```

+++

### Algorithm

:::{prf:algorithm} Quadratic Reciprocity for Square Checking
:label: al-sqr-qr

Given an integer $a$ and an *odd* prime $p$, we find if $a$ is a square in $\mathbb{F}_p$.

1) Initialize by changing $a$ to its reduction modulo $p$.
2) If $a = 0$, return *True*.
3) If not, initialize the result: `result = True`.
4) While $a \neq 1$:
    1) Let $k$ be the number of times that $2$ divides $a$ (i.e., `k = valuation(a, 2)`).
    2) If $k$ is odd *and* $p$ is congruent to either $3$ or $5$ modulo $8$, then `result = not result`.  (In other words, "flip" the boolean `result`.)
    3) Set $a \leftarrow a / 2^k$.
    4) If $a = 1$, return `result` (and we are done).
    5) If *both* $a$ and $p$ are congruent to $3$ modulo $4$, update `result = not result` (for flipping).
    6) Swap the values of $a$ and $p$ (e.g., `a, p = p, a` in Sage).
    7) Reduce $a$ modulo $p$.
5) When the loop is done (and if we did not return the result in the body of the loop), return `result`.
:::

:::{note}

In this algorithm we basically have value $1$ of the Jacobi symbol replaced by `True` and the value $-1$ replaced by `False`.  So, changing the sign (i.e., multiplying by $-1$) corresponds to the `not` operation of booleans.

Also note that we do not deal with negatives, since we always reduce modulo the bottom number.
:::

:::{admonition} Homework
:class: note

You will implement this algorithm in your homework.
:::

+++

(sec-sqrt-odd-primes)=
## Square Roots Modulo Odd Primes

### Number of Square Roots

:::{prf:definition} Square Roots Modulo $m$
:label: def-sqrt_mod_m


If an element $a \in \mathbb{Z}/m\mathbb{Z}$ is a square modulo $m$, i.e., if $a = b^2$ for some $b \in \mathbb{Z}/m\mathbb{Z}$, then $b$ is a *square root of $a$* (in $\mathbb{Z}/m\mathbb{Z}$).
:::

- The number of square roots varies: $1$ has one square root modulo $2$, two modulo $3$ ($\pm 1$), four modulo $8$ ($1, 3, 5, 7$).

:::{prf:proposition} Number of Square Roots Modulo Odd Primes
:label: pr-n_sqrt_odd_p


If $p$ is an *odd* prime and $a \in \mathbb{F}_p^{\times}$ has a square root in $\mathbb{F}_p$, say $a = b^2$, then $a$ has *exactly two* square roots in $\mathbb{F}_p$, namely $b$ and $-b$ (or $p-b$).  Moreover, $0$ has a single square root, namely, $0$ itself.
:::

+++

:::{prf:proof}

Clearly we have that $-b$ is also a square root, since
```{math}
(-b)^2 = b^2 = a.
```
Also note that since $p \neq 2$, we have that $-b \neq b$, as if $b = -b$, then $p \mid 2b$, and so $p \mid b$.  This means that $b=0$ and so $a= b^2 = 0$, but we assumed that $a \in \mathbb{F}_p^{\times}$, so $a$ cannot be zero.

For the last part, just note that if $0 = b^2$, then $p \mid b^2$, and hence $p \mid b$ (by Euclid's Lemma, Chapter 3), i.e., $b = 0$ in $\mathbb{F}_p$.
:::

- In $\mathbb{F}_2$: $0$ and $1$ are their own square roots.

+++

### Computing Square Roots: $p \equiv 3 \pmod 4$

- $a = b^2$ is a square (checked with {prf:ref}`pr-squares-fp` or {prf:ref}`quadratic reciprocity <th-qr-jacobi>`). How do we find $b$?
- If $p \equiv 3 \pmod{4}$: $a^{(p+1)/4}$ is a square root! ($(p+1)/4$ is an integer.) By {prf:ref}`Fermat's Little Theorem <th-flt-3>`:
```{math}
\left( a^{(p+1)/4} \right)^2  = a^{(p+1)/2} = \left( b^2 \right)^{(p+1)/2} = b^{p+1} = b^{2 + p-1} = b^2 \cdot b^{p-1} = a \cdot 1 = a.
```
- Fast with Fast Powering.

+++

### Computing Square Roots: $p \equiv 1 \pmod 4$

- Use the [Tonelli–Shanks algorithm](https://en.wikipedia.org/wiki/Tonelli%E2%80%93Shanks_algorithm):

:::{prf:algorithm} Tonelli-Shanks Algorithm
:label: al-TS


Given a prime $p \equiv 1 \pmod{4}$ and some $a \in \mathbb{F}_p^{\times}$ that we know to be a square, then to find a square root of $a$ in $\mathbb{F}_p$ (i.e., to find $b \in \mathbb{F}_p$ such that $a=b^2$), we follow:

1) *Initialization*:
    1) Find integers $h$ and $m$ such that $p-1=2^h \cdot m$, with $m$ odd.  (We can use `h = valuation(p - 1, 2)` in Sage.)
    2) Find some $c \in \mathbb{F}_p^{\times}$ that is *not* a square in $\mathbb{F}_p$.  This can be done by taking random elements and testing if it is a square.  We can use [Quadratic Reciprocity](#sec-quad_rec) for testing.  Since the probability of picking a non-square is $50\%$, we should quickly find $c$.
    3) Set
    ```{math}
        \begin{align*}
         t &\leftarrow a^m,\\
         r &\leftarrow a^{(m+1)/2}.
       \end{align*}
    ```
   (Since $m$ is odd, $(m+1)/2$ is an integer.)
2) *Loop*: while $t \neq 1$:
    1) Compute the powers $t, t^2, t^4, \ldots$ (*by squaring the previous!*) until we get $-1$, and let $k$ be such that $t^{2^{\color{red} k-1}} = -1$.
    2) Update the values (*in this order*):
       ```{math}
       \begin{align*}
       d &\leftarrow \left( c^m \right)^{2^{h-k-1}}\\
       t & \leftarrow d^2 \cdot t \\
       r & \leftarrow d \cdot r.
       \end{align*}
       ```
3) *Return:* $r$ (and/or $-r$).
:::

:::{note}

The Tonelli-Shanks algorithm also works for $p \equiv 3 \pmod{4}$, but the previous method is faster.
:::

+++

#### Why Does It Work?

- $p-1 = 2^h \cdot m$, $t = a^m$, $r = a^{(m+1)/2}$. If $t=1$:
```{math}
r^2 = \left( a^{(m+1)/2} \right)^2 = a^{m+1} = a^{m} a = ta = a.
```
- If $t \neq 1$: by {prf:ref}`pr-squares-fp`,
```{math}
t^{2^{h-1}} = (a^m)^{2^{h-1}} = a^{2^{h-1} \cdot m} = a^{(p-1)/2} = 1,
```
so ({prf:ref}`pr_power_one-2`) $|t| = 2^k$, $0 < k \leq h-1$.
- Square repeatedly until $-1$ (the next gives $1$, and that's the *only* way to get $1$): that is $t^{2^{k-1}}$.
- Also $r^2 = a^{m+1} = a \cdot t$, so:
```{math}
:label: eq-TS1

\begin{align*}
r^2 &= a \cdot t, \\
|t| &= 2^k, \quad \text{for some $1 \leq k \leq h-1$}.
\end{align*}
```

+++

- $c$ not a square, and
```{math}
\begin{align*}
d &= \left( c^m \right)^{2^{h - k - 1}}, \\
t' &= d^2 \cdot t, \\
r' &= d \cdot r.
\end{align*}
```
- Then
```{math}
(r')^2 = d^2 \cdot r^2 = d^2 \cdot a \cdot t = (d^2 \cdot t) \cdot a = t' \cdot a.
```
- And, by {prf:ref}`pr-squares-fp`:
```{math}
\begin{align*}
(t')^{2^{k-1}} &= (d^2 \cdot t)^{2^{k-1}} = d^{2^k} \cdot t^{2^{k-1}} \\
&= \left( \left( c^m \right)^{2^{h - k - 1}} \right)^{2^k} \cdot (-1) = - \left( c^m \right)^{2^{h-1}}\\
&= -c^{2^{h-1}m} = -c^{(p-1)/2} = -(-1) \\
&=1
\end{align*}
```
- So $|t'| = 2^{k'}$ with $k' < k$: a "new version" of [](#eq-TS1),
```{math}
\begin{align*}
(r')^2 &= a \cdot t' \\
|t'| &= 2^{k'}, \quad \text{for some $0 \leq k' \leq k-1$}.
\end{align*}
```
- $|t'| < |t|$: eventually the order is $1$, and $r$ is the square root.

+++

#### Example

```{code-cell} ipython3
p = 5756436641
is_prime(p)
```

```{code-cell} ipython3
p % 4
```

$5$ is a square in $\mathbb{F}_p$:

```{code-cell} ipython3
a = Mod(5, p)
a.is_square()
```

$p-1= 2^h \cdot m$, $m$ odd:

```{code-cell} ipython3
h = valuation(p - 1, 2)
m = (p - 1) // 2^h
```

+++

Initialize $t$ and $r$:

```{code-cell} ipython3
t, r = a^m, a^((m + 1)/2)
t
```

Not $1$. Need a non-square $c$ (tried a random number):

```{code-cell} ipython3
c = Mod(573847843, p)
c.is_square()
```

:::{important}

In practice, you would find `c` with something like:

```python
c = Mod(randint(2, p-1), p)
while c.is_square():
    c = Mod(randint(2, p-1), p)
```

The reason that I did not do that here is because I need some control over the number of steps, which varies depending on `c`.  So, I tried a few and found one (in just a couple of tries) to illustrate the process.
:::

+++

Find $k$ with $|t| = 2^{k}$:

```{code-cell} ipython3
k = 1
t_power = t  # powers of t
while t_power != Mod(-1, p):
    k += 1
    t_power ^= 2  # square previous
k
```

Update:

```{code-cell} ipython3
d = (c^m)^(2^(h - k - 1))
t = d^2 * t
r = d * r
```

```{code-cell} ipython3
t
```

+++

Repeat:

```{code-cell} ipython3
k = 1
t_power = t
while t_power != Mod(-1, p):
    k += 1
    t_power ^= 2

d = (c^m)^(2^(h - k - 1))
t = d^2 * t
r = d * r

t
```

Again:

```{code-cell} ipython3
k = 1
t_power = t
while t_power != Mod(-1, p):
    k += 1
    t_power ^= 2

d = (c^m)^(2^(h - k - 1))
t = d^2 * t
r = d * r

t
```

+++

$t = 1$, so `r` is our square root:

```{code-cell} ipython3
r
```

```{code-cell} ipython3
r^2 == a
```

+++

(sec-hl)=
## Square Roots Modulo Powers of Primes

- Square roots in $\mathbb{Z}/p^n\mathbb{Z}$, $n > 1$: a particular case of [Hensel's Lemma](https://en.wikipedia.org/wiki/Hensel%27s_lemma):

:::{prf:theorem} Square Roots Modulo $p^n$ for $n>1$ and $p$ Odd Prime
:label: th-hl-sqrt-odd

Let $p$ be an odd prime, $a$ an integer not divisible by $p$, and suppose that there is some integer $b_k$ such that $b_k^2 \equiv a \pmod{p^k}$ for some $k \geq 1$, i.e., $b_k$ is a square root of $a$ modulo $p^k$.  Then let
```{math}
\begin{align*}
  c_k &= \text{an inverse of $2b_k$ modulo $p^{k+1}$ (an integer)},\\
  \Delta_k &= -(b_k^2 - a) \cdot c_k \text{ reduced modulo $p^{k+1}$}, \\
  b_{k+1} &= b_k + \Delta_k.
\end{align*}
```
Then, $b_{k+1}^2 \equiv a \pmod{p^{k+1}}$, i.e., $b_{k+1}$ is a square root of $a$ modulo $p^{k+1}$.

Moreover, if $b^2 \equiv a \pmod{p^{k+1}}$ and $b \equiv b_k \pmod{p^k}$, then $b \equiv b_{k+1} \pmod{p^{k+1}}$, with $b_{k+1}$ obtained from $b_k$ using the procedure above.
:::

+++

### What It Means

- No square root modulo $p$ $\Rightarrow$ none modulo $p^k$ ($p^k \mid b^2 - a \Rightarrow p \mid b^2 - a$).
- A root $b_1$ modulo $p$ gives $b_2$ modulo $p^2$, then $b_3$ modulo $p^3$, ...: roots modulo *any* power of $p$!
- How many? Modulo $p$: $\pm b_1$. Any root modulo $p^2$ is a root modulo $p$, so (second part of the theorem) it comes from $b_1$ or $-b_1$: only $b_2$ and $-b_2$.
- Iterating:

:::{prf:proposition}
:label: pr-numb_roots

If $p$ is an odd prime, $a$ is an integer not divisible by $p$, and $a$ has a square root modulo $p$, then $a$ has *exactly* two distinct square roots modulo $p^k$ for any $k \geq 1$, with one being the negative of the other.
:::

+++

:::{prf:proof} Proof of {prf:ref}`th-hl-sqrt-odd`

First, note since $p \nmid a$ and $p^k \mid (b_k^2 - a)$, we have that $p \nmid b_k$.

Then, since $p$ is odd, we have that $p \nmid 2b_k$, and hence $\gcd(p^{k+1}, 2b_k) = 1$.  Therefore, there is some integer $c_k$ such that
```{math}
c_k \cdot 2b_k \equiv 1 \pmod{p^{k+1}}.
```

Then,
```{math}
\begin{align*}
  b_{k+1}^2 &= (b_k + \Delta_k)^2 \\
  &= b_k^2 + 2b_k \Delta_k + \Delta_k^2 \\
  &= b_k^2 - 2b_k (b_k^2 - a)c_k + (b_k^2 - a)^2 c_k^2 \\
  &\equiv b_k^2 - (b_k^2 - a) + (b_k^2 - a)^2 c_k^2  & \text{(since $c_k$ is an inverse of $2b_k$ modulo $p^{k+1}$)}\\
  &\equiv a + (b_k^2 - a)^2 c_k^2 \pmod{p^{k+1}}
\end{align*}
```

Now, we know that $p^k \mid (b_k^2 - a)$, so $p^{2k} \mid (b_k^2 - a)^2$, and since $2k \geq k+1$ (as $k \geq 1$), we have that $p^{k+1} \mid (b_k^2 - a)^2$.  Hence, in the expression above we get $b_{k+1}^2 \equiv a \pmod{p^{k+1}}$.

For the second part, suppose that $b^2 \equiv a \pmod{p^{k+1}}$ and $b \equiv b_k \pmod{p^k}$, where $b_k^2 \equiv a \pmod{p^k}$.

Also, using the algorithm in the first part we can construct $b_{k+1}$ such that $b_{k+1}^2 \equiv a \pmod{p^{k+1}}$.  (We need to show $b \equiv b_{k+1}$.)  Note that since $b_k^2 \equiv a \pmod{p^k}$, we have that $\Delta_k = -(b_k^2 -a)c_k \equiv 0 \cdot c_k = 0 \pmod{p^k}$, so $b_{k+1} = b_k + \Delta_k \equiv b_k + 0 = b_k \pmod{p^k}$.

So, we have that
```{math}
b \equiv b_k \equiv b_{k+1} \pmod{p^k},
```
and hence, $p \mid (b - b_{k+1})$.  We also have
```{math}
b^2 \equiv a \equiv b_{k+1}^2 \pmod{p^{k+1}},
```
which means that $p^{k+1} \mid b^2 - b_{k+1}^2 = (b - b_{k+1})(b + b_{k+1})$.  If $p \nmid (b + b_{k+1})$, then we must have that $p^{k+1} \mid (b - b_{k+1})$, and we are done!

But if $p \mid (b + b_{k+1})$, since also $p \mid (b - b_{k+1})$, we have that $p$ must divide the sum $2b$.  Since $p$ is odd, it must be the case that $p \mid b$.  But $b \equiv b_k \not\equiv 0 \pmod{p}$, so it cannot happen.
:::

+++

### Algorithm

:::{prf:algorithm} Square Root Modulo Powers of Odd Primes
:label: al-sqrt-power-p

Given an odd prime $p$, an integer $a$ not divisible by $p$, a square root $b$ of $a$ modulo $p$, and some integer $n \geq 1$, we find a square root of $a$ modulo $p^n$:

1) For $k$ in $\{2, 3, 4, \ldots, n\}$, we do:
   1) Set $c$ as an inverse of $2b$ modulo $p^k$.
   2) Set $\Delta$ as the reduction modulo $p^k$ of $c \cdot (a - b^2)$.
   3) Set $b \leftarrow b + \Delta$.
2) Return $b$.
:::

+++

(sec-sqrt-power-p-example)=
### Example

Square root of $3$ in $\mathbb{Z}/13^4\mathbb{Z}$. Modulo $13$: $4^2 = 16 \equiv 3$, so $b = 4$.

```{code-cell} ipython3
a = 3
p = 13
b = 4
```

Work in $\mathbb{Z}/p^2\mathbb{Z}$:

```{code-cell} ipython3
R = Zmod(p^2)
```

```{code-cell} ipython3
c = R(-2 * b)^(-1)
Delta = c * R(b^2 - a)
b = ZZ(R(b) + Delta)
b
```

```{code-cell} ipython3
Mod(b, p^2)^2 == Mod(a, p^2)
```

+++

Modulo $p^3$:

```{code-cell} ipython3
R = Zmod(p^3)
c = R(-2 * b)^(-1)
Delta = c * R(b^2 - a)
b = ZZ(R(b) + Delta)
b
```

```{code-cell} ipython3
Mod(b, p^3)^2 == Mod(a, p^3)
```

Modulo $p^4$:

```{code-cell} ipython3
R = Zmod(p^4)
c = R(-2 * b)^(-1)
Delta = c * R(b^2 - a)
b = ZZ(R(b) + Delta)
b
```

```{code-cell} ipython3
Mod(b, p^4)^2 == Mod(a, p^4)
```

:::{admonition} Homework
:class: note

You will implement this algorithm in your homework.
:::

+++

## Square Roots Modulo Powers of $2$

- {prf:ref}`th-hl-sqrt-odd` does not apply for $p=2$: more complicated!

:::{prf:proposition} Number of Square Roots Modulo $2^n$
:label: pr-n-roots-power-2


Let $a$ be an *odd* integer and $k \geq 3$.

1) If $a \not\equiv 1 \pmod{8}$, then there are no square roots of $a$ modulo $2^k$ (i.e., $a$ is not a square in $\mathbb{Z}/2^k\mathbb{Z}$).
2) If $a \equiv 1 \pmod{8}$, then there are *exactly* four square roots of $a$ modulo $2^k$ (in particular, $a$ is a square in $\mathbb{Z}/2^k\mathbb{Z}$).
:::

+++

:::{prf:proof}

For the first item, we have that if $b$ is square root modulo $2^k$, then it is also a square root modulo $8$ since $k \geq 3$.  And we can just check by hand that $1$ is the only odd square modulo $8$:
```{math}
1^2 \equiv 3^2 \equiv 5^2 \equiv 7^2 \equiv 1 \pmod{8}.
```
We can see then that the square roots of $1$ are four: $1$, $3$, $5$, and $7$.

Now suppose that $a \equiv 1 \pmod{8}$.  We must show that there is a square root modulo $2^k$.  This will follow from our next result, {prf:ref}`th-hl-sqrt-2`, which does not rely on this current proposition.

So, we can now assume that there is a square root modulo $2^k$, for $k \geq 3$, and we must show that there are exactly $4$ square roots modulo $2^k$.  Suppose that $x$ and $y$, with $x \neq y$, are two such square roots, i.e.,
```{math}
x^2 \equiv a \equiv y^2 \pmod{2^k},
```
and hence $2^k \mid y^2 - x^2 = (y-x)(y+x)$.

Since $a$ is odd, we must have that $x$ and $y$ are also odd, and so $2 \mid (y-x)$ and $2 \mid (y+x)$.  Since $2^k \mid (y-x)(y+x)$, together $y-x$ and $y+x$ must have $k$ factors of $2$.


Suppose that $4$ also divides both.  (We will show that this cannot happen.)  If so, then $4$ would also divide their sum $2y$, but that means that $y$ is even, but we know it is odd.  So, $4$ divides only one of $y-x$ and $y + x$, and this one must have $k-1$ factors of $2$.  Since we don't know which, we will write that $2^{k-1} \mid y + ux$, where $u$ is either $1$ or $-1$.  And, hence, we have that
```{math}
y \equiv -ux + t 2^{k-1} \pmod{2^k}
```
where $t$ is either $0$ or $1$.  This comes from the fact that $2^{k-1} \mid y + ux$, so $y + ux = s2^{k-1}$, for some integer $s$, and
```{math}
s 2^{k-1} \equiv
\begin{cases}
0 \pmod{2^{k}},& \text{if $s$ is even},\\
2^{k-1} \pmod{2^{k}},& \text{if $s$ is odd}.
\end{cases}
```

Therefore, since we have two choices (modulo $2^k$) for each of $u$ ($1$ or $-1$) and $t$ ($0$ or $1$), we have four possible values for $y$ (modulo $2^k$) for a fixed square root $x$ of $a$ (which includes $x$ itself, when $u=-1$ and $t=0$), and hence we have *at most* four possible roots.

Note that all four possibilities do give square roots of $a$ modulo $2^k$:
```{math}

\begin{align*}
(-ux + t 2^{k-1})^2
&= (-ux)^2 - uxt 2^{k} + t^2 2^{2k-2} \\
&\equiv u^2 x^2 - 0 + 0 && \text{(since $2k-2 > k$, as $k \geq 3$)} \\
&\equiv x^2 && \text{(since $u$ is either $1$ or $-1$)} \\
&\equiv a \pmod{2^k} && \text{(since $x$ is a square root of $a$ modulo $2^k$)}
\end{align*}
```

Therefore, to finish the proof, we just need to show that these are all distinct modulo $2^k$.  But:

1) For $t \in \{0, 1\}$, we have that
```{math}
x + t2^{k-1} \not\equiv -x + t2^{k-1} \pmod{2^k},
```
since $x$ is odd (and $k \geq 3$), and so $2x \not\equiv 0 \pmod{2^k}$.  (This takes care of the cases when we have the same value of $t$ for two possible solutions.  So now we need to check when we have different values.)

2) For $u \in \{-1, 1\}$, we have that
```{math}
ux \not\equiv ux + 2^{k-1} \pmod{2^k},
```
since $2^{k-1} \not\equiv 0 \pmod{2^k}$.  (This takes care of cases when we have different values of $t$, but the same value for $u$.)

3) For $u \in \{-1, 1\}$, we have that
```{math}
ux \not\equiv -ux + 2^{k-1} \pmod{2^k},
```
since $\pm 2x + 2^{k-1} \not\equiv 0 \pmod{2^k}$, since $x$ is odd.  (This takes care of cases when we have different values of $t$ and $u$.)
:::

+++

:::{important}

As it can be seen in the proof above, if we have one root $b$ of $a$ modulo $2^k$, then all roots are:
```{math}
b, \qquad -b, \qquad b + 2^{k-1}, \qquad -b + 2^{k-1}.
```
:::

+++

### Hensel's Lemma for $p = 2$

:::{prf:theorem} Square Roots Modulo $2^n$ for $n\geq3$
:label: th-hl-sqrt-2


Let $a$ be an odd integer and suppose that there is some integer $b_k$ such that $b_k^2 \equiv a \pmod{2^k}$ (so $(a - b_k^2)/2^k$ is an *integer*) for some $k \geq 3$, i.e., $b_k$ is a square root of $a$ modulo $2^k$.  Then let
```{math}
\begin{align*}
  c_k &= (a - b_k^2)/2^k \text{ reduced modulo $2$ (so it is either $0$ or $1$)},\\
  \Delta_k &= c_k \cdot 2^{k-1}, \\
  b_{k+1} &= b_k + \Delta_k.
\end{align*}
```
Then, $b_{k+1}^2 \equiv a \pmod{2^{k+1}}$, i.e., $b_{k+1}$ is a square root of $a$ modulo $2^{k+1}$.

Moreover, if $b^2 \equiv a \pmod{2^{k+1}}$ and $b \equiv b_k \pmod{2^{k-1}}$, then $b \equiv b_{k+1} \pmod{2^{k}}$, with $b_{k+1}$ obtained from $b_k$ using the procedure above.
:::

:::{caution}

Note that the second part is weaker than for $p$ odd: as we have $b \equiv b_{k+1} \pmod{2^{\color{red} k}}$ and not modulo $2^{k+1}$.
:::

+++

:::{prf:proof}

First, note that since $2^{k-1} \mid \Delta_k$, we have that $2^{2k-2} \mid \Delta_k^2$.  Since $k \geq 3$, we have that $2k-2 \geq k + 1$, and we have that $2^{k+1} \mid \Delta_k^2$.  Thus
```{math}
\begin{align*}
b_{k+1}^2 &= (b_k + \Delta_k)^2 \\
&=b_k^2 + 2b_k \Delta_k + \Delta_k^2 \\
&\equiv b_k^2 + b_kc_k2^{k}\\
&\equiv b_k^2 + c_k2^{k} & \text{(since $b_k \equiv 1 \pmod{2}$)} \\
&= b_k^2 + a - b_k^2 = a \pmod{2^{k+1}}.
\end{align*}
```

Now suppose that $b^2 \equiv a \pmod{2^{k+1}}$ with $b \equiv b_k \pmod{2^{k-1}}$ and $b_{k+1}$ obtained from $b_{k}$ with the method above.  Then, $b = b_k + t \cdot 2^{k-1}$ for some integer $t$, and hence
```{math}
a \equiv b^2 = b_k^2 + b_k t 2^{k} \pmod{2^{k+1}}.
```
Since $b_k$ is odd, this implies that
```{math}
a - b_k^2 \equiv b_k t 2^k \equiv t 2^k \pmod{2^{k+1}},
```
and thus
```{math}
t \equiv \frac{a - b_k^2}{2^k} \equiv c_k \pmod{2}.
```
Hence,
```{math}
b = b_k + t \cdot 2^{k-1} \equiv b_k + c_k 2^{k-1} = b_k + \Delta_k = b_{k+1} \pmod{2^k}.
```
:::

+++

### Example

- Square root of $a=33$ modulo $2^7$: exists, since $33 \equiv 1 \pmod{8}$ ({prf:ref}`pr-n-roots-power-2`).
- Roots modulo $8$: $1, 3, 5, 7$. Use $b_3 = 3$:
```{math}
\begin{align*}
c_3 &= \frac{33 - 3^2}{2^3} = \frac{24}{8} = 3 \equiv 1 \pmod{2} \\
\Delta_3 &= 1 \cdot 2^2 = 4 \\
b_4 &= 3 + 4 = 7.
\end{align*}
```
- Check: $7^2 = 49 \equiv 33 \pmod{16}$.

+++

```{math}
\begin{align*}
c_4 &= \frac{33 - 7^2}{2^4} = \frac{-16}{16} = -1 \equiv 1 \pmod{2} \\
\Delta_4 &= 1 \cdot 2^3 = 8 \\
b_5 &= 7 + 8 = 15.
\end{align*}
```
- Check: $15^2 = 225 = 1 + 32 \cdot 7 \equiv 1 \equiv 33 \pmod{2^5}$.

```{math}
\begin{align*}
c_5 &= \frac{33 - 15^2}{2^5} = \frac{-192}{32} = -6 \equiv 0 \pmod{2} \\
\Delta_5 &= 0 \cdot 2^4 = 0 \\
b_6 &= 15 + 0 = 15.
\end{align*}
```
- Check: $15^2 = 225 = 33 + 3 \cdot 64 \equiv 33 \pmod{2^6}$.

+++

```{math}
\begin{align*}
c_6 &= \frac{33 - 15^2}{2^6} = \frac{-192}{64} = -3 \equiv 1 \pmod{2} \\
\Delta_6 &= 1 \cdot 2^5 = 32 \\
b_7 &= 15 + 32 = 47.
\end{align*}
```
- Check: $47^2 = 2209 = 33 + 17 \cdot 128 \equiv 33 \pmod{2^7}$.
- Other roots:
```{math}
\begin{align*}
-47 &\equiv 81 \pmod{128}, \\
47 + 64 &\equiv 111 \pmod{128}, \\
-47 + 64 &\equiv 17 \pmod{128}.
\end{align*}
```

+++

:::{caution}

It is worth noting that if we started with $1$, instead of $3$, our algorithm would give the square root $17$.  Starting with $5$ and $7$ would give the square roots $17$ and $47$, respectively.  Therefore, the square roots $81$ and $111$ would not be obtained *directly* from this method.  We need to find other square roots as in our last step above.
:::

:::{important}

We will refer to {prf:ref}`th-hl-sqrt-odd` and {prf:ref}`th-hl-sqrt-2` collectively simply as *Hensel's Lemma*, since these are simply the application of this more general result to the computation of square roots.
:::

+++

(sec-sqrt-power-2-implementation)=
### Implementation

All square roots modulo $2^n$ of a number congruent to $1$ modulo $8$:

```{code-cell} ipython3
def sqrt_mod_power_2(a, n):
    """
    Given an integer a and an exponent n, returns all square roots of
    a modulo 2^n.

    INPUTS:
    a: an integer for which we compute the square root modulo 2^n;
    n: an integer equal to 3 or larger, that is the exponent of 2 for the modulus
       of the square root.

    OUTPUT: A list containing all four square roots of a modulo 2^n in increasing
    order.  If no square root exists, returns the empty list.
    """
    #  check if square root exists
    if a % 8 != 1:
        # no square root
        return []

    b = 1  # use 1 for square root modulo 8

    # find one root
    for k in range(3, n):
        c = ((a - b^2) // 2^k) % 2
        Delta = c * 2^(k - 1)
        b += Delta

    return sorted([
        b % 2^n,
        -b % 2^n,
        (b + 2^(n - 1)) % 2^n,
        (-b + 2^(n - 1)) % 2^n,
    ])
```

```{code-cell} ipython3
sqrt_mod_power_2(33, 7)
```

+++

## Square Roots Modulo m

- (Not needed later, but we have all the tools.)
- $m = p_1^{e_1} p_2^{e_2} \cdots p_k^{e_k}$. No root modulo some $p_i^{e_i}$ $\Rightarrow$ no root modulo $m$.
- Otherwise find roots $b_i$ modulo each $p_i^{e_i}$ and use the Chinese Remainder Theorem (Chapter 8):
```{math}

\begin{align*}
x &\equiv b_1 \pmod{p_1^{e_1}}, \\
x &\equiv b_2 \pmod{p_2^{e_2}}, \\
&\vdots \\
x &\equiv b_k \pmod{p_k^{e_k}}.
\end{align*}
```
- The solution $b$ satisfies $b^2 \equiv a \pmod{m}$.
- All roots: use all combinations. If $a$ has $n_i$ roots modulo $p_i^{e_i}$, it has $n_1 n_2 \cdots n_k$ roots modulo $m$.
