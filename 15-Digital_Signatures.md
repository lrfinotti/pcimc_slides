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

(ch-digsig)=
# Digital Signatures

+++

## Introduction

- Samantha publishes a (digital) document. Readers want to verify:
  1. Samantha is the author;
  2. the document was not altered.
- This is the goal of [*Digital Signatures*](https://en.wikipedia.org/wiki/Digital_signature).
- Like handwritten signatures (but much safer): each document has its *own* signature.

+++

### General Process

1) Samantha creates a pair of keys: a *private signing key* $K^{\mathrm{pri}}$ and a *public verification key* $K^{\mathrm{pub}}$.  The former is used to produce signatures and kept secret, while the latter is published and used to verify that the signature (and the corresponding signed document) are from Samantha.
2) Given a document $D$, Samantha uses some algorithm and her signing key $K^{\mathrm{pri}}$ to produce a digital signature $D^{\mathrm{sig}}$ (using both $D$ and $K^{\mathrm{pri}}$).
3) Samantha then publishes both the document and its signature: $(D, D^{\mathrm{sig}})$.
4) Anyone who wants to verify that $D$ is the document signed by Samantha uses the corresponding verification algorithm (entering the publicly available $D$, $D^{\mathrm{sig}}$, and $K^{\mathrm{pub}}$) to verify its authenticity.

+++

### Important Considerations

1) Hard to find $K^{\mathrm{pri}}$ from the public data ($K^{\mathrm{pub}}$, signing algorithm, $D$, $D^{\mathrm{sig}}$).
2) Hard to produce valid signatures in some other way, without $K^{\mathrm{pri}}$.
3) Hard to find $K^{\mathrm{pri}}$ even from *many* signed documents (the same key signs everything).
4) The public key must be in a secure location Samantha controls (otherwise someone can replace it with their own!). Common practice: a trusted party signs Samantha's key.

### Applications

- Software installation: [Linux](https://en.wikipedia.org/wiki/Linux) [package managers](https://en.wikipedia.org/wiki/Package_manager) only accept signed files, checked against the repository's public key.
- Email: the recipient verifies the sender and that the message was not altered.

+++

### Size and Hash Functions

- Most methods: signature about the size of the document. Bad for large $D$ (bandwidth, slow verification).
- Signing only part of $D$ is dangerous (malicious content in the unsigned part).
- Solution: a [hash function](https://en.wikipedia.org/wiki/Hash_function): $\mathrm{Hash}(D)$ has a fixed (small) number of bits.
  - Samantha publishes $(D, \mathrm{Hash}(D)^{\mathrm{sig}})$ instead of $(D, D^{\mathrm{sig}})$.
  - Verification: compute $\mathrm{Hash}(D)$, then verify the signature.
- Hash values cannot be unique: there are $D \neq D'$ with $\mathrm{Hash}(D) = \mathrm{Hash}(D')$. If Eve finds such a $D'$, it "verifies" as signed by Samantha!

+++

### Requirements for Hash Functions

1) It should be hard to find $D$ from $\mathrm{Hash}(D)$.
2) It should be hard to find $D'$ such that $\mathrm{Hash}(D) = \mathrm{Hash}(D')$.  More generally, it should be hard to find *any* pair $(D, D')$, with $D \neq D'$, such that $\mathrm{Hash}(D) = \mathrm{Hash}(D')$.  (This is called *collision resistance*.)
3) A small change in $D$ should produce a large change in its hash value.
4) It should be highly unlikely that if $D$ is a proper document (or piece of software) and $\mathrm{Hash}(D) = \mathrm{Hash}(D')$, then $D'$ is also a coherent piece of text (or working software).  (Note that this is an expectation for good hash functions, but one cannot rely on it alone for security.)

- Extra security: forging $(D, D^{\mathrm{sig}})$ may be possible if one can *choose* $D$; with hashes one cannot choose what is signed.
- Examples: [SHA-256/512](https://en.wikipedia.org/wiki/SHA-2) and [SHA-3](https://en.wikipedia.org/wiki/SHA-3).
- For simplicity, we sign "the document" itself, taken to be a *number* (any file is a sequence of bits).

+++

(sec-rsa-ds)=
## RSA Digital Signature

- Idea: "decrypt" the document and publish it as the signature; "encrypting" gives back the document.
- With the RSA Cryptosystem (Chapter 10):

1) **Setup:**  (Same as the RSA)
    1) Samantha chooses two large primes $p$ and $q$, to be *kept secret*, and computes $N = pq$.
    2) Samantha chooses a *verification key/exponent* $e$ between $2$ and $(p-1)(q-1) - 1$, with $\gcd(e, (p-1)(q-1)) = 1$.
    3) Samantha uses the Extended Euclidean Algorithm to compute an inverse $d$ of $e$ modulo $(p-1)(q-1)$, i.e., she finds $d$ such that $de \equiv 1 \pmod{(p-1)(q-1)}$.  This $d$ is the *signing key/exponent* and is kept secret.
    4) Samantha *publishes* $N$ and $e$.
2) **Signing:** The signature $D^{\mathrm{sig}}$ of $D$, where $D$ is an integer between $1$ and $N-1$, is simply the reduction modulo $N$ of $D^d$.
3) **Verification:** To verify that $D^{\mathrm{sig}}$ is indeed a signature of $D$, one uses the public verification key $e$ to compute the reduction modulo $N$ of $\left( D^{\mathrm{sig}} \right)^e$.  If the result is $D$, the signature is valid.  If not, it is invalid.

+++

### Why and How Safe?

- Works, as with RSA:
```{math}
\left( D^{\mathrm{sig}} \right)^e \equiv \left( D^d \right)^e = D^{de} \equiv D \pmod{N},
```
- Security: same as RSA (finding $d$ means factoring $N$).
- If one can choose $D$: pick any $S$ and let $D = S^e$; then $(D, S)$ is a valid pair! Solved with hash functions.

+++

### Example

```{code-cell} ipython3
p, q = 977, 1283
is_prime(p), is_prime(q)
```

```{code-cell} ipython3
N = p * q
N
```

Verification key $31$:

```{code-cell} ipython3
e = 31
gcd(e, (p - 1) * (q - 1))
```

Signing key:

```{code-cell} ipython3
d = xgcd(e, (p - 1) * (q - 1))[1] % ((p - 1) * (q - 1))
d
```

+++

Document:

```{code-cell} ipython3
D = 12345
```

Signature:

```{code-cell} ipython3
D_sig = Mod(D, N)^d
D_sig
```

Verification:

```{code-cell} ipython3
D_sig^e
```

- Equal to $D$: valid!

:::{admonition} Homework
:class: note

You will implement this process in your homework.
:::

+++

(sec-elgamal-ds)=
## ElGamal Digital Signature

1) **Setup:**
    1) Samantha chooses (or copies) and publishes a large prime $p$ and a primitive root $g \in \mathbb{F}_p^{\times}$, i.e., $g$ has order $p-1$.
    2) Samantha chooses a *private* key $a \in \{1, 2, 3, \ldots, p-2\}$ and publishes $A = g^a$ (in $\mathbb{F}_p$).
    3) Samantha publishes $(p, g, A)$.
2) **Signing:** To sign a document $D$ (a number between $2$ and $p-2$ or in $\mathbb{Z}/(p-1)\mathbb{Z}$):
   1) Samantha chooses a *random* *ephemeral* key (i.e., a random key to be discarded after a single use) $k$ relatively prime to $p-1$.
   2) Samantha computes
      - $S_1 = g^k$ in $\mathbb{F}_p$,
      - $S_2=(D - a S_1)k^{-1}$ in $\mathbb{Z}/(p-1)\mathbb{Z}$.
   3) Samantha publishes the signature $D^{\mathrm{sig}} = (S_1, S_2)$.
3) **Verification:** To verify that $(S_1, S_2)$ is a signature for $D$, one checks if
```{math}
A^{S_1} \cdot S_1^{S_2} = g^D \quad \text{(in $\mathbb{F}_p$)}.
```

+++

### Why Does It Work?

In $\mathbb{F}_p$:
```{math}
\begin{align*}
A^{S_1} \cdot S_1^{S_2}
&= (g^a)^{S_1} \cdot S_1^{(D - a S_1)k^{-1}} \\
&= g^{aS_1} \cdot (g^k)^{(D - a S_1)k^{-1}} \\
&= g^{aS_1} \cdot g^{k(D - a S_1)k^{-1}} \\
&= g^{aS_1} \cdot g^{D - a S_1} \\
&= g^{aS_1 + D - a S_1} \\
&= g^D.
\end{align*}
```

- Security: *Discrete Log Problem* (find $a = \log_g(A)$); the only known approach so far.
- Problem: the signature is about *twice* the size of the document.

:::{admonition} Homework
:class: note

As you'd expect, you will implement this digital signature method in your homework.
:::

+++

(sec-dsa)=
## Digital Signature Algorithm

- Fix the size problem: work in a "subgroup" of $\mathbb{F}_p^{\times}$. The [Digital Signature Algorithm](https://en.wikipedia.org/wiki/Digital_Signature_Algorithm):

1) **Setup:**
   1) Samantha chooses (or copies):
      - $p$ and $q$ primes, with $q \mid (p - 1)$;
      - $g \in \mathbb{F}_p^{\times}$ of order $q$.
   2) Samantha chooses a private signing key $a$ and computes $A = g^a$ (in $\mathbb{F}_p$).
   3) Samantha publishes $(p, q, g, A)$.
2) **Signing:** To sign $D \in \{ 2, 3, \ldots, (q-1) \}$ (note the size!):
   1) Samantha chooses a *random* *ephemeral* key (i.e., a random key to be discarded after a single use) $k$ with $\gcd(k, q) = 1$.
   2) Samantha computes:
      - $S_1$: compute $g^k$ in $\mathbb{F}_p$, then reduce it (as an integer) modulo $q$,
      - $S_2 = (D + a S_1)k^{-1}$ in $\mathbb{F}_q$ (where $k^{-1}$ then is the inverse of $k$ in $\mathbb{F}_q$).
   3) Samantha publishes the digital signature $D^{\mathrm{sig}}= (S_1, S_2)$.
3) **Verification:** To verify the signature $(S_1, S_2)$:
   1) One computes:
      - $V_1 = DS_2^{-1}$ (in $\mathbb{F}_q$),
      - $V_2 = S_1 S_2^{-1}$ (in $\mathbb{F}_q$).
   2) One checks if $g^{V_1}A^{V_2}$ (in $\mathbb{F}_p$) reduced modulo $q$ is equal to $S_1$.

+++

### Why Does It Work?

- $|g| = q$, so $x \equiv y \pmod{q}$ implies $g^x = g^y$. In $\mathbb{F}_p$:
```{math}
g^{V_1} A^{V_2} = g^{DS_2^{-1}} (g^a)^{S_1 S_2^{-1}} = g^{(D + aS_1)S_2^{-1}} = g^{(D + a S_1)(D + a S_1)^{-1} k} = g^k.
```
- Reducing modulo $q$ gives $S_1$.
- Security: discrete log problem (find $a$ from $A = g^a$).

+++

### Remarks

1) One usually chooses $p$ between $2^{2048}$ and $2^{3072}$ and $q$ between $2^{256}$ and $2^{320}$.  Hence, $q$ is considerably smaller than $p$.
2) If $x \in \mathbb{F}_p^{\times}$ is a primitive root, then we can take $g = x^{(p-1)/q}$.
3) Since $q \mid (p-1)$, we have that $q \nmid p$.  This means that reducing an integer modulo $q$ is *not* the same as reducing it modulo $p$ and then reducing it modulo $q$.  So, it is essential that we work in $\mathbb{F}_p$ before reducing elements modulo $q$, as in the second step of the verification or computation of $S_1$.
4) Although $q$ is much smaller than $p$ in practice, the discrete log problem is still in $\mathbb{F}_p^{\times}$, so still hard for large $p$.
5) Note that the signature is still about twice the size of the document (i.e., $2q$ versus $q$), but since the security is based on $p$, it is a lot safer for the given size!
6) As observed before, one can make it harder to break it by using a different group instead of $\mathbb{F}_p^{\times}$, since then one cannot use the index calculus to compute $\log_g(A)$.  We will soon do this (Chapter 16), by using *elliptic curves*.  In that case, the best attack is a collision algorithm, such as Shanks's Baby-Step/Giant-Step, which is less efficient than the index calculus, making it safer.  Therefore, the DSA is effectively deprecated, with the elliptic curve method, usually referred to as *ECDSA*, as a more secure alternative.

+++

### Never Repeat $k$!

:::{caution}

The random key $k$ cannot be repeated!
:::

- Same $k$ for $D$ and $D'$: $S_1 = S_1'$, and in $\mathbb{F}_q$:
```{math}
S_2 - S_2' = (D+aS_1)k^{-1} - (D'+aS_1)k^{-1} = (D - D') k^{-1},
```
so
```{math}
k = \frac{D-D'}{S_2-S_2'}.
```
- Solving $S_2 = (D+ a S_1)k^{-1}$ for $a$:
```{math}
a = \frac{S_2 k - D}{S_1} = \frac{DS_2'-D'S_2}{S_1(S_2-S_2')}.
```
- All known: Eve gets the signing key $a$!

+++

### Example

```{code-cell} ipython3
p, q = 1997, 499
is_prime(p), is_prime(q), (p - 1) % q == 0
```

A primitive root:

```{code-cell} ipython3
primitive_root = Zmod(p).multiplicative_generator()
primitive_root
```

:::{note}

If you use `FiniteField(p)` (or `GF(p)`) instead of `Zmod(p)`, you can *also* use the `.primitive_element()` method instead of `.multiplicative_generator()`.  But with `Zmod(p)` you can only use the latter.
:::

```{code-cell} ipython3
primitive_root.multiplicative_order() == p - 1
```

+++

$g$ = primitive root to the power $(p - 1) / q$:

```{code-cell} ipython3
g = primitive_root^((p - 1) // q)
g
```

```{code-cell} ipython3
g.multiplicative_order() == q
```

Private key and public key:

```{code-cell} ipython3
a = 571
```

```{code-cell} ipython3
A = g^a
A
```

+++

Document (its hash):

```{code-cell} ipython3
D = 1234
```

Random key (should be really random!):

```{code-cell} ipython3
k = randint(1, q - 1)
```

```{code-cell} ipython3
S1 = Mod(ZZ(g^k), q)  # note we convert from F_p to integers to F_q
```

```{code-cell} ipython3
S2 = (Mod(D, q) + a * S1) * Mod(k, q)^(-1)
```

```{code-cell} ipython3
D_sig = (S1, S2)
D_sig
```

+++

Verification:

```{code-cell} ipython3
V1 = D * S2^(-1)
V2 = S1 * S2^(-1)
```

```{code-cell} ipython3
Mod(ZZ(g^ZZ(V1) * A^ZZ(V2)), q) == S1
```

It works! Now a slightly different document:

```{code-cell} ipython3
DD = 1235
```

```{code-cell} ipython3
V1 = DD * S2^(-1)  # wrong document
V2 = S1 * S2^(-1)

Mod(ZZ(g^ZZ(V1) * A^ZZ(V2)), q) == S1  # this should fail!
```

- Fails, as it should!

:::{admonition} Homework
:class: note

You will implement the DSA in your homework.
:::
