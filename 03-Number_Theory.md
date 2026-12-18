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

(ch-number_theory)=
# Number Theory

+++

## What is Number Theory?

- [Number Theory](https://en.wikipedia.org/wiki/Number_theory): the study of the integers
  ```{math}
  \mathbb{Z} = \{\ldots -3, -2, -1, 0, 1, 2, 3, \ldots\}.
  ```
- One of the oldest branches of mathematics; *prime numbers* play a central role.
- For a long time, few concrete applications. [G. H. Hardy](https://en.wikipedia.org/wiki/G._H._Hardy) called it "useless":

> I have never done anything 'useful'. No discovery of mine has made, or is likely to make, directly or indirectly, for good **or ill**, the least difference to the amenity of the world.

- With computers came many applications, most notably **cryptography**.
- We will learn the basics (concretely and computationally) before the applications.

+++

## Bibliography

Good introductory texts:

1) William Stein's [Elementary Number Theory](https://wstein.org/ent/): uses Sage (Stein created Sage!); freely available; a good "companion".
2) Niven, Zuckerman, and Montgomery's [An Introduction to the Theory of Numbers](https://www.amazon.com/Introduction-Theory-Numbers-Ivan-Niven/dp/0471625469): a classic.
3) Kenneth Rosen's [Elementary Number Theory and Its Applications](https://www.pearson.com/en-us/subject-catalog/p/elementary-number-theory/P200000007112/9780135696897): includes cryptography.
4) Ireland and Rosen's [A Classical Introduction to Modern Number Theory](https://link.springer.com/book/10.1007/978-1-4757-2103-4): more advanced, very well written.

+++

(sec-long_div)=
## Long Division

:::{prf:theorem} Long Division
:label: th-long_division

Given $a,b \in \mathbb{Z}$, with $b \neq 0$, there is a *unique* pair of integers $(q,r)$ such that $a=bq+r$ and $r \in \{0, 1, 2, \ldots, |b|-1\}$.
:::

- $q$: **quotient**; $r$: **remainder**.
- $\in$ means "*belongs to*"; $|b|$ is the *absolute value* of $b$.
- For $a, b > 0$: subtract $b$ from $a$ until what is left is less than $b$.
  - number of subtractions = $q$; what is left = $r$.

+++

:::{prf:example}  Long Division
:nonumber:

What are the quotient and remainder of $182$ when divided by $37$?
:::

```{code-cell} ipython3
a, b = 182, 37
a - b, a - 2*b, a - 3*b, a - 4*b
```

$34 < 37$, so:

```{math}
182 = 37 \cdot \underbrace{4}_{\text{quotient}} + \underbrace{34}_{\text{remainder}}.
```

+++

### Automating It

```{code-cell} ipython3
def positive_long_div(a, b):
    """
    Given two positive integers a and b, return the quotient and remainder
    of the long division of a by b.

    INPUTS:
    a: the dividend (positive integer)
    b: the divisor (positive integer)

    OUTPUT:
    (q, r): q the quotient and r the remainder of the long division of a by b.
    """
    q = 0  # initialize the quotient as 0
    r = a  # initialize the remainder as a
    while r >= b:
        q += 1
        r -= b
    return (q, r)
```

```{code-cell} ipython3
positive_long_div(182, 37)
```

```{code-cell} ipython3
positive_long_div(5, 7)  # a < b: quotient 0, remainder a
```

+++

### Negative Dividends

- Still want $0 \leq r \leq b - 1$: **add** $b$ until we get a non-negative number.

```{code-cell} ipython3
a, b = -182, 37
a + b, a + 2*b, a + 3*b, a + 4*b, a + 5*b
```

```{math}
-182 = 37 \cdot \underbrace{(-5)}_{\text{quotient}} + \underbrace{3}_{\text{remainder}}.
```

- (We won't bother with negative $b$: rather unusual.)

+++

```{code-cell} ipython3
def long_div(a, b):
    """
    Given an integer a and a positive integer b, return the quotient and remainder
    of the long division of a by b.

    INPUTS:
    a: the dividend (integer)
    b: the divisor (positive integer)

    OUTPUT:
    (q, r): q the quotient and r the remainder of the long division of a by b.
    """
    if a >= 0:
        q = 0  # initialize the quotient as 0
        r = a  # initialize the remainder as a
        while r >= b:
            q += 1
            r -= b
        return (q, r)

    # no need for else, as we only get here when a < 0:
    q = -1  # initialize the quotient as -1
    r = a + b  # initialize the remainder as a + b
    while r < 0:
        q -= 1
        r += b
    return (q, r)
```

```{code-cell} ipython3
long_div(182, 37), long_div(-182, 37)
```

+++

### Sage's Builtin Tools

- Good exercise in [algorithmic](https://en.wikipedia.org/wiki/Algorithm) thinking, but: `//` gives the quotient, `%` the remainder.

```{code-cell} ipython3
182 // 37, 182 % 37
```

```{code-cell} ipython3
-182 // 37, -182 % 37
```

```{code-cell} ipython3
help(divmod)
```

+++

### Testing Our Function

```{code-cell} ipython3
number_of_tests = 1_000
max_int = 1_000_000
for _ in range(number_of_tests):
    a = randint(-max_int, max_int)
    b = randint(1, max_int)  # it cannot be zero!
    result = long_div(a, b)  # my result
    expected = divmod(a, b)  # Sage's
    if result != expected:  # check for problems and print data!
        print(f"Failed for {a = } and {b = }.")
        print(f"Sage's result: {expected}.")
        print(f"My result:     {result}")
        break  # stop!
else:  # runs when for loop ended without break!!!!!
    print("It worked (for all tests)!")
```

```{important}
`for`-loops can have an `else`: it runs when the loop ends **without** a `break`. (A better name would be `nobreak`.)
```

+++

### Divisibility

:::{prf:definition} Divisibility

We say that $b$ *divides* $a$ if the remainder of the long division of $a$ by $b$ is zero, or, equivalently, if there is an integer $q$ such that $a = bq$.

If "$b$ divides $a$", we can also say:
* $b$ is a *factor* of $a$, or
* $a$ is a *multiple* of $b$.

(They all mean the same thing.)

**Notation:** We write $b \mid a$ for "$b$ divides $a$".
:::

:::{attention}
$b / a$ is a *number* ($b$ divided by $a$); $b \mid a$ is a *boolean* ($b$ divides $a$).
:::

- In Sage/Python: `b` divides `a` exactly when `a % b == 0`.

+++

(sec-primes)=
## Primes

:::{prf:definition} Prime and Composite
:nonumber:

A positive integer $p$ is *prime* if it is not $1$ and its only positive divisors are $1$ and $p$ itself.  Integers greater than $1$ that are not prime are called *composite*.
:::

:::{note}
$1$ is *neither* prime nor composite!
:::

- First five primes: $2$, $3$, $5$, $7$, $11$.
- $4$ is composite ($2 \mid 4$).
- **Testing primality** is a very important problem in Number Theory.

+++

### A Naive Primality Test

Look for all possible divisors:

```{code-cell} ipython3
def prime_test(n):
    """
    Given an integer n >= 1, returns True if n is prime and False
    if it is not.

    INPUT:
    n: number to be tested for primality (integer >= 1).

    OUTPUT:
    boolean for whether or not n is prime.
    """
    # 1 is not prime
    if n == 1:
        return False
    # we do n = 2 separately
    if n == 2:
        return True
    # now, test for divisors
    for div in xsrange(2, n):  # stops at n-1
        if n % div == 0:  # found divisor
            return False
    # if we get here, no divisor was found and the number is prime!
    return True
```

```{code-cell} ipython3
for n in xsrange(2, 20):
    if prime_test(n):
        print(f"{n = } is prime!")
    else:
        print(f"{n = } is composite.")
```

+++

It works, but it is (relatively) **slow**:

```{code-cell} ipython3
!inxi --system --cpu --memory
```

$30{,}000{,}001$ is prime:

```{code-cell} ipython3
%%time
prime_test(3 * 10^7 + 1)
```

+++

### Only Test up to $\sqrt{n}$

- Suppose $n = a \cdot b$, with $1 < a \leq b < n$.
- If $a > \sqrt{n}$, then $b > \sqrt{n}$, and
  ```{math}
  n = a \cdot b > \sqrt{n} \cdot \sqrt{n} = n,
  ```
  **impossible!**
- So: if $n$ is composite, its **smallest divisor is $\leq \sqrt{n}$**.
- Only test divisors up to $\sqrt{n}$: about $\sqrt{n}$ divisions instead of $n - 2$.
  - For $n = 30{,}000{,}001$: $5{,}476$ instead of $29{,}999{,}999$!

+++

```{code-cell} ipython3
def prime_test_2(n):
    """
    Given an integer n >= 1, returns True if n is prime and False
    if it is not.

    INPUT:
    n: number to be tested for primality (integer >= 1).

    OUTPUT:
    boolean for whether or not n is prime.
    """
    # 1 is not prime
    if n == 1:
        return False
    # we do n = 2 separately
    if n == 2:
        return True
    # now, test for divisors
    for div in xsrange(2, floor(sqrt(n)) + 1):  # stops at sqrt(n)  (NOTE the "+1")
        if n % div == 0:  # found divisor
            return False
    # if we get here, no divisor was found and the number is prime!
    return True
```

```{code-cell} ipython3
%%time
prime_test_2(3 * 10^7 + 1)
```

```{important}
A simple mathematical idea gave a *huge* improvement. Knowing math can have a much greater impact on your code than coding tricks!
```

+++

## The Sieve of Eratosthenes

- Natural idea: after testing $2$, skip all even numbers (cuts the time in *half*).
- After $3$, skip multiples of $3$; then $5$, $7$, $11$, ...
- So we only need to divide by **primes**! But we don't know which numbers are prime yet...
- [Sieve of Eratosthenes](https://en.wikipedia.org/wiki/Sieve_of_Eratosthenes):
  - uses this idea, with **no divisions**;
  - more memory intensive (stores all numbers up to $n$);
  - gives *all* primes *up to* $n$.

+++

### Example: Is $101$ Prime?

List all integers from $2$ to $101$:

```{math}
\begin{array}{rrrrrrrrrr}
2 & 3 & 4 & 5 & 6 & 7 & 8 & 9 & 10 & 11 \\
12 & 13 & 14 & 15 & 16 & 17 & 18 & 19 & 20 & 21 \\
22 & 23 & 24 & 25 & 26 & 27 & 28 & 29 & 30 & 31 \\
32 & 33 & 34 & 35 & 36 & 37 & 38 & 39 & 40 & 41 \\
42 & 43 & 44 & 45 & 46 & 47 & 48 & 49 & 50 & 51 \\
52 & 53 & 54 & 55 & 56 & 57 & 58 & 59 & 60 & 61 \\
62 & 63 & 64 & 65 & 66 & 67 & 68 & 69 & 70 & 71 \\
72 & 73 & 74 & 75 & 76 & 77 & 78 & 79 & 80 & 81 \\
82 & 83 & 84 & 85 & 86 & 87 & 88 & 89 & 90 & 91 \\
92 & 93 & 94 & 95 & 96 & 97 & 98 & 99 & 100 & 101
\end{array}
```

+++

$2$ is prime: cross out its multiples (every other element):

```{math}
\begin{array}{rrrrrrrrrr}
{\color{red} 2} & 3 & {\color{gray} \cancel{4}} & 5 & {\color{gray} \cancel{6}} & 7 & {\color{gray} \cancel{8}} & 9 & {\color{gray} \cancel{10}} & 11 \\
{\color{gray} \cancel{12}} & 13 & {\color{gray} \cancel{14}} & 15 & {\color{gray} \cancel{16}} & 17 & {\color{gray} \cancel{18}} & 19 & {\color{gray} \cancel{20}} & 21 \\
{\color{gray} \cancel{22}} & 23 & {\color{gray} \cancel{24}} & 25 & {\color{gray} \cancel{26}} & 27 & {\color{gray} \cancel{28}} & 29 & {\color{gray} \cancel{30}} & 31 \\
{\color{gray} \cancel{32}} & 33 & {\color{gray} \cancel{34}} & 35 & {\color{gray} \cancel{36}} & 37 & {\color{gray} \cancel{38}} & 39 & {\color{gray} \cancel{40}} & 41 \\
{\color{gray} \cancel{42}} & 43 & {\color{gray} \cancel{44}} & 45 & {\color{gray} \cancel{46}} & 47 & {\color{gray} \cancel{48}} & 49 & {\color{gray} \cancel{50}} & 51 \\
{\color{gray} \cancel{52}} & 53 & {\color{gray} \cancel{54}} & 55 & {\color{gray} \cancel{56}} & 57 & {\color{gray} \cancel{58}} & 59 & {\color{gray} \cancel{60}} & 61 \\
{\color{gray} \cancel{62}} & 63 & {\color{gray} \cancel{64}} & 65 & {\color{gray} \cancel{66}} & 67 & {\color{gray} \cancel{68}} & 69 & {\color{gray} \cancel{70}} & 71 \\
{\color{gray} \cancel{72}} & 73 & {\color{gray} \cancel{74}} & 75 & {\color{gray} \cancel{76}} & 77 & {\color{gray} \cancel{78}} & 79 & {\color{gray} \cancel{80}} & 81 \\
{\color{gray} \cancel{82}} & 83 & {\color{gray} \cancel{84}} & 85 & {\color{gray} \cancel{86}} & 87 & {\color{gray} \cancel{88}} & 89 & {\color{gray} \cancel{90}} & 91 \\
{\color{gray} \cancel{92}} & 93 & {\color{gray} \cancel{94}} & 95 & {\color{gray} \cancel{96}} & 97 & {\color{gray} \cancel{98}} & 99 & {\color{gray} \cancel{100}} & 101
\end{array}
```

+++

Next uncrossed, $3$, is prime: cross out its multiples (step size $3$):

```{math}
\begin{array}{rrrrrrrrrr}
{\color{red} 2} & {\color{red}3 } & {\color{gray} \cancel{4}} & 5 & {\color{gray} \cancel{6}} & 7 & {\color{gray} \cancel{8}} & {\color{gray} \cancel{9}} & {\color{gray} \cancel{10}} & 11 \\
{\color{gray} \cancel{12}} & 13 & {\color{gray} \cancel{14}} & {\color{gray} \cancel{15}} & {\color{gray} \cancel{16}} & 17 & {\color{gray} \cancel{18}} & 19 & {\color{gray} \cancel{20}} & {\color{gray} \cancel{21}} \\
{\color{gray} \cancel{22}} & 23 & {\color{gray} \cancel{24}} & 25 & {\color{gray} \cancel{26}} & {\color{gray} \cancel{27}} & {\color{gray} \cancel{28}} & 29 & {\color{gray} \cancel{30}} & 31 \\
{\color{gray} \cancel{32}} & {\color{gray} \cancel{33}} & {\color{gray} \cancel{34}} & 35 & {\color{gray} \cancel{36}} & 37 & {\color{gray} \cancel{38}} & {\color{gray} \cancel{39}} & {\color{gray} \cancel{40}} & 41 \\
{\color{gray} \cancel{42}} & 43 & {\color{gray} \cancel{44}} & {\color{gray} \cancel{45}} & {\color{gray} \cancel{46}} & 47 & {\color{gray} \cancel{48}} & 49 & {\color{gray} \cancel{50}} & {\color{gray} \cancel{51}} \\
{\color{gray} \cancel{52}} & 53 & {\color{gray} \cancel{54}} & 55 & {\color{gray} \cancel{56}} & {\color{gray} \cancel{57}} & {\color{gray} \cancel{58}} & 59 & {\color{gray} \cancel{60}} & 61 \\
{\color{gray} \cancel{62}} & {\color{gray} \cancel{63}} & {\color{gray} \cancel{64}} & 65 & {\color{gray} \cancel{66}} & 67 & {\color{gray} \cancel{68}} & {\color{gray} \cancel{69}} & {\color{gray} \cancel{70}} & 71 \\
{\color{gray} \cancel{72}} & 73 & {\color{gray} \cancel{74}} & {\color{gray} \cancel{75}} & {\color{gray} \cancel{76}} & 77 & {\color{gray} \cancel{78}} & 79 & {\color{gray} \cancel{80}} & {\color{gray} \cancel{81}} \\
{\color{gray} \cancel{82}} & 83 & {\color{gray} \cancel{84}} & 85 & {\color{gray} \cancel{86}} & {\color{gray} \cancel{87}} & {\color{gray} \cancel{88}} & 89 & {\color{gray} \cancel{90}} & 91 \\
{\color{gray} \cancel{92}} & {\color{gray} \cancel{93}} & {\color{gray} \cancel{94}} & 95 & {\color{gray} \cancel{96}} & 97 & {\color{gray} \cancel{98}} & {\color{gray} \cancel{99}} & {\color{gray} \cancel{100}} & 101
\end{array}
```

+++

### Start Crossing at $p^2$

- When we reach a prime $p$, start crossing at $p^2$ (not $2p$):
  - if $1 < k < p$, then $k$ has a smaller prime factor, so $k \cdot p$ was already crossed out.

$5$ is prime: cross out multiples starting at $5^2 = 25$:

```{math}
\begin{array}{rrrrrrrrrr}
{\color{red} 2} & {\color{red}3 } & {\color{gray} \cancel{4}} & {\color{red} 5} & {\color{gray} \cancel{6}} & 7 & {\color{gray} \cancel{8}} & {\color{gray} \cancel{9}} & {\color{gray} \cancel{10}} & 11 \\
{\color{gray} \cancel{12}} & 13 & {\color{gray} \cancel{14}} & {\color{gray} \cancel{15}} & {\color{gray} \cancel{16}} & 17 & {\color{gray} \cancel{18}} & 19 & {\color{gray} \cancel{20}} & {\color{gray} \cancel{21}} \\
{\color{gray} \cancel{22}} & 23 & {\color{gray} \cancel{24}} & {\color{gray} \cancel{25}} & {\color{gray} \cancel{26}} & {\color{gray} \cancel{27}} & {\color{gray} \cancel{28}} & 29 & {\color{gray} \cancel{30}} & 31 \\
{\color{gray} \cancel{32}} & {\color{gray} \cancel{33}} & {\color{gray} \cancel{34}} & {\color{gray} \cancel{35}} & {\color{gray} \cancel{36}} & 37 & {\color{gray} \cancel{38}} & {\color{gray} \cancel{39}} & {\color{gray} \cancel{40}} & 41 \\
{\color{gray} \cancel{42}} & 43 & {\color{gray} \cancel{44}} & {\color{gray} \cancel{45}} & {\color{gray} \cancel{46}} & 47 & {\color{gray} \cancel{48}} & 49 & {\color{gray} \cancel{50}} & {\color{gray} \cancel{51}} \\
{\color{gray} \cancel{52}} & 53 & {\color{gray} \cancel{54}} & {\color{gray} \cancel{55}} & {\color{gray} \cancel{56}} & {\color{gray} \cancel{57}} & {\color{gray} \cancel{58}} & 59 & {\color{gray} \cancel{60}} & 61 \\
{\color{gray} \cancel{62}} & {\color{gray} \cancel{63}} & {\color{gray} \cancel{64}} & {\color{gray} \cancel{65}} & {\color{gray} \cancel{66}} & 67 & {\color{gray} \cancel{68}} & {\color{gray} \cancel{69}} & {\color{gray} \cancel{70}} & 71 \\
{\color{gray} \cancel{72}} & 73 & {\color{gray} \cancel{74}} & {\color{gray} \cancel{75}} & {\color{gray} \cancel{76}} & 77 & {\color{gray} \cancel{78}} & 79 & {\color{gray} \cancel{80}} & {\color{gray} \cancel{81}} \\
{\color{gray} \cancel{82}} & 83 & {\color{gray} \cancel{84}} & {\color{gray} \cancel{85}} & {\color{gray} \cancel{86}} & {\color{gray} \cancel{87}} & {\color{gray} \cancel{88}} & 89 & {\color{gray} \cancel{90}} & 91 \\
{\color{gray} \cancel{92}} & {\color{gray} \cancel{93}} & {\color{gray} \cancel{94}} & {\color{gray} \cancel{95}} & {\color{gray} \cancel{96}} & 97 & {\color{gray} \cancel{98}} & {\color{gray} \cancel{99}} & {\color{gray} \cancel{100}} & 101
\end{array}
```

+++

Then $7$ (starting at $49$):

```{math}
\begin{array}{rrrrrrrrrr}
{\color{red} 2} & {\color{red}3 } & {\color{gray} \cancel{4}} & {\color{red} 5} & {\color{gray} \cancel{6}} & {\color{red} 7} & {\color{gray} \cancel{8}} & {\color{gray} \cancel{9}} & {\color{gray} \cancel{10}} & 11 \\
{\color{gray} \cancel{12}} & 13 & {\color{gray} \cancel{14}} & {\color{gray} \cancel{15}} & {\color{gray} \cancel{16}} & 17 & {\color{gray} \cancel{18}} & 19 & {\color{gray} \cancel{20}} & {\color{gray} \cancel{21}} \\
{\color{gray} \cancel{22}} & 23 & {\color{gray} \cancel{24}} & {\color{gray} \cancel{25}} & {\color{gray} \cancel{26}} & {\color{gray} \cancel{27}} & {\color{gray} \cancel{28}} & 29 & {\color{gray} \cancel{30}} & 31 \\
{\color{gray} \cancel{32}} & {\color{gray} \cancel{33}} & {\color{gray} \cancel{34}} & {\color{gray} \cancel{35}} & {\color{gray} \cancel{36}} & 37 & {\color{gray} \cancel{38}} & {\color{gray} \cancel{39}} & {\color{gray} \cancel{40}} & 41 \\
{\color{gray} \cancel{42}} & 43 & {\color{gray} \cancel{44}} & {\color{gray} \cancel{45}} & {\color{gray} \cancel{46}} & 47 & {\color{gray} \cancel{48}} & {\color{gray} \cancel{49}} & {\color{gray} \cancel{50}} & {\color{gray} \cancel{51}} \\
{\color{gray} \cancel{52}} & 53 & {\color{gray} \cancel{54}} & {\color{gray} \cancel{55}} & {\color{gray} \cancel{56}} & {\color{gray} \cancel{57}} & {\color{gray} \cancel{58}} & 59 & {\color{gray} \cancel{60}} & 61 \\
{\color{gray} \cancel{62}} & {\color{gray} \cancel{63}} & {\color{gray} \cancel{64}} & {\color{gray} \cancel{65}} & {\color{gray} \cancel{66}} & 67 & {\color{gray} \cancel{68}} & {\color{gray} \cancel{69}} & {\color{gray} \cancel{70}} & 71 \\
{\color{gray} \cancel{72}} & 73 & {\color{gray} \cancel{74}} & {\color{gray} \cancel{75}} & {\color{gray} \cancel{76}} & {\color{gray} \cancel{77}} & {\color{gray} \cancel{78}} & 79 & {\color{gray} \cancel{80}} & {\color{gray} \cancel{81}} \\
{\color{gray} \cancel{82}} & 83 & {\color{gray} \cancel{84}} & {\color{gray} \cancel{85}} & {\color{gray} \cancel{86}} & {\color{gray} \cancel{87}} & {\color{gray} \cancel{88}} & 89 & {\color{gray} \cancel{90}} & {\color{gray} \cancel{91}} \\
{\color{gray} \cancel{92}} & {\color{gray} \cancel{93}} & {\color{gray} \cancel{94}} & {\color{gray} \cancel{95}} & {\color{gray} \cancel{96}} & 97 & {\color{gray} \cancel{98}} & {\color{gray} \cancel{99}} & {\color{gray} \cancel{100}} & 101
\end{array}
```

+++

### Done!

- Next uncrossed: $11 > \sqrt{101}$, so **stop** (we would start at $11^2 = 121$).
- *Every* non-crossed out element is prime:

```{math}
\begin{array}{rrrrrrrrrr}
{\color{red} 2} & {\color{red}3 } & {\color{gray} \cancel{4}} & {\color{red} 5} & {\color{gray} \cancel{6}} & {\color{red} 7} & {\color{gray} \cancel{8}} & {\color{gray} \cancel{9}} & {\color{gray} \cancel{10}} & {\color{red} 11} \\
{\color{gray} \cancel{12}} & {\color{red} 13} & {\color{gray} \cancel{14}} & {\color{gray} \cancel{15}} & {\color{gray} \cancel{16}} & {\color{red} 17} & {\color{gray} \cancel{18}} & {\color{red} 19} & {\color{gray} \cancel{20}} & {\color{gray} \cancel{21}} \\
{\color{gray} \cancel{22}} & {\color{red} 23} & {\color{gray} \cancel{24}} & {\color{gray} \cancel{25}} & {\color{gray} \cancel{26}} & {\color{gray} \cancel{27}} & {\color{gray} \cancel{28}} & {\color{red} 29} & {\color{gray} \cancel{30}} & {\color{red} 31} \\
{\color{gray} \cancel{32}} & {\color{gray} \cancel{33}} & {\color{gray} \cancel{34}} & {\color{gray} \cancel{35}} & {\color{gray} \cancel{36}} & {\color{red} 37} & {\color{gray} \cancel{38}} & {\color{gray} \cancel{39}} & {\color{gray} \cancel{40}} & {\color{red} 41} \\
{\color{gray} \cancel{42}} & {\color{red} 43} & {\color{gray} \cancel{44}} & {\color{gray} \cancel{45}} & {\color{gray} \cancel{46}} & {\color{red} 47} & {\color{gray} \cancel{48}} & {\color{gray} \cancel{49}} & {\color{gray} \cancel{50}} & {\color{gray} \cancel{51}} \\
{\color{gray} \cancel{52}} & {\color{red} 53} & {\color{gray} \cancel{54}} & {\color{gray} \cancel{55}} & {\color{gray} \cancel{56}} & {\color{gray} \cancel{57}} & {\color{gray} \cancel{58}} & {\color{red} 59} & {\color{gray} \cancel{60}} & {\color{red} 61} \\
{\color{gray} \cancel{62}} & {\color{gray} \cancel{63}} & {\color{gray} \cancel{64}} & {\color{gray} \cancel{65}} & {\color{gray} \cancel{66}} & {\color{red} 67} & {\color{gray} \cancel{68}} & {\color{gray} \cancel{69}} & {\color{gray} \cancel{70}} & {\color{red} 71} \\
{\color{gray} \cancel{72}} & {\color{red} 73} & {\color{gray} \cancel{74}} & {\color{gray} \cancel{75}} & {\color{gray} \cancel{76}} & {\color{gray} \cancel{77}} & {\color{gray} \cancel{78}} & {\color{red} 79} & {\color{gray} \cancel{80}} & {\color{gray} \cancel{81}} \\
{\color{gray} \cancel{82}} & {\color{red} 83} & {\color{gray} \cancel{84}} & {\color{gray} \cancel{85}} & {\color{gray} \cancel{86}} & {\color{gray} \cancel{87}} & {\color{gray} \cancel{88}} & {\color{red} 89} & {\color{gray} \cancel{90}} & {\color{gray} \cancel{91}} \\
{\color{gray} \cancel{92}} & {\color{gray} \cancel{93}} & {\color{gray} \cancel{94}} & {\color{gray} \cancel{95}} & {\color{gray} \cancel{96}} & {\color{red} 97} & {\color{gray} \cancel{98}} & {\color{gray} \cancel{99}} & {\color{gray} \cancel{100}} & {\color{red} 101}
\end{array}
```

```{code-cell} ipython3
prime_range(102)
```

- To test only whether $n$ is prime, we can stop as soon as $n$ is crossed out.

+++

### Implementation

```{code-cell} ipython3
def prime_sieve(maxn):
    """
    Given an integer maxn, returns a list of all primes up to (and possibly including) maxn.

    INPUT:
    maxn: the upper bound for our list of primes.

    OUTPUT:
    A list of all primes up to (and possibly including) maxn.
    """
    # dictionary for primes: key = number, value: is it prime?
    prime_dict = {i: True for i in range(2, maxn + 1)}
    last_to_try = floor(sqrt(maxn))  # we can stop here
    p = 2  # we start with 2
    while p <= last_to_try:
        # mark multiples of p as not prime
        for j in range(p^2, maxn + 1, p):
            prime_dict[j] = False
        # move on to the next prime
        p += 1
        while (p <= last_to_try) and (not prime_dict[p]):
            p += 1
    return [x for x in prime_dict if prime_dict[x]]
```

```{code-cell} ipython3
prime_sieve(101) == prime_range(102)
```

```{code-cell} ipython3
prime_sieve(10^6) == prime_range(10^6 + 1)
```

+++

### Efficiency

Slower to test a single number:

```{code-cell} ipython3
%%time
n = 3*10^7 + 1
n in prime_sieve(n)
```

But much faster to get a **list** of primes:

```{code-cell} ipython3
%%time
n = 10^5
test_1 = [p for p in range(2, n + 1) if prime_test_2(p)]
```

```{code-cell} ipython3
%%time
test_2 = prime_sieve(n)
```

```{code-cell} ipython3
test_1 == test_2
```

+++

(sec-gcd)=
## The Greatest Common Divisor

- The **greatest common divisor (GCD)** of $a$ and $b$, denoted $\gcd(a, b)$ or $(a, b)$: the greatest positive integer dividing both.

:::{prf:property} Properties of the GCD
:label: pr-gcd


1) Since $1$ divides any integer $a$ (as $a = 1 \cdot a$, and $a$ is an integer), we have that $\boxed{\gcd(1, a) = 1}$ for any integer $a$.
2) Any integer $a$ divides $0$, since $0 = a \cdot 0$ (and $0$ is an integer).  So, if $a$ is a **positive** integer, then $\boxed{\gcd(a, 0)=a}$.
3) Signs do not affect divisibility: if $a \mid b$, then $-a \mid b$, $a \mid -b$ and $-a \mid -b$, and so $\boxed{\gcd(a, b) = \gcd(|a|, |b|)}$.
4) If $a$ and $b$ are **positive**, and $a \mid b$, then $\gcd(a, b) = a$.
5) If $p$ is prime, then
   ```{math}
    \gcd(p, a) = \begin{cases}
    1,& \text{if $p \nmid a$,}\\
    p,& \text{if $p \mid a$.}
    \end{cases}
   ```
:::

+++

:::{prf:definition} Relatively Prime
:nonumber:

We say that two integers are *relatively prime* if their GCD is $1$.
:::

:::{prf:proposition}
:label: pr-rp_div

Suppose that $a \mid c$ and $b \mid c$.  If $a$ and $b$ are relatively prime, i.e., if $\gcd(a, b)=1$, then we also have that $ab \mid c$.
:::

- Proof: from {prf:ref}`Bézout's Lemma <lm-bezout>` or {prf:ref}`Prime Factorization <th-fta>` (below).
- False if not relatively prime: $6 \mid 18$ and $9 \mid 18$, but $6 \cdot 9 = 54 \nmid 18$.

+++

(sec-naive-gcd)=
### Computing the GCD (Naively)

**Method 1:** list the divisors, e.g., $\gcd(12, 15)$:

```{math}
\begin{align*}
\text{positive divisors of $12$} &= \{1, 2, 3, 4, 6, 12\},\\
\text{positive divisors of $15$} &= \{1, 3, 5, 15\},\\
\text{common divisors} &= \{1, \boxed{3}\}
\end{align*}
```

Finding all divisors might take a while.

**Method 2:** test $1, 2, 3, \ldots$ up to the smaller number; the last common divisor is the GCD.

**Method 3 (better):** test *downward* from the smaller number ($12, 11, 10, \ldots$) and stop at the first common divisor.

- For $\gcd(12, 15)$: $14$ divisions instead of $18$.
- For $\gcd(1{,}000{,}000, 2{,}000{,}000)$: only two divisions (instead of at least $1{,}000{,}000$)!

But there is a **much** more efficient way!

+++

(sec-ea)=
## The Euclidean Algorithm

:::{prf:theorem}
We have that $d$ divides both $a$ and $b$ *if, and only if*, $d$ also divides both $a$ and $b - a$.  This implies that
```{math}
\{\text{common divisors of $a$ and $b$}\} = \{\text{common divisors of $a$ and $b - a$}\},
```
and hence $\boxed{\gcd(a, b) = \gcd(a, b-a)}$.
:::

**Why:**

- If $d \mid a, b$: $\dfrac{b - a}{d} = \dfrac{b}{d} - \dfrac{a}{d}$ is an integer, so $d \mid (b - a)$.
- If $d \mid a, (b-a)$: $\dfrac{b}{d} = \dfrac{b-a}{d} + \dfrac{a}{d}$ is an integer, so $d \mid b$.

+++

Not convinced? Test it:

```{code-cell} ipython3
number_of_tests = 100
maxn = 1_000_000

for i in range(number_of_tests):
    # a, b as two random integers from 1 to maxn
    a = randint(1, maxn)
    b = randint(1, maxn)
    if gcd(a, b) != gcd(a, b - a):
        print(f"Failed for {a = } and {b = }!")
        break  # get out of the loop!
else:  # no break
    print("It worked for all tests!")
```

+++

### Repeated Subtraction

Replace the larger number by the difference:

```{math}
\begin{align*}
\gcd(12, 15) &= \gcd(12, 3) = \gcd(9, 3) = \gcd(6, 3) = \gcd(3, 3) = \gcd(0, 3) = \boxed{3}.
\end{align*}
```

- Last step: $\gcd(a, 0) = a$ for $a > 0$. **No divisions**, only subtractions!

```{math}
\begin{align*}
\gcd(159, 48) & = \gcd(111, 48) = \gcd(63, 48) = \gcd(15, 48) \\
&= \gcd(15, 33) = \gcd(15, 18) = \gcd(15, 3) \\
&= \gcd(12, 3) = \gcd(9, 3) = \gcd(6, 3) = \gcd(3, 3) = \gcd(0, 3) = \boxed{3}.
\end{align*}
```

+++

### Using Long Division

- Repeating: $\gcd(a, b) = \gcd(a, b-a) = \gcd(a, b - 2a) = \gcd(a, b - 3a) = \cdots$
- If $a = bq + r$ (with $0 \leq r < b$), then
  ```{math}
  \gcd(a, b) = \gcd(a - qb, b) = \gcd(r, b)  \quad \text{and $r < b$}.
  ```

```{math}
\begin{align*}
\gcd(159, 48) & = \gcd(159 - 3 \cdot 48, 48) = \gcd(15, 48) && \text{[since $159 = 48 \cdot 3 + 15$]}\\
&= \gcd(15, 48 - 3 \cdot 15) = \gcd(15, 3) && \text{[since $48 = 15 \cdot 3 + 3$]}\\
&= \gcd(15 - 3 \cdot 5, 3) = \gcd(0, 3) = \boxed{3}.   && \text{[since $15 = 3 \cdot 5 + 0$]}
\end{align*}
```

+++

### The Algorithm

Named after [Euclid](https://en.wikipedia.org/wiki/Euclid):

```{prf:algorithm} Euclidean Algorithm
:label: alg-ea

To compute $\gcd(a, b)$:

1) Perform the long division of the larger by the smaller and replace the larger by the remainder.  (This remainder now is smaller than the previous smallest element!)
2) Repeat until you get a remainder of $0$.
3) The GCD is the last divisor (meaning, the last non-zero remainder/smallest element).
```

```{math}
\begin{align*}
\gcd(a,b): && a &= b \cdot q_1 + r_1 && (0< r_1 < b) \\
\gcd(b,r_1): && b &= r_1 \cdot q_2 + r_2 && (0< r_2 < r_1) \\
\gcd(r_1,r_2): && r_1 &= r_2 \cdot q_3 + r_3 && (0 < r_3 < r_2) \\
\gcd(r_2,r_3): && r_2 &= r_3 \cdot q_4 + r_4 && (0 < r_4 < r_3) \\
 && &\;\; \vdots \\
\gcd(r_{n-2},r_{n-1}): && r_{n-2} &= r_{n-1} \cdot q_n + \boxed{r_n} \leftarrow \text{GCD} && (0 < r_n < r_{n-1}) \\
\gcd(r_{n-1}, r_n): &&  r_{n-1} &= r_n \cdot q_{n+1} + {\color{red} 0}
\end{align*}
```

+++

### Example: $\gcd(1{,}027, 349)$

```{code-cell} ipython3
1027 % 349  # remember that '%' gives the remainder
```

```{code-cell} ipython3
349 % 329
```

```{code-cell} ipython3
329 % 20
```

```{code-cell} ipython3
20 % 9
```

```{code-cell} ipython3
9 % 2
```

```{code-cell} ipython3
2 % 1
```

- Last non-zero remainder: $\gcd(1{,}027, 349) = 1$.

```{code-cell} ipython3
gcd(1027, 349)
```

:::{admonition} Homework
:class: note

In your homework you will implement the Euclidean Algorithm as a function.
:::

+++

## How Fast Is the Euclidean Algorithm

- One can prove: remainders satisfy
  ```{math}
  r_{i+2} < \frac{r_i}{2}, \quad \text{for $i=0,1,2, \ldots$}
  ```
  (after two long divisions, the remainder is *at most half*).
- With $r_0 = b$:
  ```{math}
  r_2 < b/2, \quad r_4 < b/4, \quad r_6 < b/8, \quad \ldots, \quad r_{2k} < \dfrac{b}{2^k}.
  ```
- So:
  ```{math}
  \text{number of long divisions} < 2 \log_2(b) + 2,
  ```
  where $b$ is the smaller of $a$ and $b$.

+++

:::{note}
$\log_b(x) = y$ means $b^y = x$. E.g.: $\log_3(9) = 2$, $\log_2(16) = 4$, $\log_5(1/25) = -2$.
:::

For $b = 1{,}000{,}000$, at most:

```{code-cell} ipython3
2 * floor(log(10^6, 2)) + 2
```

- And usually far fewer! Sage's `gcd` (an improved Euclidean Algorithm):

```{code-cell} ipython3
%%time
gcd(76497326597236475295264957264957246971641974697326592743619743, 89435098282058743250982430584059850982437095214350820)
```

+++

## The Extended Euclidean Algorithm

:::{prf:lemma} Bézout's Lemma
:label: lm-bezout


Let $a$ and $b$ be positive integers.  Then, there are integers $u$ and $v$ (maybe negative), such that:
```{math}
\gcd(a, b) = au + bv.
```
:::

**Examples:**

- $\gcd(12, 15) = 3 = 12 \cdot (-1) + 15 \cdot 1$: $u=-1$, $v=1$.
- $\gcd(159, 48) = 3 = 159 \cdot (-3) + 48 \cdot 10$: $u=-3$, $v=10$.
- $\gcd(1{,}027, 349) = 1 = 1{,}027 \cdot 157 + 349 \cdot (-462)$: $u = 157$, $v=-462$.

```{code-cell} ipython3
159 * (-3) + 48 * 10
```

```{code-cell} ipython3
1027 * 157 + 349 * (-462)
```

+++

### $u$ and $v$ Are Not Unique!

```{math}
\begin{align*}
3 &= 12 \cdot (-1) + 15 \cdot 1 && \text{($u=-1$, $v=1$)} \\
&= 12 \cdot 4 + 15 \cdot (-3) && \text{($u=4$, $v=-3$)} \\
&= 12 \cdot (-6) + 15 \cdot 5 && \text{($u=-6$, $v=5$)}.
\end{align*}
```

- *Infinitely many*: for any integer $k$,
  ```{math}
  12 \cdot (-1 + 5k) + 15 \cdot (1 - 4k) = -12 + 60k + 15 - 60k = 3.
  ```
- So $u = -1 + 5k$, $v = 1 - 4k$ work for *any* $k \in \mathbb{Z}$.

**Now:** how to find *one* pair?

+++

### The Idea: $\gcd(159, 48)$

- Compute $u$, $v$ **and** the GCD at the same time.
- Start with trivial equalities:

```{math}
\begin{array}{rcrclcrcl}
159 & = & 159 & \cdot & {\color{red} 1} & + & 48 & \cdot & {\color{blue} 0} \\
48 & = & 159 & \cdot & {\color{red} 0} & + & 48 & \cdot & {\color{blue} 1}
\end{array}
```

- Euclidean Algorithm step: $159 = 48 \cdot 3 + 15$. Subtract $3$ times the second **equation** from the first:

```{math}
\begin{array}{rcrclcrcl}
159 & = & 159 & \cdot & {\color{red} 1} & + & 48 & \cdot & {\color{blue} 0} \\
(-3) \cdot 48 & = & 159 & \cdot & {\color{red} (-3) \cdot 0} & + & 48 & \cdot & {\color{blue} (-3) \cdot 1} \\[1ex]
\hline
15 & = & 159 &\cdot & {\color{red} 1} & +  & 48 & \cdot & {\color{blue} (-3)}
\end{array}
```

+++

- Keep the last two equations; divide $48 = 15 \cdot 3 + 3$:

```{math}
\begin{array}{rcrclcrcl}
48 & = & 159 & \cdot & {\color{red} 0} & + & 48 & \cdot & {\color{blue} 1} \\
(-3) \cdot 15 & = & 159 &\cdot & {\color{red} (-3) \cdot 1} & +  & 48 & \cdot & {\color{blue} (-3) \cdot (-3)} \\[1ex]
\hline
3 & = & 159 &\cdot & {\color{red} (-3)} & +  & 48 & \cdot & {\color{blue} 10}
\end{array}
```

:::{note}
We use the [distributive property](https://en.wikipedia.org/wiki/Distributive_property):
${\color{green} 159} \cdot {\color{red} 0} + (-3) \cdot {\color{green} 159 }\cdot {\color{red} 1} = {\color{green} 159} \cdot ({\color{red} -3})$, and similarly for ${\color{green} 48}$.
:::

- Next: $15 = 3 \cdot 5 + 0$. So:

```{math}
\underbrace{3}_{=\gcd(159, 48)} = 159 \cdot  {\color{red} \underbrace{(-3)}_{=u}} +  48 \cdot {\color{blue} \underbrace{10}_{=v}}.
```

+++

### With Sage: $\gcd(1{,}037, 349)$

- Two equations: left sides `x`, `y`; coefficients `u1`, `v1` and `u2`, `v2`:

```{math}
\begin{array}{rcrclcrcl}
\underbrace{1{,}037}_{x} & = & 1{,}037 & \cdot & {\color{red} \underbrace{1}_{u_1}} & + & 349 & \cdot & {\color{blue} \underbrace{0}_{v_1}} \\
\underbrace{349}_{y} & = & 1{,}037 & \cdot & {\color{red} \underbrace{0}_{u_2}} & + & 349 & \cdot & {\color{blue} \underbrace{1}_{v_2}}
\end{array}
```

```{code-cell} ipython3
a, b = 1037, 349

# initial values
x, y = a, b
u1, v1 = 1, 0
u2, v2 = 0, 1
```

Long division; new `x` is old `y`, new `y` is `r`:

```{code-cell} ipython3
q, r = divmod(x, y)  # quotient and remainder
x, y = y, r
x, y
```

+++

- New `u1`, `v1` are old `u2`, `v2`; new `u2`, `v2` are `u1 - q * u2`, `v1 - q * v2`:

```{code-cell} ipython3
u1, v1, u2, v2 = u2, v2, (u1 - q * u2), (v1 - q * v2)
u1, v1, u2, v2
```

:::{important}
Use **multiple assignments** here (or you'd need intermediate variables)!
:::

```{math}
\begin{array}{rcrclcrcl}
\underbrace{349}_{x} & = & 1{,}037 & \cdot & {\color{red} \underbrace{0}_{u_1}} & + & 349 & \cdot & {\color{blue} \underbrace{1}_{v_1}} \\
\underbrace{339}_y & = & 1{,}037 & \cdot & {\color{red} \underbrace{1}_{u_2}} & + & 349 & \cdot & {\color{blue} \underbrace{(-2)}_{v_2}}
\end{array}
```

+++

Repeat until the remainder is zero:

```{code-cell} ipython3
q, r = divmod(x, y)
x, y = y, r
u1, v1, u2, v2 = u2, v2, (u1 - q * u2), (v1 - q * v2)
print(f"{r = }, {x = }, {u1 = }, {v1 = }, {y = }, {u2 = }, {v2 = }")
```

```{code-cell} ipython3
q, r = divmod(x, y)
x, y = y, r
u1, v1, u2, v2 = u2, v2, (u1 - q * u2), (v1 - q * v2)
print(f"{r = }, {x = }, {u1 = }, {v1 = }, {y = }, {u2 = }, {v2 = }")
```

```{code-cell} ipython3
q, r = divmod(x, y)
x, y = y, r
u1, v1, u2, v2 = u2, v2, (u1 - q * u2), (v1 - q * v2)
print(f"{r = }, {x = }, {u1 = }, {v1 = }, {y = }, {u2 = }, {v2 = }")
```

```{code-cell} ipython3
q, r = divmod(x, y)
x, y = y, r
u1, v1, u2, v2 = u2, v2, (u1 - q * u2), (v1 - q * v2)
print(f"{r = }, {x = }, {u1 = }, {v1 = }, {y = }, {u2 = }, {v2 = }")
```

+++

Remainder zero: GCD is `x`, and $u$, $v$ are `u1`, `v1`:

```{code-cell} ipython3
x, u1, v1
```

```{code-cell} ipython3
1 == 1037 * (-35) + 349 * 104
```

Success!

+++

### Improvement: Skip the $v$'s

- Only compute the `u`'s; at the end, solve for $v$:
  ```{math}
  v = \frac{\gcd(a, b) - a u }{b}.
  ```
- (Matters for *very* large numbers, which we will soon use.)

```{code-cell} ipython3
a, b = 1037, 349

# initial values
x, y = a, b
u1 = 1
u2 = 0

q, r = divmod(x, y)
x, y = y, r
u1, u2 = u2, (u1 - q * u2)
print(f"{r = }, {x = }, {u1 = }, {y = }, {u2 = }")
```

+++

```{code-cell} ipython3
q, r = divmod(x, y)
x, y = y, r
u1, u2 = u2, (u1 - q * u2)
print(f"{r = }, {x = }, {u1 = }, {y = }, {u2 = }")
```

```{code-cell} ipython3
q, r = divmod(x, y)
x, y = y, r
u1, u2 = u2, (u1 - q * u2)
print(f"{r = }, {x = }, {u1 = }, {y = }, {u2 = }")
```

```{code-cell} ipython3
q, r = divmod(x, y)
x, y = y, r
u1, u2 = u2, (u1 - q * u2)
print(f"{r = }, {x = }, {u1 = }, {y = }, {u2 = }")
```

```{code-cell} ipython3
q, r = divmod(x, y)
x, y = y, r
u1, u2 = u2, (u1 - q * u2)
print(f"{r = }, {x = }, {u1 = }, {y = }, {u2 = }")
```

- GCD is $1$ and $u = -35$. Then:

```{code-cell} ipython3
v = (x - a * u1) // b
v
```

+++

### Summary (Algorithm)

:::{prf:algorithm} Extended Euclidean Algorithm
:label: al-eea


To compute the GCD of `a` and `b` and `u` and `v` such that `gcd(a, b) = a * u + b * v`:

1) Initialize
   ```python
    x, y, u1, u2 = a, b, 1, 0
    r = x % y
   ```
2) While `r` is not zero, repeat the steps
   ```python
    q, r = divmod(x, y)
    x, y, u1, u2  = y, r, u2, (u1 - q * u2)
   ```
3) When `r` is zero, we have that:
    * `x` is the GCD of `a` and `b`;
    * `u1` is the required `u`;
    * `(x - a * u1) // b` is the required `v`.
:::

:::{admonition} Homework
:class: note

You will implement this algorithm in your homework.
:::

Sage's `xgcd` (GCD, $u$, $v$):

```{code-cell} ipython3
xgcd(1037, 349)
```

+++

## Other Solutions

We know how to find **all** solutions:

:::{prf:theorem}
:label: pr-bezout_mult_sol


Let $a$ and $b$ be positive integers, $d$ be their GCD, and $u_0$ and $v_0$ be *some* pair of integers such that
```{math}
d = a u_0 + b v_0.
```
Then, $u$ and $v$ are integers such that
```{math}
d = au + bv
```
if, and only if,
```{math}
\begin{align*}
u &= u_0 + k \cdot \frac{b}{d} \\
v &= v_0 - k \cdot \frac{a}{d}
\end{align*}
```
for some integer $k$.
:::

:::{note}
1) The **same** $k$ for both $u$ and $v$.
2) $b/d$ and $a/d$ are *integers* ($d$ is a common divisor).
3) The signs are different for $u$ and $v$.
:::

+++

### Example

```{math}
\underbrace{3}_{\gcd(159, 48)} = \underbrace{159}_a \cdot  {\color{red} \underbrace{(-3)}_{u_0}} +  \underbrace{48}_b \cdot {\color{blue} \underbrace{10}_{v_0}}.
```

With $k = 1$: $u = -3 + 1 \cdot \frac{48}{3} = 13$, $v = 10 - 1 \cdot \frac{159}{3} = -43$.

```{code-cell} ipython3
159 * 13 + 48 * (-43)
```

```{code-cell} ipython3
bound = 100

a, b, u0, v0 = 159, 48, -3, 10
d = gcd(a, b)

for k in range(-bound, bound + 1):
    u = u0 + k * (b // d)
    v = v0 - k * (a // d)
    if a * u + b * v != d:  # fail!
        print(f"Formula fails for {k = }.")
        break
else:  # no break
    print("It seems to work!")
```

+++

### Why the Formula Gives Solutions

```{math}
\begin{align*}
a u + b v &= a \left(u_0 +  k \cdot \frac{b}{d}\right) + b \left( v_0 - k \cdot \frac{a}{d}\right) \\[1ex]
&= a u_0 +  ak \cdot \frac{b}{d} + bv_0 - bk \cdot \frac{a}{d} \\[1ex]
&= \underbrace{\left(au_0 + bv_0 \right)}_{d} + k \underbrace{\left( \frac{ab}{d} - \frac{ba}{d} \right)}_{0} \\[1ex]
&= d + k \cdot 0 = d.
\end{align*}
```

- The theorem says more: these are **all** the solutions!

+++

### Checking We Get *All* Solutions

- If $au + bv = d$, then $v = \dfrac{d - au}{b} \in \mathbb{Z}$, so $b \mid (d - au)$.
- Search: try $u$ in a range; if $b \mid (d-au)$, we get a $v$.

```{code-cell} ipython3
max_number = 10^4  # max size of a and b
repetitions = 100  # number of tries
max_k = 30  # maximum k from the formula; go from -max_k to max_k

for _ in range(repetitions):
    # random a and b in the range
    a = randint(2, max_number)
    b = randint(2, max_number)

    # get GCD and initial u and v
    d, u0, v0 = xgcd(a, b)

    # solutions from the formula
    formula_solutions = {(u0 + k * (b // d), v0 - k * (a // d)) for k in range(-max_k, max_k + 1)}

    # initialize found solutions as empty set
    found_solutions = set()

    # find solutions with u in the same range used by the formula
    for u in range(u0 + (-max_k) * (b // d), u0 + max_k * (b // d) + 1):
        # if the division is exact, then the quotient is v
        v, r = divmod(d - a * u, b)
        if r == 0:
            # add solution found ones!
            found_solutions.add((u, v))

    # check if the sets match!
    if found_solutions != formula_solutions:
        print("Failed!")
        # give information of example for which it failed
        print(f"{a = }, {b = }, {d = }, {u0 = }, {v0 = }.")

        # does the formula miss solutions?
        print(f"Solutions found, but not from the formula:\n {found_solutions - formula_solutions}\n\n")

        # does the formula give solutions we did not find?
        print(f"Solutions from the formula, but not found:\n {formula_solutions - found_solutions}")
        break
else:  # no break
    print("It seems to work!")
```

+++

(sec-specific-solution)=
### Finding a Specific Solution

Goal: the solution with the **smallest positive $u$**. Example: $\gcd(293, 58) = 1 = 293 \cdot \underbrace{(-135)}_{u_0} + 58 \cdot \underbrace{682}_{v_0}$.

```{code-cell} ipython3
a, b = 293, 58
u0, v0 = -135, 682
d = gcd(a, b)
d, d == a * u0 + b * v0
```

- $u_0 < 0$: **add** $b/d$ to $u$ (and subtract $a/d$ from $v$) until $u$ is positive (assuming $a, b > 0$):

```{code-cell} ipython3
# initialize
u, v = u0, v0

# replace
u = u + b // d
v = v - a // d
print(u)
```

```{code-cell} ipython3
u = u + b // d
v = v - a // d
print(u)
```

```{code-cell} ipython3
u = u + b // d
v = v - a // d
print(u)
```

```{code-cell} ipython3
v
```

- $\boxed{u=39, \; v = -197}$.

+++

### Starting with Positive $u_0$

$u_0 = 155$, $v_0 = -783$:

```{code-cell} ipython3
u0, v0 = 155, -783

# check:
d == a * u0 + b * v0
```

- **Subtract** $b/d$ from $u$ until it becomes negative; then go back one step.

```{code-cell} ipython3
# initialize
u, v = u0, v0

# replace: note the signs!
u = u - b // d
v = v + a // d
print(u)
```

```{code-cell} ipython3
u = u - b // d
v = v + a // d
print(u)
```

```{code-cell} ipython3
u = u - b // d
v = v + a // d
print(u)
```

```{code-cell} ipython3
# switch addition/subtraction
u = u + b // d
v = v - a // d

u, v
```

+++

:::{admonition} Homework
:class: note

In your homework, you will write a function that, given a particular solution $(u_0, v_0)$, finds the one with the least positive $u$.
:::

- Could do two cases ($u_0$ positive or negative) as above.
- But there is a clever way using **long division**. Can you find it?

```{hint}
What happens if you divide $u_0$ by $b/d$?
```

+++

## The Fundamental Theorem of Arithmetic

:::{prf:lemma} Euclid's Lemma
:label: lm-euclid

If $p$ is a prime and $p \mid a \cdot b$, then either $p \mid a$ or $p \mid b$ (or both, as in mathematics/logic, "or" is *not exclusive*).

More generally, if $p \mid a_1 \cdot a_2 \cdots a_k$, then $p$ divides (at least) one of the $a_i$'s in the product.
:::

- Primes are *indivisible parts*: we cannot "create" $p$ from parts of $a$ and $b$.
- Fails for composites: $6 \mid 9 \cdot 10 = 90$, but $6 \nmid 9$ and $6 \nmid 10$ ($6$ is "made" from a $2$ in $10$ and a $3$ in $9$).

+++

Proof using {prf:ref}`Bézout's Lemma <lm-bezout>`:

:::{prf:proof}
Suppose that $p \mid a \cdot b$, but $p \nmid a$.  We then need to show that $p \mid b$.

Since $p \nmid a$, we have that $\gcd(a, p) = 1$, and by Bézout's Lemma, there are integers $u$ and $v$ such that
```{math}
1 = ua + vp.
```
Multiplying this by $b$, we get
```{math}
b = uab + vpb.
```
Now $p$ divides $ab$, so it divides $uab$.  Also, clearly it divides $vpb$.  Then it divides the right-side of the equation above, so it divides the left-side as well, i.e., $p \mid b$.

The case for more than two factors can be done by breaking down the product in twos.  For example, if $p \mid abc = (ab) \cdot c$, then, by the case above with *two* factors, we have that either $p \mid ab$ or $p \mid c$.  The former gives us that $p$ divides either $a$ or $b$, so we have that $p$ divides either $a$, $b$, or $c$.

(The proper way to prove this more general case is to use [Mathematical Induction](https://en.wikipedia.org/wiki/Mathematical_induction), but the idea is hopefully clear.)
:::

+++

### Prime Factorization

Using {prf:ref}`Euclid's Lemma <lm-euclid>`:

:::{prf:theorem} Fundamental Theorem of Arithmetic (Prime Factorization)
:label: th-fta


Let $n$ be an integer greater than or equal to $2$.  Then, there are primes $p_1 < p_2 < \cdots < p_k$, for some $k \geq 1$ and *positive* integers $e_1, e_2, \ldots, e_k$ such that
```{math}
n = p_1^{e_1} \cdot  p_2^{e_2} \cdots p_k^{e_k}.
```
Moreover, this representation is *unique*!
:::

```{math}
2{,}024 = 2^3 \cdot 11 \cdot 23, \qquad 2{,}025 = 3^4 \cdot 5^2, \qquad 2{,}026 = 2 \cdot 1{,}013.
```

- Primes are the *(indivisible) building blocks* of the integers.
- (Proof not too hard; skipped.)

+++

:::{admonition} Homework
:class: note

You will write a function to compute the prime decomposition of an integer in your homework.
:::

Sage's own:

```{code-cell} ipython3
for year in range(2024, 2027):
    print(f"{year} = {factor(year)}")
```

```{note}
GCDs via prime factorization (as in school) work for small numbers, but the Euclidean Algorithm is **a lot** more efficient!
```

+++

### Infinitely Many Primes

:::{prf:theorem}
:label: th-infprimes

There are infinitely many primes.
:::

:::{prf:proof}
This proof also goes back to Euclid.  Suppose we have only finitely many primes, say $N$ primes in total.  Let all these primes then be denoted $p_1$ to $p_N$.  Let then $m = p_1 p_2 \cdots p_N + 1$.  Since $m>1$, by the {prf:ref}`Fundamental Theorem of Arithmetic <th-fta>`, we have that $m$ is divisible by some prime, say $p_i$ (where $p_i$ is a prime appearing in the factorization of $m$).  This means that $m / p_i$ is an integer.  But
```{math}
\begin{align*}
\frac{m}{p_i} &= \frac{p_1 p_2 \cdots p_N + 1}{p_i} \\
&= \frac{p_1 p_2 \cdots p_N}{p_i} + \frac{1}{p_i} \\
&= p_1 p_2 \cdots p_{i-1} p_{i+1} \cdots p_N + \frac{1}{p_i}.
\end{align*}
```
Clearly the first of those summands is an integer, and hence has no decimals, while the second is clearly not an integer, and hence *does* have decimals.  Adding those will result in a number *with* decimals, and hence, not an integer.  But that contradicts the fact that $m/p_i$ *is* an integer (as observed above).  This contradiction comes from the fact we assumed that there were finitely many primes.  Since we do not have contradictions in mathematics, this assumption must be *false*, i.e., there must be infinitely many primes.
:::

+++

## Integers vs Real Numbers

- Integers seem simpler, but problems with integers are often **harder**!
- The reals were created to "make things easier" (e.g., to solve $x^2 = 2$).

**Example:** solve $x^2 + y^2 = z^2$.

- **Real** solutions: easy! If $z=0$: only $(0,0,0)$. Otherwise
  ```{math}
  \left(\frac{x}{z}\right)^2 + \left(\frac{y}{z}\right)^2 = 1,
  ```
  a point on the unit circle, so all solutions are $(z \cos(\theta), z \sin(\theta), z)$, $\theta \in [0, 2\pi)$, $z \in \mathbb{R}$.
- **Integer** solutions: much harder! Easy ones like $(3k, 4k, 5k)$, but finding all needs clever ideas.

+++

## Some Open Problems

- Easy to state and understand, but very difficult!
- A **conjecture**: a statement believed to be true (lots of numerical evidence), but not proven.

+++

### The Goldbach Conjecture

:::{prf:conjecture} Goldbach Conjecture
:label: cj-goldbach
:nonumber:

Every *even* integer greater than or equal to four is a sum of two prime numbers.
:::

- E.g., $18 = 5 + 13$, $60 = 7 + 53$.

```{code-cell} ipython3
def goldbach(n):
    """
    Given an even integer n >= 4, finds a pair of primes that add to n.

    INPUT:
    n: an even integer greater than or equal to 4.

    OUTPUT:
    Two primes that add to n.
    """
    p = 2
    while not is_prime(n - p) and p <= n / 2:  # NOTE THE n / 2!
        p = next_prime(p)
    if p > n / 2:
        print(f"{n} is a counterexample!")  # not going to happen!!!
        return None

    # print(f"{n} = {p} + {n - p}")
    return p, n - p
```

+++

```{code-cell} ipython3
for n in range(4, 101, 2):
    p, q = goldbach(n)
    print(f"{n:>3} = {p:>3} + {q:>3}")
```

- Tested up to really huge numbers, but **not proved**.

+++

### The Twin Primes Conjecture

:::{prf:definition} Twin Primes
:label: def-twin_primes
:nonumber:

Two primes are called *twin primes* if they differ by $2$.  This means that, apart from $2$ and $3$, they are as close as possible, since they will both be odd.
:::

- E.g., $11$ and $13$; $101$ and $103$.

:::{prf:conjecture} Twin Primes Conjecture

There are infinitely many pairs of twin primes.  In other words, given any integer $N$ (no matter how large), there is a prime $p \geq N$ such that $p + 2$ is also prime.
:::

```{code-cell} ipython3
def twin_test(N):
    """
    Given N, finds a pair of twin primes with the smaller one greater than N.
    """
    p = next_prime(N)
    while not is_prime(p + 2):
        p = next_prime(p)
    return p, p + 2
```

```{code-cell} ipython3
N = 10^12  # very large
twin_test(N)
```
