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

(ch-factorization)=
# Factorization

+++

## Naive Factorization

- Test each prime: if it divides $N$, count how many times, save prime and exponent, divide, and continue until we reach $1$.

```{code-cell} ipython3
def naive_factor(n):
    """
    Given n returns the factorization of n as a list of tuples (p, k),
    where p is prime, and k is the power of p dividing n.
    """
    factorization = []  # result
    p = 1  # initialized (not used)
    while n > 1:
        p = next_prime(p)  # prime
        k = 0  # exponent
        while n % p == 0:
            k += 1
            n //= p
        if k != 0:
            factorization.append((p, k))
    return factorization
```

- Sage's `next_prime`. Without Sage we need a primality test, and a *probabilistic* one is fine here:
  - a composite $q$ wrongly called prime cannot divide what's left (its prime factors were already removed);
  - so: an unnecessary division, but no error in the result.

+++

```{code-cell} ipython3
naive_factor(6)
```

```{code-cell} ipython3
naive_factor(17)
```

More extensive test:

```{code-cell} ipython3
lower_bound = 2
upper_bound = 10^6

number_of_tests = 10^2
for _ in range(number_of_tests):
    n = randint(lower_bound, upper_bound)
    factorization = naive_factor(n)
    m = prod(p^k for (p, k) in factorization)
    if n != m:
        print(f"Failed for {n = }.  Factorization given: {factorization}.")
        break
else:
    print("It works!")
```

- Works, but **slow**: we need more efficient methods, especially when there are only large prime factors.

+++

(sec-pollards_p-1)=
## Pollard's $p-1$ Factorization Algorithm

- Introduced by [J. Pollard](https://en.wikipedia.org/wiki/John_Pollard_(mathematician)) in 1974.
- Factor $N = pq$ ($p$, $q$ large distinct primes, as in RSA). Suppose we have $L$ with:
  1) $L = (p - 1)i$, so $p - 1$ divides $L$;
  2) $L = (q - 1)j + k$, $k \in \{ 1, 2, \ldots, (q-2) \}$, so $q-1$ does *not* divide $L$.
- If $\gcd(a, N) = 1$, by Fermat's Little Theorem (or Euler's Theorem), Chapter 5:
```{math}
a^L = a^{(p-1)i} = \left( a^{p-1} \right)^i \equiv 1^i = 1 \pmod{p}
```
and
```{math}
a^L = a^{(q-1)j + k} = \left( a^{q-1} \right)^j \cdot a^k \equiv 1^j \cdot a^k = a^k \pmod{q}.
```
- Likely $a^k \not\equiv 1 \pmod{q}$, so $p \mid a^L - 1$, $q \nmid a^L - 1$, and $\gcd(a^L - 1, N) = p$!

+++

### How to Find $L$?

- **Pollard's observation:** if $p - 1$ is a product of *small primes only*, then $p-1 \mid n!$ for some $n$ "not too large". So if $\gcd(a, p) = 1$:
```{math}
a^{n!} = \left( a^{p-1} \right)^{n!/(p-1)} \equiv 1^{n!/(p-1)} = 1 \pmod{p}.
```
- Hoping $a^{n!} \not\equiv 1 \pmod{q}$: reduce $a^{n!}$ modulo $N$ to get $r$, and compute $\gcd(r - 1, N)$. If neither $1$ nor $N$, it's $p$!

+++

### Illustration

```{code-cell} ipython3
p, q = 76801, 55837
is_prime(p), is_prime(q)
```

```{code-cell} ipython3
factor(p - 1)
```

```{code-cell} ipython3
factor(q - 1)
```

Need $n \geq 12$ for $p - 1 \mid n!$:

```{code-cell} ipython3
factorial(11) % (p - 1)
```

```{code-cell} ipython3
factorial(12) % (p - 1)
```

+++

But $q - 1 \nmid 12!$:

```{code-cell} ipython3
factorial(12) % (q - 1)
```

So:

```{code-cell} ipython3
Mod(2, p)^factorial(12)
```

```{code-cell} ipython3
Mod(2, q)^factorial(12)
```

+++

### The Algorithm

:::{prf:algorithm} Pollard's $p-1$ Factorization
:label: al-pollard


Given a composite integer $N$, we want to find a proper factor (i.e., a factor different from $1$ and $N$) of $N$.

1) Choose a bound $B$ for $n$ (as in the $n!$ above).
2) Initialize $a \leftarrow 2$ (in $\mathbb{Z}/N\mathbb{Z}$) and $b \leftarrow a$.
3) For $j$ in $\{ 2, 3, \ldots, B \}$:
   1) Set $b$ as the reduction modulo $N$ of $b^j$.
   2) Compute $d = \gcd(b-1, N)$.
   3) If $d \neq 1, N$, then it is a factor, and we return it (and stop).  If $d=1$, go to the next iteration of the loop.  If $d=N$, break out of the loop.
4) If the loop did not find a factor, increase $a$, avoiding perfect powers, e.g., going to the next prime, set $b \leftarrow a$, and repeat (from 3).
:::

- Step 3 computes $a^{j!}$:
```{math}
b \leftarrow a = a^{1!}, \quad b \leftarrow b^2 = a^2 = a^{2!}, \quad b \leftarrow b^3 = (a^2)^3 = a^{3!}, \quad b \leftarrow b^4 = (a^{3!})^4 = a^{4!}, \quad \text{etc.}
```

+++

### Variation: GCD Every $k$ Steps

- If $(p-1) \mid n!$, then $(p-1) \mid m!$ for all $m > n$.
- So compute only $\gcd(a^{k!} - 1, N)$, $\gcd(a^{(2k)!} - 1, N)$, $\gcd(a^{(3k)!} - 1, N)$, etc.: fewer GCDs.
- Downside: higher chance that both $p-1$ and $q-1$ divide $(rk)!$. Fine if $k$ is not too large.

:::{admonition} Homework
:class: note

You will implement this algorithm in your homework.
:::

+++

### Number of Operations

- Powers with Fast Powering (Chapter 5): at worst
```{math}
\begin{align*}
(2 \log_2(2) + 2) &+ (2 \log_2(3) + 2) + \cdots + (2 \log_2(B) + 2) \\
&= 2 (\log_2(2) + \log_2(3) + \cdots + \log_2(B)) + 2B - 2 \\
&= 2 \log_2(B!) + 2B - 2
\end{align*}
```
products: $B$ cannot be large!
- GCDs: at most
```{math}
(B-1) \cdot (2 \log_2(N) + 2)
```
long divisions (divided by $k$ if we skip in steps of $k$).
- Great improvement when $p-1$ has only small prime factors, but still time-consuming.

+++

(sec-pollard-example)=
### Example

$N = 4{,}288{,}337{,}437$:

```{code-cell} ipython3
N = 4288337437
```

```{code-cell} ipython3
a = b = Mod(2, N)
```

- No explicit $B$: just see how many iterations we need.

```{code-cell} ipython3
j = 2
b ^= j  # or b = b^j
```

:::{important}

Note that, since `b` is an element of $\mathbb{Z}/N\mathbb{Z}$ (and not an integer), `b^j` efficiently computes the power $b^j$ and reduces it modulo $N$.  **Do not** compute the power of an integer and then reduce it, as in `Mod(ZZ(b)^j, N)`, as it is a lot less efficient.
:::

GCD (convert $b$ to an integer!):

```{code-cell} ipython3
d = gcd(ZZ(b) - 1, N)
d
```

+++

Repeat:

```{code-cell} ipython3
j = 3
b ^= j
d = gcd(ZZ(b) - 1, N)
d
```

```{code-cell} ipython3
j = 4
b ^= j
d = gcd(ZZ(b) - 1, N)
d
```

```{code-cell} ipython3
j = 5
b ^= j
d = gcd(ZZ(b) - 1, N)
d
```

```{code-cell} ipython3
j = 6
b ^= j
d = gcd(ZZ(b) - 1, N)
d
```

+++

```{code-cell} ipython3
j = 7
b ^= j
d = gcd(ZZ(b) - 1, N)
d
```

```{code-cell} ipython3
j = 8
b ^= j
d = gcd(ZZ(b) - 1, N)
d
```

```{code-cell} ipython3
j = 9
b ^= j
d = gcd(ZZ(b) - 1, N)
d
```

```{code-cell} ipython3
j = 10
b ^= j
d = gcd(ZZ(b) - 1, N)
d
```

+++

```{code-cell} ipython3
j = 11
b ^= j
d = gcd(ZZ(b) - 1, N)
d
```

```{code-cell} ipython3
j = 12
b ^= j
d = gcd(ZZ(b) - 1, N)
d
```

Found a factor:

```{code-cell} ipython3
divmod(N, 76801)
```

```{code-cell} ipython3
N == 76801 * 55837
```

- (Is it the *prime* factorization? Must be, if $N$ is an RSA modulus.)

+++

### Example: GCD Every $k=3$ Steps

```{code-cell} ipython3
a = b = Mod(2, N)
```

```{code-cell} ipython3
j = 2
b ^= j

j = 3
b ^= j

j = 4
b ^= j
```

```{code-cell} ipython3
d = gcd(ZZ(b) - 1, N)
d
```

```{code-cell} ipython3
j = 5
b ^= j

j = 6
b ^= j

j = 7
b ^= j

d = gcd(ZZ(b) - 1, N)
d
```

+++

```{code-cell} ipython3
j = 8
b ^= j

j = 9
b ^= j

j = 10
b ^= j

d = gcd(ZZ(b) - 1, N)
d
```

```{code-cell} ipython3
j = 11
b ^= j

j = 12
b ^= j

j = 13
b ^= j

d = gcd(ZZ(b) - 1, N)
d
```

- Same factor $76801$.

+++

### Why Did It Work?

$p-1$ has only small factors:

```{code-cell} ipython3
factor(76800)
```

$q-1$ has some "large-ish" factors:

```{code-cell} ipython3
factor(55836)
```

+++

## Choosing $p$ and $q$ for the RSA Cryptosystem

:::{important}

Since {prf:ref}`al-pollard` is a lot more efficient than the naive factorization, when producing $N = pq$ for the RSA cryptosystem, we need to choose $p$ and $q$ such that $p-1$ and $q-1$ have large prime factors!
:::

:::{prf:definition} $B$-Smooth Numbers
:label: def-b_smooth


For some $B >0$, a number $n$ is called *$B$-smooth* if all its prime factors are less than or equal to $B$.  (Note that we consider $1$ to be $B$-smooth for all $B>0$.)
:::

- RSA: $p-1$, $q-1$ should not be $B$-smooth for small $B$.
- How likely is it that $(p-1)/2$ (like a random number of size $p/2$; $p - 1$ is always even) is $B$-smooth?

+++

:::{admonition} Question
:class: note

Given $B$, how likely is it that $n$, within a certain bound, is $B$-smooth?
:::

Or, alternatively:

:::{admonition} Question
:class: note

Given a certain range, how large must $B$ be so that a random element $n$ in that range has a "good chance" of being $B$-smooth?
:::

- Relevant to *all* modern factorization methods: see [Smooth Numbers](#smooth-numbers) below.

+++

(sec-diff-squares)=
## Factorization via Difference of Squares

:::{prf:definition} Perfect Square
:label: def-perfect_square


An integer $x$ is a *perfect square* if there is another integer $y$ such that $x = y^2$.
:::

- From Algebra:
```{math}
x^2 - y^2 = (x-y)(x+y).
```
- Find $b$ with $N + b^2 = a^2$ a perfect square (so $a > b$). Then
```{math}
N = a^2 - b^2 = (a-b)(a+b).
```
- If $a > b + 1$, then $a - b$ is a proper factor! ($a = b + 1$ only if $b = (N-1)/2$.)
- Random $b$'s: too slow for large $N$ (and how to check for perfect squares?).

+++

### Improvement

- Random $b$ and $k$ with $kN + b^2 = a^2$: $kN = (a-b)(a+b)$.
- *Often* $a-b$ or $a+b$ contains a factor of $N$: compute $\gcd(N, a - b)$.
- $kN = a^2 - b^2$ means $a^2 = b^2$ in $\mathbb{Z}/N\mathbb{Z}$, and $a^2 > N$, so we want
```{math}
:label: eq-diff_sqrs

a^2 = b^2  \quad \text{in $\mathbb{Z}/N\mathbb{Z}$, with $a > \lfloor \sqrt{N} \rfloor$.}
```
- Still too slow without a better method to find $a$ and $b$...

+++

### General Procedure

1) **Relation Building:**  Find "many" $a_1, a_2, \ldots, a_r > \lfloor \sqrt{N} \rfloor$ such that the reduction modulo $N$ of $a_i^2$, which we shall denote by $c_i$, is {prf:ref}`B-smooth <def-b_smooth>` for some relatively small $B$.

2) **Elimination:**  Take a product of $c_{i_1} c_{i_2} \cdots c_{i_s}$ of *some* of the $c_i$'s such that every prime in the product appears an *even* number of times, i.e., with an even power in the prime factorization, so that $c_{i_1} c_{i_2} \cdots c_{i_s} = b^2$ for some integer $b$.

3) **GCD Computation:** Let $a = a_{i_1} a_{i_2} \cdots a_{i_s}$ (with the same indices, i.e., we take the products of the $a_i$'s corresponding to the $c_i$'s we've used in the Elimination).  Then
```{math}
a^2 = a_{i_1}^2 a_{i_2}^2 \cdots a_{i_s}^2 \equiv c_{i_1} c_{i_2} \cdots c_{i_s} = b^2 \pmod{N},
```
so we compute $\gcd(N, a - b)$.  If this GCD is neither $1$ nor $N$, we've found a factor of $N$.

+++

:::{note}

The fact that $a_i > \lfloor \sqrt{N} \rfloor$ implies that $a_i^2 > N$, so when we reduce $a_i^2$ modulo $N$ (to get a number between $0$ and $N-1$), we are getting a different integer than $a_i^2$ itself.  This is important for this method!  If not, in the *Elimination* process, each $c_i$ would automatically always have even powers for each prime divisor, making the process futile.
:::

:::{important}

In the *Elimination* process, we will need to *factor* each $c_i$, and that is why it is important that they are all $B$-smooth for some small $B$, so that these can be quickly factored.
:::

+++

### Chance of Success

- Worst case: $N=pq$. Then
```{math}
(a-b)(a+b) = a^2 - b^2 = kN = kpq.
```
- $p$ divides $a-b$ or $a+b$ with about the same probability, and same for $q$.
- About $50\%$ chance that $p \mid (a-b)$ and $q \nmid (a-b)$.
- Then $q \mid (a+b)$ and likely $p \nmid (a+b)$ (would need $p \mid k$): so one GCD suffices; use the smaller $a-b$.
- $50\%$ per pair $(a, b)$ is good: few pairs needed.

+++

(sec-diff-squares-example)=
### Example: Elimination

- *Relation Building*: later (Chapter 14). *GCD Computation*: straightforward. Focus on *Elimination*.
- Suppose we got the $11$-smooth $c_i$'s:
```{math}
\begin{align*}
c_1 &= 3 \cdot 5^2 \cdot 7^3 \cdot 11, \\
c_2 &= 3 \cdot 5^5 \cdot \phantom{7^3 \cdot} 11, \\
c_3 &= \phantom {3 \cdot} 5\phantom{^5} \cdot 7\phantom{^3} \cdot 11^3.
\end{align*}
```
- Perfect square $\Leftrightarrow$ all exponents even:
```{math}
x = p_1^{2r_1} p_2^{2r_2} \cdots p_k^{2 r_k} \quad \Longleftrightarrow \quad x = \left( p_1^{r_1} p_2^{r_2} \cdots p_k^{r_k} \right)^2.
```

+++

- A product of $c_i$'s, with $v_i \in \{0, 1\}$ ($0$: left out, $1$: used):
```{math}
c_1^{v_1} c_2^{v_2} c_3^{v_3} = 3^{v_1 + v_2} \cdot 5^{2v_1 + 5 v_2 + v_3} \cdot 7^{3v_1 + v_3} \cdot 11^{v_1 + v_2 + 3v_3}
```
- The $v_i$'s are our *unknowns*:
```{math}
:label: eq-og_system

\begin{align*}
\phantom{2}v_1 + \phantom{5}v_2 \phantom{+ 3v_3} & \equiv 0 \pmod{2}, \\
2v_1 + 5v_2 + \phantom{3}v_3 & \equiv 0 \pmod{2}, \\
3v_1 + \phantom{5v_2 + } \phantom{3}v_3 & \equiv 0 \pmod{2}, \\
\phantom{2}v_1 + \phantom{5}v_2 + 3v_3 & \equiv 0 \pmod{2}.
\end{align*}
```

+++

- A system in $\mathbb{F}_2 = \mathbb{Z}/2\mathbb{Z}$ (reduce the coefficients too):
```{math}
\begin{align*}
v_1 + v_2  \phantom{+ v_3} & =0, \\
\phantom{v_1 +} v_2 + v_3 & =0, \\
v_1 + \phantom{v_2 +} v_3 & =0, \\
v_1 + v_2 + v_3 & =0.
\end{align*}
```
- Easy to solve: usual techniques, but $x = -x$ in $\mathbb{F}_2$.
- First: $v_1 = v_2$. Second: $v_2 = v_3$. Fourth:
```{math}
0 = v_1 + v_2 + v_3 = v_1 + v_1 + v_1 = 3 v_1 = v_1,
```
- Only $v_1 = v_2 = v_3 = 0$: useless! **We need more $c_i$'s.**

+++

- Back to *Relation Building*:
```{math}
\begin{align*}
c_4 &= 3\phantom{^3} \cdot \phantom{5 \cdot 7^2 \cdot} 11^2, \\
c_5 &= 3^3 \cdot 5 \cdot 7^2.
\end{align*}
```
- Now:
```{math}
:label: eq-ex-elimination1

c_1^{v_1} c_2^{v_2} c_3^{v_3} c_4^{v_4} c_5^{v_5}= 3^{v_1 + v_2 + v_4 + 3v_5} \cdot 5^{2v_1 + 5 v_2 + v_3 + v_5} \cdot 7^{3v_1 + v_3 + 2v_5} \cdot 11^{v_1 + v_2 + 3v_3 + 2v_4}.
```
- System in $\mathbb{F}_2$:
```{math}
\begin{align*}
v_1 + v_2  +\phantom{v_3 +} v_4 + v_5& =0, \\
\phantom{v_1 +} v_2 + v_3 + \phantom{v_4 +} v_5 & =0, \\
v_1 + \phantom{v_2 +} v_3 \phantom{+ v_4 + v_5}& =0, \\
v_1 + v_2 + v_3 \phantom{ + v_4 + v_5}& =0.
\end{align*}
```

+++

- Third: $v_1 = v_3$. Fourth:
```{math}
0 = v_1 + v_2 + v_3 = 2v_1 + v_2 = v_2,
```
- Second:
```{math}
0 = 0 + v_1 + v_5 \qquad \Longrightarrow \qquad v_5 = v_1,
```
- First:
```{math}
0 = v_1 + 0 + v_4 + v_1 = 2v_1 + v_4 = v_4,
```
- Solutions: $(v_1, 0, v_1, 0, v_1)$. Take $v_1 = 1$:
```{math}
c_1^1 \cdot c_2^0 \cdot c_3^1 \cdot c_4^0 \cdot c_5^1 = c_1 c_3 c_5
```
- Indeed, from [](#eq-ex-elimination1):
```{math}
c_1 c_3 c_5 = 3^4 \cdot 5^4 \cdot 7^6 \cdot 11^4 = \left( 3^2 \cdot 5^2 \cdot 7^3 \cdot 11^2 \right)^2.
```

+++

(sec-diff-squares-sage)=
#### Solving the System with Sage

The system that did not work:

```{code-cell} ipython3
list_c = [3 * 5^2 * 7^3 * 11, 3 * 5^5 * 11, 5 * 7 * 11^3]
```

- A [matrix](https://en.wikipedia.org/wiki/Matrix_(mathematics)): "table" of coefficients (more on matrices in Chapter 17). The system
```{math}
\begin{align*}
v_1 + v_2  \phantom{+ v_3} & =0, \\
\phantom{v_1 +} v_2 + v_3 & =0, \\
v_1 + \phantom{v_2 +} v_3 & =0, \\
v_1 + v_2 + v_3 & =0.
\end{align*}
```
gives
```{math}
\begin{bmatrix}
1 & 1 & 0 \\
0 & 1 & 1 \\
1 & 0 & 1 \\
1 & 1 & 1
\end{bmatrix}.
```
- Column $i$: coefficients of $v_i$.

+++

List of rows:

```{code-cell} ipython3
M = matrix(GF(2), [[1, 1, 0], [0, 1, 1], [1, 0, 1], [1, 1, 1]])
M
```

- `GF(2)` (same as `FiniteField(2)`, basically `Zmod(2)`): entries in the [field](https://en.wikipedia.org/wiki/Field_(mathematics)) $\mathbb{F}_2$, reduced automatically. So we can use the coefficients of [](#eq-og_system) directly:

```{code-cell} ipython3
M = matrix(GF(2), [[1, 1, 0], [2, 5, 1], [3, 0, 1], [1, 1, 3]])
M
```

+++

Solutions: `.right_kernel()`:

```{code-cell} ipython3
M.right_kernel()
```

- `[]`: only the zero solution. Check with `.dimension()` ($0$ means only zeros):

```{code-cell} ipython3
K = M.right_kernel()
K.dimension()
```

+++

Add $c_4$ and $c_5$:

```{code-cell} ipython3
list_c.extend([3 * 11^2, 3^3 * 5 * 7^2])
```

```{code-cell} ipython3
M = matrix(GF(2), [[1, 1, 0, 1, 3], [2, 5, 1, 0, 1], [3, 0, 1, 0, 2], [1, 1, 3, 2, 0]])
M
```

```{code-cell} ipython3
K = M.right_kernel()
K
```

- `[1 0 1 0 1]`: our solution!

```{code-cell} ipython3
K.dimension()
```

+++

All solutions:

```{code-cell} ipython3
for v in K:
    print(v)
```

Non-zero solutions (slice):

```{code-cell} ipython3
for v in K[1:]:
    print(v)
```

+++

#### Automating the Matrix

- The $c_i$'s are $B$-smooth (here $11$-smooth): use `valuation` with each prime up to $B$.

```{code-cell} ipython3
list_p = list(primes(12))  # all primes less than or equal to 11
```

- Row for prime `p` (exponents of `p` in all $c_i$'s):

```python
[valuation(c, p) for c in list_c]
```

```{code-cell} ipython3
coef_matrix = matrix(ZZ, [[valuation(c, p) for c in list_c] for p in list_p])
coef_matrix
```

- (`ZZ`: integer entries; useful later!)

+++

Reduce to $\mathbb{F}_2$:

```{code-cell} ipython3
M = matrix(GF(2), coef_matrix)
M
```

- Extra row for prime $2$ (all zeros): no effect.

```{code-cell} ipython3
K = M.right_kernel()
K
```

+++

#### Computing $b$

- $b^2 = c_1^1 \cdot c_2^0 \cdot c_3^1 \cdot c_4^0 \cdot c_5^1 = c_1 \cdot c_3 \cdot c_5$, so take a square root:

```{code-cell} ipython3
v = K[1]  # first non-zero solution
b = sqrt(prod(c^x for (c, x) in zip(list_c, v)))
b
```

- With `list_a` (the $a_i$'s), similarly (no square root):
```python
a = prod(ai^x for (ai, x) in zip(list_a, v))
```

+++

#### Faster $b$: Matrix Multiplication

- Exponents of the primes in $b^2$: [matrix multiplication](https://en.wikipedia.org/wiki/Matrix_multiplication) of `coef_matrix` (*not* `M`) by the solution:

```{code-cell} ipython3
coef_matrix * vector(ZZ, list(v))  # note the *list* there!
```

- (Convert the solution to a [vector](https://en.wikipedia.org/wiki/Euclidean_vector) with integer entries.)

```{math}
\underbrace{\begin{bmatrix}
0 & 0 & 0 & 0 & 0 \\
1 & 1 & 0 & 1 & 3 \\
2 & 5 & 1 & 0 & 1 \\
3 & 0 & 1 & 0 & 2 \\
1 & 1 & 3 & 2 & 0
\end{bmatrix}}_{\text{coefficient matrix}}
\cdot
\underbrace{\begin{bmatrix}
1 \\
0 \\
1 \\
0 \\
1
\end{bmatrix}}_{\text{solution}} =
\underbrace{\begin{bmatrix}
0 \\
4 \\
4 \\
6 \\
4
\end{bmatrix}}_{\text{exponents of the primes}}
```

+++

- So
```{math}
b^2 = 2^0 \cdot 3^4 \cdot 5^4 \cdot 7^6 \cdot 11^4, \qquad
b = 2^0 \cdot 3^2 \cdot 5^2 \cdot 7^3 \cdot 11^2.
```
- Divide the exponents by $2$:

```{code-cell} ipython3
exponents = 1/2 * coef_matrix * vector(ZZ, list(v))
b = prod(p^x for (p, x) in zip(list_p, exponents))
b
```

- Same result, faster!

+++

:::{note}

This method only works for $b$ and not for $a$, which we would still compute as above:

```python
a = prod(ai^x for (ai, x) in zip(list_a, v))
```
:::

:::{important}

If we are trying to factor $N$, as we would in practice, we should reduce each $a$ and $b$ modulo $N$, as in

```python
a = ZZ(prod(Mod(ai, N)^x for (ai, x) in zip(list_a, v)))
b = ZZ(prod(Mod(p, N)^x for (p, x) in zip(list_p, exponents)))
```

to speed up the computation of the GCD.  Note that we compute the products in $\mathbb{Z}/N\mathbb{Z}$ and then convert them back to $\mathbb{Z}$ to make this reduction modulo $N$ more efficient.
:::

+++

#### Putting It Together

- Loop over the solutions in `K[1:]`: compute $a$, $b$, and $\gcd(N, a - b)$.
- Neither $1$ nor $N$: found a divisor! Otherwise, next solution.
- No solution works: the method failed.

:::{admonition} Homework
:class: note

You will implement this *Elimination* process in your homework.
:::

+++

(smooth-numbers)=
## Smooth Numbers

- {prf:ref}`Smooth numbers <def-b_smooth>` appear in all modern factorization methods.
- Proofs beyond our scope: we just state properties.

:::{prf:example} $5$-Smooth Numbers
:label: ex-5-smooth


We can break down the integers into $5$-smooth numbers and not $5$-smooth:
```{math}
\begin{align*}
\text{$5$-smooth:} &\quad 1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 16, 18, 20, 24, 25, 27, 30, \ldots \\
\text{not $5$-smooth:} &\quad 7, 11, 13, 14, 17, 19, 21, 22, 23, 26, 28, 29, \ldots
\end{align*}
```
:::

:::{prf:definition} Number of Smooth Numbers
:label: def-n_smooth


We define $\psi(x, B)$ to be the number of $B$-smooth numbers less than or equal to $x$.
:::

- E.g., $\psi(30, 5) = 18$.

+++

:::{prf:definition} Function $L$
:label: def-function_L

We define function $L(x)$, for $x >0$, as
```{math}
L(x) = e^{\sqrt{\log(x) \cdot \log(\log(x))}}.
```
(Remember that $\log(x)$ is the *natural log*, i.e., the log base $e \approx 2.7183$).
:::

:::{prf:theorem}
:label: th-psi_L

For any real number $c$ with $0 < c < 1$ and for "large" values of $x$, we have
```{math}
\psi(x, L(x)^c) \approx x \cdot L(x)^{- \frac{1}{2c} \cdot (1 + s_x)},
```
where $s_x$ approaches $0$ as $x$ gets large.
:::

+++

### Application to Difference of Squares

- Guaranteed non-zero solution: more variables than equations.
  - Equations: $\pi(B)$ (number of primes $\leq B$).
  - Variables: number of $c_i$'s.
- So we need more than $\pi(B)$ $B$-smooth $c_i$'s.

:::{prf:theorem}
:label: th-b_smooth_application

Let $N$ be a large integer and set $B = L(N)^{\frac{1}{\sqrt{2}}}$.  We expect to check about $B^2 = L(N)^{\sqrt{2}}$ random numbers modulo $N$ to find $\pi(B)$ numbers that are $B$-smooth.  Thus, we expect to check $B^2 = L(N)^{\sqrt{2}}$ random numbers of the form $a^2$ reduced modulo $N$ to be able to factor $N$.
:::

+++

### Sizes

:::{table} Sizes of $L(N)$ and $L(N)^{\sqrt{2}}$ compared to $N$.
:align: center
:name: tb-b_smooth_sizes

| $N$        | $L(N)$       | $L(N)^{\sqrt{2}}$ |
|------------|--------------|-------------------|
| $2^{100}$  | $2^{24.73}$  | $2^{34.97}$       |
| $2^{250}$  | $2^{43.12}$  | $2^{60.98}$       |
| $2^{500}$  | $2^{64.95}$  | $2^{91.85}$       |
| $2^{1000}$ | $2^{97.14}$  | $2^{137.38}$      |
| $2^{5000}$ | $2^{242.48}$ | $2^{342.91}$      |
:::

:::{table} Number of digits of $L(N)$ and $L(N)^{\sqrt{2}}$ compared to $N$.
:align: center
:name: tb-b_smooth_sizes_digits

| $\log_{10}(N)$ | $\log_{10}(L(N))$ | $\log_{10}(L(N)^{\sqrt{2}})$ |
|----------------|-------------------|------------------------------|
| $31$           | $8$               | $11$                         |
| $76$           | $13$              | $19$                         |
| $151$          | $20$              | $28$                         |
| $302$          | $30$              | $42$                         |
| $1506$         | $73$              | $104$                        |
:::

- Improvement: take $a_i$'s slightly larger than $\sqrt{N}$ (not random): only about $L(N)$ tries.
- More on *Relation Building* in Chapter 14.

+++

### Checking for $B$-Smoothness in Sage

- Do *not* use `factor`! It works if the number *is* $B$-smooth for small $B$:

```{code-cell} ipython3
a = 2^6 * 7^3 * 11^4 * 13^5 * 23^2
a
```

```{code-cell} ipython3
B = 23
a = 63127307789850304

# test
prime_divisors = [x[0] for x in factor(a)]

if max(prime_divisors) <= B:
    print(f"{a} is {B}-smooth.")
else:
    print(f"{a} is not {B}-smooth.")
```

+++

Or with Sage's `prime_factors`:

```{code-cell} ipython3
B = 23
a = 63127307789850304

# test
if max(prime_factors(a)) <= B:
    print(f"{a} is {B}-smooth.")
else:
    print(f"{a} is not {B}-smooth.")
```

But if it is not, it takes a lot longer than necessary!

```{code-cell} ipython3
%%time

a = 505315045110283216972911558435118337
B = 23

# test
if max(prime_factors(a)) <= B:
    print(f"{a} is {B}-smooth.")
else:
    print(f"{a} is not {B}-smooth.")
```

+++

### Better: `valuation`

- See how many times each prime $\leq B$ divides the number, and check if their product gives the number:

```python
a == prod(p^(valuation(a, p)) for p in primes(B + 1))
```

```{code-cell} ipython3
%%time

a = 505315045110283216972911558435118337
B = 23

# test
if a == prod(p^(valuation(a, p)) for p in primes(B + 1)):
    print(f"{a} is {B}-smooth.")
else:
    print(f"{a} is not {B}-smooth.")
```

- A lot faster: only divisibility by small numbers!

+++

Computer used:

```{code-cell} ipython3
!inxi --system --cpu --memory
```
