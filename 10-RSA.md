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

# The RSA Cryptosystem

+++

## Euler's Formula

Review from Chapter 5 (Powers):

:::{prf:definition} The Euler $\varphi$-Function
:label: def-euler_phi-2

Given a positive integer $m$, we defined $\varphi(m)$ as $|(\mathbb{Z}/m\mathbb{Z})^{\times}|$, i.e., the number of elements of $(\mathbb{Z}/m\mathbb{Z})^{\times}$, in other words
```{math}
\varphi(m) = |\{a \in \{1, 2, \ldots, m-1\} \; : \; \gcd(a, m) = 1 \}|.
```

We also define $\varphi(1)$ as $1$.  This function is called the *Euler $\varphi$ function*.
:::

- ($|S|$ = number of elements of the set $S$.)

:::{prf:theorem} Formula for $\varphi(m)$
:label: th-phi_comp-2


Let $m$ be a positive integer greater than one and
```{math}
m = p_1^{e_1} \cdot p_2^{e_2} \cdots p_k^{e_k}
```
be its prime decomposition.  Then
```{math}
\varphi(m) = \left( (p_1 - 1) \cdot p_1^{e_1 -1} \right) \cdot \left((p_2 - 1) \cdot p_2^{e_2 - 1}\right) \cdots \left((p_k - 1) \cdot p_k^{e_k - 1}\right).
```
:::

+++

:::{prf:theorem} Euler's Theorem
:label: th-euler-2


Let $a$ be a unit in $\mathbb{Z}/m\mathbb{Z}$ (i.e., $\gcd(a, m) = 1$).  Then $a^{\varphi(m)} = 1$ in $\mathbb{Z}/m\mathbb{Z}$ (i.e., $a^{\varphi(m)} \equiv 1 \pmod{m}$).
:::

:::{prf:proposition} Reducing Powers
:label: pr-power_eq_1-2


Let $a$ be in $\mathbb{Z}/m\mathbb{Z}$ and suppose that $k$ is a *positive* integer such that $a^k = 1$.  Then, if $r \equiv s \pmod{k}$ (so, modulo $k$, *and not $m$*!), then $a^r = a^s$.  Therefore, we can reduce exponents modulo $k$ (and not $m$).
:::

+++

### Modulus $N = pq$

- In this chapter: $N = pq$, $p \neq q$ (*very* large) primes, so $\varphi(N)=(p-1)(q-1)$.
- {prf:ref}`Euler's Theorem <th-euler-2>`: $\gcd(a, N) = 1 \Rightarrow a^{(p-1)(q-1)} = 1$. But we can do better:

:::{prf:theorem} Euler's Formula
:label: th-order_pq


Let $p$ and $q$ be distinct primes, $N = pq$, and $g = \gcd((p-1), (q-1))$, and $a \in (\mathbb{Z}/N\mathbb{Z})^{\times}$.  Then, $a^{(p-1)(q-1)/g} = 1$ (in $\mathbb{Z}/N\mathbb{Z}$).  In particular, if both $p$ and $q$ are odd, we have that $a^{(p-1)(q-1)/2} = 1$.
:::

:::{note}
Note how we could reduce the power necessary to obtain $1$ from $(p-1)(q-1)$ to $(p-1)(q-1)/g$.
:::

+++

:::{prf:proof}

Since $\gcd(a, pq) = 1$ (as $a$ is a unit in $\mathbb{Z}/N\mathbb{Z}$), we have that $\gcd(a, p) = \gcd(a, q) = 1$, so $a$ (as an integer) is also a unit in $\mathbb{Z}/p\mathbb{Z}$ and $\mathbb{Z}/q\mathbb{Z}$.  Then, by {prf:ref}`Euler's Theorem <th-euler-2>`, and noting that $(p-1)/g$ and $(q-1)/g$ are both *integers*, we have that
```{math}
\begin{align*}
a^{(p-1)(q-1)/g} & = \left( a^{p-1} \right)^{(q-1)/g} \equiv 1^{(q-1)/g} = 1 \pmod{p} \qquad \Longrightarrow \qquad &p \mid a^{(p-1)(q-1)/g} - 1, \\[1.7ex]
a^{(p-1)(q-1)/g} & = \left( a^{q-1} \right)^{(p-1)/g} \equiv 1^{(p-1)/g} = 1 \pmod{q} \qquad \Longrightarrow \qquad &q \mid a^{(p-1)(q-1)/g} - 1.
\end{align*}
```

Since $\gcd(p, q) = 1$, this means that $pq \mid a^{(p-1)(q-1)/g} - 1$, i.e., $a^{(p-1)(q-1)/g} = 1$ in $\mathbb{Z}/N\mathbb{Z}$.

Note that if $p$ and $q$ are odd, then $p-1$ and $q-1$ are even and hence $2 \mid \gcd(p - 1, q - 1) = g$.  Thus, $g/2$ is an integer and hence, in $\mathbb{Z}/N\mathbb{Z}$ we have
```{math}
 a^{(p-1)(q-1)/2} = a^{(p-1)(q-1)(g/2)/g} = \left( a^{(p-1)(q-1)/g} \right)^{g/2} = 1^{g/2} = 1.
```
:::

+++

## Roots Modulo $N = pq$

- ElGamal: security based on the discrete log problem.
- Next cryptosystem: security based on the difficulty of taking **roots modulo $N = pq$**.

:::{admonition} Question
:class: note

Given two distinct large primes $p$ and $q$, $N = pq$, $c \in \mathbb{Z}/N\mathbb{Z}$, and a positive integer $e$, how can we find $x$ such that $x^e = c$ (in $\mathbb{Z}/N\mathbb{Z}$), i.e., find the $e$-th root of $c$ (in $\mathbb{Z}/N\mathbb{Z}$)?
:::

+++

### Prime Modulus First

:::{prf:proposition} Roots in $\mathbb{Z}/p\mathbb{Z}$
:label: prop-root_mod_p


Let $p$ be prime, $c \in \mathbb{Z}/p\mathbb{Z}$, and $e$ a positive integer with $\gcd(e, p-1) = 1$.  Then, let $d$ be the inverse of $e$ modulo $p-1$ (i.e., $ed \equiv 1 \pmod{p-1}$).  Then, in $\mathbb{Z}/p\mathbb{Z}$, we have that
```{math}
x^e = c \quad \text{if and only if} \quad x = c^d.
```
(So, $c^d$ is the *only* $e$-th root of $c$ in $\mathbb{Z}/p\mathbb{Z}$.)
:::

:::{prf:proof}

First, note that since the modulus is prime, we have that $x=0$ if and only if *any positive power* of $x$ is zero. (This follows from Euclid's Lemma, Chapter 3.)  So, if $c=0$, then $x^e=0$ if and only if $x=0$, and $x=0$ if and only if $x = 0 = c^d$.

So, assume that $x \neq 0$ (in $\mathbb{Z}/p\mathbb{Z}$), i.e., $x \in (\mathbb{Z}/p\mathbb{Z})^{\times}$.  Since $\varphi(p) = p-1$, by {prf:ref}`{name} <th-euler-2>` we have that $x^{p-1} = 1$.  Since $(p-1) \mid (de - 1)$, we have that $x^{de-1} = 1$, i.e., $x^{de} = x$.  Since $c = x^e \neq 0$ is also a unit, the same argument tells us that $c^{de} = c$.

So, if $x^e = c$, then raising both sides to the $d$-th power, we have that
```{math}
x = x^{de} = c^d.
```

And if $x=c^d$, then raising both sides to the $e$-th power, we have that
```{math}
x^e = c^{de} = c.
```
:::

+++

### Modulus $N = pq$

:::{prf:proposition} Roots in $\mathbb{Z}/pq\mathbb{Z}$
:label: prop-root_mod_pq


Let $p$ and $q$ be distinct primes, $N=pq$, $c \in \mathbb{Z}/N\mathbb{Z}$, and $e$ a positive integer with $\gcd(e, \varphi(N)) = 1$.  Then, let $d$ be the inverse of $e$ modulo $\varphi(N)$ (i.e., $ed \equiv 1 \pmod{\varphi(N)}$).  Then
```{math}
x^e = c \quad \text{if and only if} \quad x = c^d.
```
(So, $c^d$ is the *only* $e$-th root of $c$ in $\mathbb{Z}/N\mathbb{Z}$.)
:::

:::{prf:proof}

First note that since $\gcd(e, \varphi(N)) = \gcd(e, (p-1)(q-1)) = 1$, then $\gcd(e, (p-1)) = \gcd(e, (q-1)) = 1$.  Also, since $ed \equiv 1 \pmod{(p-1)(q-1)}$, then $ed \equiv 1 \pmod{p-1}$ and $ed \equiv 1 \pmod{q-1}$.

So, if $x^e = c$ (in $\mathbb{Z}/N\mathbb{Z}$), by {prf:ref}`prop-root_mod_p`, we have
```{math}
\begin{align*}
x^e \equiv c \pmod{pq} \quad &\Longrightarrow \quad x^e \equiv c \pmod{p} \quad &\Longrightarrow \quad x \equiv c^d \pmod{p}, \\
x^e \equiv c \pmod{pq} \quad &\Longrightarrow \quad x^e \equiv c \pmod{q} \quad &\Longrightarrow \quad x \equiv c^d \pmod{q}, \\
\end{align*}
```
which together, since $\gcd(p, q) = 1$, tell us that $x \equiv c^d \pmod{N}$ (as $N=pq$), i.e., $x = c^d$ in $\mathbb{Z}/N\mathbb{Z}$.

The converse can be proved in a similar manner, again using {prf:ref}`prop-root_mod_p`.
:::

+++

### A Faster Way

:::{prf:proposition}
:label: pr-root

Let $p$ and $q$ be distinct primes, $N = pq$, $g = \gcd(p-1, q-1)$, $e$ a positive integer, and $d$ an inverse of $e$ modulo $(p-1)(q-1)/g$.  Then, for all $c \in \mathbb{Z}/N\mathbb{Z}$, we have that $x = c^d$ is such that $x^e = c$, i.e., $c^d$ is an $e$-th root of $c$ in $\mathbb{Z}/N\mathbb{Z}$.
:::

:::{important}

This means that when finding $d$ to find the $e$-th root of $c$ (as in {prf:ref}`prop-root_mod_pq`), we can find an inverse in modulo $(p-1)(q-1)/g$ instead of modulo $(p-1)(q-1)$, which is likely faster (if $g>1$) and likely yields a smaller decryption exponent.
:::

:::{prf:proof}

By {prf:ref}`th-order_pq`, if $c$ is a unit, then we have that $c^{(p-1)(q-1)/g} = 1$, so by {prf:ref}`pr-power_eq_1-2`, we have that $c^{ed} = c^1 = c$.  If $c$ is not a unit, i.e., if $c$ is a multiple of $p$ or of $q$, then an argument similar to the one in the proof of {prf:ref}`prop-root_mod_pq`, where we look at congruences modulo $p$ and $q$ separately, gives the result.  Hence, if $x = c^d$, then $x^e = c^{de} = c$.
:::

- **Bottom line:** to solve $x^e = c$, invert $e$ modulo $\varphi(N)$ (or $(p-1)(q-1)/g$). So we need $\varphi(N)$!

+++

## How to compute $\varphi(N)$?

:::{admonition} Question
:class: important

How can we find $\varphi(N)$ from $N = pq$, i.e., how can we either compute $\varphi(N)$ directly or factor $N$?  How hard is it to solve either problem?
:::

- **The two problems are equivalent:**
  - Know $p$, $q$ $\Rightarrow$ $\varphi(N) = (p-1)(q-1)$ ({prf:ref}`the formula <th-phi_comp-2>`).
  - Know $\varphi(N)$ $\Rightarrow$ $\varphi(N) = N - p - q + 1$, so $p+q = N - \varphi(N) + 1$. With $p+q$ and $pq = N$:
```{math}
(x - p)(x - q) = x^2 -(p+q)x + pq = x^2 - (N - \varphi(N) + 1)x + N.
```
  - The roots (e.g., [quadratic formula](https://en.wikipedia.org/wiki/Quadratic_formula)) are $p$ and $q$!

+++

### Example

$N = 28{,}651{,}547 = pq$ and $\varphi(N) = 28{,}640{,}496$:
```{math}
x^2 - (N - \varphi(N) + 1)x + N = x^2 - (28{,}651{,}547 - 28{,}640{,}496 + 1 )x + 28{,}651{,}547 = x^2 - 11{,}052 x +  28{,}651{,}547= 0.
```

```{code-cell} ipython3
solve(x^2 - 11052*x + 28651547 == 0, x)
```

```{code-cell} ipython3
is_prime(4153) and is_prime(6899) and 4153 * 6899 == 28651547
```

+++

(sec-rsa)=
## The RSA Cryptosystem

- 1977: [Ron Rivest](https://en.wikipedia.org/wiki/Ron_Rivest), [Adi Shamir](https://en.wikipedia.org/wiki/Adi_Shamir), and [Leonard Adleman](https://en.wikipedia.org/wiki/Leonard_Adleman): the [RSA Cryptosystem](https://en.wikipedia.org/wiki/RSA_cryptosystem).
- First publicly available public-key cryptosystem (before ElGamal's).
- An equivalent system was developed secretly in 1973 at GCHQ (British intelligence) by Clifford Cocks; declassified in 1997.
- Security: difficulty of taking $e$-th roots in $\mathbb{Z}/N\mathbb{Z}$, i.e., of factoring $N$.

+++

### The Protocol

**The RSA Cryptosystem:** In order for Bob (or anyone else) to send encrypted messages to Alice:

1) **Set up:**
    1) Alice chooses two large primes $p$ and $q$, to be *kept secret*, and computes $N = pq$.
    2) Alice chooses an *encryption exponent* $e$ between $2$ and $(p-1)(q-1) - 1$, with $\gcd(e, (p-1)(q-1)) = 1$.
    3) Alice uses the Extended Euclidean Algorithm to compute an inverse $d$ of $e$ modulo $(p-1)(q-1)$, i.e., she finds $d$ such that $de \equiv 1 \pmod{(p-1)(q-1)}$.  This $d$ is the *decryption exponent* and is kept secret.
    4) Alice *publishes* $N$ and $e$.
2) **Encryption:** To send a message $m$ (a number in $\{2, 3, \ldots, N-1\}$) to Alice, Bob computes $c=m^e$ in $\mathbb{Z}/N\mathbb{Z}$, and sends $c$ to Alice.
3) **Decryption:**  Alice decodes the encrypted message $c$ by computing $c^d$ in $\mathbb{Z}/N\mathbb{Z}$.

Decryption works by {prf:ref}`pr-root` (for *all* $m$, not only units):
```{math}
c^d = \left( m^e \right) ^d = m^{de} = m \quad \text{(in $\mathbb{Z}/N\mathbb{Z}$).}
```

+++

### Choosing the Parameters

:::{warning}

As we will see later (Chapter 12), it is crucial to choose the primes $p$ and $q$ such that both $p-1$ and $q-1$ have large prime factors!
:::

- Current recommendation: each prime with at least $1024$ bits ($\geq 2^{1023}$), so $N$ has $2048$ bits. Extra security: double it.

:::{note}

1) Unlike ElGamal's cryptosystem, one cannot use someone else's setup, as $p$ and $q$ must be kept secret.
2) Encrypting and decrypting are done by computing powers in $\mathbb{Z}/N\mathbb{Z}$, so Fast Powering (Chapter 5) comes in handy!
3) It is important to have fast encryption, so using a small $e$ helps.  Of course we cannot use $e=1$ and $2$ is not relatively prime to $(p-1)(q-1)$, so it is also out.  So, one could use $e=3$, if it is relatively prime to $(p-1)(q-1)$.  This *seems* to be safe, but there are some concerns.  An option is to use $e = 2^{16} + 1$ (a prime!), if it is relatively prime to $(p-1)(q-1)$, as computing $m^e$ then takes only $17$ products ($16$ squarings and one multiplication)!
4) One should be careful once $d$ is found, that it is not too small.  We need $d > \sqrt[4]{N}$.  If that is not the case, one should choose another $e$ or $p$ and $q$.
5) Although we only know how to compute roots in $\mathbb{Z}/N\mathbb{Z}$ if we know how to factor $N$, it is possible that there might be a yet unknown, novel way without it.  Therefore, strictly speaking, the security of the RSA relies on the difficulty of computing roots in $\mathbb{Z}/N\mathbb{Z}$ (quickly enough), and not (necessarily) on the difficulty of factoring $N$.
:::

+++

:::{admonition} Homework
:class: note

In your homework you will write functions to generate keys, and to encrypt and decrypt messages with the RSA cryptosystem.
:::

:::{note}

The RSA is still currently used, but has been mostly superseded by elliptic curve cryptography (Chapter 16), which we will discuss later.
:::

+++

## Example

Alice's primes and modulus:

```{code-cell} ipython3
p, q = 7853847607, 3654374677
N = p * q
N
```

```{code-cell} ipython3
is_prime(p) and is_prime(q)
```

```{code-cell} ipython3
phiN = (p - 1) * (q - 1)
phiN
```

Encryption exponent $e = 2^{16} + 1$, if relatively prime to $\varphi(N)$:

```{code-cell} ipython3
e = 2^16 + 1
gcd(e, phiN)
```

+++

Decryption exponent:

```{code-cell} ipython3
d = ZZ(Mod(e, phiN)^(-1))
d
```

Or, alternatively:

```{code-cell} ipython3
g = gcd(p - 1, q - 1)
d = ZZ(Mod(e, phiN // g)^(-1))
d
```

- Alice publishes $N$ and $e$; keeps $p$, $q$, $d$ secret.

+++

Bob's message:

```{code-cell} ipython3
m = Mod(1001001, N)
```

Bob encrypts and sends:

```{code-cell} ipython3
encrypted_message = m^e
encrypted_message
```

Alice decrypts:

```{code-cell} ipython3
encrypted_message^d
```

Success!

+++

## Implementation and Security Issues

### Quantum Computers

- RSA is **not** [quantum-safe](https://en.wikipedia.org/wiki/Post-quantum_cryptography) (Chapter 1): [Shor's algorithm](https://en.wikipedia.org/wiki/Shor%27s_algorithm) factors large numbers quickly on a quantum computer.

### "Guessing"

- RSA is *deterministic*: same message $\Rightarrow$ same encrypted message.
- Eve can test a guess: encrypt it and compare with the intercepted message.
- Fix: add random "padding", e.g., [optimal asymmetric encryption padding (OAEP)](https://en.wikipedia.org/wiki/Optimal_asymmetric_encryption_padding).

+++

### Oracle

- Eve asks Alice to prove she is "Alice": decrypt a "random" message and send it back. Alice is then an *oracle*.
- Alice refuses anything that looks non-random or suspicious... but:
- Eve intercepts $c = m^e$ (Bob to Alice), picks $k \in (\mathbb{Z}/N\mathbb{Z})^{\times}$, $k \neq 1$, sends $c' = k^e c$. Alice computes
```{math}
(c')^d = (k^e c)^d = (k^e m^e)^d = (km)^{ed} = km.
```
- $km$ looks random, so Alice sends it back.
- Eve computes $k^{-1} \cdot (km) = m$: reads Bob's message without taking a root!
- *Alice should never decrypt arbitrary messages for anyone*!

+++

### Multiple Encrypting Exponents

- Alice publishes $e_1$, $e_2$ for the *same* $N$, with $\gcd(e_1, e_2) = 1$.
- Eve reads the same message twice: $c_1 = m^{e_1}$, $c_2 = m^{e_2}$.
- Extended Euclidean Algorithm: $ue_1 + ve_2 = 1$. Then
```{math}
c_1^u \cdot c_2^v = (m^{e_1})^u \cdot (m^{e_2})^v = m^{ue_1} \cdot m^{ve_2} = m^{ue_1 + ve_2} = m^1 = m.
```
- (One of $u$, $v$ is negative: fine, $c_1$, $c_2$ are units.)
- The *common modulus attack*.
- Realistic: e.g., a retailer changes its exponent between two transactions with the same credit card number.
- If Alice needs to change the encryption, *she should change the modulus $N$, and not only the encrypting/decoding exponents*.
