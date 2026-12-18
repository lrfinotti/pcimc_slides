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

(ch-aes)=
# Finite Fields and the Advanced Encryption Standard (AES)

+++

(sec-finite-fields)=
## Finite Fields

- $p$ prime: $\mathbb{F}_p = \mathbb{Z}/p\mathbb{Z}$ is a [field](https://en.wikipedia.org/wiki/Field_(mathematics)) (Chapter 4): every non-zero element has an inverse.
- $\mathbb{Z}/4\mathbb{Z}$ is *not* a field: $a \cdot 2 \neq 1$ for all $a$:

```{code-cell} ipython3
# test if we can get 1
for a in range(4):
    print(f"{a} * 2 = {Mod(a *2, 4)}")
```

+++

### A Field with $4$ Elements

- But there *is* a field with $4$ elements! $\mathbb{F}_4 = \{0, 1, a, b\}$ with:
```{math}
:name: eq-f4-1

\begin{array}{r|cccc}
   {}+ & 0 & 1 & a & b \\
   \hline
   0 & 0 & 1 & a & b \\
   1 & 1 & 0 & b & a \\
   a & a & b & 0 & 1 \\
   b & b & a & 1 & 0
\end{array} \qquad \qquad
\begin{array}{r|cccc}
   {}\times & 0 & 1 & a & b \\
   \hline
   0 & 0 & 0 & 0 & 0 \\
   1 & 0 & 1 & a & b \\
   a & 0 & a & b & 1 \\
   b & 0 & b & 1 & a
\end{array}
```
- Inverses: $1^{-1} = 1$, $a^{-1} = b$, $b^{-1} = a$.
- Systematic construction of larger finite fields from $\mathbb{F}_p$: first, polynomials.

+++

### Polynomials

- A [polynomial](https://en.wikipedia.org/wiki/Polynomial):
```{math}

a_n x^n + a_{n-1}x^{n-1} + \cdots + a_1 x + a_0,
```
- Coefficients $a_i$ can be in $\mathbb{F}_p$! E.g., in $\mathbb{F}_2$:
```{math}
:name: eq-aespol

f = x^8 + x^4 + x^3 + x + 1.
```
- $\mathbb{F}_p[x]$: polynomials with coefficients in $\mathbb{F}_p$ and variable $x$. So $f \in \mathbb{F}_2[x]$.

+++

### Polynomials in Sage

```{code-cell} ipython3
F2 = GF(2)  # or F2 = FiniteField(2)
F2x.<x> = F2[]
F2x
```

:::{note}

The notation here is somewhat strange.  One could also do

```python
F2x.<x> = F2["x"]
```

or

```python
F2x.<x> = PolynomialRing(F2)
```

But the first version is shorter.  The `x` in `F2x.<x>` specifies the variable in Sage that we will use for the polynomial variable.
:::

+++

`x` is now the variable of $\mathbb{F}_2[x]$:

```{code-cell} ipython3
f = x^8 + x^4 + x^3 + x + 1
f
```

```{code-cell} ipython3
parent(f)
```

+++

### Terminology

:::{prf:definition} Basic Definitions for Polynomials
If $g = a_n x^n + a_{n-1}x^{n-1} + \cdots + a_1 x + a_0$, with $n \geq 0$ and $a_n \neq 0$, then:

1) The *degree* of $g$ is $n$, i.e., the highest power of the variable that appears in $g$, and we write $\deg g = n$.
2) We define the degree of the zero polynomial $0$ as $-\infty$.  (Some authors prefer to leave it undefined.  But we will not need this degree here, so it makes no real difference to us.)
3) The *leading coefficient* of $g$ is $a_n$, i.e., the coefficient of the highest power of the variable that appears in $g$.
4) For some "number" $c$, we define $g(c) = a_n c^n + a_{n-1}c^{n-1} + \cdots + a_1 c + a_0$, the *evaluation of $g$ at $x=c$*.
5) The element $c$ is a *root* or *zero* of $g$ if $g(c)=0$.
:::

+++

In Sage:

```{code-cell} ipython3
f
```

```{code-cell} ipython3
f.degree()
```

```{code-cell} ipython3
f.leading_coefficient()
```

```{code-cell} ipython3
f(0)
```

```{code-cell} ipython3
f.roots()
```

- ($f$ has no roots in $\mathbb{F}_2$.)

+++

### Irreducible Polynomials

:::{prf:definition} Irreducible Polynomial

A non-constant polynomial $f$ is *irreducible* if it cannot be written as a product of two polynomials of smaller degrees.
:::

- In $\mathbb{F}_2[x]$: $x^2 + 1 = (x + 1)^2$ is *reducible* ($2 = 0$).
- $x^2 + x + 1$ is irreducible: otherwise
```{math}

x^2 + x + 1 = (x + c_1)(x + c_2) = x^2 + (c_1 + c_2)x + c_1c_2,
```
so
```{math}

\begin{align*}
c_1 + c_2 &= 1, \\
c_1 \cdot c_2 &=1,
\end{align*}
```
impossible in $\mathbb{F}_2$ ($c_1 = c_2 = 1$ gives $c_1 + c_2 = 0$).

+++

In Sage:

```{code-cell} ipython3
(x^2 + 1).is_irreducible()
```

```{code-cell} ipython3
(x^2 + 1).factor()
```

```{code-cell} ipython3
(x^2 + x + 1).is_irreducible()
```

$f = x^8 + x^4 + x^3 + x + 1$ is irreducible:

```{code-cell} ipython3
f.is_irreducible()
```

+++

###  Construction of Larger Finite Fields

- $p$ prime and $g \in \mathbb{F}_p[x]$ *irreducible* of degree $n$: a field with $p^n$ elements!
- Just like $\mathbb{Z}/p\mathbb{Z}$ from $\mathbb{Z}$:
  - long division of polynomials;
  - irreducible polynomials $\leftrightarrow$ primes ("smaller" = smaller degree).
- For $f, g_1, g_2 \in \mathbb{F}_p[x]$:
```{math}

g_1 \equiv g_2 \pmod{f} \qquad \text{if } f \mid (g_1 - g_2).
```
- $\mathbb{F}_p[x] / f\mathbb{F}_p[x]$: remainders of division by $f$ (degree $< \deg f$). Congruent elements become *equal*.
- Operations: compute in $\mathbb{F}_p[x]$, then reduce modulo $f$.
- $\deg f = n$: $p^n$ elements ($a_{n-1}x^{n-1} + \cdots + a_0$, $p$ choices for each $a_i$).

+++

:::{prf:example} $\mathbb{F}_4$

In $\mathbb{F}_2[x]$, let $f = x^2 + x + 1$.  Then since $\deg f = 2$, we have
```{math}

\mathbb{F}_2[x]/f \mathbb{F}_2[x] = \{0, 1, x, x+1\},
```
and hence it has $2^2$ elements.

Note that in $\mathbb{F}_2[x]/f \mathbb{F}_2[x]$ we have that $x^2$ is equal to the remainder of the division of $x^2$ by $f$, so $x^2 = x+1$.  In fact, we have the following addition and multiplication tables:
```{math}

\begin{array}{r|cccc}
   {}+ & 0 & 1 & x & x+1 \\
   \hline
   0 & 0 & 1 & x & x+1 \\
   1 & 1 & 0 & x+1 & x \\
   x & x & x+1 & 0 & 1 \\
   x+1 & x+1 & x & 1 & 0
\end{array} \qquad \qquad
\begin{array}{r|cccc}
   {}\times & 0 & 1 & x & x+1 \\
   \hline
   0 & 0 & 0 & 0 & 0 \\
   1 & 0 & 1 & x & x+1 \\
   x & 0 & x & x+1 & 1 \\
   x+1 & 0 & x+1 & 1 & x
\end{array}
```
Comparing with [](#eq-f4-1), we see it is the same table if we replace $a$ and $b$ by $x$ and $x+1$ respectively.  Therefore, we can see that $x^{-1} = x+1$ and $(x+1)^{-1} =x$ and $\mathbb{F}_2[x]/(x^2+x+1) \mathbb{F}_2[x]$ is a field with $4$ elements.
:::

+++

### $\mathbb{F}_4$ in Sage

- Use `X` for the variable in the field (keep `x` for the polynomial ring):

```{code-cell} ipython3
F4.<X> = GF(4)  # same as FiniteField(4)
```

```{code-cell} ipython3
for element in F4:
    print(element)
```

```{code-cell} ipython3
X^2  # this should give X + 1
```

+++

Addition table:

```{code-cell} ipython3
title = "ADDITION TABLE:"
print(f"{title:^39}\n")

add = "+"
table = f"{add:^7}"

for a in F4:
    table += f"|{a.__repr__():^7}"

table += "\n"

table += 7 * "-" + 4 * ("|" + 7 * "-") + "\n"

for a in F4:
    table += f"{a.__repr__():^7}"
    for b in F4:
        table += f"|{(a + b).__repr__():^7}"
    table += "\n"

print(table)
```

+++

Multiplication table:

```{code-cell} ipython3
title = "MULTIPLICATION TABLE:"
print(f"{title:^39}\n")

mult = "*"
table = f"{mult:^7}"

for a in F4:
    table += f"|{a.__repr__():^7}"

table += "\n"

table += 7 * "-" + 4 * ("|" + 7 * "-") + "\n"

for a in F4:
    table += f"{a.__repr__():^7}"
    for b in F4:
        table += f"|{(a * b).__repr__():^7}"
    table += "\n"

print(table)
```

+++

### The Field with $256$ Elements

- Used in the [AES](#sec-aes): $f =  x^8 + x^4 + x^3 + x + 1 \in \mathbb{F}_2[x]$ gives $\mathbb{F}_{256}$ ($2^8$ elements):
```{math}

a_7 x^7 + a_6 x^6 + \cdots + a_1x + a_0, \qquad a_i \in \mathbb{F}_2.
```
- Identify elements with lists of $8$ bits and with $8$-bit integers:
```{math}
:name: eq-f256-ident

a_7 x^7 + a_6 x^6 + \cdots + a_1x + a_0 \quad \longleftrightarrow \quad
[a_0, a_1, a_2, \ldots, a_7] \quad \longleftrightarrow \quad a_0 + a_1 \cdot 2 + a_2 \cdot 2^2 + \cdots + a_7 \cdot 2^7.
```

+++

### $\mathbb{F}_{256}$ in Sage

```{code-cell} ipython3
f, parent(f)
```

```{code-cell} ipython3
F256.<X> = GF(256, modulus=f)
F256
```

:::{important}

If one omits the option `modulus=f`, as in `F256.<X> = GF(256)`, Sage will construct a finite field with $256$ elements, but the element `X` will not satisfy the polynomial `f`, which is necessary for our implementation of the AES below.  Note that we must use the keyword `modulus`: in `GF(256, f)` the second argument would be interpreted as the *name* of the variable, and `f` would be silently ignored!
:::

+++

```{code-cell} ipython3
element1 = X^7 + X^6 + X^3 + X
element2 = X^7 + X^3 + 1
```

```{code-cell} ipython3
element1 + element2
```

```{code-cell} ipython3
element1 * element2
```

To lists (entries in $\mathbb{F}_2$):

```{code-cell} ipython3
element1.list()
```

To $8$-bit integers:

```{code-cell} ipython3
sum([ZZ(coef) * 2^i for i, coef in enumerate(element1.list())])
```

+++

Inverse operations:

```{code-cell} ipython3
F256([0, 1, 1, 0, 0, 1, 0, 1])  # should be X + X^2 + X^5 + X^7
```

```{code-cell} ipython3
F256(132.bits())  # 132 = 4 + 128, so we should get X^2 + X^7
```

+++

### Conversion Functions

```{code-cell} ipython3
def f256_to_bits(x):
    """
    Converts an element of the field with 256 elements to a list of bits.

    INPUT: An element of the field with 256 elements (GF(256)).
    OUTPUT: The list of corresponding bits.  If the element is given by
            a0 + a1 * x + ... + a7 * x^7, with ai in GF(2), returns the
            list [a0, a1, ... , a7].
    """
    return x.list()

def f256_to_int(x):
    """
    Converts an element of the field with 256 elements to an 8-bit integer.

    INPUT: An element of the field with 256 elements (GF(256)).
    OUTPUT: The corresponding integer.  If the element is given by
            a0 + a1 * x + ... + a7 * x^7, with ai in GF(2), returns the
            integer a0 + a1 * 2 +  ... + a7 * 2^7.
    """
    return sum([ZZ(coef) * 2^i for i, coef in enumerate(x.list())])

def int_to_f256(n):
    """
    Converts an 8-bit integer to an element of the field with 256 elements.

    INPUT: An 8-bit integer.
    OUTPUT: The corresponding element of GF(256): if the integer is given by
            a0 + a1 * 2 +  ... + a7 * 2^7, returns the element of GF(256) given
            by a0 + a1 * x + ... + a7 * x^7.
    """
    PR.<x> = GF(2)[]
    f = x^8 + x^4 + x^3 + x + 1
    F256.<X> = GF(2^8, modulus=f)

    return F256(n.bits())

def bits_to_f256(b):
    """
    Converts a list of 8 bits (in GF(2)) to an element of the field with 256 elements.

    INPUT: A list of 8 bits (in GF(2)).
    OUTPUT: The corresponding element of GF(256): if the list is given by
            [a0, a1, ... , a7], returns the element of GF(256) given by
            a0 + a1 * x + ... + a7 * x^7.
    """
    PR.<x> = GF(2)[]
    f = x^8 + x^4 + x^3 + x + 1
    F256.<X> = GF(2^8, modulus=f)

    return F256(b)
```

+++

### Facts About Finite Fields

- (Proofs in algebra references: [Dummit and Foote's Algebra](https://www.wiley.com/en-us/Abstract+Algebra%2C+3rd+Edition-p-9780471433347), [Jacobson's Basic Algebra I](https://store.doverpublications.com/products/9780486471891), [Lang's Algebra](https://link.springer.com/book/10.1007/978-1-4613-0041-0).)

:::{prf:proposition} Facts About Finite Fields

1) If $F$ is a field with $m$ elements, then $m=p^n$ for some prime $p$ and some integer $n \geq 1$.  Moreover, $F$ can be constructed, as above, using an irreducible polynomial of degree $n$.
2) For every prime $p$ and every integer $n \geq 1$, there is an irreducible polynomial in $\mathbb{F}_p[x]$ of degree $n$, and hence there is a field with $p^n$ elements.
3) If $F_1$ and $F_2$ are two fields with $p^n$ elements, they are "basically the same".  (Vaguely, we can identify the elements in such a way that they behave identically in both fields.)  So, essentially, for each prime $p$ and integer $n \geq 1$ there is one, and only one, field with $p^n$ elements, which we denote by $\mathbb{F}_{p^n}$.
4) If $F$ is a finite field with $p^n$ elements, then there is some $a \in F$ of order $p^n-1$, and therefore all non-zero elements of $F$ are powers of this $a$.  Such an element is called a *primitive element* of $F$.
:::

+++

(sec-matrices)=
## Matrices

- A matrix: a table of numerical data (reals, elements of $\mathbb{Z}/m\mathbb{Z}$, of a finite field...).
- $m$ rows and $n$ columns: an $m \times n$ matrix. Entries in $\mathbb{F}_{256}$: a matrix *over* $\mathbb{F}_{256}$.
- To create
```{math}

\left[
\begin{array}{ccc}
1 & 2 & 3 \\
4 & 5 & 6
\end{array}
\right]
```
give a list of rows:

```{code-cell} ipython3
matrix([[1, 2, 3], [4, 5, 6]])
```

Or dimensions and a single list:

```{code-cell} ipython3
matrix(2, 3, srange(1, 7))
```

+++

- First argument: the parent of the entries. E.g.,
```{math}

\left[
\begin{array}{cc}
x^2 + 1 & x^5 + x^3 \\
x^6 + x & 1
\end{array}
\right]
```
over $\mathbb{F}_{256}$:

```{code-cell} ipython3
matrix(F256, [[X^2 + 1, X^5 + X^3], [X^6 + X, 1]])
```

+++

### Matrix Addition

- Same size, entrywise:
```{math}
\left[
\begin{array}{cc}
a & b \\
c & d
\end{array}
\right] +
\left[
\begin{array}{cc}
x & y \\
z & w
\end{array}
\right] =
\left[
\begin{array}{cc}
a + x & b + y \\
c + z & d + w
\end{array}
\right].
```

```{code-cell} ipython3
A = matrix(2, 2, srange(1, 5))
B = matrix(2, 2, srange(5, 9))
A, B
```

```{code-cell} ipython3
A + B
```

+++

### Matrix Multiplication

- [Matrix multiplication](https://en.wikipedia.org/wiki/Matrix_multiplication): start with a *row matrix* times a *column matrix*:
```{math}
\left[
\begin{array}{cccc}
a_1 & a_2 & \cdots & a_n
\end{array}
\right] \cdot
\left[
\begin{array}{c}
x_1 \\
x_2 \\
\vdots \\
x_n
\end{array}
\right] =
\left[
\begin{array}{c}
a_1 x_1 + a_2 x_2 + \cdots + a_n x_n
\end{array}
\right].
```
- Sizes must match: $1 \times n$ times $n \times 1$ gives $1 \times 1$ (a number).

```{code-cell} ipython3
A = matrix(1, 2, [1, 2])
B = matrix(2, 1, [3, 4])

A, B
```

```{code-cell} ipython3
A * B
```

+++

- Column matrices = *vectors*:

```{code-cell} ipython3
A = matrix(1, 2, [1, 2])
v = vector([3, 4])

A, v
```

- Displayed "horizontally" with parentheses, but behave as columns:

```{code-cell} ipython3
A * v
```

+++

### $m \times n$ Times $n \times 1$

- Each row of the first times the column: an $m \times 1$ result.
```{math}

\underbrace{\left[
\begin{array}{ccc}
a_1 & a_2 & a_3 \\
b_1 & b_2 & b_3
\end{array}
\right]}_{2 \times 3} \cdot
\underbrace{\left[
\begin{array}{c}
x_1 \\
x_2 \\
x_3
\end{array}
\right]}_{3 \times 1} =
\underbrace{\left[
\begin{array}{cccc}
a_1 x_1 + a_2 x_2 + a_3 x_3 \\
b_1 x_1 + b_2 x_2 + b_3 x_3
\end{array}
\right]}_{2 \times 1}
```

Over $\mathbb{F}_{256}$:

```{code-cell} ipython3
A = matrix(F256, [[1, X, X^2], [X^3, X^4, X^6]])
B = matrix(F256, 3, 1, [X + 1, X^2 + X, X^3 + X^2])

A, B
```

```{code-cell} ipython3
A * B
```

+++

With vectors:

```{code-cell} ipython3
A = matrix(F256, [[1, X, X^2], [X^3, X^4, X^6]])
v = vector(F256, [X + 1, X^2 + X, X^3 + X^2])

A, v
```

```{code-cell} ipython3
A * v
```

+++

### General Product

- $m \times n$ times $n \times r$: entry $(i, j)$ is row $i$ of the first times column $j$ of the second; result $m \times r$.
```{math}

\underbrace{\left[
\begin{array}{ccc}
a_1 & a_2 & a_3 \\
b_1 & b_2 & b_3
\end{array}
\right]}_{2 \times 3} \cdot
\underbrace{\left[
\begin{array}{cc}
x_1 & y_1 \\
x_2 & y_2\\
x_3 & y_3
\end{array}
\right]}_{3 \times 2} =
\underbrace{\left[
\begin{array}{cccc}
a_1 x_1 + a_2 x_2 + a_3 x_3 & a_1 y_1 + a_2 y_2 + a_3 y_3 \\
b_1 x_1 + b_2 x_2 + b_3 x_3 & b_1 y_1 + b_2 y_2 + b_3 y_3
\end{array}
\right]}_{2 \times 2}
```
- So a system
```{math}

\begin{align*}
ax + by &= u \\
cx + dy &= v
\end{align*}
```
in matrix form:
```{math}

\left[
\begin{array}{cc}
a & b \\
c & d
\end{array}\right]
\cdot
\left[
\begin{array}{c}
x \\
y
\end{array}
\right] =
\left[
\begin{array}{c}
u \\
v
\end{array}
\right]
```

+++

```{code-cell} ipython3
A = matrix(F256, [[1, 0, x], [x^3, 1, 0]])
B = matrix(F256, [[1, x], [x^2, x^3], [x^4, x^5]])

A, B
```

```{code-cell} ipython3
A * B
```

`show` formats the result:

```{code-cell} ipython3
show(A * B)
```

+++

:::{important}

When multiplying matrices, **order matters**!  Even when it is *possible* to switch order, the results might not be the same.  For example,

```{math}

\left[
\begin{array}{rr}
1 & 2 \\
0 & 0
\end{array}\right] \cdot
\left[
\begin{array}{rr}
1 & 0 \\
0 & -1
\end{array}\right] =
\left[
\begin{array}{rr}
1 & -2 \\
0 & 0
\end{array}\right] \qquad \text{ but } \qquad
\left[
\begin{array}{rr}
1 & 0 \\
0 & -1
\end{array}\right] \cdot
\left[
\begin{array}{rr}
1 & 2 \\
0 & 0
\end{array}\right] =
\left[
\begin{array}{rr}
1 & 2 \\
0 & 0
\end{array}\right]
```
:::

+++

### The Identity Matrix

- $I_n$ (or $I$): $n \times n$, $1$'s on the diagonal, $0$'s elsewhere.
- For $A$ $m \times n$: $A \cdot I_n = A$ and $I_m \cdot A = A$.

```{code-cell} ipython3
I_3 = identity_matrix(F256, 3)
I_3
```

+++

### The Inverse of a Matrix

- $A$ ($n \times n$, *square*) is *invertible* if there is $B$ with $AB = BA = I_n$; $B = A^{-1}$.
- Not all are: the zero matrix $O$ gives $OB = BO = O \neq I_n$.

```{code-cell} ipython3
O = zero_matrix(F256, 3)
O
```

```{code-cell} ipython3
O.is_invertible()
```

+++

```{code-cell} ipython3
A = matrix(F256, 2, [[X, 1], [X^3 + 1, X^6 + X + 1]])
A
```

```{code-cell} ipython3
A.is_invertible()
```

```{code-cell} ipython3
B = A^(-1)
B
```

```{code-cell} ipython3
A * B
```

```{code-cell} ipython3
B * A
```

+++

### Solving Linear Systems

- If the matrix of coefficients $A$ of
```{math}

\left[
\begin{array}{cc}
a & b \\
c & d
\end{array}\right]
\cdot
\left[
\begin{array}{c}
x \\
y
\end{array}
\right] =
\left[
\begin{array}{c}
u \\
v
\end{array}
\right]
```
is invertible, multiply both sides by $A^{-1}$:
```{math}

\left[
\begin{array}{c}
x \\
y
\end{array}
\right] =
I_2 \cdot
\left[
\begin{array}{c}
x \\
y
\end{array}
\right]
= A^{-1} \cdot A
\left[
\begin{array}{c}
x \\
y
\end{array}
\right] = A^{-1} \cdot
\left[
\begin{array}{c}
u \\
v
\end{array}
\right]
```
- Solution:
```{math}

\left[
\begin{array}{c}
x \\
y
\end{array}
\right] =  A^{-1} \cdot
\left[
\begin{array}{c}
u \\
v
\end{array}
\right]
```

+++

(sec-aes)=
## The Advanced Encryption Standard (AES)

- 1997: the [National Institute of Standards and Technology (NIST)](https://en.wikipedia.org/wiki/National_Institute_of_Standards_and_Technology) called for proposals for a new "standard" encryption algorithm.
- Winner: Rijndael, now (with minor changes) the [Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard). Very safe and quite fast.

+++

### Important Observations

1) The AES is the most widely used encryption method in use today!
2) The American National Security Agency allows the use of AES (in its strongest variant) for [top secret](https://en.wikipedia.org/wiki/Classified_information) classified data.  (This is a very strong testament for its security!)
3) The AES is a *symmetrical* cryptosystem, meaning that the same key is used both for encryption and decryption.  Therefore, it is usually used with a key exchange, such as the Elliptic Curve Diffie-Hellman Key Exchange (Chapter 16).
4) Unlike all the *public-key* cryptosystems covered in this book, the AES *is* [quantum resistant](https://en.wikipedia.org/wiki/Post-quantum_cryptography) when used with large enough keys!  Note, though, that [Grover's algorithm](https://en.wikipedia.org/wiki/Grover%27s_algorithm) (for quantum computers) halves the effective key length, which is why AES-256 is recommended for long-term quantum resistance.

:::{important}

Although we will implement the AES here using Sage, we will do it in a naive direct way.  There are more efficient ways to implement it, but the code presented should illustrate the process and ideas behind it.
:::

+++

### Confusion and Diffusion

- Two key ideas: [confusion and diffusion](https://en.wikipedia.org/wiki/Confusion_and_diffusion).
- **Confusion:** each bit of the encoded text depends on several parts of the key (obscures the connection).
- **Diffusion:** changing one bit of the original text changes about half the bits of the encoded text (and vice-versa). Protects against statistical attacks.

+++

### General Idea

- A [block cipher](https://en.wikipedia.org/wiki/Block_cipher): data broken into blocks, each encoded (as in Encrypting Large Numbers, Chapter 6).
- Block size: $128$ bits. Key sizes: $128$ (standard), $192$ or $256$ bits: AES-128, AES-192, AES-256. (NSA's CNSA 2.0 requires $256$-bit keys for national security systems.)
- Encryption in rounds; each round, except the last, has four layers:

1) Byte substitution (ByteSub).  (Provides confusion.)
2) Shift row (ShiftRow).  (Provides diffusion).
3) Mix column (MixCol).  (Provides diffusion).
4) Key addition.

- The last round has no mix column; there is an extra key addition at the beginning.

+++

### Number of Rounds

| Key size   | Number of rounds |
|:----------:|:----------------:|
| $128$ | $10$ |
| $192$ | $12$ |
| $256$ | $14$ |

- We illustrate only AES-128.

+++

### Blocks

- The $128$ bits of the block and of the key are split into $16$ *bytes* ($8$ bits each), placed along the columns:
```{math}

A =
\left[\begin{array}{cccc}
  A_0 & A_4 & A_8 & A_{12} \\
  A_1 & A_5 & A_9 & A_{13} \\
  A_2 & A_6 & A_{10} & A_{14} \\
  A_3 & A_7 & A_{11} & A_{15}
\end{array}\right]  \qquad \text{ and } \qquad
K = \left[\begin{array}{cccc}
  K_0 & K_4 & K_8 & K_{12} \\
  K_1 & K_5 & K_9 & K_{13} \\
  K_2 & K_6 & K_{10} & K_{14} \\
  K_3 & K_7 & K_{11} & K_{15}
\end{array}\right]
```
- Each byte is an element of $\mathbb{F}_{256}$: $[a_0, a_1, \ldots, a_7] \leftrightarrow a_0 + a_1 x + \cdots + a_7 x^7$.

+++

### First Key Addition

```{math}
A + K =
\left[\begin{array}{cccc}
  A_{0} + K_{0} & A_{4} + K_{4} & A_{8} + K_{8} & A_{12} + K_{12} \\
  A_{1} + K_{1} & A_{5} + K_{5} & A_{9} + K_{9} & A_{13} + K_{13} \\
  A_{2} + K_{2} & A_{6} + K_{6} & A_{10} + K_{10} & A_{14} + K_{14} \\
  A_{3} + K_{3} & A_{7} + K_{7} & A_{11} + K_{11} & A_{15} + K_{15}
\end{array}\right]
```
- Addition in $\mathbb{F}_{256}$. Call the result $B$ (entries $B_i$).

### Round Keys

- From $K$ we produce $10$ more keys $K^{(1)}, K^{(2)}, \ldots, K^{(10)}$, one per round (described below).

+++

(ssec-bytesub)=
### Byte Substitution

- The [Rijndael S-box](https://en.wikipedia.org/wiki/Rijndael_S-box) $S$, applied to each byte $B_i$ (in $\mathbb{F}_{256}$):
  1. replace $B_i$ by $B_i^{-1}$ if non-zero (unchanged if zero): $C_i = [c_0, c_1, \ldots, c_7]$ (bits);
  2. over $\mathbb{F}_2$:

```{math}
\left[\begin{array}{rrrrrrrr}
1 & 0 & 0 & 0 & 1 & 1 & 1 & 1 \\
1 & 1 & 0 & 0 & 0 & 1 & 1 & 1 \\
1 & 1 & 1 & 0 & 0 & 0 & 1 & 1 \\
1 & 1 & 1 & 1 & 0 & 0 & 0 & 1 \\
1 & 1 & 1 & 1 & 1 & 0 & 0 & 0 \\
0 & 1 & 1 & 1 & 1 & 1 & 0 & 0 \\
0 & 0 & 1 & 1 & 1 & 1 & 1 & 0 \\
0 & 0 & 0 & 1 & 1 & 1 & 1 & 1
\end{array}\right] \cdot
\left[
\begin{array}{c}
c_0 \\
c_1 \\
c_2 \\
c_3 \\
c_4 \\
c_5 \\
c_6 \\
c_7
\end{array}
\right] +
\left[
\begin{array}{c}
1 \\
1 \\
0 \\
0 \\
0 \\
1 \\
1\\
0
\end{array}
\right] =
\left[
\begin{array}{c}
d_0 \\
d_1 \\
d_2 \\
d_3 \\
d_4 \\
d_5 \\
d_6 \\
d_7
\end{array}
\right]
```

- $S(B_i) = D_i = [d_0, d_1, \ldots, d_7]$.

+++

In Sage:

```{code-cell} ipython3
def byte_subs(x):
    """
    Given an element of GF(256), applies the Rijndael S-box.

    INPUT: An element of GF(256).
    OUTPUT: The corresponding output of the S-box, also an element of GF(256).
    """
    S_M = matrix(
        GF(2),
        [
            [1, 0, 0, 0, 1, 1, 1, 1],
            [1, 1, 0, 0, 0, 1, 1, 1],
            [1, 1, 1, 0, 0, 0, 1, 1],
            [1, 1, 1, 1, 0, 0, 0, 1],
            [1, 1, 1, 1, 1, 0, 0, 0],
            [0, 1, 1, 1, 1, 1, 0, 0],
            [0, 0, 1, 1, 1, 1, 1, 0],
            [0, 0, 0, 1, 1, 1, 1, 1],
        ],
    )
    S_v = vector(GF(2), [1, 1, 0, 0, 0, 1, 1, 0])

    if x == 0:
        return bits_to_f256(S_v)

    c = vector(f256_to_bits(x^(-1)))

    return bits_to_f256(S_M * c + S_v)
```

- $S$ is defined on $8$ bits: could use a "look-up table" (a dictionary) with all $256$ outputs instead.

+++

### Inverting the S-Box

- Undo each step in reverse order. First, invert `S_M`:

```{code-cell} ipython3
S_M = matrix(
    GF(2),
    [
        [1, 0, 0, 0, 1, 1, 1, 1],
        [1, 1, 0, 0, 0, 1, 1, 1],
        [1, 1, 1, 0, 0, 0, 1, 1],
        [1, 1, 1, 1, 0, 0, 0, 1],
        [1, 1, 1, 1, 1, 0, 0, 0],
        [0, 1, 1, 1, 1, 1, 0, 0],
        [0, 0, 1, 1, 1, 1, 1, 0],
        [0, 0, 0, 1, 1, 1, 1, 1],
    ],
)

S_M_inv = S_M^(-1)
S_M_inv
```

- Hard-code it. In $\mathbb{F}_2$, adding and subtracting are the same ($1 = -1$): undo adding `S_v` by adding it again.

+++

```{code-cell} ipython3
def byte_subs_inv(x):
    """
    Given an element of GF(256), applies the inverse Rijndael S-box.

    INPUT: An element of GF(256).
    OUTPUT: The corresponding output of the inverse S-box, also an element of
            GF(256).
    """
    # create the field
    PR.<xx> = GF(2)[]
    f = xx^8 + xx^4 + xx^3 + xx + 1
    F256.<X> = GF(2^8, modulus=f)

    # the inverse matrix
    S_M_inv = matrix(
        GF(2),
        8,
        [
            [0, 0, 1, 0, 0, 1, 0, 1],
            [1, 0, 0, 1, 0, 0, 1, 0],
            [0, 1, 0, 0, 1, 0, 0, 1],
            [1, 0, 1, 0, 0, 1, 0, 0],
            [0, 1, 0, 1, 0, 0, 1, 0],
            [0, 0, 1, 0, 1, 0, 0, 1],
            [1, 0, 0, 1, 0, 1, 0, 0],
            [0, 1, 0, 0, 1, 0, 1, 0],
        ],
    )
    S_v = vector(GF(2), [1, 1, 0, 0, 0, 1, 1, 0])

    d = vector(GF(2), f256_to_bits(x))
    if d == S_v:
        return F256(0)

    c = S_M_inv * (d + S_v)

    y = bits_to_f256(c.list())

    return y^(-1)
```

Test:

```{code-cell} ipython3
x = F256.random_element()

byte_subs_inv(byte_subs(x)) == x
```

+++

### Shift Row

```{math}

\left[\begin{array}{llll}
  D_0 & D_4 & D_8 & D_{12} \\
  D_1 & D_5 & D_9 & D_{13} \\
  D_2 & D_6 & D_{10} & D_{14} \\
  D_3 & D_7 & D_{11} & D_{15}
\end{array}\right] \mapsto
\left[\begin{array}{llll}
  D_0 & D_4 & D_8 & D_{12} \\
  D_5 & D_9 & D_{13} & D_1 \\
  D_{10} & D_{14} & D_2 & D_6 \\
  D_{15} & D_3 & D_7 & D_{11}
\end{array}\right]
```

- First row intact; second shifted left by $1$ (wrapping), third by $2$, fourth by $3$. Result: $E$.

+++

```{code-cell} ipython3
def shift_rows(M):
    """
    Performs the shift rows step of the AES on a 4x4 matrix with entries in GF(256).

    INPUT: A 4x4 matrix M with entries in GF(256).
    OUTPUT: A 4x4 matrix with entries in GF(256), obtained by rotating the second
            row by 1 to the left, the third by 2, and the fourth by 3.
    """
    N = matrix(M)  # copy of M!
    for i in range(1, 4):
        N[i] = N[i][i:].concatenate(N[i][:i])
    return N
```

Inverse:

```{code-cell} ipython3
def shift_rows_inv(M):
    """
    Performs the inverse of the shift rows step of the AES on a 4x4 matrix with
    entries in GF(256).

    INPUT: A 4x4 matrix M with entries in GF(256).
    OUTPUT: A 4x4 matrix with entries in GF(256), obtained by rotating the second
            row by 3 to the left, the third by 2, and the fourth by 1.
    """
    N = matrix(M)
    for i in range(1, 4):
        N[i] = N[i][4 - i :].concatenate(N[i][: 4 - i])
    return N
```

+++

Test:

```{code-cell} ipython3
M = random_matrix(F256, 4)

shift_rows_inv(shift_rows(M)) == M
```

+++

### Mix Columns

- Replace $E$ by $F$ (entries in $\mathbb{F}_{256}$):
```{math}

\left[\begin{array}{cccc}
  F_0 & F_4 & F_8 & F_{12} \\
  F_1 & F_5 & F_9 & F_{13} \\
  F_2 & F_6 & F_{10} & F_{14} \\
  F_3 & F_7 & F_{11} & F_{15}
\end{array}\right] =
\left[\begin{array}{cccc}
  x & x+1 & 1 & 1 \\
  1 & x & x+1 & 1 \\
  1 & 1 & x & x+1 \\
  x+1 & 1 & 1 & x
\end{array}\right] \cdot
\left[\begin{array}{cccc}
  E_0 & E_4 & E_8 & E_{12} \\
  E_1 & E_5 & E_9 & E_{13} \\
  E_2 & E_6 & E_{10} & E_{14} \\
  E_3 & E_7 & E_{11} & E_{15}
\end{array}\right],
```

+++

```{code-cell} ipython3
def mix_cols(M):
    """
    Performs the mix columns step of the AES on a 4x4 matrix with entries in
    GF(256).

    INPUT: A 4x4 matrix M with entries in GF(256).
    OUTPUT: A 4x4 matrix with entries in GF(256), obtained by multiplying it on
            the left by
            matrix(GF(256), [[X, X + 1, 1, 1], [1, X, X + 1, 1], [1, 1, X, X + 1], [X + 1, 1, 1, X]])
            where X^8 + X^4 + X^3 + X + 1 = 0.
    """
    F256 = parent(M[0, 0])
    X = F256.0
    N = matrix(F256, [[X, X + 1, 1, 1], [1, X, X + 1, 1], [1, 1, X, X + 1], [X + 1, 1, 1, X]])
    return N * M
```

Invert the matrix:

```{code-cell} ipython3
matrix(
    F256, [[X, X + 1, 1, 1], [1, X, X + 1, 1], [1, 1, X, X + 1], [X + 1, 1, 1, X]]
)^(-1)
```

+++

Hard-coded:

```{code-cell} ipython3
def mix_cols_inv(M):
    """
    Performs the inverse of the mix columns step of the AES on a 4x4 matrix with
    entries in GF(256).

    INPUT: A 4x4 matrix M with entries in GF(256).
    OUTPUT: A 4x4 matrix with entries in GF(256), obtained by multiplying it on
            the left by 
             matrix(
                GF(256),
                4,
                [
                    X ^ 3 + X ^ 2 + X,
                    X ^ 3 + X + 1,
                    X ^ 3 + X ^ 2 + 1,
                    X ^ 3 + 1,
                    X ^ 3 + 1,
                    X ^ 3 + X ^ 2 + X,
                    X ^ 3 + X + 1,
                    X ^ 3 + X ^ 2 + 1,
                    X ^ 3 + X ^ 2 + 1,
                    X ^ 3 + 1,
                    X ^ 3 + X ^ 2 + X,
                    X ^ 3 + X + 1,
                    X ^ 3 + X + 1,
                    X ^ 3 + X ^ 2 + 1,
                    X ^ 3 + 1,
                    X ^ 3 + X ^ 2 + X,
                ],
            )
            where X^8 + X^4 + X^3 + X + 1 = 0.
    """
    PR.<x> = GF(2)[]
    f = x^8 + x^4 + x^3 + x + 1
    F256.<X> = GF(2^8, modulus=f)

    N = matrix(
        F256,
        4,
        [
            X ^ 3 + X ^ 2 + X,
            X ^ 3 + X + 1,
            X ^ 3 + X ^ 2 + 1,
            X ^ 3 + 1,
            X ^ 3 + 1,
            X ^ 3 + X ^ 2 + X,
            X ^ 3 + X + 1,
            X ^ 3 + X ^ 2 + 1,
            X ^ 3 + X ^ 2 + 1,
            X ^ 3 + 1,
            X ^ 3 + X ^ 2 + X,
            X ^ 3 + X + 1,
            X ^ 3 + X + 1,
            X ^ 3 + X ^ 2 + 1,
            X ^ 3 + 1,
            X ^ 3 + X ^ 2 + X,
        ],
    )

    return N * M
```

+++

Test:

```{code-cell} ipython3
M = random_matrix(F256, 4)

mix_cols_inv(mix_cols(M)) == M
```

+++

### Key Addition

- Add the round key $K^{(i)}$ to $F$ (in $\mathbb{F}_{256}$):
```{math}

\left[\begin{array}{cccc}
  F_0 & F_4 & F_8 & F_{12} \\
  F_1 & F_5 & F_9 & F_{13} \\
  F_2 & F_6 & F_{10} & F_{14} \\
  F_3 & F_7 & F_{11} & F_{15}
\end{array}\right] +
\left[
\begin{array}{cccc}
  K^{(i)}_0 & K^{(i)}_4 & K^{(i)}_8 & K^{(i)}_{12} \\
  K^{(i)}_1 & K^{(i)}_5 & K^{(i)}_9 & K^{(i)}_{13} \\
  K^{(i)}_2 & K^{(i)}_6 & K^{(i)}_{10} & K^{(i)}_{14} \\
  K^{(i)}_3 & K^{(i)}_7 & K^{(i)}_{11} & K^{(i)}_{15}
\end{array}\right] =
\left[\begin{array}{cccc}
  F_{0} + K^{(i)}_0 & F_{4} + K^{(i)}_4 & F_{8} + K^{(i)}_8 & F_{12} + K^{(i)}_{12} \\
  F_{1} + K^{(i)}_1 & F_{5} + K^{(i)}_5 & F_{9} + K^{(i)}_9 & F_{13} + K^{(i)}_{13} \\
  F_{2} + K^{(i)}_2 & F_{6} + K^{(i)}_6 & F_{10} + K^{(i)}_{10} & F_{14} + K^{(i)}_{14} \\
  F_{3} + K^{(i)}_3 & F_{7} + K^{(i)}_7 & F_{11} + K^{(i)}_{11} & F_{15} + K^{(i)}_{15}
\end{array}\right].
```
- Adding = subtracting (over $\mathbb{F}_2$): undo a key addition by adding the key again.

+++

### Round Key Generation

- Start with the $4$ columns of $K$: $W(0)$, $W(1)$, $W(2)$, $W(3)$. Add columns recursively until $44$ columns: columns $5$–$8$ are $K^{(1)}$, $9$–$12$ are $K^{(2)}$, etc.
- If $4 \nmid (i+1)$: $W(i+1) = W(i - 3) + W(i)$ (entrywise, in $\mathbb{F}_{256}$).
- If $4 \mid (i+1)$: $W(i + 1) = W(i - 3) + T(W(i))$, where
```{math}
T \left(
\left[
\begin{array}{c}
a \\
b \\
c \\
d
\end{array}
\right]
\right)
=
\left[
\begin{array}{c}
x^{(i - 3)/4} + S(b) \\
S(c) \\
S(d) \\
S(a)
\end{array}
\right],
```
and $S$ is the [Rijndael $S$-box](#ssec-bytesub). ($(i-3)/4$ is an integer.)

+++

```{code-cell} ipython3
def round_key_gen(K):
    """
    Given a 4x4 matrix K that represents the key for the AES, generates all the
    ten extra round keys.

    INPUT: A 4x4 matrix K with entries in GF(256).
    OUTPUT: A list of 11 4x4 matrices in GF(256) corresponding to K and the ten
            extra round keys for the layers of the AES.
    """
    F256 = parent(K[0, 0])
    X = F256.0
    KK = matrix(K)
    for i in range(3, 43):
        if (i + 1) % 4 != 0:
            new_col = KK[:, i - 3] + KK[:, i]
            KK = KK.augment(new_col)
        else:
            new_col = KK[:, i]

            new_col.swap_rows(0, 1)
            new_col.swap_rows(1, 2)
            new_col.swap_rows(2, 3)

            for j in range(4):
                new_col[j, 0] = byte_subs(new_col[j, 0])

            new_col[0, 0] += X^((i - 3) // 4)

            new_col += KK[:, i - 3]

            KK = KK.augment(new_col)
    return [KK[:, i : (i + 4)] for i in range(0, 41, 4)]
```

+++

### Encryption and Decryption

- Key and plaintext given as integers: convert to $4 \times 4$ matrices over $\mathbb{F}_{256}$ and back.

```{code-cell} ipython3
def int128_to_f256_mat(n):
    """
    Given a 128-bit integer, break into 16 bytes [b_0, b_1, ..., b_15], convert
    each byte b_i to an element of GF(256) A_i, and return the matrix
    [A_0  A_4  A_8  A_12]
    [A_1  A_5  A_9  A_13]
    [A_2  A_6  A_10 A_14]
    [A_3  A_7  A_11 A_15]

    INPUT: A 128-bit integer n.
    OUTPUT: A 4x4 matrix with entries in GF(256) that correspond to bytes of n,
            arranged by columns.
    """
    n = ZZ(n)  # make sure it is a Sage integer

    # create GF(256)
    PR.<x> = GF(2)[]
    f = x^8 + x^4 + x^3 + x + 1
    F256.<X> = GF(2^8, modulus=f)

    list_bytes = n.digits(base=256)
    list_bytes.extend((16 - len(list_bytes)) * [0])  # add extra zeros if necessary
    list_f256 = [int_to_f256(x) for x in list_bytes]

    return matrix(F256, 4, 4, list_f256).transpose()  # transpose to arrange in cols

def f256_mat_to_int128(M):
    """
    Given a 4x4 matrix with entries in GF(256), convert each entry to a byte, then
    make a 128-bit integer by putting the bytes together by columns.

    INPUT: A 4x4 matrix M with entries in GF(256).
    OUTPUT: A 128-bit integer obtained by converting each entry of M to a byte, then
    making a 128-bit integer by putting the bytes together by columns.
    """
    list_bytes = [f256_to_int(x) for x in M.transpose().list()]
    return sum(x * 256^i for i, x in enumerate(list_bytes))
```

+++

Inverses?

```{code-cell} ipython3
n = randint(0, 2^128 - 1)
f256_mat_to_int128(int128_to_f256_mat(n)) == n
```

```{code-cell} ipython3
M = random_matrix(F256, 4, 4)
int128_to_f256_mat(f256_mat_to_int128(M)) == M
```

+++

### Encryption

```{code-cell} ipython3
def aes128_enc(n, k):
    """
    Given a 128-bit integer n to be encrypted and a 128-bit key, use the AES to
    encrypt n.

    INPUTS:
    * A 128-bit integer to be encrypted (the plaintext).
    * A 128-bit key (also an integer).

    OUTPUT: The encrypted n (the ciphertext), also a 128-bit integer.
    """
    # create GF(256)
    PR.<x> = GF(2)[]
    f = x^8 + x^4 + x^3 + x + 1
    F256.<X> = GF(2^8, modulus=f)

    # generate round keys
    list_K = round_key_gen(int128_to_f256_mat(k))

    # convert n to matrix
    M = int128_to_f256_mat(n)

    # start
    M += list_K[0]

    # rounds
    for i in range(1, 10):
        M = matrix(F256, 4, 4, [byte_subs(x) for x in M.list()])  # byte subst.
        M = shift_rows(M)  # shift rows
        M = mix_cols(M)  # mix cols
        M += list_K[i]  # add key

    # last round
    M = matrix(F256, 4, 4, [byte_subs(x) for x in M.list()])  # byte subst.
    M = shift_rows(M)  # shift row
    M += list_K[10]  # add key

    return f256_mat_to_int128(M)
```

+++

### Decryption

```{code-cell} ipython3
def aes128_dec(n, k):
    """
    Given a 128-bit integer n to be decrypted and a 128-bit key, use the AES to
    decrypt n.

    INPUTS:
    * A 128-bit integer to be decrypted (the ciphertext).
    * A 128-bit key (also an integer).

    OUTPUT: The decrypted n (the plaintext), also a 128-bit integer.
    """
    # create GF(256)
    PR.<x> = GF(2)[]
    f = x^8 + x^4 + x^3 + x + 1
    F256.<X> = GF(2^8, modulus=f)

    # generate round keys
    list_K = round_key_gen(int128_to_f256_mat(k))

    # convert n to matrix
    M = int128_to_f256_mat(n)

    # undo the last round
    M += list_K[10]  # undo add key
    M = shift_rows_inv(M)  # undo shift rows
    M =  matrix(F256, 4, 4, [byte_subs_inv(x) for x in M.list()])  # undo byte subs

    # rounds
    for i in range(9, 0, -1):
        M += list_K[i]  # undo add round key
        M = mix_cols_inv(M)  # undo mix cols
        M = shift_rows_inv(M)  # undo shift rows
        M =  matrix(F256, 4, 4, [byte_subs_inv(x) for x in M.list()])  # undo byte subs

    M += list_K[0]  # undo initial add key

    return f256_mat_to_int128(M)
```

+++

### Test

Random $128$-bit integer and key:

```{code-cell} ipython3
n = randint(0, 2^128 - 1)
k = randint(0, 2^128 - 1)

n, k
```

```{code-cell} ipython3
encrypted_n = aes128_enc(n, k)
encrypted_n
```

Decrypt:

```{code-cell} ipython3
aes128_dec(encrypted_n, k) == n  # use same key!
```

It works!

+++

### Official Test

- [Federal Information Processing Standards (FIPS) Publication 197](https://nvlpubs.nist.gov/nistpubs/fips/nist.fips.197.pdf) (which introduced the AES), Appendix C.1, in [hexadecimal (base 16)](https://en.wikipedia.org/wiki/Hexadecimal) (Chapter 2):
```{math}
\begin{align*}
  &\text{plaintext}: & & 00112233445566778899AABBCCDDEEFF \\
  &\text{key}: & & 000102030405060708090A0B0C0D0E0F
\end{align*}
```
- Ciphertext should be $69C4E0D86A7B0430D8CDB78070B4C55A$:

```{code-cell} ipython3
plaintext_string = "00112233445566778899AABBCCDDEEFF"
key_string = "000102030405060708090A0B0C0D0E0F"

# make them into integers  -- the "little" option follows our convention
# where the most significant digit is the last in the array.
plaintext = ZZ(int.from_bytes(bytes.fromhex(plaintext_string), "little"))
key = ZZ(int.from_bytes(bytes.fromhex(key_string), "little"))

# test our aes128_enc function (using upper since Sage uses lowercase characters for hex)
int(aes128_enc(plaintext, key)).to_bytes(16, "little").hex().upper() == "69C4E0D86A7B0430D8CDB78070B4C55A"
```

It also works!
