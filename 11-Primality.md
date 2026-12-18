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

(ch-primality)=
# Primality Testing

+++

## Overview

- RSA keys need **very large primes**.
- So we need an efficient way to test if large numbers are prime.

+++

## Applying Fermat's Little Theorem

:::{prf:theorem} Fermat's Little Theorem
:label: th-flt-2


If $p$ is prime and $p \nmid a$, then $a^{p-1} = 1$ in $\mathbb{Z}/p\mathbb{Z}$ (i.e., $a^{p-1} \equiv 1 \pmod{p}$).  In particular, for any integer $a$, we have that $a^p = a$ in $\mathbb{Z}/p\mathbb{Z}$.
:::

- (A consequence of Euler's Theorem, Chapter 5.)

:::{prf:algorithm} Fermat's Little Theorem Compositeness Test
:label: al-flt


To test if $n$ is *composite*:

1) Take a random integer $a \in \{ 2, 3, \ldots, (n-1) \}$.
2) If $a^n \neq a$ (in $\mathbb{Z}/n\mathbb{Z}$), then $n$ is **composite** (and we are done).  (This $a$ would be a *witness for the compositeness of $n$*.)
3) If $a^n = a$, then the test is **inconclusive**, but we can repeat the steps to try again.
:::

- One application (one $a$) is fast: Fast Powering!

+++

### Example

$n = 8{,}704{,}201$:

```{code-cell} ipython3
n = 8704201
```

Test $a=2$:

```{code-cell} ipython3
Mod(2, n)^n
```

- Not $2$, so $n$ is *not* prime!
- (Lucky: witnesses can be very large, in general.)

+++

### Carmichael Numbers

- Idea: if $a^n = a$ for *all* $a$ only happens for primes, test all $a = 2, \ldots, n-1$.
- Too slow for large $n$... and even worse, **not true**:

```{code-cell} ipython3
n = 3 * 11 * 17

for a in srange(2, (n-1)):
    if Mod(a, n)^n != Mod(a, n):
        print(f"{a} is a witness for the compositeness of {n}.")
        break
else:
    print("No witness found.")
```

- $561 = 3 \cdot 11 \cdot 17$ is composite, but has no witness!
- {prf:ref}`al-flt` can never guarantee primality, but: *we can, at least in some cases, find that a number is **not** prime, without factoring!*

+++

:::{prf:definition} Carmichael Number
:label: def-carmichael


A *composite* integer $n > 2$ is a *Carmichael number* if $a^n = a$ in $\mathbb{Z}/n\mathbb{Z}$ for all $a \in \mathbb{Z}$.  (So, $n$ is composite, but there is no witness for its compositeness.)
:::

:::{admonition} Homework
:class: note

In your homework you will write a function to test if a number is either composite or a Carmichael number using {prf:ref}`al-flt`.
:::

:::{note}

Mathematicians proved that there are *infinitely* many Carmichael numbers, but they are rare.
:::

+++

## The Miller-Rabin Test

- Same idea: test primality without factoring, but now an efficient (probabilistic) test.

:::{prf:theorem}
:label: th-mr

Let $p>2$ be a prime, let $p-1=2^kq$, with $q$ odd, and $a$ an integer not divisible by $p$.  Then, either:
1) $a^q = 1$ in $\mathbb{Z}/p\mathbb{Z}$, or
2) at least one among $a^q, a^{2q}, a^{4q}, a^{8q}, \ldots, a^{2^{k-1}q}$ is equal to $-1$ in $\mathbb{Z}/p\mathbb{Z}$.
:::

+++

:::{prf:proof}

First note that $b^2 = 1$ in $\mathbb{Z}/p\mathbb{Z}$ if and only if $p \mid (b^2 -1) = (b-1)(b+1)$.  Since $p$ is prime, this is true if and only if $p$ divides either $b-1$ or $b + 1$, i.e., if and only if $b$ is either $1$ or $-1$ in $\mathbb{Z}/p\mathbb{Z}$.

Since $p$ is prime and $p \nmid a$, by {prf:ref}`Fermat's Little Theorem <th-flt-2>` we know that
```{math}
\left( a^{2^{k-1}q} \right)^2 =  a^{2^kq} = a^{p-1} = 1 \quad \text{(in $\mathbb{Z}/p\mathbb{Z}$)}.
```
Thus, we have that $a^{2^{k-1}q}$ is either $1$ or $-1$.  If $-1$, we are in case 2.  If $1$, we can repeat and have
```{math}
\left( a^{2^{k-2}q} \right)^2 =  a^{2^{k-1}q} =  1,
```
and hence $a^{2^{k-2}q}$ is either $1$ or $-1$.  By repeating this process, we either have that some $a^{2^i q} = -1$, or we arrive at the last step with $a^q$ as either $1$ (and we would be in case 1) or $-1$ (and we would be in case 2).
:::

+++

:::{important}

{prf:ref}`th-mr` tells us that *if* $p$ is prime, then one of the two conditions must be true.  It does **not** say that if a number $n$ satisfies one of these conditions, then $n$ must be prime.
:::

- Example: $n = 49$ (not prime), $a = 18$: $48 = 2^4 \cdot 3$, so $k=4$, $q=3$, and $a^q = 1$:

```{code-cell} ipython3
Mod(18, 49)^3
```

+++

### Witnesses and the Test

:::{prf:definition} Miller-Rabin Witness
:label: def-mr_witness


Let $n$ be an odd, positive integer, and write $n - 1= 2^{k}q$, with $q$ odd.  If $a$ is an integer such that

1) $\gcd(a, n) = 1$,
2) $a^q \neq 1$ in $\mathbb{Z}/n\mathbb{Z}$,
3) and $a^{2^iq} \neq -1$ for all $i \in \{ 0, 1, \ldots, (k-1) \}$,

then $n$ is composite and we call $a$ a *Miller-Rabin witness for the compositeness of $n$*.
:::

- Such $a$ proves $n$ composite: if $n$ were prime, {prf:ref}`th-mr` would make item 2 or 3 false.

+++

:::{prf:algorithm} Miller-Rabin Compositeness Test
:label: al-mr


Let $n > 2$ be an integer (to be tested for compositeness) and $a \in \{ 2, 3 ,\ldots, (n-1) \}$ (a potential witness), which we see as an element of $\mathbb{Z}/n\mathbb{Z}$.

1) If $n > 2$ and even, or if $\gcd(a, n) > 1$, then $n$ is **composite**.
2) If not, find $k$ and $q$ such that $n-1 = 2^k q$, with $q$ odd.
3) Initialize $b \leftarrow a^q$ (in $\mathbb{Z}/n\mathbb{Z}$).
4) If $b=1$, then the test **fails** (it is inconclusive and we can stop here).
5) If $b \neq 1$, then for $i = 0, 1, 2, \ldots, (k-1)$ we do:
   1) If $b=-1$, then the test **fails**.
   2) If $b \neq -1$, then set $b \leftarrow b^2$ and try next $i$.
6) If we finish the loop without failing, then $n$ is **composite** and $a$ is a Miller-Rabin witness.
:::

:::{note}

The [Miller-Rabin test](https://en.wikipedia.org/wiki/Miller%E2%80%93Rabin_primality_test) was first devised by [G.L. Miller](https://en.wikipedia.org/wiki/Gary_Miller_(professor)) in 1976 and then improved by [M.O. Rabin](https://en.wikipedia.org/wiki/Michael_O._Rabin) in 1980.
:::

+++

### Number of Operations

- One Euclidean Algorithm (fast), plus at most $\log_2(n-1)$ products in $\mathbb{Z}/n\mathbb{Z}$: very efficient.

### Why Does It Work?

- $\gcd(a, n) > 1$: a divisor between $2$ and $n-1$, so composite.
- $b = a^q = 1$: possible for primes ({prf:ref}`th-mr`): inconclusive.
- Otherwise $b$ runs through $a^q, a^{2q}, a^{4q}, \ldots, a^{2^{k-1}q}$:
  - some $-1$: possible for primes: inconclusive;
  - no $-1$: impossible for primes ({prf:ref}`th-mr`): **composite**.

+++

(sec-mr-example)=
### Example

Carmichael number $n = 561 = 3 \cdot 11 \cdot 17$ ({prf:ref}`al-flt` fails here):

```{code-cell} ipython3
n = 3 * 11 * 17
```

```{code-cell} ipython3
a = Mod(2, n)
```

- $\gcd(2, 561) = 1$ ($561$ is odd).
- $k$ = number of times $2$ divides $n-1$: Sage's `valuation(n, p)`:

```{code-cell} ipython3
k = valuation(n - 1, 2)
k
```

```{code-cell} ipython3
q = (n - 1) // 2^k  # exact division, q odd
q
```

+++

Step 3:

```{code-cell} ipython3
b = a^q
b
```

- Step 4: $b \neq 1$. Loop (step 5):

```{code-cell} ipython3
# i = 0
b == Mod(-1, n)
```

```{code-cell} ipython3
b = b^2
```

```{code-cell} ipython3
# i = 1
b == Mod(-1, n)
```

```{code-cell} ipython3
b = b^2
```

+++

```{code-cell} ipython3
# i = 2
b == Mod(-1, n)
```

```{code-cell} ipython3
b = b^2

# i = 3
b == Mod(-1, n)
```

- $i = k - 1 = 3$: loop finished without failing, so $n$ is **composite**!

:::{admonition} Homework
:class: note

As usual, you will implement this algorithm in your homework.
:::

+++

(sec-mr-witnesses)=
### Proportion of Witnesses

- Are there "Carmichael-like" numbers for Miller-Rabin (composite, no witnesses)? **No!**

:::{prf:theorem} Miller-Rabin Witnesses
:label: th-mr_witness


If $n$ is an odd, composite number, at least three quarters of $a \in \{2, 3, \ldots, (n-1)\}$ are Miller-Rabin witnesses.
:::

:::{admonition} Homework
:class: note

The proportion of Miller-Rabin witnesses is often even larger than $3/4$, in fact most of the time it is larger than $7/8$.  In your homework you will write code to test if some $a$ is a Miller-Rabin witness for the compositeness of $n$ and check what sort of proportions we get in practice.
:::

+++

### Deterministic vs. Probabilistic

- **Deterministic:** check all $a \in \{2, \ldots, n-1\}$ (or just up to $\lceil n/4 \rceil$): always correct, but far too slow.
- **Probabilistic:** pick *random* $a$'s. If $n$ is composite, each fails with probability $< 1/4$. Ten failures:
```{math}
\left( \frac{1}{4} \right)^{10} = \frac{1}{4^{10}} = \frac{1}{1{,}048{,}576}.
```
  - About one in a million! Twenty: less than one in a million **millions**.
- Very fast probabilistic primality test: the most widely used today!

:::{important}

Note that this method of repeating the Miller-Rabin test for different random potential witnesses will always be accurate when it returns that the number is **composite**, since it means that it found a witness.  Only when it returns that the number is **prime** it is probabilistic, meaning that it is probably prime, but there is a small chance (if enough tries were used) that it is composite.
:::

:::{admonition} Homework
:class: note

You will implement this test in your homework.
:::

+++

### Deterministic Miller-Rabin

- [Generalized Riemann Hypothesis (GRH)](https://en.wikipedia.org/wiki/Generalized_Riemann_hypothesis): a [conjecture](https://en.wikipedia.org/wiki/Conjecture) (believed true, no proof yet) about primes.
  - One of the most important conjectures in Mathematics. A particular case, the [Riemann Hypothesis](https://en.wikipedia.org/wiki/Riemann_hypothesis), is a [Millennium Prize Problem](https://en.wikipedia.org/wiki/Millennium_Prize_Problems) (one million dollars!).
  - Ample evidence it is true; many results get stronger assuming it.

:::{prf:theorem} Deterministic Miller-Rabin
:label: th-dmr

If the GRH is true, then every composite, odd $n$ has a Miller-Rabin witness $a$ with $a \leq 2 (\log(n))^2$.
:::

- Only check $a \in \{2, 3, \ldots, \lfloor 2 (\log(n))^2 \rfloor \}$.
- $n \approx 10^{12}$: $1{,}526$ tests instead of about $250{,}000{,}000{,}000$! (Still slower than the probabilistic test.)

+++

## Distribution of Primes

- Probability a random $a \in \{1, 2, \ldots, N\}$ is prime:
```{math}
\frac{\text{Number of primes in $\{1, 2, 3, \ldots, N\}$}}{N}.
```

:::{prf:definition} Number of Primes Function
:label: def-pi

Let $x$ be a positive real number.  Then, $\pi(x)$ denotes the number of primes less than or equal to $x$.
:::

- So the probability is $\pi(N)/N$.
- $\pi(x)$ is very hard to compute exactly.

+++

### The Prime Number Theorem

:::{prf:theorem} Prime Number Theorem
:label: th-pnt


We have that
```{math}
\lim_{x \to \infty} \frac{\pi(x)}{x/\log(x)} = 1.
```
(Here $\log(x)$ is the *natural log*, i.e., the log base $e$.)
:::

- For *very* large $x$: $\pi(x)$ is (relatively) close to $x/\log(x)$.

:::{table} $\pi(x)$ versus $x/\log(x)$ for Large $x$
:name: tb-pi
:align: center

| $n$       | $\pi(n)$               | $n / \log(n)$             |
|-----------|------------------------|---------------------------|
| $10^6$    | $78{,}498$             | $72{,}382.41$             |
| $10^9$    | $50{,}847{,}534$       | $48{,}254{,}942.43$       |
| $10^{12}$ | $37{,}607{,}912{,}018$ | $36{,}191{,}206{,}825.27$ |
:::

- *Relatively* close: for $10^{12}$ the difference is over a billion, but only about $3.77\%$ of $\pi(10^{12})$.

+++

Sage's `prime_pi`:

```{code-cell} ipython3
prime_pi(10^12)
```

- Probability that a random number in $\{1, \ldots, N\}$ is prime:
```{math}
\frac{\pi(N)}{N} \approx \frac{N / \log(N)}{N} = \frac{1}{\log(N)}.
```
- $N = 10^{12}$: about $3.62\%$. Gets smaller as $N$ grows, but *very* slowly.

+++

:::{prf:example} Number of Primes between $9 \cdot 10^5$ and $10^6$


Estimate the number of primes between $9 \cdot 10^5$ and $10^6$.
:::

```{math}
\pi(10^6) - \pi(9 \cdot 10^5) \approx \frac{10^6}{\log(10^6)} - \frac{9 \cdot 10^5}{\log(9 \cdot 10^5)}:
```

```{code-cell} ipython3
numerical_approx(10^6/log(10^6) - (9 * 10^5)/log(9 * 10^5))
```

Exact number:

```{code-cell} ipython3
prime_pi(10^6) - prime_pi(9 * 10^5)
```

+++

(sec-find_random_prime)=
## Finding a Random Prime

- Random $1024$-bit prime: $2^{1023} < p < 2^{1024}$. About
```{math}
\frac{2^{1024}}{1024 \cdot \log(2)} - \frac{2^{1023}}{1023 \cdot \log(2)} \approx 1.26 \cdot 10^{305}
```
such primes, but probability about $0.14\%$: test about $(0.0014)^{-1} \approx 714$ random numbers (with Miller-Rabin).
- **Better:** avoid multiples of $2$, $3$, $5$, $7$, $11$. Pick a number relatively prime to $2 \cdot 3 \cdot 5 \cdot 7 \cdot 11 = 2310$, e.g., $13$.

+++

### Avoiding Small Primes

- $a = 2310 \cdot k + 13$ is relatively prime to $2310$ (idea of the Euclidean Algorithm):
```{math}
\gcd(a, 2310) = \gcd(a - 2310 \cdot k, 2310) = \gcd(13, 2310) = 1.
```
- Pick $k$ from $\lceil (2^{1023} - 13)/2310 \rceil$ to $\lfloor (2^{1024} - 13) / 2310 \rfloor$.
- Why does it help? Such $x$ satisfy
```{math}
\begin{align*}
x &\equiv 1 \pmod{2} \\
x &\equiv a_3 \pmod{3} \\
x & \equiv a_5 \pmod{5} \\
x &\equiv a_7 \pmod{7} \\
x &\equiv a_{11} \pmod{11}
\end{align*}
```
  with $a_p \in \{1, \ldots, p-1\}$.

+++

- Up to $N$, about
```{math}
N \cdot \frac{2-1}{2} \cdot \frac{3-1}{3} \cdot \frac{5-1}{5} \cdot \frac{7-1}{7} \cdot \frac{11-1}{11} \approx 0.21 \cdot N,
```
numbers not divisible by $2$, $3$, $5$, $7$, or $11$.
- Probability that such a number is prime:
```{math}
\frac{\pi(N) - 4}{0.21 \cdot N} \approx  4.8 \cdot \frac{\pi(N) - 4}{N} \approx 4.8 \cdot \frac{1}{\log(N)}.
```
- About $0.21 \cdot 714 \approx 150$ tests instead of $714$!

+++

### Adding More Primes?

- Each extra prime $p$ improves the probability by a factor of only $p/(p-1)$ (close to $1$).
- Avoiding $2, 3, 5, \ldots, p_k$: factor
```{math}
\frac{2}{1} \cdot \frac{3}{2} \cdot \frac{5}{4} \cdots \frac{p_k}{p_k - 1}.
```

:::{table} Improvement Factors by Avoiding Primes Up to $p_k$
:align: center
:name: tb-impr

| $p_k$      | Improvement Factor (Approximate) |
|------------|----------------------------------|
| $11$       | $4.8$                            |
| $13$       | $5.2$                            |
| $17$       | $5.5$                            |
| $19$       | $5.8$                            |
| $1{,}009$  | $12.3$                           |
| $10{,}007$ | $16.4$                           |
:::

:::{admonition} Homework
:class: note

You will implement this idea to get random primes in an interval in your homework.
:::
