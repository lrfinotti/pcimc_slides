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

# Discrete Logs, Diffie-Hellman Key Exchange, and the ElGamal Cryptosystem

+++

(sec-dl)=
## The Discrete Log Problem

### Logarithms

- $\log_{\color{red} 2}({\color{blue} 4})$ asks: *what power of ${\color{red} 2}$ gives ${\color{blue} 4}$*? Since ${\color{red} 2}^2 = {\color{blue} 4}$, $\boxed{\log_2(4) = 2}$.
- Harder than powers:
  - $5^3$: compute directly, $5 \cdot 5 \cdot 5 = 125$;
  - $\log_5(125)$: *solve* $5^x = 125$.
- Similar to square roots: $\sqrt{9}$ is the non-negative solution of $x^2 = 9$.

+++

### Discrete Logs

- For $a, g \in \mathbb{Z}/m\mathbb{Z}$: is there $k$ with $a = g^k$? If so, $k = \log_g(a)$.
- For reals ($b > 0$, $b \neq 1$, $a > 0$), $\log_b(a)$ always exists (and is unique). In $\mathbb{Z}/m\mathbb{Z}$, not so!
- E.g., in $\mathbb{Z}/8\mathbb{Z}$, no power of $2$ gives $3$.
- When to stop computing $2^0, 2^1, 2^2, \ldots$? At a **repetition**: if $2^k = 2^l$, then
  ```{math}
  2^{k+r} = 2^r \cdot 2^k = 2^r \cdot 2^l = 2^{l+r},
  ```
  so the powers repeat (in the same order).

+++

### Examples in $\mathbb{Z}/8\mathbb{Z}$

```{code-cell} ipython3
Mod(2, 8)^2, Mod(2, 8)^3, Mod(2, 8)^4
```

- Powers of $2$: only $1, 2, 4, 0, 0, \ldots$, so $\log_2(3)$ **does not exist**.

```{code-cell} ipython3
Mod(3, 8)^2
```

- Powers of $3$: $1, 3, 1, 3, \ldots$, so $\log_3(5)$ does not exist.
- $\log_3(1)$ exists: $3^0 = 1$. But also $3^2 = 1$, $3^4 = 1$, ... Which one is $\log_3(1)$? (We'll come back to this.)

+++

#### Terminology

- **Discrete log**: the result is an *integer*.
  - [*Discrete*](https://en.wikipedia.org/wiki/Discrete_mathematics_): integers have gaps between them;
  - [*continuous*](https://en.wikipedia.org/wiki/List_of_continuity-related_mathematical_topics): reals fill the whole line.
- More generally: any "log" (asking for powers) whose results are integers. Later: discrete logs on elliptic curves.

+++

#### Properties

:::{prf:property} Discrete Log Properties
:label: pr-dl


1) If $\log_g(a)$ and $\log_g(b)$ both exist, then $\log_g(ab)$ also exists and $\boxed{\log_g(ab) = \log_g(a) + \log_g(b)}$.

2) If $\log_g(a)$ exists and $k$ is a positive integer, then $\log_g(a^k)$ also exists and $\boxed{\log_g(a^k) = k \cdot \log_g(a)}$.

(As we will see below, these equalities should be understood modulo $|g|$, i.e., in $\mathbb{Z}/|g|\mathbb{Z}$.)
:::

+++

### Computing the Discrete Log

- If $g$ is a **primitive root** of $\mathbb{Z}/p\mathbb{Z}$ ($p$ prime) and $a$ is a unit, $\log_g(a)$ **exists**.
- Multiple exponents give $a$: think of exponents (and the log) in $\mathbb{Z}/(p-1)\mathbb{Z}$, since $|g| = p - 1$.
  - In general, the log is in $\mathbb{Z}/|g|\mathbb{Z}$.
- Real logs: fast numerical methods. Discrete logs: powers **bounce around randomly**!

+++

$17$ is a primitive root of $\mathbb{Z}/31\mathbb{Z}$:

:::{table} Powers of $17$ in $\mathbb{Z}/31\mathbb{Z}$
:name: tb-pw17mod3

| $k$ |  $17^k$ |   | $k$ | $17^k$ |   | $k$ | $17^k$ |
|----:|:-------|---|----:|:-------|---|----:|:-------|
|   0 | 1      |   |  10 | 25     |   |  20 | 5      |
|   1 | 17     |   |  11 | 22     |   |  21 | 23     |
|   2 | 10     |   |  12 | 2      |   |  22 | 19     |
|   3 | 15     |   |  13 | 3      |   |  23 | 13     |
|   4 | 7      |   |  14 | 20     |   |  24 | 4      |
|   5 | 26     |   |  15 | 30     |   |  25 | 6      |
|   6 | 8      |   |  16 | 14     |   |  26 | 9      |
|   7 | 12     |   |  17 | 21     |   |  27 | 29     |
|   8 | 18     |   |  18 | 16     |   |  28 | 28     |
|   9 | 27     |   |  19 | 24     |   |  29 | 11     |
:::

```{code-cell} ipython3
list_plot([power_mod(17, x, 31) for x in range(30)])
```

+++

### The DLP

- So far, only **brute force**: compute $g^0, g^1, g^2, \ldots$ until we get $a$ (or a repetition).
- Extremely time-consuming if $|g|$ is large: we can build a cryptosystem on this difficulty!

:::{prf:definition} The Discrete Log Problem (DLP)
:label: def-dlp

We call the (computationally intensive) problem of computing a discrete log $\log_g(a)$, i.e., finding a power $x$ (in $\mathbb{Z}/|g|\mathbb{Z}$) such that $g^x = a$ in $\mathbb{Z}/m\mathbb{Z}$, the *discrete log problem (DLP)*.
:::

+++

## Cryptosystems

- [Cryptosystem](https://en.wikipedia.org/wiki/Cryptosystem): a set of algorithms for transmitting private messages.
- Bob encodes a message for Alice; Eve should not be able to decode it without some secret knowledge.
- Formally, for a plain message $m$:
  - Bob uses an *encoding key* $e$ to get an **encryption function** $E_e$; $E_e(m)$ is the encrypted message;
  - Alice uses a *decoding key* $d$ (depending on $e$) to get a **decryption function** $D_d$ with $D_d(E_e(m)) = m$.
- Substitution cipher (Chapter 1): $e$ is the permutation table; $d$ is its inverse table.

+++

## Symmetric versus Asymmetric Cryptosystems

- **Symmetric** ([*symmetric-key*](https://en.wikipedia.org/wiki/Symmetric-key_algorithm)): knowing $e$ gives $d$; one key encrypts and decrypts (e.g., substitution cipher).
  - Problem: how to exchange the key?
- **Asymmetric**: Alice publishes an encoding key, keeps her decoding key secret; hard to get $d$ from $e$.
  - encoding key = **public key**; decoding key = **private key**;
  - also called [*public-key cryptosystems*](https://en.wikipedia.org/wiki/Public-key_cryptography).
- Naive methods tend to be symmetric. First: a safe way to exchange a key for a symmetric system.

+++

(DH_key_exchange)=
## The Diffie-Hellman Key Exchange

[Whitfield Diffie](https://en.wikipedia.org/wiki/Whitfield_Diffie) and [Martin Hellman](https://en.wikipedia.org/wiki/Martin_Hellman) (1976), based on the DLP:

**The Diffie-Hellman Key Exchange:**

1) A trusted party publishes:
    - a large prime $p$ and
    - an element $g$ of $\mathbb{F}_p^{\times}$ of large *prime* order $q$.  (The order $q$ is also public.)
2) Alice chooses a *secret* integer $a$, and Bob chooses a *secret* integer $b$.
3) Alice computes $A = g^a$ and *publicly* sends the result $A$ to Bob.  (So, $A$ is known, but not the exponent $a$ to produce it.)  Similarly, Bob computes $B = g^b$ and *publicly* sends the result $B$ to Alice.
4) Alice computes $B^a$ and Bob computes $A^b$.  These values are equal and that is their **shared key**.

+++

- Why equal? $A^b = (g^a)^b = g^{ab}$ and $B^a = (g^b)^a = g^{ab}$.
- Eve knows $p$, $g$, $q$, $A$, $B$ (public), but not $a$ (only Alice) or $b$ (only Bob).
- Alice and Bob then use the shared key to produce a key for a symmetric cryptosystem.

:::{note}
Numbers are very large: the Fast Powering Algorithm (Chapter 5) is essential!
:::

- Security discussed [below](#sec:find_shared_key).

+++

(sec-finding-q-g)=
### Finding $q$ and $g$

- $|g| = q \mid \varphi(p)=p-1$ (Chapter 5). Since $p$ is odd, the largest possible $q$: $p-1 = 2q$.
- So: find $p$ of the desired size such that $(p-1)/2$ is also prime.

```{code-cell} ipython3
%%time

# let's find a 64-bit prime
lower_bound = 2^63
upper_bound = 2^64 - 1

while True:
    p = random_prime(upper_bound, lbound=lower_bound)
    q = (p - 1) // 2
    if is_prime(q):
        break

print(f"We can take {p = } and {q = }.")
```

```{code-cell} ipython3
!inxi --system --cpu --memory
```

+++

### Finding $g$ of Order $q$ (when $p = 2q + 1$)

- For random $a \in \mathbb{F}_p^{\times}$: $|a| \mid 2q$, so $|a| \in \{1, 2, q, 2q\}$.
  - $|a| = 1$ only for $a = 1$; $|a| = 2$ only for $a = -1 = p-1$.
- If $a^2 \neq 1$, then $|a| = q$ or $2q$. By the Order of a Power Proposition (Chapter 5):
  - $|a|=q$: $|a^2| = \dfrac{q}{\gcd(q, 2)} = q$ ($q$ is odd);
  - $|a|=2q$: $|a^2| = \dfrac{2q}{\gcd(2q, 2)} = q$.
- So: take random $a \in \{2, \ldots, p-2\}$ and let $g = a^2$.

+++

More generally, for a prime $q \mid p - 1$:

:::{prf:proposition} Finding $g$
:label: find_g


Given primes $p$ and $q$, with $q$ dividing $p-1$, and a random element $a \in \mathbb{F}_p^{\times}$, then the probability that $a^{\frac{p-1}{q}}$ has order $q$ is $(q-1)/q$.  (If $q$ is large, this probability is quite high!)
:::

:::{admonition} Homework
:class: note

In your homework you will implement this general method of finding $g$ of order $q$ and check the statement about the probability above.
:::

+++

### Example

$p$ between $100{,}000$ and $200{,}000$ with $(p-1)/2$ prime (too small to be safe, but illustrates the process):

```{code-cell} ipython3
while True:
    p = next_prime(randint(10^5, 2*10^5))
    q = (p-1) // 2
    if is_prime(q):
        break

print(f"We have {p = }, and {q = }.")
```

```{code-cell} ipython3
g = Mod(randint(2, p-2), p)^2
g
```

```{code-cell} ipython3
g.multiplicative_order() == q
```

+++

Alice's and Bob's secret keys:

```{code-cell} ipython3
a = randint(2, q - 1)
a
```

```{code-cell} ipython3
b = randint(2, q - 1)
b
```

Public values:

```{code-cell} ipython3
A = g^a
A
```

```{code-cell} ipython3
B = g^b
B
```

+++

- Alice sends Bob $A$ and Bob sends Alice $B$; they keep $a$ and $b$ secret.

Alice computes $B^a$; Bob computes $A^b$:

```{code-cell} ipython3
B^a
```

```{code-cell} ipython3
A^b
```

Same as $g^{ab}$:

```{code-cell} ipython3
g^(a * b)
```

+++

(sec:find_shared_key)=
### Finding the Shared Key

:::{prf:definition} Diffie-Hellman Problem
:label: def-DH


We call the *Diffie-Hellman Problem* the problem of being able to break the Diffie-Hellman key exchange, namely: given a prime $p$, $g \in \mathbb{F}_p^{\times}$, and $A=g^a$ and $B=g^b$ (without knowing $a$ and $b$ themselves), find $g^{ab}$.
:::

- Solving the **DLP** solves the Diffie-Hellman Problem: $a = \log_g(A)$, then compute $B^a$.
- The converse is **not known**.

+++

### Security Considerations

- *Believed* secure if $p$ and $q = |g|$ are large and $a$, $b$ are *random* in $\{2, \ldots, q-1\}$: the DLP and Diffie-Hellman Problem are *believed* to be hard.

:::{note}
We want $p$ with at least $2048$ bits ($p \geq 2^{2047}$, which has $617$ *digits*), ideally with $q = (p-1)/2$ prime ($2047$ bits).
:::

- Random $a$ and $b$: avoid easy guesses (birth dates, phone numbers, ...).

+++

### Why "Believed" Secure?

- Long-standing math problems that very capable mathematicians have tried to solve for a long time.
- Mathematicians would most likely *publish* a solution.
- But: no guarantee someone won't find a solution *tomorrow*, or keep it secret for personal, financial, or military gain.
- **Basing security on long-standing mathematical problems is the best idea we have so far.**

:::{danger} Update (December 2026)
With AI, new attacks can be generated and tested at an unprecedented pace, so the security of current cryptosystems is *considerably* less certain.

So far, this seems to require substantial computing power, affordable only to very large companies and governments. One can only hope they divulge new vulnerabilities before malicious actors can use them.
:::

+++

### Why Prime Order?

- If $|g|$ is not prime, Eve can compute $|A| = |g^a|$. If $|A| \neq |g|$, by the Order of a Power Proposition (Chapter 5):
  ```{math}
  |A| = \frac{|g|}{\gcd(|g|, a)} \qquad \Longrightarrow \qquad \gcd(|g|, a) = \frac{|g|}{|A|},
  ```
  a divisor of Alice's private key $a$ (try multiples of it!).
- Even worse: if $|g|$ is not prime, there are faster methods for $\log_g(A)$ (Chapter 9, *Improvements on Computations of Discrete Logs*).

+++

(ssec-mitm)=
#### Man-in-the-Middle

- Breaking the math is usually infeasible: attackers look for other ways.
- [Man-in-the-middle attack](https://en.wikipedia.org/wiki/Man-in-the-middle_attack): Eve can **intercept and replace** messages.

With the [Diffie-Hellman key exchange](#DH_key_exchange) (Eve knows $p$, $g$, $q$):
1) Alice chooses a secret key $a$, and sends $A = g^a$ (computed in $\mathbb{F}_p$) to Bob.
2) Eve intercepts $A$, chooses her own secret key $k$, and sends Bob $E = g^k$, who believes it came from Alice.
3) Bob chooses a secret key $b$, and sends $B = g^b$ to Alice.
4) Eve intercepts $B$, and sends the *same* $E$ as above to Alice as well, who believes it came from Bob.
5) The secret, shared key between Alice and Bob, was supposed to be $B^a = A^b = g^{ab}$.  But instead, Alice has $E^a = g^{ka}$ and what Bob has is $E^b = g^{kb}$.  So, Alice and Bob actually share individual keys with *Eve*, while thinking that they share a key with each other.

+++

### Man-in-the-Middle: Messages

- Suppose Bob sends $m$ to Alice encoded with the shared key (as in ElGamal): $m' = A^b m$, decrypted with $(B^a)^{-1} m' = m$.
- Instead, Bob sends $m' = E^b m$; Eve intercepts it and decrypts with $B^k = E^b$.
- Eve sends $m'' = A^k m$ to Alice, who decrypts with $E^a = A^k$ and gets $m$.
- Alice thinks all went well, but **Eve read the message**!
- Prevention: public keys must be **authenticated** (digital signatures, Chapter 15).

+++

### Public Setup

- Advantage of a public setup ($p$, $g$, $q$): copy it from an organization whose security depends on it (NSA, large online retailers, ...).

```{note}
Copying can still have problems. Recommended: standards from [Request for Comments (RFCs)](https://www.rfc-editor.org/series/rfc/), such as [RFC 3526](https://www.rfc-editor.org/info/rfc3526/) or [RFC 7919](https://www.rfc-editor.org/info/rfc7919/).
```

+++

(sec-elgamal)=
## The ElGamal Public-Key Cryptosystem

- Diffie-Hellman gives a shared key. How to get a *public-key* cryptosystem?
- [Taher ElGamal](https://en.wikipedia.org/wiki/Taher_Elgamal) (1985): the [ElGamal Cryptosystem](https://en.wikipedia.org/wiki/ElGamal_encryption).

:::{note}
Not the first public-key cryptosystem: [RSA](https://en.wikipedia.org/wiki/RSA_cryptosystem) (1977) came first, and does not use Diffie-Hellman (Chapter 10).
:::

- For now, messages are **numbers** (text: [below](#sec:converting_text)).

+++

(sec-elgamal-steps)=
### Steps for ElGamal Encryption

1) **Set up:** Choose and publish large prime $p$ and element $g \in \mathbb{F}_p^{\times}$ of large prime order.
2) **Key Creation:** Alice chooses a *private* key $a \in \{2, 3, \ldots, |g|-1\}$ and publishes $A = g^a$ (in $\mathbb{F}_p^{\times}$).
3) **Encryption:** To encrypt the message $m$ (a *number* between $1$ and $p-1$), Bob chooses a *random* *ephemeral* key (i.e., a random key to be discarded after a single use) $k \in \{2, 3, \ldots, |g|-1\}$, computes $c_1 = g^k$, and $c_2=mA^k$ (both in $\mathbb{F}_p^{\times}$), and sends the pair $(c_1, c_2)$ to Alice.  (This pair is the encrypted message.)
4) **Decryption:** To decrypt $(c_1, c_2)$ sent by Bob, Alice, using her private key $a$, computes $(c_1^a)^{-1} \cdot c_2$ (in $\mathbb{F}_p$).  This last expression is equal to the message $m$.

+++

### Why It Works

```{math}
\begin{align*}
  (c_1^a)^{-1} \cdot c_2 &= {\left({\left(g^k\right)}^a\right)}^{-1} \cdot m A^k && \text{(since $c_1 = g^k$, and $c_2=mA^k$)}\\
  &= {\left(g^{ak}\right)}^{-1} \cdot m A^k\\
  &= {\left({\left(g^a\right)}^k\right)}^{-1} \cdot m A^k \\
  &= {\left(A^k\right)}^{-1} \cdot m A^k && \text{(since $g^a = A$)}\\
  &= m \cdot (A^k)^{-1} A^k \\
  &= m.
\end{align*}
```

:::{note}
Inside it, a Diffie-Hellman key exchange: Alice has $A = g^a$, Bob has $g^k$; the shared key is $A^k = g^{ak} = c_1^a$.
:::

+++

### Example

#### Set Up

Same $p$ and $g$ as above (or repeat the steps, or copy from a trusted source):

```{code-cell} ipython3
print(f"We will use {p = } and {g = }.")
```

#### Private/Public Keys

```{code-cell} ipython3
a = randint(2, p - 2)
print(f"Alice will use {a = }.")
```

```{code-cell} ipython3
A = g^a
```

+++

#### Encryption

Bob sends the last four digits of his SSN, $m = 1234$:

:::{note}
$m$ must be in $\{1, \ldots, p-1\}$: we'll see how to deal with this [later](#sec:large_numbers).
:::

```{code-cell} ipython3
m = Mod(1234, p)
```

Random ephemeral key (used only once):

```{code-cell} ipython3
k = randint(2, p - 2)
```

```{code-cell} ipython3
c1 = g^k
c2 = m * A^k
encrypted_message = (c1, c2)

encrypted_message
```

+++

#### Decryption

Alice computes $(c_1^a)^{-1} \cdot c_2$:

```{code-cell} ipython3
c1, c2 = encrypted_message  # Alice reads c1 and c2 from encrypted message received
(c1^a)^(-1) * c2
```

:::{admonition} Homework
:class: note
You will implement these steps more generally in your homework.
:::

+++

### Security Considerations

- As with Diffie-Hellman: $|g|$ must be **prime** (best: $|g| = (p-1)/2$).
  - Faster DLP methods exist when it is not (Pohlig-Hellman, Chapter 9).
- Bob must use a **new random ephemeral key $k$ for each message**!
  - If Eve knows one pair $m$, $(c_1, c_2)$, and Bob reuses $k$ for $m'$, giving $(c_1', c_2')$:

```{math}
m \cdot \frac{c_2'}{c_2}
= m \cdot \frac{m' \cdot A^k}{m \cdot A^k}
= m'.
```

+++

(sec:quantum_comp)=
## A Note on Quantum Computers

- [Shor's Algorithm](https://en.wikipedia.org/wiki/Shor%27s_algorithm): efficient discrete logs on [quantum computers](https://en.wikipedia.org/wiki/Quantum_computing) $\Rightarrow$ ElGamal and Diffie-Hellman **unsafe**!
- Small quantum computers exist, but with very limited capability; wide range of estimates on when they become a threat.
  - (The author has heard "in the next five years" for almost twenty years...)
- Not just faster: their architecture solves *some problems* (like the DLP) much more efficiently.

+++

### Post-Quantum Cryptography

- Research on [quantum cryptography](https://en.wikipedia.org/wiki/Quantum_cryptography) and [post-quantum (quantum-safe) cryptography](https://en.wikipedia.org/wiki/Post-quantum_cryptography), e.g., [lattice-based cryptography](https://en.wikipedia.org/wiki/Lattice-based_cryptography).
- Problems:
  - based on newer problems, not yet tested by years of attempts: less certain security;
  - switching is very costly for industry and governments.

:::{important}
None of the *public-key* methods in this course is quantum-safe! Only AES (Chapter 17) is (with large keys, e.g., AES-256), but it is symmetric, so it is used together with a key exchange method.
:::

- Still, these ideas are a good introduction to cryptography in general.

+++

:::{danger} Update
In late 2026, the [NSA](https://www.nsa.gov/) issued a [press release](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) to accelerate the transition to [Post-Quantum Cryptography (PQC)](https://en.wikipedia.org/wiki/Post-quantum_cryptography), partly motivated by AI-generated attacks.

- Recommendation: **mix** traditional methods (RSA, Chapter 10; elliptic curves, Chapter 16) with the new ones, so each is a fallback for the other.
- Officially, RSA and elliptic curve methods (with large keys) remain safe (December 2026); the concern is the not too distant future, since changing methods is slow and costly.
- AI has produced some attacks on quantum-safe methods, but so far no real threat.
:::

+++

## Encrypting Text and Large Numbers

(sec:converting_text)=
### Converting Text

- Cryptosystems encode **numbers**; we need text $\leftrightarrow$ numbers.
- Use [ASCII](https://en.wikipedia.org/wiki/ASCII) values ($0$ to $127$), with `ord` (character $\to$ number) and `chr` (number $\to$ character):

| Characters | Values |
|:-----------|:-------|
| space      | $32$ |
| `0`--`9`   | $48$--$57$ |
| `A`--`Z`   | $65$--$90$ |
| `a`--`z`   | $97$--$122$ |

+++

#### Example

```{code-cell} ipython3
ord('c'), ord('a'), ord('t')
```

- Combine *uniquely and reversibly*: use them as digits in **base $128$**:

```{code-cell} ipython3
m = 99 + 97 * 128 + 116 * 128^2
m
```

- Encrypt $m$. To decode, take digits in base $128$ and apply `chr`:

```{code-cell} ipython3
v = 1913059.digits(base=128)
v
```

```{code-cell} ipython3
chr(99) + chr(97) + chr(116)
```

+++

#### Smaller Base

- Long text $\Rightarrow$ very large numbers. Smaller: **base $26$** (letters only).
  - lowercase, remove non-letters, subtract $97$ (`ord('a')`):

```{code-cell} ipython3
ord('c') - 97, ord('a') - 97, ord('t') - 97
```

```{code-cell} ipython3
m = 2 + 0 * 26 + 19 * 26^2
m
```

```{code-cell} ipython3
v = 12846.digits(base=26)
v
```

```{code-cell} ipython3
chr(2 + 97) + chr(0 + 97) + chr(19 + 97)
```

+++

#### Problem: Trailing "a"s

- "a" is $0$, so trailing "a"s are lost: "sod" and "soda" give the same number:

```{math}
\begin{align*}
    \text{``sod'':}& & & 18 + 14 \cdot 26 + 3 \cdot 26^2 &=2410\\
    \text{``soda'':}& & & 18 + 14 \cdot 26 + 3 \cdot 26^2  + 0 \cdot 26^3 &=2410
\end{align*}
```

- Fix: **base $27$**: space $= 0$ (trailing spaces can be removed), "a" $= 1$, "b" $= 2$, ...

+++

#### Functions

`small=True`: base $27$; `small=False`: base $128$:

```{code-cell} ipython3
def string2number(string, small=True):
    """
    Converts a string to its numerical representation in either base 27 (lowercase letters and spaces only) or
    in base 128 (using full ASCII characters).

    INPUT:
      * string: string to be converted to a number;
      * small: if True, use base 27, if False, use base 128.

    OUTPUT:
    An integer obtained by using the numerical values of the characters as digits in the corresponding
    base.
    """
    # find appropriate base
    # difference is the value to be subtracted of the ASCII value
    if small:
        base = 27
        difference = 96
        # lower case only in base 27
        string = string.lower()
    else:
        base = 128
        difference = 0

    res = 0  # final result
    factor = 1  # power of the base
    for char in string:  # we can loop over a string!
        if small and char == " ":
            digit = 0
        else:
            digit = ord(char) - difference  # digit
        # skip the rest if base 27 and character is invalid
        if small and (digit < 0 or digit > 26):
            continue
        res += digit * factor
        factor *= base
    return res
```

+++

```{code-cell} ipython3
def number2string(number, small=True):
    """
    Converts a number to its string representation in either base 27 (lowercase letters and spaces only) or
    in base 128 (using full ASCII characters).

    INPUT:
      * number: integer to be converted to a string;
      * small: if True, use base 27, if False, use base 128.

    OUTPUT:
    A string obtained by using the digits in the corresponding base as the numerical values for the characters.
    """
    if small:
        base = 27
        difference = 96
        # replace the ` (ASCII code 96) with space
        return "".join(chr(x + difference) for x in number.digits(base)).replace("`", " ")

    base = 128
    difference = 0
    return "".join(chr(x + difference) for x in number.digits(base))
```

+++

```{code-cell} ipython3
string2number("Luis is the best professor ever!")
```

```{code-cell} ipython3
number2string(158985257544856927892968303130219987396738103)
```

Full ASCII:

```{code-cell} ipython3
string2number("Luis is the best professor ever!", small=False)
```

```{code-cell} ipython3
number2string(7139509106217299707736390611080077508851787183905427399303772142284, small=False)
```

+++

(sec:large_numbers)=
### Encrypting Large Numbers

- Messages live in $\mathbb{Z}/m\mathbb{Z}$: we cannot distinguish $n$ from $n + km$!
- E.g., $p = 24{,}778{,}948{,}499$ (too small to be safe) is smaller than our message:

```{code-cell} ipython3
p = 24778948499
n = string2number("Luis is the best professor ever!")
print(f"The original number is {n}, but modulo p it is {n % p}.")
```

```{code-cell} ipython3
number2string(n % p)
```

Gibberish!

+++

### Fix: Use Base $m$

- Break the number into parts: its **digits in base $m$** (the modulus)!

```{code-cell} ipython3
v = n.digits(base=p)
v
```

- Encrypt each digit separately; Bob sends a *tuple* of encrypted digits.
- Alice decrypts each one and puts them back together in base $m$:

```{code-cell} ipython3
base = p
res = sum(digit * base^i for i, digit in enumerate(v))
res, number2string(res)
```

- More efficient (successive powers via single products):

```{code-cell} ipython3
base = p
res = 0
factor = 1
for digit in v:
    res += digit * factor
    factor *= base
res, number2string(res)
```
