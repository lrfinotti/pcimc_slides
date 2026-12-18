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

(ch:improve_dl)=
# Improvements on Computations of Discrete Logs

+++

## Overview

- Methods that improve on Shanks's Baby-Step/Giant-Step algorithm (Chapter 7) when the **order of the base is not prime**.

+++

## Solving the Discrete Log for Powers of Prime Orders

- Setting: $g \in \mathbb{F}_p^{\times}$ with $|g| = q^e$, $q$ prime, $e > 1$.
- We could use Shanks's Baby-Step/Giant-Step (Chapter 7), but there is a more efficient way!

+++

### Algorithm

:::{prf:algorithm} Discrete Log for Power of Prime Order
:label: al-dl-power


Let $g, h \in \mathbb{F}_p^{\times}$ such that $|g| = q^e$, where $q$ is some prime and $e \geq 1$.  To compute $\log_g(h)$:

1) Initialize $N_0 = |g| = q^e$, $N = N_0$, $x = 0$.
2) While $N > 1$:
   1) Compute $y = \log_{g^{N/q}}\left( h^{N/q}\right)$ using Shanks's Baby-Step/Giant-Step algorithm.
   2) Let $x \leftarrow x + y N_0/N$, $h \leftarrow g^{-y}h$, $g \leftarrow g^q$, and $N \leftarrow N/q$.
3) Return $x$.
:::

- $\leftarrow$ denotes *assignment* (Chapter 8).
- Each iteration divides $N$ by $q$: a total of $e$ iterations.

+++

### Why Does It Work?

Recall from Chapter 5 (Powers):

:::{prf:proposition} Properties of Powers
:label: prop-powers


If $a$ is a unit in $\mathbb{Z}/m\mathbb{Z}$ of order $N$, then:

1) For any integer $k$ we have:
```{math}
|a^k| = \frac{|a|}{\gcd(|a|, k)} = \frac{N}{\gcd(N, k)}.
```
2) We have:
```{math}
a^k = a^l \quad \text{ if and only if } \quad k \equiv l \pmod{|a|}.
```
:::

+++

#### Finding the First Digit

- $|g| = q^e$, $e \geq 2$, and $h = g^{x}$ for some (unknown, but existing!) $x \in \{0, 1, \ldots , q^e - 1\}$.
- Write $x$ in base $q$:
```{math}
x = d_0 + d_1 q + d_2 q^2 + \cdots + d_{e-1} q^{e-1}, \quad d_i \in \{ 0, 1, \ldots, q-1 \} .
```
- Raise $g^x = h$ to the power $q^{e-1}$:
```{math}
:label: eq-dl1

\left( g^x \right)^{q^{e-1}} = h^{q^{e-1}} \quad \Longrightarrow \quad \left( g^{q^{e-1}} \right)^x = h^{q^{e-1}}.
```
- By the first part of {prf:ref}`prop-powers`:
```{math}
\left| g^{q^{e-1}} \right| = \frac{|g|}{\gcd(|g|, q^{e-1})} = \frac{q^e}{\gcd(q^e, q^{e-1})} = \frac{q^e}{q^{e-1}} = q.
```
- Order $q$ (prime): Shanks's finds a solution $y$, so $\left( g^{q^{e-1}} \right)^{y} = h^{q^{e-1}} = \left( g^{q^{e-1}} \right)^x$, and by the second item of {prf:ref}`prop-powers`:
```{math}
y \equiv x \equiv d_0 \pmod{q}.
```
- Solving [](#eq-dl1) gives $d_0$!

+++

#### The Next Digits

```{math}
h = g^x = g^{ d_0 + d_1 q + d_2 q^2 + \cdots + d_{e-1} q^{e-1}} = g^{d_0} \cdot \left( g^q \right)^{d_1 + d_2 q + d_3 q^2 + \cdots + d_{e-1}q^{e-2}}.
```

- Let $g' = g^q$, $h' = g^{-d_0}h$, $x' = d_1 + d_2 q + \cdots + d_{e-1}q^{e-2}$. Multiplying by $g^{-d_0}$:
```{math}
h' = g^{-d_0} g^x = \left( g^q \right)^{d_1 + d_2 q + d_3 q^2 + \cdots + d_{e-1}q^{e-2}} = (g')^{x'}.
```
- $|g'| = q^{e-1}$ (by {prf:ref}`prop-powers`): order went down by a factor of $q$.
- Repeat to find $d_1$, then $d_2$, ... ($e$ iterations).

+++

(sec-dl-power-example)=
### Example

$p = 2{,}116{,}179{,}719$ and $q = 1{,}019$, both primes:

```{code-cell} ipython3
p = 2116179719
q = 1019
is_prime(p), is_prime(q)
```

```{code-cell} ipython3
p == 2 * q^3 + 1
```

$g = 2$ has order $q^3$:

```{code-cell} ipython3
g = Mod(2, p)
g.multiplicative_order() == q^3
```

```{code-cell} ipython3
h = Mod(805343147, p)
```

- Find $x$ with $g^x = h$, following {prf:ref}`al-dl-power`.
- Algorithm changes `g` and `h`: save the originals (not needed inside a function!):

```{code-cell} ipython3
g_original = g
h_original = h
```

+++

Initialize:

```{code-cell} ipython3
x = 0
N0 = N = g.multiplicative_order()
```

Discrete log with base of order $q$ (using Sage's `discrete_log`):

```{code-cell} ipython3
power = N // q  # compute it only once!
y = discrete_log(h^power, g^power)
y
```

Update:

```{code-cell} ipython3
x += y * (N0 // N)
h *= g^(-y)
g = g^q
N = N // q
```

```{code-cell} ipython3
N
```

+++

Not one: repeat.

```{code-cell} ipython3
power = N // q
y = discrete_log(h^power, g^power)
y
```

```{code-cell} ipython3
x += y * (N0 // N)
h *= g^(-y)
g = g^q
N = N // q
```

```{code-cell} ipython3
N
```

+++

Repeat again:

```{code-cell} ipython3
power = N // q
y = discrete_log(h^power, g^power)
y
```

```{code-cell} ipython3
x += y * (N0 // N)
h *= g^(-y)
g = g^q
N = N // q
```

```{code-cell} ipython3
N
```

Done! `x` is our discrete log:

```{code-cell} ipython3
x
```

```{code-cell} ipython3
g_original^x == h_original
```

+++

### Number of Operations

- Shanks's directly, with $|g| = q^e$:
```{math}
\frac{\sqrt{q^e}}{2}  \cdot \log_2(q^e) = \frac{q^{e/2}}{2} \cdot e \cdot \log_2(q)
```
- New method: $e$ discrete logs with base of order $q$:
```{math}
\boxed{e \cdot \frac{q^{1/2}}{2} \cdot \log_2(q)}
```
- Ratio:
```{math}
\frac{q^{1/2}}{q^{e/2}} = \frac{1}{q^{(e-1)/2}} .
```
- In our example: Shanks's directly uses $q = 1{,}019$ *times* as many operations! Larger $q$ and/or $e$: even bigger gains.

### Memory Usage

- Much lower (when $e \geq 2$): each step stores only $\sqrt{q}$ powers of elements of order $q$, and they can be discarded after each step.
- Memory is a big bottleneck for Shanks's: very important improvement.

:::{admonition} Homework
:class: note

You will implement this algorithm in your homework.
:::

+++

(sec-pohlig-hellman)=
## The Pohlig-Hellman Algorithm

- Now $|g| = N$ with prime factorization
```{math}
N = q_1^{e_1} q_2^{e_2} \cdots q_k^{e_k}.
```

:::{prf:algorithm} Pohlig-Hellman Algorithm
:label: al-ph


Let $g, h \in \mathbb{F}_p^{\times}$ and suppose that $|g| = N =  q_1^{e_1} q_2^{e_2} \cdots q_k^{e_k}$, with $q_i$'s distinct primes, and $e_i \geq 1$ for $i = 1, 2, \ldots, k$.  To compute $\log_g(h)$:

1) For each $i \in \{ 1, 2, \ldots, k \}$ let $N_i = N/q_i^{e_i}$, $g_i = g^{N_i}$ and $h_i = h^{N_i}$ and find $y_i = \log_{g_i} \left( h_i \right)$ using {prf:ref}`al-dl-power`.

2) Use the Chinese Remainder Theorem (Chapter 8) to find $x$ such that
```{math}
\begin{align*}
x &\equiv y_1 \pmod{q_1^{e_1}},\\
x &\equiv y_2 \pmod{q_2^{e_2}},\\
& \;\; \vdots \\
x &\equiv y_k \pmod{q_k^{e_k}}.
\end{align*}
```

Then, $\log_g(h) = x$.
:::

+++

### Why Does It Work?

- $|g_i| = q_i^{e_i}$:
```{math}
|g_i| = \frac{|g|}{\gcd(|g|, N_i)} = \frac{N}{\gcd(N, N/q_i^{e_i})} = \frac{N}{N/q_i^{e_i}} = q_i^{e_i}.
```
- So $x \equiv y_i \pmod{q_i^{e_i}}$ gives $g_i^x = g_i^{y_i} = h_i$ for all $i$.
- $\gcd(N_1, \ldots, N_k) = 1$ ($q_i \nmid N/q_i^{e_i}$), so by the Generalized Extended Euclidean Algorithm (Chapter 8) there are $r_i$'s with
```{math}
r_1 \cdot N_1 + r_2 \cdot N_2 + \cdots + r_k \cdot N_k = 1.
```

+++

Then:
```{math}
\begin{align*}
g^x &= \left( g^1 \right)^x = \left( g^{r_1 \cdot N_1 + \cdots + r_k \cdot N_k} \right)^x \\[1.7ex]
&= g^{r_1 \cdot N_1 x + \cdots + r_k \cdot N_kx} = \left( g^{r_1 N_1 x} \right)  \cdots \left( g^{r_k N_k x} \right)  \\[1.7ex]
&= \left( \left( g^{N_1} \right)^x  \right)^{r_1} \cdots \left( \left( g^{N_k} \right)^x  \right)^{r_k} = \left( g_1^x \right)^{r_1} \cdots \left( g_k^x \right)^{r_k} \\[1.7ex]
&= \left( g_1^{y_1} \right)^{r_1} \cdots \left( g_k^{y_k} \right)^{r_k} = \left( h_1 \right)^{r_1} \cdots \left( h_k \right)^{r_k} \\[1.7ex]
&= \left( h^{N_1} \right)^{r_1} \cdots \left( h^{N_k} \right)^{r_k} = h^{r_1 \cdot N_1 + \cdots + r_k \cdot N_k} \\[1.7ex]
&= h^1 = h.
\end{align*}
```

+++

### Number of Operations

- $2k$ powers with Fast Powering (Chapter 5), at most:
```{math}
\begin{align*}
(2 \log_2(N_1) + 2) &+ (2 \log_2(N_2) + 2) + \cdots + (2 \log_2(N_k) + 2) \\[1.7ex]
&= 2 \log_2 \left( N_1 N_2 \cdots N_k \right) + 2k \\[1.7ex]
&= 2 \log_2 \left( \frac{N}{q_1^{e_1}} \frac{N}{q_2^{e_2}} \cdots \frac{N}{q_k^{e_k}} \right) + 2k \\[1.7ex]
&= 2 \log_2 \left( \frac{N^k}{N}  \right) + 2k = \boxed{2(k-1) \log_2(N) +  2k}.
\end{align*}
```
- Discrete logs (bases of prime power order):
```{math}
\boxed{e_1 \frac{q_1^{1/2}}{2} \log_2(q_1) + e_2 \frac{q_2^{1/2}}{2} \log_2(q_2) + \cdots + e_k \frac{q_k^{1/2}}{2} \log_2(q_k)}
```
- CRT: about $\boxed{2 \log_2(N) + 2(k-1)}$ long divisions.
- Shanks's directly: about $2\sqrt{N}$ multiplications and $(\sqrt{N}/2) \log_2(N)$ comparisons.

+++

### Comparison

A very large $N$ (order of $g$):

```{code-cell} ipython3
N = 275478590580404620961069223105530214854517114273998667300885664883160258239634122227989362418355423134437149221136296365217903294873136621174602837803
```

But it factors:

```{code-cell} ipython3
N_factorization = factor(N)
N_factorization
```

Shanks's directly:

```{code-cell} ipython3
floor(sqrt(N)/2 * log(N, base=2))
```

{prf:ref}`al-ph`:

```{code-cell} ipython3
k = len(N_factorization)  # number of prime factors

# operations from powers + operations from discrete logs
floor(2 * (k - 1) * log(N, base=2) + 2 * k) + floor(sum(e * sqrt(q)/2 * log(q, base=2) for (q, e) in N_factorization))
```

Plus long divisions:

```{code-cell} ipython3
k = len(N_factorization)
floor(2 * log(N, 2) + 2 * (k - 1))
```

- *Considerably* better!

+++

:::{note}

Note that using Pohlig-Hellman's algorithm, we still use Shanks's Baby-Step/Giant-Step algorithm to compute some discrete logs, but only for bases of prime order.
:::

:::{admonition} Homework
:class: note

You will implement Pohlig-Hellman's algorithm in your homework.
:::

:::{important}

The Pohlig-Hellman algorithm shows how important it is that we choose $g$ of *prime* order in the Diffie-Hellman key exchange and ElGamal cryptosystem.  If not, Eve has more efficient methods to solve the discrete log problem.
:::

+++

### Memory Usage

- Never store more than $\sqrt{q}$ powers at once, $q = \max\{q_1, q_2, \ldots, q_k\}$, instead of $\sqrt{N}$ (when $k \geq 2$).
- Again a considerable improvement.

+++

### Example

```{code-cell} ipython3
N = 22974332779312916308087541215025543130953873335484909873
p = 2 * N + 1
```

```{code-cell} ipython3
is_prime(p)
```

First, factor $N$:

```{code-cell} ipython3
N_factorization = factor(N)
N_factorization
```

:::{important}

We did not take this step into account when counting the number of operations for this algorithm.  As we soon shall see, factoring a large number $N$ can be quite difficult and time-consuming.  But factoring is hard precisely when $N$ has large prime factors, and in that case Pohlig-Hellman does not help much anyway.
:::

+++

$3$ has order $N$ in $\mathbb{F}_p^{\times}$:

```{code-cell} ipython3
g = Mod(3, p)
g.multiplicative_order() == N
```

```{code-cell} ipython3
h = Mod(117619616680834488747814058359345855076997576088312309, p)
```

Lists for the right-hand sides and moduli of the CRT:

```{code-cell} ipython3
y = []
m = []
```

+++

First prime and power:

```{code-cell} ipython3
q, e = N_factorization[0]
q, e
```

```{code-cell} ipython3
NN = N // q^e  # power for g and h (compute it only once!)
gg = g^NN
hh = h^NN
```

Discrete log with base of order `q^e` ({prf:ref}`al-dl-power`; Sage's `discrete_log` does that internally):

```{code-cell} ipython3
y.append(discrete_log(hh, gg))  # add discrete log to the list
m.append(q^e)  # add the modulus to the list
y, m
```

+++

Next prime and power:

```{code-cell} ipython3
q, e = N_factorization[1]
q, e
```

```{code-cell} ipython3
NN = N // q^e
gg = g^NN
hh = h^NN
y.append(discrete_log(hh, gg))
m.append(q^e)
y, m
```

Last one:

```{code-cell} ipython3
q, e = N_factorization[2]
q, e
```

```{code-cell} ipython3
NN = N // q^e
gg = g^NN
hh = h^NN
y.append(discrete_log(hh, gg))
m.append(q^e)
y, m
```

+++

Solve with the CRT:

```{code-cell} ipython3
x = crt(y, m)
x
```

```{code-cell} ipython3
g^x == h
```

It worked!

+++

## Further Improvements?

- An even more efficient method for the DLP: *index calculus* (Chapter 14).
