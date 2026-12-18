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

(ch-powers)=
# Powers Modulo m

+++

(sec-base)=
## Bases and Binary Numbers

- *Decimal notation* (*base $10$*): ten digits, $0$ to $9$; when we run out, add a digit "in front".
- Using $10^n = 1\underbrace{000\ldots 000}_{\text{$n$ zeros}}$:

```{math}
9{,}217 = 9{,}000 + 200 + 10 + 7 = 9 \cdot 10^3 + 2 \cdot 10^2 + 1 \cdot 10 + 7 \cdot 10^0.
```

- *Counting from the right*, multiply the $k$-th digit by $10^{k-1}$ and add:

```{math}
\begin{align*}
81 &= 8 \cdot 10 + 1 \cdot 10^0, \\
107 &= 1 \cdot 10^2 + 0 \cdot 10 + 7 \cdot 10^0, \\
3{,}445 &= 3 \cdot 10^3 + 4 \cdot 10^2 + 4 \cdot 10 + 5 \cdot 10^0.
\end{align*}
```

+++

### Base $8$

- Only $8$ digits $\{0, 1, \ldots, 7\}$ (e.g., if we had $8$ fingers): $8$ and $9$ *do not exist*.
- Counting: $0, 1, 2, 3, 4, 5, 6, 7, {\color{red} 10}, 11, 12, 13, 14, 15, 16, 17, {\color{red} 20}, 21 \ldots$
- Subscript for the base (*base $8$*, or *octal*): $10_8 = 8$, $11_8 = 9$, $12_8 = 10$, ...
- Same idea with powers of $8$:

```{math}
\begin{align*}
7_8 &= 7 \cdot 8^0 = 7,\\
10_8 &= 1 \cdot 8^1 + 0 \cdot 8^0 = 8, \\
215_8 &= 2 \cdot 8^2 + 1 \cdot 8 + 5 = 141, \\
1{,}046_8 &= 1 \cdot 8^3 + 0 \cdot 8^2 + 4 \cdot 8 + 6 \cdot 8^0  = 550.
\end{align*}
```

+++

### Binary and Hexadecimal

- Computers use [*binary numbers*](https://en.wikipedia.org/wiki/Binary_number) (*base $2$*): digits $0$ and $1$.
- Primitive computers: switches either on ($1$) or off ($0$).

```{figure} ./images/switch.jpg
:alt: switch
:align: center
:width: 200px
:name: switch

Power switch
```

- $5$ switches: from $00000_2$ (all off) to $11111_2 = 31$ (all on). Each digit is a **bit**.
- [*Hexadecimal*](https://en.wikipedia.org/wiki/Hexadecimal) (base $16$): digits $0$--$9$ plus $A = 10$, $B = 11$, $C = 12$, $D = 13$, $E = 14$, $F = 15$:
  ```{math}
  A3D7_{16} = 10 \cdot 16^3 + 3 \cdot 16^2 + 13 \cdot 16 + 7 \cdot 16^0 = 41{,}943.
  ```
  Each hexadecimal digit corresponds to $4$ bits.

+++

### Converting Bases

- Base $b$ $\to$ base $10$: clear. What about the other way?

:::{prf:algorithm} Base Change
:label: al-base


To convert a positive integer $n$ from base $10$ to base $b$, we perform a series of long divisions by $b$: while the quotient $q_i$ is not zero, we do:
```{math}
\begin{align*}
n &= b \cdot q_0 + r_0, \\
q_0 &= b \cdot q_1 + r_1, \\
q_1 &= b \cdot q_2 + r_2, \\
&\;\; \vdots \\
q_{k-1} &= b \cdot q_k + r_k, \\
q_k &= b \cdot 0 + r_{k+1}.
\end{align*}
```
Then, we have that
```{math}
n = r_{k+1} \cdot b^{k+1} + r_k \cdot b^k + \cdots + r_2 \cdot b^2 + r_1 \cdot b + r_0 \cdot b^0,
```
i.e.,
```{math}
n = (r_{k+1}r_k\cdots r_2r_1r_0)_b.
```
:::

:::{note}
The first remainder is the *last* digit!
:::

+++

### Example: $550$ in Base $8$

```{code-cell} ipython3
divmod(550, 8)  # divmod gives the quotient and remainder, in that order
```

- Last digit: $\boxed{6}$. Divide the quotient by $8$:

```{code-cell} ipython3
divmod(68, 8)
```

- Next digit: $\boxed{4}$. Quotient $8 \neq 0$, so continue:

```{code-cell} ipython3
divmod(8, 8)
```

- Next digit: $\boxed{0}$. Quotient $1 \neq 0$:

```{code-cell} ipython3
divmod(1, 8)
```

- Quotient $0$: done. First digit $\boxed{1}$, so $550 = 1{,}046_8$.

+++

### Base Change in Sage

:::{admonition} Homework
:class: note

You will implement this algorithm in your homework.
:::

`.digits` (from right to left, i.e., least significant digit first):

```{code-cell} ipython3
550.digits(base=8)
```

- Bases greater than $10$ give *numbers*, not really digits:

```{code-cell} ipython3
41943.digits(base=16)
```

```{code-cell} ipython3
41943.digits(base=16, digits="0123456789ABCDEF")
```

- Base $2$: also `.bits`:

```{code-cell} ipython3
41943.bits()
```

```{code-cell} ipython3
41943.digits(base=2)
```

(fast_powering)=
## Fast Powering

- Many encryption methods rely on computing **very large powers**: we need efficiency!
- Naive: $g^N$ with $N-1$ products:

```{math}
g^2 = g \cdot g, \quad g^3 = g^2 \cdot g, \quad g^4 = g^3 \cdot g, \quad \ldots, \quad g^N = g^{N-1} \cdot g.
```

+++

:::{prf:algorithm} Fast Powering Algorithm (Successive Squaring)
:label: al-fast_power


To compute $g^N$, where $g$ is in $\mathbb{Z}/m\mathbb{Z}$:

1) Write $N$ in base $2$, i.e.,
   ```{math}
   N = N_0 + N_1 \cdot 2 + N_2 \cdot 2^2 + \cdots + N_r \cdot 2^r
   ```
   with $N_i \in \{0, 1\}$.  (Note that $r = \lfloor \log_2(N) \rfloor$, where $\lfloor x \rfloor$ is just rounding down $x$ to the largest integer less than or equal to $x$, the so-called [*floor function*](https://en.wikipedia.org/wiki/Floor_and_ceiling_functions).)
2) Compute the powers:
    ```{math}
    \begin{align*}
        a_0 &\equiv g && \pmod{m} \\
        a_1 &\equiv a_0^2 \equiv g^2 && \pmod{m} \\
        a_2 &\equiv a_1^2 \equiv g^{2^2} &&\pmod{m} \\
        a_3 &\equiv a_2^2 \equiv g^ {2^3} &&\pmod{m} \\
       &\;\;\vdots \\
       a_r &\equiv a_{r-1}^2 \equiv g^{2^r} &&\pmod{m}
       \end{align*}
    ```
   *reducing modulo $m$ at every step!*  (Note that this gives a total of $r$ products, one for each squaring.)
3) Now, using properties of powers, we have
```{math}
\begin{align*}
    g^N &= g^{N_0 + N_1 \cdot 2 + N_2 \cdot 2^2 + \cdots + N_r \cdot 2^r} \\
    &= g^{N_0} \cdot (g^2)^{N_1} \cdot (g^{2^2})^{N_2} \cdots (g^{2^r})^{N_r} \\
    &= a_0^{N_0} \cdot a_1^{N_1} \cdot a_2^{N_2} \cdots a_r^{N_r}.
   \end{align*}
```

Note that the powers of $N_i$ do not require extra products, since if $N_i$ is $0$, the factor $a_i^{N_i} = 1$ and can be simply skipped, and if $N_i=1$, then $a_i^{N_i} = a_i$.  Hence, this last step requires *at most* another $r$ products.
:::

+++

### How Fast?

- At most $2 r = 2 \cdot \lfloor \log_2(N) \rfloor$ products.

```{warning}
Compute $g^{{2^k}}$ by **squaring** the previous $g^{2^{k-1}}$, *not* directly as `g^(2^k)`.
```

```{code-cell} ipython3
N = 10^6
2 * floor(log(N, base=2))
```

- For $N = 10^6$: from $999{,}999$ products to only $38$!

+++

### Example

```{prf:example}
Compute $11^{156}$ in $\mathbb{Z}/1237\mathbb{Z}$.
```

```{code-cell} ipython3
digits_base_2 = 156.digits(base=2)
digits_base_2
```

```{code-cell} ipython3
len(digits_base_2)
```

- `res`: the result (start at $1$); `a`: successive squares (start at $g$).
- Use `Mod(11, 1237)` so each squaring is automatically reduced modulo $1237$.

```{code-cell} ipython3
res = 1
a = Mod(11, 1237)
```

- At each binary digit:
  - digit $1$: replace `res` by `res * a`; digit $0$: leave `res` alone;
  - then replace `a` by `a^2`.

```{code-cell} ipython3
digits_base_2[0]
```

```{code-cell} ipython3
a ^= 2  # same as a = a^2
```

```{code-cell} ipython3
digits_base_2[1]
```

```{code-cell} ipython3
a ^= 2  # same as a = a^2
```

```{code-cell} ipython3
digits_base_2[2]
```

```{code-cell} ipython3
res *= a  # same as res = res * a
a ^= 2
```

```{code-cell} ipython3
digits_base_2[3]
```

```{code-cell} ipython3
res *= a
a ^= 2
```

```{code-cell} ipython3
digits_base_2[4]
```

```{code-cell} ipython3
res *= a
a ^= 2
```

```{code-cell} ipython3
digits_base_2[5]
```

```{code-cell} ipython3
a ^= 2
```

```{code-cell} ipython3
digits_base_2[6]
```

```{code-cell} ipython3
a ^= 2
```

```{code-cell} ipython3
digits_base_2[7]
```

Last digit: no need to square, only update `res`:

```{code-cell} ipython3
res *= a
```

```{code-cell} ipython3
res
```

```{code-cell} ipython3
Mod(11, 1237)^156
```

- Only $11$ products (instead of $155$), and numbers kept small by reducing at each step!

:::{admonition} Homework
:class: note

You will implement this algorithm in your homework (use a loop and some if clauses).
:::

+++

## Negative Powers

- In general, no "natural" negative powers in $\mathbb{Z}/m\mathbb{Z}$.
- But if $a$ is a **unit**, for $k$ a positive integer:

```{math}
a^0 = 1 \qquad \text{and} \qquad a^{-k} = \underbrace{a^{-1} \cdot a^{-1} \cdots a^{-1}}_{\text{$k$ factors of $a^{-1}$}}.
```

- The usual properties of powers still hold with zero or negative exponents.

+++

## The Euler $\varphi$-Function

:::{prf:definition} (Number of Elements of a Set)
:label: def-number_elements

If $S$ is a finite set, we denote by $|S|$ the *number of elements* of $S$.  If $S$ is infinite, we write $|S| = \infty$.
:::

An important [arithmetic function](https://en.wikipedia.org/wiki/Arithmetic_function):

:::{prf:definition} The Euler $\varphi$-Function
:label: def-euler_phi

Given a positive integer $m$, we define $\varphi(m)$ as $|(\mathbb{Z}/m\mathbb{Z})^{\times}|$, i.e., the number of elements of $(\mathbb{Z}/m\mathbb{Z})^{\times}$, in other words
```{math}
\varphi(m) = |\{a \in \{1, 2, \ldots, m-1\} \; : \; \gcd(a, m) = 1 \}|.
```
We also define $\varphi(1)$ as $1$.  This function is called the *Euler $\varphi$-function*.
:::

+++

:::{prf:example}
:nonumber:

1) Since $(\mathbb{Z}/5\mathbb{Z})^{\times} = \{1, 2, 3, 4\}$, then $\varphi(5) = 4$.
2) Since $(\mathbb{Z}/24\mathbb{Z})^{\times} = \{1, 5, 7, 11, 13, 17, 19, 23\}$, then $\varphi(24) = 8$.
:::

:::{note}
If $p$ is prime, then $\varphi(p) = p-1$.
:::

- Important for the RSA Cryptosystem (Chapter 10).
- Checking each integer for $\gcd(a, m) = 1$ is slow for large $m$. Another way?

+++

### Computing $\varphi(m)$

:::{prf:theorem} Formula for $\varphi(m)$
:label: th-phi_comp


Let $m$ be a positive integer greater than one and
```{math}
m = p_1^{e_1} \cdot p_2^{e_2} \cdots p_k^{e_k}
```
be its prime decomposition.  Then
```{math}
\varphi(m) = \left( (p_1 - 1) \cdot p_1^{e_1 -1} \right) \cdot \left((p_2 - 1) \cdot p_2^{e_2 - 1}\right) \cdots \left((p_k - 1) \cdot p_k^{e_k - 1}\right).
```
:::

:::{prf:example}
:nonumber:

1) Since $5$ is prime, then $\varphi(5) = (5 - 1) \cdot 5^{1-1}  = 4$.
2) More generally, for any prime $p$ we have that $\varphi(p) = p-1$.
3) Since $24 = 2^3 \cdot 3$, we have $\varphi(24) = \left( (2-1) \cdot 2^{3-1} \right) \cdot \left( (3-1) \cdot 3^{1-1} \right) = 4 \cdot 2 = 8$.
:::

+++

Check against Sage's `euler_phi`:

```{code-cell} ipython3
def euler_phi_from_fact(m):
    """
    Given a positive integer m, returns the Euler phi-function of m by
    using the prime factorization of m.

    INPUT:
    m: positive integer.

    OUTPUT:
    The Euler phi-function at m (a positive integer).
    """
    return prod((p - 1) * p^(e - 1) for p, e in factor(m))
```

```{code-cell} ipython3
number_tries = 100
max_number = 10^5

for _ in range(number_tries):
    m = randint(2, max_number + 1)
    if euler_phi(m) != euler_phi_from_fact(m):
        print(f"Failed for {m = }.")
        break
else:
    print("It seems to work!")
```

- Problem: **factoring** can be slow for very large $m$ with only large prime factors!

+++

## Reducing Powers

- We cannot reduce *exponents* modulo $m$: in $\mathbb{Z}/4\mathbb{Z}$, $4 = 0$, but $2^0 = 1 \neq 0 = 2^4$.
- The exponent is in $\mathbb{Z}$, not in $\mathbb{Z}/4\mathbb{Z}$. But:

:::{prf:proposition} Reducing Powers
:label: pr-power_eq_1

Let $a$ be in $\mathbb{Z}/m\mathbb{Z}$ and suppose that $k$ is a *positive* integer such that $a^k = 1$.  Then, if $r \equiv s \pmod{k}$ (so, modulo $k$, *and not $m$*!), then $a^r = a^s$.  Therefore, we can reduce exponents modulo $k$ (and not $m$).
:::

**Why:** $s = r + nk$, so

```{math}
a^s = a^{r + nk} = a^r \cdot a^{nk} = a^r \cdot (a^k)^n = a^r \cdot 1^n = a^r.
```

+++

### Example

In $\mathbb{Z}/7\mathbb{Z}$, $3^6 = 1$:

```{code-cell} ipython3
Mod(3, 7)^6
```

So we can reduce exponents modulo $6$ (not $7$!):

```{code-cell} ipython3
number_tries = 1000
max_exp = 3000

for _ in range(number_tries):
    r = randint(7, max_exp)
    s = r % 6  # residue modulo 6
    if Mod(3, 7)^r != Mod(3, 7)^s:
        print(f"Failed for {r = } and {s = }.")
        break
else:
    print("It seems to work!")
```

### Euler's Theorem

- If $a^k = 1$, then $a \cdot a^{k-1} = 1$, so $a$ must be a **unit**.
- For a unit $a$, how do we find such $k$? Does it exist?

:::{prf:theorem} Euler's Theorem
:label: th-euler


Let $a$ be a unit in $\mathbb{Z}/m\mathbb{Z}$ (i.e., $\gcd(a, m) = 1$).  Then $a^{\varphi(m)} = 1$ in $\mathbb{Z}/m\mathbb{Z}$ (i.e., $a^{\varphi(m)} \equiv 1 \pmod{m}$).  (Here $\varphi$ is the Euler $\varphi$ function.)
:::

- (Proof not terribly difficult; we test it instead.)

```{code-cell} ipython3
number_tries = 1000
max_m = 3000

for _ in range(number_tries):
    m = randint(4, max_m)
    while True:
        a = randint(2, m  - 1)
        if gcd(a, m) == 1:
            break
    if Mod(a, m)^euler_phi(m) != Mod(1, m):
        print(f"Failed for {m = } and {a = }.")
        break
else:
    print("It seems to work!")
```

### Fermat's Little Theorem

The case of a **prime** modulus:

:::{prf:theorem} Fermat's Little Theorem
:label: th-flt


If $p$ is prime and $p \nmid a$, then $a^{p-1} = 1$ in $\mathbb{Z}/p\mathbb{Z}$ (i.e., $a^{p-1} \equiv 1 \pmod{p}$).
:::

- Follows from Euler's Theorem: $\varphi(p) = p-1$, and $\gcd(a, p) = 1 \Leftrightarrow p \nmid a$.

+++

### Example

:::{prf:example}
:nonumber:

What is the remainder of $100324^{657483384}$ when divided by $15$?
:::

```{code-cell} ipython3
100324 % 15
```

- $100324^{657483384} \equiv 4^{657483384} \pmod{15}$, and $\gcd(4, 15) = 1$.
- $\varphi(15) = \varphi(3 \cdot 5) = 2 \cdot 4 = 8$: by {prf:ref}`Euler's Theorem <th-euler>` and {prf:ref}`pr-power_eq_1`, reduce the exponent modulo $8$:

```{code-cell} ipython3
657483384 % 8
```

```{math}
100324^{657483384} \equiv 4^0 = 1 \pmod{15}.
```

```{code-cell} ipython3
Mod(100324, 15)^657483384
```

```{important}
`Mod(100324, 15)^657483384`, *not* `Mod(100324^657483384, 15)` (much less efficient, maybe too large even for computers).
```

+++

## Order of Units

- $a^{\varphi(m)} = 1$ always, but $\varphi(m)$ might not be the *smallest* such power.
- In $\mathbb{Z}/7\mathbb{Z}$: $\varphi(7) = 6$ and $6^6 = 1$, but also $6^2 = 36 = 1$.

:::{prf:definition} Order of an Element
:label: def-ord


If $a$ is a unit of $\mathbb{Z}/m\mathbb{Z}$, then the *order of $a$*, usually denoted by $|a|$, is the smallest positive power $k$ such that $a^k = 1$.
:::

- By Euler's Theorem, $|a| \leq \varphi(m)$.

:::{caution}
Three meanings of $| \cdot |$:

1) $x$ real: *absolute value*;
2) $S$ a set: *number of elements*;
3) $a \in (\mathbb{Z}/m\mathbb{Z})^{\times}$: the *order* of $a$.
:::

+++

:::{prf:proposition}
:label: pr-power_one

Let $a$ be a unit of $\mathbb{Z}/m\mathbb{Z}$. If $a^k = 1$, for some integer $k$, then $|a| \mid k$.  In particular, we always have that $|a| \mid \varphi(m)$.
:::

:::{prf:proof}
This is not too hard to see: suppose that $a^k = 1$ and let's denote $n = |a|$.  We can perform the long division of $k$ by $n$: $k = qn + r$, for integers $q$ and $r$, with $r \in \{0, 1, 2, \ldots, (n-1)\}$.  Then,
```{math}
1 = a^k = a^{nq + r} = a^{nq} \cdot a^r = (a^n)^q \cdot a^r = 1^q \cdot a^r = a^r.
```
Therefore $r$ is a power smaller than $n=|a|$ that gives $1$.  But since, by definition of order $n$ is the smallest *positive* power that gives $1$, we must have that $r=0$ (remember $0$ is neither positive, nor negative!), i.e., $n \mid k$.
:::

+++

### Computing Orders

:::{admonition} Homework
:class: note

In your homework you will write a function that computes the order of a unit of $\mathbb{Z}/m\mathbb{Z}$. "Brute force": test $a^1$, $a^2$, $a^3$, ... until we get $1$.
:::

Order of $3$ in $\mathbb{Z}/11\mathbb{Z}$:

```{code-cell} ipython3
Mod(3, 11)^2, Mod(3, 11)^3, Mod(3, 11)^4, Mod(3, 11)^5
```

- So $|3| = 5$ in $\mathbb{Z}/11\mathbb{Z}$.
- Alternative: only test **divisors** of $\varphi(m)$ (here $\{1, 2, 5, 10\}$), using `divisors`. Better for most numbers, but $\varphi(m)$ can be hard to compute.

+++

Sage: `.multiplicative_order()`:

```{code-cell} ipython3
Mod(3, 11).multiplicative_order()
```

:::{caution}
`.order()` is *not* what we want (it is an *additive* order)!
:::

```{code-cell} ipython3
Mod(3, 11).order()
```

### Orders of Powers

- Useful, in particular, for {prf:ref}`primitive roots <def-prim>`.

:::{prf:proposition} Order of a Power
:label: pr-order_power


Let $a \in (\mathbb{Z}/m\mathbb{Z})^{\times}$ with $|a| = n$.  Then, we have that
```{math}
|a^k| = \frac{n}{\gcd(n, k)}.
```
:::

Partial proof: with $d = \gcd(n, k)$, both $n/d$ and $k/d$ are integers, and

```{math}
(a^k)^{n/d} = a^{n \cdot k/d} = (a^n)^{k/d} = 1^{k/d} = 1.
```

- By {prf:ref}`pr-power_one`, $|a^k|$ *divides* $n/d$.
- Still need: $n/d$ is the *smallest* such power (not too hard; we test instead).

```{code-cell} ipython3
# bounds for the modulus
min_m = 30
max_m = 10^6

# number of tests
number_tries = 10^4

for _ in range(number_tries):
    # find random m
    m = randint(min_m, max_m)

    # find random *unit* a
    a = randint(2, m - 1)
    while gcd(a, m) != 1:
        # if not unit, try again!
        a = randint(2, m - 1)

    n = Mod(a, m).multiplicative_order()
    k = randint(1, euler_phi(m) - 1)
    d = gcd(n, k)

    # check!
    if (Mod(a, m)^k).multiplicative_order() != n // d:
        print(f"Fails for {m = }, {a = }, and {k = }.")
        break
else:
    print("It seems to work!")
```

(successive_powers)=
### Computing Successive Powers

- When computing successive powers $3^0, 3^1, 3^2, \ldots, 3^{100{,}000}$, use **single products**, not powers!

```{code-cell} ipython3
%%time
max_power = 10**5
base = 3

for i in range(max_power + 1):
    x = base ** i
```

- Each `base ** i` involves several multiplications. Much better:

```{code-cell} ipython3
%%time
max_power = 10**5
base = 3

x = 1
for i in range(max_power):
    x *= base
```

:::{important}
Remember this in your homework (and future code!): it makes a considerable difference in performance!
:::

```{code-cell} ipython3
!inxi --system --cpu --memory
```

:::{note} Side Note
With `base = 2`, the first code is slightly faster in Sage (it uses fast binary operations). In pure *Python*, the second is still a lot faster.
:::

+++

## Primitive Roots

Recall: $(\mathbb{Z}/m\mathbb{Z})^{\times} = \{a \in \mathbb{Z}/m\mathbb{Z} \; : \; \gcd(a, m) = 1\}$. For **prime** moduli:

:::{prf:theorem} Primitive Root Theorem
:label: th-prim_root


Let $p$ be a prime.  (Remember then that $\mathbb{F}_p$ is just another way to write $\mathbb{Z}/p\mathbb{Z}$.  Remember also that, for a composite $m$, $\mathbb{F}_m$ does *not* mean $\mathbb{Z}/m\mathbb{Z}$!)  Then, there is an element $g \in \mathbb{F}_p^{\times}$ such that every element of $\mathbb{F}_p^{\times}$ is a power of $g$.  In other words:
```{math}
\mathbb{F}_p^{\times} = \{1, g, g^2, g^3, \ldots, g^{p-2}\}.
```
:::

:::{prf:definition} Primitive Root
:label: def-prim


A $g$ as above is called a *primitive root* of $\mathbb{F}_p$ or a *generator* of $\mathbb{F}_p^{\times}$.
:::

:::{note}
$g$ is a primitive root $\Leftrightarrow$ $|g| = p-1$. So: look for elements of order $p-1$.
:::

+++

### Examples

Not unique! Primitive roots of $\mathbb{F}_{11}$:

```{code-cell} ipython3
for i in xsrange(1, 11):
    if Mod(i, 11).multiplicative_order() == 10:
        print(f"{i} is a primitive root (modulo 11).")
```

Their powers give all of $\mathbb{F}_{11}^{\times} = \{1, 2, \ldots, 10\}$:

```{code-cell} ipython3
for i in [2, 6, 7, 8]:
    powers = sorted(Mod(i, 11)^x for x in range(10))
    print(f"{i}: {powers}")
```

- The modulus **must be prime**: composite moduli may have no primitive root.
- $\mathbb{Z}/8\mathbb{Z}$: $\varphi(8) = (2-1) \cdot 2^2 = 4$, $(\mathbb{Z}/8\mathbb{Z})^{\times} = \{1, 3, 5, 7\}$, but:

```{code-cell} ipython3
for i in [1, 3, 5, 7]:
    print(f"Order of {i} is {Mod(i, 8).multiplicative_order()}")
```

- No element of order $4$!
