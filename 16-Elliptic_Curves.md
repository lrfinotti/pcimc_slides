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

# Elliptic Curves

+++

(sec-ec)=
## Definition of an Elliptic Curve

- [Elliptic Curves](https://en.wikipedia.org/wiki/Elliptic_curve): very important in number theory, with applications to cryptography and digital signatures.

:::{prf:definition} Elliptic Curve
:label: def-ec

A curve given by a *Weierstrass equation* of the form
```{math}
:label: eq-basic-weq

y^2 = x^3 + ax + b,  \quad \text{for some $a$ and $b$ with $\Delta = -16 \cdot (4a^3 + 27b^2) \neq 0$}
```
is called an *elliptic curve*.  The quantity $\Delta = -16 \cdot (4a^3 + 27b^2)$ is the *discriminant* of the curve.
:::

:::{note}

We should observe that not all elliptic curves can be given by an equation of the form of [](#eq-basic-weq).  But this definition is adequate for our modest goals in this book.
:::

- Usually we think of curves in the *Cartesian plane* $\mathbb{R}^2$: points $(x, y)$, $x, y$ real, satisfying the equation.

:::{caution}

Elliptic curves are not [ellipses](https://en.wikipedia.org/wiki/Ellipse)!  The name comes from the fact that an equation similar to [](#eq-basic-weq) appears when we try to compute the *arc length* (perimeter) of an ellipse.
:::

+++

### Examples

$y^2 = x^3 + 1$:

```{code-cell} ipython3
E1 = EllipticCurve([0, 1])  # a = 0, b = 1, so y^2 = x^3 + 1
E1
```

```{code-cell} ipython3
plot(E1)
```

```{code-cell} ipython3
E1.discriminant()
```

### Why $\Delta \neq 0$?

- So the curve is [smooth](https://en.wikipedia.org/wiki/Curve#Differential_geometry). Avoid a *node* (self-intersection), as in $y^2 = x^3 - 3x + 2$:

```{code-cell} ipython3
y = var("y")
implicit_plot(y^2 == x^3  - 3 * x + 2, (-2.1, 2), (-3, 3)) + point([1, 0], color="red", size=50)
```

- And a *cusp* (sharp edge), as in $y^2 = x^3$:

```{code-cell} ipython3
implicit_plot(y^2 == x^3, (-0.2, 2), (-3, 3)) + point([0, 0], color="red", size=50)
```

### Two Components

- E.g., $y^2 = x^3 - x$:

```{code-cell} ipython3
E2 = EllipticCurve([-1, 0])
E2
```

```{code-cell} ipython3
plot(E2)
```

## Adding Points

### General Rule

- We can *add points* on an elliptic curve $E$:

1) Draw a line through $P$ and $Q$.
2) This line will intersect the curve $E$ at a third point, say $R$.
3) Draw a *vertical line* through $R$.
4) This line will intersect the curve at a second point.  This point is our $P + Q$.

```{code-cell} ipython3
:tags: [hide-input]

# static

x1 = -0.5  # x-coord of P
sign1 = 1  # sign of y-coord of P

x2 = 1.1  # x-coord of Q
sign2 = -1  # sign of y-coord of Q

# points (get y-coord)
P = E2.base_extend(RR).lift_x(RR(x1), all=True)[0]
Q = E2.base_extend(RR).lift_x(RR(x2), all=True)[0]

# adjust y-coord signs
if sign1 * P[1] < 0:
    P = -P
if sign2 * Q[1] < 0:
    Q = -Q

# get affine coordinates
P = P.xy()
Q = Q.xy()

# get R, the third intersection point
m = (Q[1] - P[1]) / (Q[0] - P[0])
c = P[1] - m * P[0]
x3 = m ^ 2 - P[0] - Q[0]
y3 = m * x3 + c
R = (x3, m * x3 + c)

# sum P + Q
S = (x3, -y3)

# boundaries for the plot
# numerical values from plot(E2).get_axes_range()
xmin = min(-1.0, P[0], Q[0], R[0])
xmax = max(1.64, P[0], Q[0], R[0])
ymin = min(-1.67, P[1], Q[1], R[1], S[1])
ymax = max(1.67, P[1], Q[1], R[1], S[1])

# start plotting
p = plot(E2, xmin=xmin, xmax=xmax, ymin=ymin, ymax=ymax)  # elliptic curve

# add P and Q and their labels
p += point(P, color="black", size=40)
p += text("$P$", P, vertical_alignment="bottom", color="black", fontsize=17)

p += point(Q, color="black", size=40)
p += text("$Q$", Q, vertical_alignment="bottom", color="black", fontsize=17)

# line through P and Q
p += plot(
    m * x + c,
    (x, xmin, xmax),
    color="black",
    linestyle="dashed",
)

# Add R and its label
p += point(R, color="green", size=40)
p += text(
    "$R$",
    R,
    vertical_alignment="bottom",
    horizontal_alignment="right",
    color="green",
    fontsize=17,
)

# vertical line through  R
p += line(
    [(x3, ymin), (x3, ymax)], color="green", linestyle="dashed"
)

# add P + Q and its label
p += text(
    "$P + Q$",
    S,
    vertical_alignment="bottom",
    horizontal_alignment="right",
    color="red",
    fontsize=17,
)
p += point(S, color="red", size=40)

p.show(xmin=xmin, xmax=xmax, ymin=ymin, ymax=ymax)
```

### Questions

1) Do we know if the point $R$ (the third point on the curve on the line through $P$ and $Q$) exists?  If it does, is it unique?  (If not, which point do we pick?)
2) Do we know if the vertical line through $R$ will intersect the curve at a second (and different) point? Are there more points on the intersection?
3) How do we add a point to itself, i.e., how do we compute $P + P$?  (This is a problem since $P$ does not determine a line by itself.)

+++

### Adding $P + Q$, with $P \neq Q$ (and $x_1 \neq x_2$)

- $P = (x_1, y_1)$, $Q = (x_2, y_2)$. If $x_1 = x_2$ (but $y_1 \neq y_2$): $y_2 = -y_1$ are the only solutions of $y^2 = x_1^3 + ax_1 + b$: **no third point!**
- If $x_1 \neq x_2$, the line through $P$ and $Q$:
```{math}
y = \left(\frac{y_2-y_1}{x_2-x_1}\right)(x - x_1) + y_1 = \left(\frac{y_2-y_1}{x_2-x_1}\right) x + \left(y_1 - \left(\frac{y_2-y_1}{x_2-x_1}\right) x_1 \right).
```
- With
```{math}
m = \frac{y_2 - y_1}{x_2 - x_1}, \qquad c = y_1 - m x_1,
```
the line is $y=mx + c$.

+++

- Common solutions of
```{math}
\begin{align*}
y^2 &= x^3 + ax + b && \text{(the elliptic curve)},\\
y&= mx + c && \text{(the line)}.
\end{align*}
```
- Substituting:
```{math}
(mx+c)^2 = x^3 + ax + b \qquad \Longrightarrow \qquad x^3 - m^2x^2 + (a -2mc)x + (b-c^2) = 0.
```
- $x_1$, $x_2$ are roots; let $x_3$ be the third:
```{math}
\begin{align*}
x^3 - m^2x^2 + (a -2mc)x + (b-c^2)
&= (x - x_1)(x - x_2)(x - x_3) \\
&= x^3 -(x_1 + x_2 + x_3)x^2 + (x_1x_2 + x_1x_3 + x_2x_3)x - x_1x_2x_3.
\end{align*}
```
- So
```{math}
-m^2 = -(x_1 + x_2 + x_3) \quad \Longrightarrow \quad x_3 = m^2 - x_1 - x_2.
```
- The *only* other solution! $y_3 = mx_3 + c$, and $P + Q = (x_3, -y_3)$.

+++

:::{prf:algorithm} $P + Q$, with $x_1 \neq x_2$
:label: al-sum-notvert


Let $P = (x_1, y_1)$ and $Q = (x_2, y_2)$ be points on the elliptic curve given by $y^2 = x^3 + ax + b$, with $x_1 \neq x_2$.  Then, let
```{math}
\begin{align*}
m &= \frac{y_2 - y_1}{x_2 - x_1},\\
c &= y_1 - m x_1, \\
x_3 &= m^2 - x_1 - x_2,\\
y_3 &= mx_3 + c.
\end{align*}
```
Then $P + Q = (x_3, {\color{red} -}y_3)$.
:::

- Still to handle: $P \neq Q$ with $x_1 = x_2$ (later).

+++

### Adding $P + P$ (with $y_1 \neq 0$)

- As in calculus: the line through $P$ and "itself" is the [tangent line](https://en.wikipedia.org/wiki/Tangent) at $P$:

```{code-cell} ipython3
:tags: [hide-input]

# point P between 0 and -1
x1 = -0.8
sign1 = 1  # sign of y-coord of P
# points (get y-coord)
P = E2.base_extend(RR).lift_x(RR(x1), all=True)[0]
# adjust y-coord signs
if sign1 * P[1] < 0:
    P = -P
P = P.xy()

# initial Q
x2 = 0

# number of secant lines
steps = 8

delta = (x2 - x1) / steps

# curve and P
p = plot(E2, xmin=-1, xmax=0)
p += point(P, color="black", size=40)
p += text("$P$", P, vertical_alignment="bottom", color="black", fontsize=17)

for i in range(1, steps + 1):
    # new Q
    x2 = x1 + i * delta
    Q = E2.base_extend(RR).lift_x(RR(x2), all=True)[0]
    if Q[1] < 0:
        Q = -Q
    Q = Q.xy()

    p += point(Q, color="gray", size=40)

    # line through P and Q
    m = (Q[1] - P[1]) / (Q[0] - P[0])
    c = P[1] - m * P[0]

    p += plot(
        m * x + c,
        (x, -1, 0),
        color="red",
        linestyle="dashed",
        alpha=0.8 - i * 0.7/steps  # opacity
    )

# tangent line
m = (3*P[0]^2 - 1)/(2 * P[1])
p += plot(m * (x - P[0]) + P[1], (x, -1, 0), color="red")

show(p)
```

- Tangent line (solid): the [limit](https://en.wikipedia.org/wiki/Limit_(mathematics)) of the secant lines (dashed) as the second point approaches $P$.

+++

### The Tangent Line

- [Implicit differentiation](https://en.wikipedia.org/wiki/Implicit_function#Implicit_differentiation) of $y^2 = x^3 + ax + b$:
```{math}
2yy' = 3x^2 + a \qquad \Longrightarrow \qquad y' = \frac{3x^2 + a}{2y}.
```
- If $y_1 \neq 0$, slope:
```{math}
m = \frac{3x_1^2 + a}{2y_1},
```
and with $c = y_1 - mx_1$ the tangent line is $y = mx + c$.

:::{note}

If $y_1 = 0$, then the tangent line at $P$ is *vertical*!  It will then not intersect the curve in any other point.
:::

+++

- $x_1$ is now a [double root](https://en.wikipedia.org/wiki/Multiplicity_(mathematics)#Multiplicity_of_a_root_of_a_polynomial):
```{math}
\begin{align*}
x^3 - m^2x^2 + (a -2mc)x + (b-c^2)
&= (x - x_1)(x - x_1)(x - x_3) \\
&= x^3 -(2x_1 + x_3)x^2 + (x_1^2 + 2x_1x_3)x - x_1^2x_3.
\end{align*}
```
- So
```{math}
-m^2 = -(2x_1 + x_3) \quad \Longrightarrow \quad x_3 = m^2 - 2x_1.
```
- $y_3 = mx_3 + c$ and $2P = (x_3, -y_3)$.

+++

:::{prf:algorithm} $P + P$, with $y_1 \neq 0$
:label: al-sum-vertnottwo


Let $P = (x_1, y_1)$ be a point on the elliptic curve given by $y^2 = x^3 + ax + b$, with $y_1 \neq 0$.  Then, let
```{math}
\begin{align*}
m &= \frac{3x_1^2 + a}{2y_1} ,\\
c &= y_1 - m x_1, \\
x_3 &= m^2 - 2x_1,\\
y_3 &= mx_3 + c.
\end{align*}
```
Then $P + P = 2P = (x_3, {\color{red} -}y_3)$.
:::

:::{note}
Note that {prf:ref}`al-sum-vertnottwo` is the same as {prf:ref}`al-sum-notvert` with $x_2 = x_1$, *except* for the formula of $m$, which is different.
:::

+++

### The Point at Infinity

- Remaining problems: $P \neq Q$ with $x_1 = x_2$, and $P = Q$ with $y_1 = 0$. In both, the line is *vertical*:

```{code-cell} ipython3
:tags: [hide-input]

P  = E2((1, 0))

p = plot(E2)
p += point(P.xy(), color="black", size=40)
p += line([(1, -1.67), (1, 1.67)], color="red")
p += text("$P = Q$", P.xy(), vertical_alignment="bottom", horizontal_alignment="right", color="black", fontsize=17)

Q = E2.lift_x(-0.5)
p += point(Q.xy(), color="black", size=40)
p += text("$P$", Q.xy(), vertical_alignment="bottom", horizontal_alignment="right", color="black", fontsize=17)
p += point((-Q).xy(), color="black", size=40)
p += text("$Q$", (-Q).xy(), vertical_alignment="bottom", horizontal_alignment="right", color="black", fontsize=17)
p += line([(-0.5, -1.67), (-0.5, 1.67)], color="red")

show(p)
```

- Our curve is *missing a point*!

+++

### Projective Geometry

- Elliptic curves are [projective curves](https://en.wikipedia.org/wiki/Projective_geometry).
- The [projective plane](https://en.wikipedia.org/wiki/Projective_plane) has an extra "line at infinity": its points are *directions* (slopes). *All lines with the same slope pass through the same point at infinity* ("parallel lines meet at infinity").
- Elliptic curves *always* have one point on the line at infinity: the one for *vertical lines*, denoted $\mathcal{O}$.
- The tangent line at $\mathcal{O}$ is the line at infinity: no other point of the curve on it.

:::{note}

As we have it here, note that $\mathcal{O}$ has no coordinates!  One can give it *projective coordinates*, but we will avoid it here, and just treat this point according to its properties.
:::

+++

### Summary

1) Every elliptic curve has an extra point $\mathcal{O}$ "at infinity".
2) Every vertical line on the plane passes through $\mathcal{O}$.
3) The tangent line at $\mathcal{O}$ does not pass through any other point of the elliptic curve.
4) The line through $P \neq \mathcal{O}$ and $\mathcal{O}$ is the *vertical* line through $P$.

+++

### Adding $P + Q$ (Remaining Cases)

Rephrased rule:

1) Draw a line through $P$ and $Q$.  If $P=Q$, draw the tangent line at $P$.
2) This line will intersect the curve $E$ at a third point, say $R$.
3) Draw a line through $R$ and $\mathcal{O}$.  If $R = \mathcal{O}$, draw the tangent line at $\mathcal{O}$.
4) This line will intersect the curve at a second point.  This point is our $P + Q$.

+++

- $P \neq Q$ (neither $\mathcal{O}$), $x_1 = x_2$: vertical line, $R = \mathcal{O}$; tangent at $\mathcal{O}$ gives $\mathcal{O}$. So $P + Q = \mathcal{O}$.
- $P = Q$, $y_1 = 0$: vertical tangent, $R = \mathcal{O}$, so $P + P = \mathcal{O}$.
- $P + \mathcal{O}$, $P \neq \mathcal{O}$: vertical line through $P$ gives $R$; the line through $R$ and $\mathcal{O}$ is the same vertical line, giving back $P$. So $P + \mathcal{O} = P$.
- $\mathcal{O} + \mathcal{O}$: tangent at $\mathcal{O}$ twice: $\mathcal{O} + \mathcal{O} = \mathcal{O}$.
- **$\mathcal{O}$ is like zero!**

+++

### The Full Algorithm

:::{prf:algorithm} Addition on Elliptic Curve
:label: al-sum


Let $P$ and $Q$ be points on an elliptic curve with equation $y^2 = x^3 + ax + b$.  Then:
1) If $P = \mathcal{O}$, then $P + Q = Q$.
2) If $Q = \mathcal{O}$, then $P + Q = P$.
3) If $P = (x_1, y_1) \neq Q = (x_2, y_2)$:
   1) if $x_1=x_2$ (and so $y_1 \neq y_2$), then $P + Q = \mathcal{O}$;
   2) if $x_1 \neq x_2$, then we use {prf:ref}`al-sum-notvert`.
4) If $P = Q = (x_1, y_1)$:
   1) if $y_1 = 0$, then $P + Q = \mathcal{O}$;
   2) if $y_1 \neq 0$, then we use {prf:ref}`al-sum-vertnottwo`.
:::

:::{admonition} Homework
:class: note

You will implement this algorithm in your homework.
:::

### Notation

- $2P = P + P$, $3P = P + P + P$, etc.
- If $P + Q = \mathcal{O}$, then $Q = -P$. So:
```{math}
- \mathcal{O} = \mathcal{O} \qquad \text{and} \qquad - (x_1, y_1) = (x_1, -y_1).
```

+++

## Base Field

- So far: *over the real numbers*. Other [fields](https://en.wikipedia.org/wiki/Field_(mathematics)): $\mathbb{C}$, $\mathbb{Q}$, finite fields $\mathbb{F}_p$...
- Coefficients and coordinates in the field $F$: the curve is *defined over $F$*:
```{math}
E / F :\; y^2 = x^3 + ax + b.
```
- $E(F)$: the set of points of $E$ with coordinates in $F$. E.g., for
```{math}
E /\mathbb{R} : y^2 = x^3 - 1,
```
we can ask for $E(\mathbb{Q})$ or $E(\mathbb{C})$ (besides $E(\mathbb{R})$).

:::{important}

The point at infinity $\mathcal{O}$ is in $E(F)$ for *any* field $F$.
:::

+++

### Example

```{math}
E / \mathbb{F}_5 : \; y^2 = x^3 + 2x + 1
```
- Try all $25$ pairs $(x, y)$:

```{code-cell} ipython3
F5 = Zmod(5)
res = []
for x in F5:
    for y in F5:
        if y^2 == x^3 + 2*x + 1:
            res.append((x, y))
res
```

- $E(\mathbb{F}_5) = \{ (0, 1), (0, 4), (1, 2), (1, 3), (3, 2), (3, 3), \mathcal{O} \}$.

+++

## Elliptic Curves in Sage

```{math}
E / \mathbb{F}_{11}: \; y^2 = x^3 + 7x + 2
```

```{code-cell} ipython3
E = EllipticCurve([Mod(7, 11), Mod(2, 11)])
E
```

$(8, 3)$ and $(10, 4)$ are on the curve:

```{code-cell} ipython3
x1, y1 = Mod(8, 11), Mod(3, 11)
x2, y2 = Mod(10, 11), Mod(4, 11)
a, b = Mod(7, 11), Mod(2, 11)

y1^2 == x1^3 + a * x1 + b, y2^2 == x2^3 + a * x2 + b
```

Or:

```{code-cell} ipython3
(x1, y1) in E, (x2, y2) in E
```

$(1, 1)$ is not:

```{code-cell} ipython3
(Mod(1, 11), Mod(1, 11)) in E
```

Make them *points* on the curve:

```{code-cell} ipython3
P = E((x1, y1))
Q = E(x2, y2)
P, Q
```

:::{note}

Sage will always give points on elliptic curves in the form $(a:b:c)$.  (These are *projective coordinates*.)  Most of the time it will be $(a:b:1)$, and in this case it corresponds to the point $(a,b)$.  So, in the case above, we have that $P = (8, 3)$ and $Q = (10, 4)$.

I've never seen Sage give a point $(a:b:c)$, where $c \neq 0, 1$, but if you do, then it corresponds to the point $\left( \dfrac{a}{c}, \dfrac{b}{c} \right)$.
:::

*Affine coordinates*: `.xy`:

```{code-cell} ipython3
P.xy(), Q.xy()
```

- A point not on the curve gives an error:

```python
E((Mod(1, 11), Mod(1, 11)))
```

```
TypeError: Coordinates [1, 1, 1] do not define a point on Elliptic Curve defined by y^2 = x^3 + 7*x + 2 over Ring of integers modulo 11
```

+++

### Operations

```{code-cell} ipython3
(P + Q).xy()  # adding P and Q
```

```{code-cell} ipython3
(-Q).xy()  # negative of Q
```

```{code-cell} ipython3
(3 * P - 4 * Q).xy()
```

$\mathcal{O}$ is `E(0)`:

```{code-cell} ipython3
O = E(0)
O
```

- Always `(0 : 1 : 0)` (the only case with last coordinate $0$).
- No affine coordinates: `O.xy()` gives

```
ZeroDivisionError: inverse of Mod(0, 11) does not exist
```

+++

$\mathcal{O}$ works as zero:

```{code-cell} ipython3
O + P == P
```

```{code-cell} ipython3
O + Q == Q
```

$E(\mathbb{F}_{11})$ is finite:

```{code-cell} ipython3
E.points()
```

Coefficients $a$ and $b$: `.a4()` and `.a6()`:

```{code-cell} ipython3
E.a4() == a, E.a6() == b
```

## Elliptic Curve as an Abelian Group

1) **Commutativity:** If $P, Q \in E$, then $P + Q = Q + P$.
2) **Associativity:** If $P, Q, R \in E$, then $(P + Q) + R = P + (Q + R)$.
3) **Neutral Element:** There is an element $\mathcal{O} \in E$ such that for any $P \in E$ we have $P + \mathcal{O} = \mathcal{O} + P = P$.
4) **Inverse Element:** For any element $P \in E$, there is some element $-P \in E$ such that $P + (-P) = (-P) + P = \mathcal{O}$.

:::{note}

Note the difference in the associativity.  For $(P + Q) + R$, we first add $P + Q$ and then add $R$ to the result of the addition.  For $P + (Q + R)$ we add to $P$ the result of the addition of $Q + R$.  Since both give the same result, then we can simply write $P + Q + R$ (with no parentheses) and let the reader decide on the order they want to add them.

We are very used to doing this, but not every operation is associative.  For instance, *subtraction* is not.  Note the difference between $(1 - 2) - 3$ and $1 - (2 - 3)$:
```{math}
\begin{align*}
(1 - 2) - 3 &= -1 - 3 = -4, \\
1 - (2 - 3) &= 1 - (-1) = 2.
\end{align*}
```
:::

- Easy to check, except Associativity (*a lot* of cases!).

+++

### Groups

$\mathbb{F}_p^{\times}$ has the same properties with respect to the *product*:

1) **Commutativity:** If $a, b \in \mathbb{F}_p^{\times}$, then $a \cdot b = b \cdot a$.
2) **Associativity:** If $a, b, c \in \mathbb{F}_p^{\times}$, then $(a \cdot b) \cdot c = a \cdot (b \cdot c)$.
3) **Neutral Element:** There is an element $1 \in \mathbb{F}_p^{\times}$ such that for any $a \in \mathbb{F}_p^{\times}$ we have $a \cdot 1 = 1 \cdot a = a$.
4) **Inverse Element:** For any element $a \in \mathbb{F}_p^{\times}$, there is some element $a^{-1} \in \mathbb{F}_p^{\times}$ such that $a \cdot a^{-1} = a^{-1} \cdot a = 1$.

- Last three properties: a [group](https://en.wikipedia.org/wiki/Group_(mathematics)). All four: an [Abelian group](https://en.wikipedia.org/wiki/Abelian_group).
- An elliptic curve is an Abelian group with respect to addition of points.

:::{note}

Note that with the ElGamal Cryptosystem (Chapter 6) or DSA (Chapter 15), one can replace $\mathbb{F}_p^{\times}$ with any other *finite* Abelian group with similar properties.  (Of course, extreme care is needed with the choice!)  This often has the benefit of making the index calculus (Chapter 14), the most efficient method of attack, unavailable.
:::

+++

### Order of an Element

- In $\mathbb{F}_p^{\times}$: $|a|$ = smallest $k > 0$ with $a^k = 1$ (times we *multiply* $a$ to get the neutral element).
- On an elliptic curve: $|P|$ = smallest $k > 0$ with $k \cdot P = \mathcal{O}$ (times we *add* $P$ to get the neutral element). (Powers become multiples!)
- It might not exist: *infinite order*, $|P| = \infty$.

+++

### Example

$E / \mathbb{F}_{11}: \; y^2 = x^3 + 7x + 2$, $P = (8, 3)$, $Q = (10, 4)$:

```{code-cell} ipython3
2 * P
```

```{code-cell} ipython3
3 * P
```

```{code-cell} ipython3
4 * P
```

```{code-cell} ipython3
5 * P
```

```{code-cell} ipython3
6 * P
```

```{code-cell} ipython3
7 * P
```

So $|P| = 7$:

```{code-cell} ipython3
P.order()
```

```{code-cell} ipython3
Q.order()
```

### Finite and Infinite Order

- Finite group (e.g., elliptic curve over a finite field): every element has finite order, dividing the number of elements.
  - [Lagrange's Theorem](https://en.wikipedia.org/wiki/Lagrange%27s_theorem_(group_theory)): generalizes Euler's Theorem ($\mathbb{F}_p^{\times}$ has $p-1$ elements).
- Infinitely many points: possibly infinite order. E.g.:
```{math}
E /\mathbb{Q} : \; y^2 = x^3 - 2x.
```

```{code-cell} ipython3
E = EllipticCurve([-2,0])
E
```

```{code-cell} ipython3
P = E((-1, 1))
P.xy()
```

```{code-cell} ipython3
P.order()
```

## Elliptic Curves over $\mathbb{F}_p$

- Cryptography needs large *finite* groups to replace $\mathbb{F}_p^{\times}$.
- Over $\mathbb{F}_p$: finite (at most $p^2$ pairs $(x, y)$).

:::{important}

We should observe that {prf:ref}`def-ec` above does not work when $p=2$ or $p=3$. Since these primes are too small to give large groups, we will assume here that $p \geq 5$ and so we can assume that our elliptic curves are given by the Weierstrass equation given by equation [](#eq-basic-weq).
:::

:::{note}

Note that, although we do not have the geometry when working with elliptic curves over $\mathbb{F}_p$, the algebraic formulas we've deduced still properly define a sum (or group operation) on the curve.
:::

+++

### Number of Points

- What is $|E(\mathbb{F}_p)|$? Trivially $\leq p^2 + 1$: too large.
- Recall (Chapter 13):

:::{prf:proposition}
:label: pr-squares_gen-2

If $g$ is a primitive root in $\mathbb{F}_p$ and $a \in \mathbb{F}_p^{\times}$, then $a$ is a square if and only if $a = g^k$ with $k$ *even*.  In particular, a random element in $\mathbb{F}_p^{\times}$ has a $50\%$ chance of being a square.
:::

- For
```{math}
E / \mathbb{F}_p : \; y^2 = x^3 + ax + b
```
a random $x_0$ gives $x_0^3 + ax_0 + b$ a square $y_0^2$ about $50\%$ of the time, and then *two* points $(x_0, \pm y_0)$ (distinct, as $p \neq 2$).
- Estimate: $|E(\mathbb{F}_p)| \approx p + 1$ (half the $x$'s give two points, plus $\mathcal{O}$).

+++

### Hasse's Theorem

:::{prf:theorem} Hasse's Theorem
:label: th-hasse


Let $E / \mathbb{F}_p$ be an elliptic curve.  Then,
```{math}
|E(\mathbb{F}_p)| = p + 1 - t_p, \quad \text{where $|t_p| \leq 2 \sqrt{p}$}.
```
The *error term* $t_p$ is *the trace of the Frobenius*.
:::

- Small error: $p \approx 1{,}000{,}000$ gives $|t_p| \leq 2{,}000$.
- Proof beyond our scope; empirical check:

```{code-cell} ipython3
number_of_tries = 20  # number of random elliptic curves to try

res = "|  p  | number of points | p + 1 |  t_p  | 2*sqrt(p) | |t_p| / 2*sqrt(p) |\n"
res += "|-----|------------------|-------|-------|-----------|-------------------|\n"

for _ in range(number_of_tries):
    p = random_prime(1000, lbound=5)
    Fp = FiniteField(p)  # base field

    # find a and b that work
    a = b = Fp(0)
    while 4 * a^3 + 27 * b^2 == 0:
        a = Fp.random_element()
        b = Fp.random_element()

    E = EllipticCurve([a, b])
    n = E.order()  # number of points
    tp = p + 1 - n  # trace of the Frobenius
    bound = numerical_approx(2 * sqrt(p))  # upper bound for t_p
    quot = abs(tp) / bound  # ratio between t_p and bound
    res += f"|{p:^5}|{n:^18}|{p + 1:^7}|{tp:^7}|{bound:^11.2f}|{quot:^19.2f}|\n"
print(res)
```

## The  Elliptic Curve Discrete Log Problem

- Replace $\mathbb{F}_p^{\times}$ by $E(\mathbb{F}_p)$ in ElGamal and DSA. Their security: the *Discrete Log Problem*. Analogue:

:::{prf:definition} Elliptic Curve Discrete Log Problem (ECDLP)
:label: def-ecdlp


Given an elliptic curve $E/\mathbb{F}_p$ and $P, Q \in E(\mathbb{F}_p)$, the *discrete log of $Q$ base $P$*, denoted by $\log_P(Q)$, is the integer $n$ such that $n \cdot P = Q$.  The *Elliptic Curve Discrete Log Problem (ECDLP)* asks how we can compute these logs efficiently.
:::

:::{important}

Note that, as with $\mathbb{F}_p^{\times}$, the discrete log might not exist!
:::

:::{note}

Since, by definition $|P| \cdot P = \mathcal{O}$, we may assume that the value of $\log_P(Q)$ is in $\mathbb{Z}/|P|\mathbb{Z}$.
:::

+++

:::{caution}

Note since the operation on elliptic curves is *addition*, rather than multiplication, the properties of $\log_P$ are different from the usual log.  For instance, we have:
```{math}
\begin{align*}
\log_P(k \cdot Q) &= k \cdot \log_P(Q) && \text{(the analogue of $\log_b(x^k) = k \log_b(x)$)};\\
\log_P(Q_1 + Q_2) &= \log_P(Q_1) + \log_P(Q_2)  && \text{(the analogue of $\log_b(x_1 x_2) = \log_b(x_1) + \log_b(x_2)$)}.
\end{align*}
```

A better notation would have been $Q/P$, as if $Q = nP$, it would make sense to say $n = Q/P$.  But the $\log_P(Q)$ notation is the standard.
:::

+++

### How Hard Is the ECDLP?

- No guarantees, but so far hard (addition of points is complicated). Someone could find a clever idea *tomorrow*!
- Best methods so far: collision methods, like Shanks's Baby-Step/Giant-Step (Chapter 7), adapted to elliptic curves.
- **Index calculus does not work for elliptic curves!**
- About $\sqrt{q}$ steps, $q$ the largest prime divisor of $|P|$: infeasible for very large $q$.
- Avoid special cases: $|E(\mathbb{F}_p)|$ equal to $p$ or $p+1$, or curves over fields with $2^m$ elements, $m$ composite.

+++

## Fast Multiplication

- We need large *multiples* $n \cdot P$: adapt Fast Powering (Chapter 5) with *successive doubling*.

:::{prf:algorithm} Fast Multiplying Algorithm (Successive Doubling)
:label: al-fast_mult

To compute $n \cdot P$, where $P$ is a point on an elliptic curve:

1) Write $n$ in base $2$, i.e.,
   ```{math}
   n = n_0 + n_1 \cdot 2 + n_2 \cdot 2^2 + \cdots + n_r \cdot 2^r
   ```
   with $n_i \in \{0, 1\}$.  (Note that $r = \lfloor \log_2(n) \rfloor$.)

2) Compute all multiples:
   ```{math}
   \begin{align*}
    P_0 &= P\\
    P_1 &= 2P_0\\
    P_2 &= 2P_1 = 2^2 P_0\\
    P_3 &= 2P_2 = 2^3 P_0\\
   &\;\;\vdots \\
    P_r &= 2P_{r-1} = 2^r P_0.
   \end{align*}
   ```
   (Note that this gives a total of $r$ sums, one for each doubling.)

3) Now we have
   ```{math}
   \begin{align*}
    n \cdot P &= (n_0 + n_1 \cdot 2 + n_2 \cdot 2^2 + \cdots + n_r \cdot 2^r) \cdot P \\
    &= n_0 \cdot P + n_1 \cdot 2 \cdot P + n_2 \cdot 2^2 \cdot P + \cdots + n_r \cdot 2^r \cdot P \\
    &= n_0 \cdot P_0 + n_1 \cdot P_1 +n_2 \cdot P_2 + \cdots + n_r \cdot P_r.
   \end{align*}
   ```
   (Note that the multiplications by $n_i$ do not require extra sums, since if $n_i$ is $0$, the summand $n_i \cdot P_i = \mathcal{O}$ and can be simply skipped, and if $n_i=1$, then $n_i \cdot P_i = P_i$.  Hence, this last step requires *at most* another $r$ sums.)
:::

- At most $2 \lfloor \log_2(n) \rfloor$ sums of points.

+++

(sec-ternary-expansion)=
### Ternary Expansion

- Negatives are free (change the sign of $y$): use $d \cdot P$ with $d \in \{0, 1, -1\}$!
- Geometric sum: $S = 1 + 2 + \cdots + 2^s$ gives $2S - S$:
```{math}
1 + 2 + 2^2 + \cdots + 2^s = 2^{s + 1} - 1.
```
- Multiplying by $2^r$:
```{math}
:label: eq:sp2
2^r + 2^{r+1} + 2^{r+2} + \cdots + 2^{r+s} = 2^{r+s+1} - 2^r.
```

+++

:::{prf:example} Computing $3545 \cdot P$.
:label: ex-ternary


Compute $3545 \cdot P$.
:::

- Base $2$:
```{math}
3545 = 1 + 2^3 + 2^4 + 2^6 + 2^7 + 2^8 + 2^{10} + 2^{11}.
```
- Use [](#eq:sp2) from the lower powers: $2^3 + 2^4 = 2^5 - 2^3$:
```{math}
3545 = 1 {\color{red} - 2^3 + 2^5} + 2^6 + 2^7 + 2^8 + 2^{10} + 2^{11}.
```
- New run: $2^5 + 2^6 + 2^7 + 2^8 = 2^9 - 2^5$:
```{math}
3545 = 1 - 2^3 {\color{red} - 2^5 + 2^9} + 2^{10} + 2^{11}.
```
- Again: $2^9 + 2^{10} + 2^{11} = 2^{12} - 2^{9}$:
```{math}
3545 = 1 - 2^3 - 2^5 {\color{red}- 2^9 + 2^{12}}.
```

+++

- So:
```{math}
3545 \cdot P = P + 2^3 \cdot (-P)+ 2^5 \cdot (-P) + 2^{9} \cdot (-P) + 2^{12} \cdot P.
```
- $12$ doublings and $4$ additions: $16$ sums ($2^r \cdot (-P) = -(2^r \cdot P)$ is free).
- Successive doubling: $11$ doublings and $7$ sums: $18$ sums.
- Small gain here, but it matters for large $n$.

+++

:::{prf:algorithm} Ternary Expansion
:label: al:ternary

Given a positive integer $n$, obtain a list of zeros, ones, and negative ones, corresponding to the ternary expansion (as above) as follows:

1) Get a list $t$ containing the binary expansion of $n$, with earlier entries corresponding to lower powers of $2$ and let $r$ be the last valid index of $t$, i.e., one less than its length.
2) Set $i \leftarrow 0$ (the index of the current element).
3) While $i < r$:
   1) If the $i$-th element of $t$ (i.e., `t[i]`) is zero, set $i \leftarrow i + 1$, and skip the rest of the loop.  (In Python/Sage, the keyword `continue` can be used to skip the remaining of the body of a loop.)
   2) If the $(i+1)$-st element of $t$ is zero, set $i \leftarrow i + 2$, and skip the rest of the loop.
   3) Set $j \leftarrow i + 1$.
   4) While $j < r$ and the $(j+1)$-st element of $t$ is one, set $j \leftarrow j + 1$.
   5) Replace the $i$-th value of $t$ by $-1$.
   6) Replace the values with indices from $i+1$ to $j$, both inclusive, by $0$.
   7) If $j = r$, append $1$ to the end of $t$.  If not, make the $(j+1)$-st element of $t$ one.
   8) Set $i \leftarrow j+1$.
:::

:::{important}

What we call *ternary expansion* here is often referred to as *non-adjacent form (NAF)*, as it prevents adjacent nonzero digits.
:::

+++

### How Much Do We Gain?

:::{prf:proposition} Ternary Expansion
:label: pr:ternary_exp


Let $n$ be a positive integer and $k = \lfloor \log_2(n) \rfloor + 1$.  Then, we can write
```{math}
n = u_0 + u_1 \cdot 2 + u_2 \cdot 2^2 + \cdots + u_k \cdot 2^k, \qquad \text{with $u_i \in \{ 0, 1, -1 \}$,}
```
and at most $\lceil (k+1)/2 \rceil$ of the $u_i$'s different from zero.
:::

- (Idea: no two consecutive non-zero digits remain, so at worst they alternate.)
- With $k = \lfloor \log_2(n) \rfloor$, *worst cases*:
  * *binary expansion*: $2k$ additions ($k$ doublings and $k$ additions);
  * *ternary expansion*: $3k/2 + 2$ additions ($k+1$ doublings, and $k/2 + 1$ additions).
- *Average*:
  * *binary expansion*: $3k/2$ additions ($k$ doublings and $k/2$ additions);
  * *ternary expansion*: $4k/3 + 1$ additions ($k+1$ doublings, and $k/3$ additions).

:::{admonition} Homework
:class: note

In your homework you will write a function in Sage that takes an integer and returns the ternary expansion, i.e., you will implement {prf:ref}`al:ternary`.
:::

+++

(sec-ecdh)=
## Elliptic Curve Diffie-Hellman Key Exchange

Adapting the Diffie-Hellman Key Exchange (Chapter 6):

**The Elliptic Curve Diffie-Hellman Key Exchange:**

1) A trusted party publishes:
    - a large prime $p$,
    - some elliptic curve $E/\mathbb{F}_p$ given by $y^2 = x^3 + ax + b$,
    - an element $P$ of $E(\mathbb{F}_p)$ of large order.
2) Alice chooses a *secret* integer $n_A$, and Bob chooses a *secret* integer $n_B$.
3) Alice computes $Q_A = n_A \cdot P$ and *publicly* sends the result $Q_A$ to Bob.  (So, $Q_A$ is known, but not the integer $n_A$ used to produce it.)  Similarly, Bob computes $Q_B = n_B \cdot P$ and *publicly* sends the result $Q_B$ to Alice.
4) Alice computes $n_A \cdot Q_B$ and Bob computes $n_B \cdot Q_A$.  Both of these are equal to $(n_A n_B) \cdot P$ and that is their **shared key**.

+++

### Smaller Key Sizes

- Points have size about $2p$ (two coordinates). Use only $x$-coordinates!
- Bob gets $x_A$ and computes a square root of $x_A^3 + ax_A + b$ (Chapter 13): $\pm y_A$, he can't know which.
- Either way: $n_B \cdot (x_A, \pm y_A) = \pm (n_B \cdot Q_A) = (\pm n_A n_B) \cdot P$. Same for Alice.
- Points may differ in sign, but the **$x$-coordinates agree**: that's the shared secret.

+++

**The Diffie-Hellman Key Exchange ($x$-Coordinates):**

1) A trusted party publishes:
    - a large prime $p$,
    - some elliptic curve $E/\mathbb{F}_p$ given by $y^2 = x^3 + ax + b$,
    - an element $P$ of $E(\mathbb{F}_p)$ of large order.
2) Alice chooses a *secret* integer $n_A$, and Bob chooses a *secret* integer $n_B$.
3) Alice computes $Q_A = n_A \cdot P = (x_A, y_A)$ and *publicly* sends $x_A$ to Bob.  Similarly, Bob computes $Q_B = n_B \cdot P = (x_B, y_B)$ and *publicly* sends $x_B$ to Alice.
4) Alice computes a square root $y_B'$ of $x_B^3 + a x_B + b$ and $n_A \cdot (x_B, y_B')$ and Bob computes a square root $y_A'$ of $x_A^3 + a x_A + b$ and $n_B \cdot (x_A, y_A')$.  The $x$-coordinates of both of these points are equal to the $x$-coordinate of $(n_A n_B) \cdot P$ and that is their **shared key**.

+++

### Example

$p = 42{,}997{,}061$ and
```{math}
E / \mathbb{F}_p : \; y^2 = x^3 +  32{,}122{,}457 \cdot x + 12{,}623{,}843.
```

```{code-cell} ipython3
p = 42997061
Fp = FiniteField(p)

a, b = Fp(32122457), Fp(12623843)

E = EllipticCurve([a, b])
E
```

$P = (22035006, 41971927)$, of order $42{,}994{,}062$ (an error would occur if $P$ were not on $E$):

```{code-cell} ipython3
P = E((22035006, 41971927))
N = P.order()
N
```

Alice computes $x_A$ and sends it to Bob:

```{code-cell} ipython3
nA = randint(2, N - 1)
QA = nA * P
xA = QA[0]
xA
```

Bob computes $x_B$ and sends it to Alice:

```{code-cell} ipython3
nB = randint(2, N - 1)
QB = nB * P
xB = QB[0]
xB
```

Alice's shared secret:

```{code-cell} ipython3
yyB = sqrt(xB^3 + a * xB + b)
shared_key_A = (nA * E((xB, yyB))).xy()[0]
shared_key_A
```

Bob's:

```{code-cell} ipython3
yyA = sqrt(xA^3 + a * xA + b)
shared_key_B = (nB * E((xA, yyA))).xy()[0]
shared_key_B
```

```{code-cell} ipython3
shared_key_A == shared_key_B
```

The $y$-coordinates might differ:

```{code-cell} ipython3
yyA == QA[1]
```

```{code-cell} ipython3
yyB == QB[1]
```

But the $x$-coordinate is that of $n_A n_B \cdot P$:

```{code-cell} ipython3
(nA * nB * P)[0] == shared_key_A == shared_key_B
```

(sec-ec_crypto)=
## Elliptic Curve ElGamal Cryptography

Adapting ElGamal (Chapter 6):

1) **Set up:** Choose (or copy from trusted source) and publish:
   - a large prime $p$,
   - an elliptic curve $E/\mathbb{F}_p$ given by $y^2 = x^3 + ax + b$,
   - and a point $P \in E(\mathbb{F}_p)$ of large order.
2) **Key Creation:** Alice chooses a *private* key $n_A$ and publishes $Q_A = n_A \cdot P$.
3) **Encryption:** To encrypt the message $m$, Bob:
   - converts *somehow* $m$ to a point $M \in E(\mathbb{F}_p)$,
   - chooses some *random* integer $n_B$,
   - computes:
      - $C_1 = n_B \cdot P$,
      - $C_2 = M + n_B \cdot Q_A$,
   - sends $(C_1, C_2)$ to Alice.
4) **Decryption:** To decrypt $(C_1, C_2)$ sent by Bob, Alice, using her private key $n_A$, computes $C_2 - n_A \cdot C_1$ .  This last expression is equal to the point $M$, from which she can recover the message $m$.

+++

### Does It Work? Problems?

- It works:
```{math}
\begin{align*}
  C_2 - n_A \cdot C_1
  &= M + n_B \cdot Q_A - n_A n_B \cdot P \\
  &= M + n_B n_A \cdot P - n_A n_B \cdot P \\
  &= M + \mathcal{O} \\
  &= M
\end{align*}
```
- Problems:
  - How to convert a message $m$ (a number, Chapter 6) to a point $M$?
  - About $p + 1$ possible messages, but the encrypted message has size $4p$: **four times** larger!

+++

(sec-ec-mve-crypto)=
## Menezes-Vanstone ElGamal Cryptography

Fixes both problems:

1) **Set up:** Choose (or copy from trusted source) and publish:
   - a large prime $p$,
   - an elliptic curve $E/\mathbb{F}_p$ given by $y^2 = x^3 + ax + b$,
   - and a point $P \in E(\mathbb{F}_p)$ of large order.
2) **Key Creation:** Alice chooses a *private* key $n_A$ and publishes $Q_A = n_A \cdot P$.
3) **Encryption:** To encrypt the message $m \in \{0, 1, 2, \ldots, p^2-1\}$, Bob:
   - writes $m$ in base $p$, i.e., $m = m_1 + m_2 \cdot p$ with $m_i \in \{0, 1, \ldots, p-1\}$,
   - chooses some *random* integer $n_B$ such that $n_B \cdot Q_A \neq \mathcal{O}$ and has both coordinates different from $0$;
   - computes:
      - $R = n_B \cdot P$,
      - $S = n_B \cdot Q_A = (x_S, y_S)$,
      - $c_1 = m_1 \cdot x_S \in \mathbb{F}_p$,
      - $c_2 = m_2 \cdot y_S \in \mathbb{F}_p$,
   - sends $(R, c_1, c_2)$ to Alice.
4) **Decryption:** To decrypt $(R, c_1, c_2)$ sent by Bob, Alice, using her private key $n_A$, computes:
   - $n_A \cdot R = S = (x_S, y_S)$,
   - $x_S^{-1} \cdot c_1 = m_1$ (in $\mathbb{F}_p$),
   - $y_S^{-1} \cdot c_2 = m_2$ (in $\mathbb{F}_p$),
   - $m = m_1 + m_2 \cdot p$.

+++

- Now $p^2$ possible messages, encrypted size $4p$: much better. And $m$ is used directly as a number.
- Works: $n_A \cdot R = n_A n_B \cdot P = n_B n_A \cdot P = n_B \cdot Q_A = S$.

(sec-ec-mve-example)=
### Example

Same setup as the key exchange ($p = 42{,}997{,}061$, same $E$, $P$, $n_A$):

```{code-cell} ipython3
nA
```

```{code-cell} ipython3
QA.xy()
```

Message, between $1$ and $p^2-1$:

```{code-cell} ipython3
m = 668027158052272
```

Digits in base $p$:

```{code-cell} ipython3
m1, m2 = m.digits(base=p)
m1, m2
```

Encrypt:

```{code-cell} ipython3
nB = randint(2, N - 1)
R = nB * P
S = nB * QA
c1 = m1 * S[0]
c2 = m2 * S[1]
enc_message = (R, c1, c2)
enc_message
```

Alice decrypts with $n_A$:

```{code-cell} ipython3
xS, yS = (nA * enc_message[0]).xy()
mm1 = xS^(-1) * enc_message[1]
mm2 = yS^(-1) * enc_message[2]
mm = ZZ(mm1) + ZZ(mm2) * p  # mm1 and mm2 were in F_p, so convert to integers!
```

```{code-cell} ipython3
mm == m
```

It works!

:::{admonition} Homework
:class: note

You will implement the encryption/decryption process in your homework.
:::

+++

:::{important}

The elliptic curve encryption methods above are not very commonly used in practice, but the [](#sec-ecdh) is *widely* used to exchange keys for symmetric encryption algorithms, like the [Advanced Encryption Standard (AES)](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard), which we discuss in the next chapter (Chapter 17).  The AES provides much faster encryption and decryption, with the drawback of being symmetric.  Although quite important, the AES is not as mathematically interesting (in the author's opinion) as the other cryptosystems discussed here.
:::

+++

:::{danger} Update
In late 2026, the [National Security Agency (NSA)](https://www.nsa.gov/) issued a [press release](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) to accelerate the transition to [Post-Quantum Cryptography (PQC)](https://en.wikipedia.org/wiki/Post-quantum_cryptography), i.e., cryptosystems that would remain safe after more capable quantum computers are built.  In particular, this requires moving away from both RSA and elliptic curve cryptosystems.  So, in the near future, these might not be the most used methods of public-key cryptography anymore.  This was at least partly motivated by advances in AI, which, with enough resources, can generate and test possible attacks at a pace that was until then unimaginable.

Since the new PQC methods are newer and therefore not yet as thoroughly scrutinized, the recommendation is to mix traditional methods, including RSA and elliptic curve based ones, with these new ones, so that if the PQC method is broken, one can still fall back on the traditional ones (and vice-versa, of course).

Although according to official sources both methods remain safe (with large enough keys) at the present (December 2026), the process of changing encryption methods is costly and slow, therefore the recommendation is more a concern for the not too distant future.
:::

+++

(sec-ec_DSA)=
## Elliptic Curve DSA

Adapting the DSA (Chapter 15) to [use elliptic curves](https://en.wikipedia.org/wiki/Elliptic_Curve_Digital_Signature_Algorithm):

1) **Setup:**
   1) Samantha chooses (or copies from a trusted source):
      - a large prime $p$,
      - an elliptic curve $E/\mathbb{F}_p$ given by $y^2 = x^3 + ax + b$,
      - and a point $G \in E(\mathbb{F}_p)$, with $|G|=q$, where $q$ is a large prime.
   2) Samantha chooses a private signing key $s \in \{1, 2, 3, \ldots, q-1\}$ and computes $V = s \cdot G \in E(\mathbb{F}_p)$.
   3) Samantha publishes $(p, E, G, q, V)$.
2) **Signing:** To sign $D \in \{ 2, 3, \ldots, (q-1) \}$ (note the size!):
   1) Samantha chooses a *random* *ephemeral* key (i.e., a random key to be discarded after a single use) $e \in \{2, 3, \ldots, q-1\}$,
   2) Samantha computes:
      - $e \cdot G \in E(\mathbb{F}_p)$,
      - $s_1$ as the $x$-coordinate of $e \cdot G$ (in $\mathbb{F}_p$) reduced modulo $q$,
      - $s_2 = (D + s s_1) \cdot e^{-1}$ in $\mathbb{F}_q$.
   3) If $s_1 = 0$ or $s_2 = 0$ (in $\mathbb{F}_q$), go back to step 1.
   4) Samantha publishes the digital signature $D^{\mathrm{sig}}= (s_1, s_2)$ (along with $D$).
3) **Verification:** To verify that $D$ was signed by Samantha with signature $(s_1, s_2)$:
   1) One computes:
      - $v_1 = D \cdot s_2^{-1}$ (in $\mathbb{F}_q$),
      - $v_2 = s_1 s_2^{-1}$ (in $\mathbb{F}_q$).
   2) One checks if the $x$-coordinate of $v_1 \cdot G + v_2 \cdot V$ (in $\mathbb{F}_p$) reduced modulo $q$ is equal to $s_1$.

+++

### Why Does It Work?

- $|G| = q$ and $s \not\equiv 0 \pmod q$, so $|V| = q$: we can multiply both by elements of $\mathbb{F}_q$.
```{math}
\begin{align*}
  v_1 \cdot G + v_2 \cdot V
  &= D s_2^{-1} \cdot G + s_1 s_2^{-1} \cdot (s \cdot G)\\
  &= s_2^{-1}(D + s_1 s) \cdot G \\
  &= (D + ss_1)^{-1} e (D + s_1 s) \cdot G \\
  &= e \cdot G.
\end{align*}
```
- So its $x$-coordinate reduced modulo $q$ is $s_1$.

+++

### Example

- Same $p$ and $E$. $P$ does not have prime order, so use $G = (14600094, 16940532)$, of order $q = 2{,}388{,}559$:

```{code-cell} ipython3
G = E((14600094, 16940532))
q = G.order()
q, is_prime(q)
```

Private key:

```{code-cell} ipython3
s = 1780580  # kept secret!
```

Public verification key:

```{code-cell} ipython3
V = s * G
V.xy()
```

Document (between $2$ and $q-1$):

```{code-cell} ipython3
D = 1234567
```

Signature $(s_1, s_2)$:

```{code-cell} ipython3
Fq = FiniteField(q)
e = randint(2, q - 1)
s1 = Fq(ZZ((e * G)[0]))  # we convert to integers before reducing mod q
s2 = (Fq(D) + s * s1) * Fq(e)^(-1)
```

Verification:

```{code-cell} ipython3
v1 = D * s2^(-1)
v2 = s1 * s2^(-1)
Fq(ZZ((v1 * G + v2 * V)[0])) == s1
```

It works!

:::{admonition} Homework
:class: note

You will implement the ECDSA in your homework.
:::

+++

## Bitcoin Authentication

- [Bitcoin](https://en.wikipedia.org/wiki/Bitcoin) ([cryptocurrency](https://en.wikipedia.org/wiki/Cryptocurrency)) uses the ECDSA: each transaction is signed by the owner of the bitcoins (like signing a check).
- Prime:
```{math}
p = 2^{256} - 2^{32} - 977.
```

```{code-cell} ipython3
p = 2^256 - 2^32 - 977
p
```

```{code-cell} ipython3
is_prime(p)
```

```{code-cell} ipython3
p.nbits()
```

- Curve [Secp256k1](https://en.bitcoin.it/wiki/Secp256k1) (named by the [Standards for Efficient Cryptography Group (SECG)](https://www.secg.org/)):
```{math}
E / \mathbb{F}_p: \; y^2 = x^3 + 7,
```

```{code-cell} ipython3
E = EllipticCurve([Mod(0, p), Mod(7, p)])
E
```

- Prime order $q$: every point other than $\mathcal{O}$ has order $q$.

```{code-cell} ipython3
q = E.order()
q
```

```{code-cell} ipython3
is_prime(q)
```

- $1^3 + 7 = 8$ is a square ($p \equiv 7 \pmod 8$), so we could use $G = (1, \sqrt{8})$:

```{code-cell} ipython3
Mod(8, p).is_square()
```

```{code-cell} ipython3
Mod(8, p).sqrt()
```

- The standard base point has huge coordinates: see Section 2.4 of [SEC 2: Recommended Elliptic Curve Domain Parameters](https://www.secg.org/sec2-v2.pdf).

:::{important}

Since 2021, Bitcoin also uses [Schnorr signatures](https://en.wikipedia.org/wiki/Schnorr_signature) on the same elliptic curve.
:::

+++

## Quantum Computers

- Elliptic curve cryptography and digital signatures are **not** [quantum-safe](https://en.wikipedia.org/wiki/Post-quantum_cryptography): [Shor's algorithm](https://en.wikipedia.org/wiki/Shor%27s_algorithm) computes elliptic curve discrete logs efficiently on a quantum computer.
