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

# Modular Arithmetic

+++

(sec-congruences)=
## Congruences

- Very important in Number Theory, and for many of our cryptography applications.

:::{prf:definition}
Let $a$, $b$, and $m$ be integers, with $m > 1$.  We say that $a$ is *congruent* to $b$ *modulo* $m$ if $m \mid (a - b)$.  We can denote it by:
```{math}
a \equiv b \pmod{m}.
```
In this case, $m$ is called the *modulus*.
:::

- Checking congruences is just a question about **divisibility**.

+++

### Examples

1) $43 \equiv 11 \pmod{8}$? $8 \mid 43-11 = 32$, so **yes**.
2) $-21 \equiv 50 \pmod{11}$? $11 \nmid -21 - 50 = -71$, so **no**: $-21 \not\equiv 50 \pmod{11}$.
3) $2{,}694{,}540 \equiv 412{,}004{,}939 \pmod{3{,}544}$? Hard by hand, easy with Sage:

```{code-cell} ipython3
a, b, m =  2694540, 412004939, 3544
(a - b) % m == 0
```

+++

### Remarks

:::{prf:remark}
:nonumber:

1) We have that $a \equiv b \pmod{m}$ if, and only if, we have that $a = b + km$ for some integer $k$.

   (*Proof:*  Since $a-b$ is divisible by $m$, it is equal to $km$ for some integer $k$.)
2) We always have $a \equiv a \pmod{m}$.

   (*Proof:* Any integer $m$ divides $0 = a - a$.)
3) If $a \equiv b \pmod{m}$, then $b \equiv a \pmod{m}$.

   (*Proof:* If $m$ divides $a-b$, then it also divides $-(a-b) = b-a$.)
4) If $a \equiv b \pmod{m}$ and $b \equiv c \pmod{m}$, then $a \equiv c \pmod{m}$.

   (*Proof:* If $m$ divides $a-b$ and $b-c$, it also divides their sum $(a-b) + (b-c) = (a-c)$.)
5) We have that $a \equiv 0 \pmod{m}$ if, and only if, $a$ is divisible by $m$.
6) If $r$ is the remainder of the division of $a$ by $m$, then $a \equiv r \pmod{m}$.

   (*Proof:*  By long division, we have that $a = mq + r$, so $a-r = qm$.)
7) If $r \in \{0, 1, 2, \ldots, m- 1\}$ (this means that $r$ *belongs to* the set $\{0, 1, 2, \ldots, m-1\}$), then $a \equiv r \pmod{m}$ if, and only if, $r$ is the remainder of the division of $a$ by $m$.
8) We have that $a \equiv b \pmod{m}$ if, and only if, $a$ and $b$ have the same remainder when divided by $m$.
:::

+++

### Residues

- The last three facts: the integers split into $m$ parts, by remainder modulo $m$.
- For $m=5$, every integer is congruent to **exactly one** of $0, 1, 2, 3, 4$:

```{math}
\begin{align*}
\cdots -15 \equiv -10 \equiv -5 \equiv {\color{red} 0} \equiv 5 \equiv 10 \equiv 15 \equiv \cdots \pmod{5}\\
\cdots -14 \equiv -9 \equiv -4 \equiv {\color{red} 1} \equiv 6 \equiv 11 \equiv 16 \equiv \cdots \pmod{5}\\
\cdots -13 \equiv -8 \equiv -3 \equiv {\color{red} 2} \equiv 7 \equiv 12 \equiv 17 \equiv \cdots \pmod{5}\\
\cdots -12 \equiv -7 \equiv -2 \equiv {\color{red} 3} \equiv 8 \equiv 13 \equiv 18 \equiv \cdots \pmod{5}\\
\cdots -11 \equiv -6 \equiv -1 \equiv {\color{red} 4} \equiv 9 \equiv 14 \equiv 19 \equiv \cdots \pmod{5}
\end{align*}
```

- The remainder of $a$ divided by $m$: the **residue** of $a$ modulo $m$ ("MOD" in calculators, `%` in Python/Sage).

```{code-cell} ipython3
101 % 37  # residue of 101 modulo 37, or remainder of 101 when divided by 37
```

+++

## Arithmetic and Congruences

:::{prf:theorem} Arithmetic Properties of Congruences
:label: th-ar_prop_congr
Let $m$ be an integer greater than $1$ and suppose that
```{math}
a_1 \equiv a_2 \pmod{m} \quad \text{and} \quad b_1 \equiv b_2 \pmod{m}.
```
Then
```{math}
\begin{align*}
a_1 + b_1 &\equiv a_2 + b_2 &&\pmod{m}, \\
a_1 - b_1 &\equiv a_2 - b_2 &&\pmod{m}, \\
a_1 \cdot b_1 &\equiv a_2 \cdot b_2 &&\pmod{m}, \\
a_1^k &\equiv a_2^k &&\pmod{m} \quad \text{for any positive integer $k$.}
\end{align*}
```
:::

- "$\equiv$" behaves like "$=$": in sums, differences, and products we can **replace a number by any number congruent to it**.

+++

:::{prf:example}

What is the remainder of
```{math}
5647438438 \cdot 85948594584 - 7548376839
```
when divided by $5$?
:::

- Same as: which number in $\{0, \ldots, 4\}$ is congruent to it modulo $5$?
- Replace each large number by its residue modulo $5$. Since $10 \equiv 0 \pmod{5}$:

```{math}
\begin{align*}
5647438438 &= 564743843 \cdot {\color{red} 10}  + 8 \\
&\equiv 564743843 \cdot {\color{red} 0} + 8 = 8 = {\color{red} 5} + 3 \equiv {\color{red} 0} + 3 = 3 \pmod{5}
\end{align*}
```

- A *positive* number is congruent to its **last digit** modulo $5$:

```{math}
8594859458{\color{blue} 4} \equiv {\color{blue} 4}, \qquad 754837683{\color{blue} 9} \equiv {\color{blue} 9} \equiv 4 \pmod{5}.
```

+++

So:

```{math}
\begin{align*}
{\color{red} 5647438438}  \cdot {\color{blue} 85948594584} - {\color{green} 7548376839}
&\equiv {\color{red} 3} \cdot {\color{blue} 4} - {\color{green} 4} \\
&\equiv 8 = {\color{orange} 5} + 3 \\
&\equiv {\color{orange} 0} + 3 = \boxed{3}  \pmod{5}
\end{align*}
```

The remainder is $3$!

+++

:::{prf:example}

What is the remainder of $13^{1{,}000{,}000{,}000}$ when divided by $7$?
:::

- $13 = 7 \cdot 1 + 6$, so $13^{1{,}000{,}000{,}000} \equiv 6^{1{,}000{,}000{,}000} \pmod{7}$.
- Still *humongous*, too large even for computers!

```{warning}
We *cannot* replace the *exponent* by its residue modulo $7$! (We will later reduce exponents, *but with a different modulus*.)
```

- Trick: $6 \equiv -1 \pmod{7}$:

```{math}
13^{1{,}000{,}000{,}000}
\equiv 6^{1{,}000{,}000{,}000}
\equiv (-1)^{1{,}000{,}000{,}000}
= \boxed{1} \pmod{7}.
```

+++

## Inverses Modulo $m$

:::{prf:definition} Inverse Modulo $m$
:label: def-inv


Let $a$, $b$, and $m$ be integers with $m>1$.  Then we say that $a$ is the *inverse* of $b$ *modulo* $m$ (or that $b$ is the *inverse* of $a$ *modulo* $m$) if $ab \equiv 1 \pmod{m}$.
:::

- $2$ is the inverse of $3$ modulo $5$: $2 \cdot 3 = 6 \equiv 1 \pmod{5}$.

:::{note}
"*The*" inverse: any two inverses are congruent. E.g., $2 \cdot 8 \equiv 1 \pmod{5}$, and $8 \equiv 3 \pmod{5}$.
:::

+++

### Not All Numbers Have Inverses

- $0$ never does. Also, $2$ has no inverse modulo $6$:

```{code-cell} ipython3
for i in range(6):
    print(f"2 * {i} is {(2 * i) % 6} modulo 6.")
```

- (No need to go beyond $5$: $6 \equiv 0$, $7 \equiv 1$, ...)

+++

### Which Numbers Are Invertible?

```{code-cell} ipython3
def find_inverses(m):
    """
    Given a modulus m, finds all invertible elements modulo m.

    INPUT:
    m: the modulus (integer greater than 1.)

    OUTPUT:
    A set of elements between 0 and m-1 invertible modulo m.
    """
    invertible = set()  # all invertible elements
    for i in xsrange(m):  # test them all
        if i not in invertible:  # no need to test if already there
            for j in xsrange(m):  # look for inverse
                if (i * j) % m == 1:
                    # both i and j are invertible!
                    invertible = invertible.union({i, j})
    return invertible
```

```{code-cell} ipython3
for m in xsrange(2, 21):
    print(f"{m:>2}: {sorted(list(find_inverses(m)))}")
```

Can we see a pattern?

+++

:::{prf:theorem} Inverses Modulo $m$
:label: th-inv


An integer $a$ is invertible modulo $m$ if, and only if, $\gcd(a, m) = 1$.  In other words,
```{math}
ax \equiv 1 \pmod{m}
```
has a solution (with $x$ *integer*) if, and only if, $\gcd(a, m) = 1$.
:::

**($\Leftarrow$)** If $\gcd(a, m) = 1$, by Bézout's Lemma (Chapter 3), $1 = au + mv$ for some integers $u$, $v$. Since $m \equiv 0 \pmod{m}$:

```{math}
1 \equiv au + mv  \equiv au + 0 = au \pmod{m}.
```

So the $u$ from the Extended Euclidean Algorithm (Chapter 3) **is the inverse** of $a$!

+++

**($\Rightarrow$)** If $ab \equiv 1 \pmod{m}$, then $ab = 1 + km$, i.e., $ab - mk = 1$. Let $d = \gcd(a,m)$:

1) $d$ divides $a$ and $m$; so
2) $d$ divides $ab$ and $mk$; so
3) $d$ divides $ab - mk$; so
4) $d$ divides $1$.

Hence $d = \gcd(a, m) = 1$.

+++

### Computing Inverses Modulo $m$

- Use the **Extended Euclidean Algorithm**!

:::{prf:example}
:nonumber:

Is $35$ invertible modulo $131$?  If so, find its inverse.
:::

```{code-cell} ipython3
xgcd(35, 131)
```

- GCD is $1$: invertible. And $1 = 35 \cdot 15 + 131 \cdot (-4)$ (careful with the order!), so the inverse is $15$:

```{code-cell} ipython3
(35 * 15) % 131
```

+++

(sec-int_mod_m)=
## The Ring of Integers Modulo $m$

:::{prf:definition} Integers Modulo $m$
Given an integer $m > 1$, we can create a new set:
```{math}
\mathbb{Z} / m\mathbb{Z} = \{0, 1, 2, \ldots, (m-1)\}
```
where *congruences become equalities*!  We call this set $\mathbb{Z} / m\mathbb{Z}$ the *set (or ring) of integers modulo $m$*.
:::

:::{warning}
***These elements are not integers any more!***  They have different properties!
:::

- Some authors write $\mathbb{Z} / m\mathbb{Z} = \{\bar{0}, \bar{1}, \bar{2}, \ldots, \overline{m-1}\}$; we (like most) drop the bars and rely on context.

+++

### Congruences Become Equalities

In $\mathbb{Z}/5\mathbb{Z} = \{0, 1, 2, 3, 4\}$:

```{math}
\begin{align*}
\cdots -15 = -10 = -5 = {\color{red} 0} = 5 = 10 = 15 = \cdots \\
\cdots -14 = -9 = -4 = {\color{red} 1} = 6 = 11 = 16 = \cdots \\
\cdots -13 = -8 = -3 = {\color{red} 2} = 7 = 12 = 17 = \cdots \\
\cdots -12 = -7 = -2 = {\color{red} 3} = 8 = 13 = 18 = \cdots \\
\cdots -11 = -6 = -1 = {\color{red} 4} = 9 = 14 = 19 = \cdots
\end{align*}
```

- E.g., $6 \in \mathbb{Z}/5\mathbb{Z}$, but $6 = 1$ there.
- By {prf:ref}`th-ar_prop_congr` we can *add*, *subtract*, and *multiply*:

```{math}
3 + 4 = 7 = \boxed{2}, \qquad 3 - 4 = -1 = \boxed{4}, \qquad 3 \cdot 4 = 12 = \boxed{2}.
```

- We usually give results in $\{0, 1, 2, 3, 4\}$: "$3 + 4 = 2$" (clearly not integers!).

+++

### Different Moduli Are Unrelated

:::{important}
$\mathbb{Z}/m\mathbb{Z}$ and $\mathbb{Z}/n\mathbb{Z}$ (for $m \neq n$) are *unrelated*: we cannot operate with, or even compare, their elements.
:::

- $\mathbb{Z}/3\mathbb{Z} = \{0, 1, 2\}$ is **not** contained in $\mathbb{Z}/4\mathbb{Z} = \{0, 1, 2, 3\}$:
  - in $\mathbb{Z}/3\mathbb{Z}$: $1 + 1 + 1 = 0$;
  - in $\mathbb{Z}/4\mathbb{Z}$: $1 + 1 + 1 = 3 \neq 0$.

:::{note}
1) [Ring](https://en.wikipedia.org/wiki/Ring_(mathematics)) ([Abstract Algebra](https://en.wikipedia.org/wiki/Abstract_algebra)): we can add, subtract, and multiply, with the expected properties.
2) $\mathbb{Z}_m$ is a common (but ambiguous) notation: $\mathbb{Z}_p$ often means the [$p$-adic numbers](https://en.wikipedia.org/wiki/P-adic_number).
:::

+++

### Finite Fields

:::{prf:definition} Notation
:label: def-fp


If $p$ is a prime number, then we might write $\mathbb{F}_p$ for $\mathbb{Z}/p\mathbb{Z}$.  That is because when $p$ is prime (and only in that case), the ring $\mathbb{Z}/p\mathbb{Z}$ is a [field](https://en.wikipedia.org/wiki/Field_(mathematics)) with $p$ elements.
:::

- *Field*: every element *except $0$* is invertible (true by {prf:ref}`th-inv`).

+++

### $\mathbb{Z}/m\mathbb{Z}$ in Sage

- `Integers(m)`, `IntegerModRing(m)`, or `Zmod(m)`:

```{code-cell} ipython3
Zmod?
```

```{code-cell} ipython3
Z5 = Zmod(5)
Z5
```

- Convert an integer `n` with `Z5(n)`:

```{code-cell} ipython3
print(3 + 4)
print(3 - 4)
print(3 * 4)
print("-----")
print(Z5(3) + Z5(4))
print(Z5(3) - Z5(4))
print(Z5(3) * Z5(4))
```

+++

```{code-cell} ipython3
parent(1)
```

```{code-cell} ipython3
parent(Z5(1))
```

- Sage reduces automatically:

```{code-cell} ipython3
Z5(12)
```

- `Mod`: create an element without creating the ring first:

```{code-cell} ipython3
Mod(2, 5)
```

```{code-cell} ipython3
parent(Mod(2, 5))
```

```{code-cell} ipython3
Mod(3, 5) * Mod(4, 5)
```

+++

- Sage knows we cannot mix moduli: `Mod(2, 3) + Mod(2, 4)` gives
  ```
  TypeError: unsupported operand parent(s) for +: 'Ring of integers modulo 3' and 'Ring of integers modulo 4'
  ```
- Their $1$'s are different:

```{code-cell} ipython3
Mod(1, 3) == Mod(1, 4)
```

+++

(ssec-finite-fields)=
### $\mathbb{Z}/p\mathbb{Z}$ and $\mathbb{F}_p$ in Sage

- For *prime* $p$: `FiniteField(p)` or `GF(p)` ([Galois Field](https://en.wikipedia.org/wiki/Finite_field)):

```{code-cell} ipython3
F = FiniteField(11)
F
```

```{code-cell} ipython3
FF = GF(11)
FF
```

```{code-cell} ipython3
FF == F
```

- Mathematically $\mathbb{F}_{11} = \mathbb{Z}/11\mathbb{Z}$, but in Sage there are technical differences (different methods):

```{code-cell} ipython3
Zmod(11) == FiniteField(11)
```

```{code-cell} ipython3
Zmod(11)
```

+++

- In practice either can be used most of the time. `Mod(a, p)` is in both:

```{code-cell} ipython3
Mod(2, 11) in FiniteField(11)
```

```{code-cell} ipython3
Mod(2, 11) in Zmod(11)
```

:::{warning}
$\mathbb{Z}/m\mathbb{Z}$ is a field if and only if $m$ is prime. `FiniteField(4)` ($\mathbb{F}_4$) exists, but it is **not** `Zmod(4)` ($\mathbb{Z}/4\mathbb{Z}$): really distinct, incompatible objects.
:::

+++

## Multiplication by $\mathbb{Z}$

For $k$ a positive integer and $a \in \mathbb{Z}/m\mathbb{Z}$:

```{math}
k \cdot a = \underbrace{a + a + \cdots + a}_{\text{$k$ summands of $a$}}, \qquad
0 \cdot a = 0, \qquad
(-k) \cdot a = \underbrace{(-a) + (-a) + \cdots + (-a)}_{\text{$k$ summands of $-a$}}.
```

- (In $0 \cdot a = 0$, the left $0$ is in $\mathbb{Z}$, the right $0$ is in $\mathbb{Z}/m\mathbb{Z}$.)

```{code-cell} ipython3
3 * Mod(5, 7)
```

- $3 \cdot 5 = 5 + 5 + 5 = 15 = 1$.

```{code-cell} ipython3
-3 * Mod(5, 7)
```

- $(-3) \cdot 5 = (-5) + (-5) + (-5) = 2 + 2 + 2 = 6$.

+++

:::{note}
Multiplying $a \in \mathbb{Z}$ by $b \in \mathbb{Z}/m\mathbb{Z}$ is the same as multiplying both as elements of $\mathbb{Z}/m\mathbb{Z}$.
:::

```{code-cell} ipython3
Mod(3, 7) * Mod(5, 7) == 3 * Mod(5, 7)
```

```{code-cell} ipython3
Mod(-3, 7) * Mod(5, 7) == -3 * Mod(5, 7)
```

+++

## Exponents

For a *positive* integer $k$:

```{math}
a^k = \underbrace{a \cdot a \cdots a}_{\text{$k$ factors of $a$}}, \qquad a^0 = 1 \quad \text{for any $a \in \mathbb{Z}/m\mathbb{Z}$.}
```

:::{warning}
Unlike with multiplication, *we cannot replace the exponent $k$ with an integer modulo $m$*!
:::

- In $\mathbb{Z}/4\mathbb{Z}$, $4 = 0$, but $2^0 = 1$ while $2^4 = 16 = 0$. So $2^0 \neq 2^4$.

+++

:::{prf:property} Properties of Exponents
:label: pr-exp


Let $m$ be an integer greater than one, $a$ and $b$ be in $\mathbb{Z}/m\mathbb{Z}$ and $x$ and $y$ be *positive* integers.  Then:

1) $a^x \cdot a^y = a^{x + y}$,
2) $\left( a^x \right)^y = a^{x \cdot y}$,
3) $(a \cdot b)^x = a^x \cdot b^x$.
:::

```{code-cell} ipython3
Mod(2, 4)^4
```

```{code-cell} ipython3
Mod(32, 101)^84938493
```

+++

### Reduce First!

:::{important}
*Always* first convert to $\mathbb{Z}/m\mathbb{Z}$ and then compute the power, *never the other way around*!
:::

```{code-cell} ipython3
!inxi --system --cpu --memory
```

```{code-cell} ipython3
%%time
Mod(32, 101)^84938493
```

```{code-cell} ipython3
%%time
Mod(32^84938493, 101)
```

- (In one run, the former was about $250$ times faster!)

+++

Same with products (as by hand): reduce first, then operate.

```{code-cell} ipython3
a = 56474384387693274659724356924789347893479865923746592374659273452769469243
b = 8594859458489073409857134650891734560199032397013428957203875028435670248705
c = 754837683987509438750283475024930293023875023485702834570248549840524
m = 4389479349347575649873659287469247
```

```{code-cell} ipython3
%%time
Mod(a * b - c, m)
```

```{code-cell} ipython3
%%time
Mod(a, m) * Mod(b, m) - Mod(c, m)
```

+++

(sec-units_zm)=
## The Group of Units of $\mathbb{Z}/m\mathbb{Z}$

- If $a \in \mathbb{Z}/m\mathbb{Z}$ and $\gcd(a, m)=1$: there is a **unique** $b \in \mathbb{Z}/m\mathbb{Z}$ with $ab=1$.
  - $a$ is *invertible* (a **unit**); $b = a^{-1}$ is its inverse.
- If $\gcd(a, m) \neq 1$: no inverse ($a$ is *not* a unit).
- The set of units:

```{math}
(\mathbb{Z}/m\mathbb{Z})^{\times} = \{ a \in \mathbb{Z}/m\mathbb{Z} \; : \; \gcd(a, m) = 1 \}.
```

:::{note}
1) [Group](https://en.wikipedia.org/wiki/Group_(mathematics)) is another Abstract Algebra term (more later).
2) $\gcd(a,m)$ is well-defined for $a \in \mathbb{Z}/m\mathbb{Z}$: if $b = a + km$, then $\gcd(b,m) = \gcd(a + km, m) = \gcd(a, m)$ (as in the Euclidean Algorithm).
:::

+++

:::{prf:property} Properties of Units
:label: pr-unity


Here are some basic properties of $(\mathbb{Z}/m\mathbb{Z})^{\times}$ (which, in fact, show it is a group under multiplication):

1) $1 \in (\mathbb{Z}/m\mathbb{Z})^{\times}$;
2) if $a, b \in (\mathbb{Z}/m\mathbb{Z})^{\times}$, then $a \cdot b \in (\mathbb{Z}/m\mathbb{Z})^{\times}$;
3) if $a \in (\mathbb{Z}/m\mathbb{Z})^{\times}$, then $a^{-1}$ exists and is in $(\mathbb{Z}/m\mathbb{Z})^{\times}$ as well;
4) if $a, b, c \in (\mathbb{Z}/m\mathbb{Z})^{\times}$, then $a \cdot (b \cdot c) = (a \cdot b) \cdot c$.
:::

+++

### Inverses in Sage

```{code-cell} ipython3
Mod(32, 101)^(-1)
```

```{code-cell} ipython3
Mod(60, 101) * Mod(32, 101)
```

- `inverse_mod` gives an **integer** (not an element of $\mathbb{Z}/101\mathbb{Z}$):

```{code-cell} ipython3
inverse_mod(32, 101)
```

```{code-cell} ipython3
parent(Mod(32, 101)^(-1)), parent(inverse_mod(32, 101))
```

- No inverse? `Mod(2, 6)^(-1)` gives `ZeroDivisionError: inverse of Mod(2, 6) does not exist`.

+++

### Units in Sage

```{code-cell} ipython3
a = Mod(2, 6)
a.is_unit()
```

The set of units:

```{code-cell} ipython3
Z5.unit_group()
```

```{code-cell} ipython3
set(Z5.unit_group())
```

- Strange output (related to algebraic properties of the group)... "Translate" back to $\mathbb{Z}/5\mathbb{Z}$:

```{code-cell} ipython3
{Z5(x) for x in Z5.unit_group()}
```

```{code-cell} ipython3
Z24 = Zmod(24)
{Z24(x) for x in Z24.unit_group()}
```
