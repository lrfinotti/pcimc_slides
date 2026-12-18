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

# Computing Discrete Logs

+++

## Setup

- Efficient discrete logs would break Diffie-Hellman and ElGamal.
- Here: a more efficient method. (Even better methods in *special cases* later: Chapters 9 and 14.)

**Notation for this chapter:**

* $p$ is a large prime number;
* $g \in \mathbb{F}_p^{\times}$ an element of large order, say $N$ (and so $N \mid (p-1)$ by Euler's Theorem);
* $h \in \mathbb{F}_p^{\times}$ such that $g^x = h$ for some $x$ (which can be taken in $\mathbb{Z}/N\mathbb{Z}$).

**Goal:** find $x = \log_g(h)$.

+++

## Brute Force Computation

- Compute $g^0, g^1, g^2, \ldots$ until we get $h$.
- Worst case: $N-1$ products, since $\left\{ 1, g, g^2, \ldots, g^{N-1} \right\}$ has $N$ distinct elements.
- For a $2047$-bit $N$ ($2^{2046} \leq N < 2^{2047}$), at one *billionth* of a second per product, in **millennia**:

```{code-cell} ipython3
prod_time = 10^(-9)

seconds = 2^2046 * prod_time
millennia = seconds / (60 * 60 * 24 * 365.25 * 1000)

millennia
```

- More than $2$ followed by $596$ zeros! Not feasible.

:::{admonition} Homework
:class: note

You will implement the brute force method in your homework.
:::

+++

(sec-bsgs)=
## Shanks's Baby-Step/Giant-Step Algorithm

- [Daniel Shanks](https://en.wikipedia.org/wiki/Daniel_Shanks) (1971): a *collision* (or *meet-in-the-middle*) algorithm, [Baby-Step/Giant-Step](https://en.wikipedia.org/wiki/Baby-step_giant-step).

:::{prf:algorithm} Shanks's Baby-Step/Giant-Step
:label: al-bs_gs


Let $g$ be an element of order $N \geq 2$ in $\mathbb{F}_p^{\times}$ for some prime $p$ and $h \in \mathbb{F}_p^{\times}$.  To compute $\log_g(h)$ (i.e., to try to find $x$ such that $h = g^x$), we do:

1) Let $n = \lfloor \sqrt{N} \rfloor + 1$ (so $n > \sqrt{N}$).
2) Compute the list of elements of $\mathbb{F}_p^{\times}$: $\{1, g, g^2, g^3, \ldots ,  g^n\}$ (the *baby-steps*).
3) Compute the inverse $g^{-n}$ of $g^n$ (computed in the previous step).
4) In a loop, start computing $h, h \cdot g^{-n}, h \cdot g^{-2n}, h \cdot g^{-3n}, \ldots, h \cdot g^{-n^2}$ (the *giant-steps*) until one of these elements has a match in the list above.
5) If we get to the last element $h \cdot g^{-n^2}$ and still found no match, then $\log_g(h)$ does not exist.  If we find a match, say $g^i = h \cdot g^{-jn}$, then $\log_g(h) = i + jn$ (in $\mathbb{Z}/N\mathbb{Z}$), i.e., we have that $g^{i+jn} = h$.
:::

+++

### Why Does It Work?

**We must find a match** (if $h = g^x$): long division of $x$ by $n$:

```{math}
x = nq + r, \quad \text{with $0 \leq r < n$.}
```

Since $0 \leq x < N$ and $n > \sqrt{N}$:

```{math}
q = \frac{x-r}{n} \leq \frac{x}{n} < \frac{N}{n} < \frac{n^2}{n} = n.
```

Then:

```{math}
h = g^x = g^{nq + r} = g^{nq} \cdot g^r \qquad \Longrightarrow \qquad h \cdot g^{-qn} = g^r, \quad \text{with $0 \leq r, q <n$.}
```

- Left side: a giant-step; right side: a baby-step. We don't know $q$, $r$, but a match **must** happen!
- **A match gives the log:** $g^i = h \cdot g^{-jn}$ $\Rightarrow$ $g^{i + jn} = h$, so $\log_g(h) = i + jn$ (modulo $N$).

+++

(sec-bsgs_n_op)=
### Number of Operations

- Baby-steps: $n$ multiplications by $g$ ($g^k = g^{k-1} \cdot g$).
- Inverting $g^n$: fast (Extended Euclidean Algorithm).
- Giant-steps: *at most* $n$ multiplications by $g^{-n}$ ($h \cdot g^{-kn} = h \cdot g^{-(k-1)n} \cdot g^{-n}$).
- So at most $2n \approx 2\sqrt{N}$ multiplications.
- **Finding matches:** naively $n$ comparisons per step, $n^2 \approx N$ total; with sorting, about $n \log_2(n) \approx (\sqrt{N}/2) \log_2(N)$.

+++

### Comparison

- From $N$ multiplications to about $2 \sqrt{N}$ multiplications and $(\sqrt{N}/2) \log_2(N)$ comparisons.
- $N =1{,}000{,}000$: $2\sqrt{N} = 2{,}000$ and $(\sqrt{N}/2) \log_2(N) \approx 9{,}965$. Huge gain!
- But for a $2047$-bit $N$: still over $2 \cdot 10^{293}$ millennia. Not feasible!

:::{important}  Computing Powers
As in *Computing Successive Powers* (Chapter 5), do **not** compute the list with `^`:
```python
powers = [g^i for i in range(n + 1)]  # BAD!
```
Instead (but see below for a better way for this problem):
```python
powers = [Mod(1, p)]
for _ in range(1, n + 1):
    powers.append(g * powers[-1])
```
:::

+++

### Memory Usage

- Big problem: we must store $\sqrt{N}$ powers of $g$ (usually very large numbers).
- For very large $N$, **memory** is the real bottleneck.

+++

### Example

```{code-cell} ipython3
!inxi --system --cpu --memory
```

$p=2{,}819$, $N = (p-1) /2 = 1{,}409$ (prime), $g = 798$:

```{code-cell} ipython3
p = 2819
N = (p - 1) // 2
g = Mod(798, p)
```

```{code-cell} ipython3
is_prime(p), g.multiplicative_order() == N
```

Compute $\log_g(h)$ for $h = 1{,}945$:

```{code-cell} ipython3
h = Mod(1945, p)
```

+++

#### Brute Force

```{code-cell} ipython3
%%time
power_of_g = 1  # first element
for x in range(N):
    if power_of_g == h:
        print(f"Found: {x = }.")
        break
    else:
        power_of_g *= g
else:
    print("No power found!  The log does not exist.")
```

```{code-cell} ipython3
h == g^x
```

+++

(sec-bsgs-example)=
#### Baby-Step/Giant-Step

```{code-cell} ipython3
n = floor(sqrt(N)) + 1
```

**How to store the baby-steps?**

- List: searching with `in` is relatively slow.
- [Set](https://docs.python.org/3/tutorial/datastructures.html#sets): *much* faster ([hashed](https://en.wikipedia.org/wiki/Hash_table)), but we also need the *exponent* $i$ of $g^i$.
- [Dictionary](https://docs.python.org/3/tutorial/datastructures.html#dictionaries) `{i: g^i}`: we'd search the *values* (slow).
- Dictionary **`{g^i: i}`**: search the *keys* (fast) and get the exponent!

+++

```{code-cell} ipython3
powers = {Mod(1, p): 0}
current_power = Mod(1, p)
for i in range(1, n + 1):
    current_power *= g
    powers[current_power] = i
```

- `powers` has pairs `g^i: i`; `current_power` is $g^n$.

Invert $g^n$:

```{code-cell} ipython3
factor = current_power^(-1)
```

Giant-steps (`in` checks the *keys*):

```{code-cell} ipython3
current_value = h
for j in range(n + 1):
    if current_value in powers:
        i = powers[current_value]
        x = (i + j * n) % N
        print(f"Found {x = }.")
        break
    current_value *= factor
else:
    print("The log does not exist.")
```

```{code-cell} ipython3
h == g^x
```

+++

### Timing the Whole Process

```{code-cell} ipython3
%%time
N = g.multiplicative_order()
n = floor(sqrt(N)) + 1

powers = {Mod(1, p): 0}
current_power = Mod(1, p)
for i in range(1, n + 1):
    current_power *= g
    powers[current_power] = i

factor = current_power^(-1)
current_value = h

for j in range(n + 1):
    if current_value in powers:
        i = powers[current_value]
        x = (i + j * n) % N
        print(f"Found {x = }.")
        break
    current_value *= factor
else:
    print("The log does not exist.")
```

:::{admonition} Homework
:class: note

In your homework you will write a discrete log function that takes $g$ and $h$ and returns $x$ with $h = g^x$, if it exists, and $-1$ if it doesn't. (Most of the work is done above!)
:::
