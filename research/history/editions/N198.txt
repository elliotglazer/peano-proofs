# A quantitative packing bound for circle averages

**Research draft.** This is a variant of Benjamin Przybocki, *A finite construction of a six-chromatic unit-distance graph* (November 2026 manuscript), Appendix B.4, pp. 74–77. The point of the lemma is the order of the quantifiers. A prescribed accuracy bounds the **number** of exceptional balls before we choose their radius. The second smoothing scale can then be made a fixed power of that radius. We use a change of variables which cancels the two original Jacobians and leaves just one angular determinant.

## 1. Statement

Write $e(t)=(\cos t,\sin t)$ and $d\sigma(t)=dt/(2\pi)$. Write $S$ for convolution with the uniform unit circle, $A_r$ for averaging on a square of half-side $r$, and use ordinary area on the plane. Let $0\le f\le1$, supported on $[-4096,4096]^2$, so $\|f\|_2^2\le 2^{26}$. The finite application uses only step functions. For $0<\beta,a\le1$ take

$$
 \lambda=2^{-5}\beta,\qquad
 \theta=2^{-100}a\beta^6,\qquad
 r=2^{-380}a^3\beta^{21},\qquad b=A_r f.
\tag{X1}
$$

There is a list of open balls of radius $a$ such that at all centres $x$ outside their union

$$
 \int |Sf(x+e(t))-Sb(x+e(t))|\,d\sigma(t)\le\beta .
\tag{X2}
$$

For five functions the list for all five together has length at most $2^{44}\beta^{-4}$, and the Lipschitz constants of all $b$ are at most $2/r$. In particular one can use $2^{60}\beta^{-4}$ balls and a bound $(2^{64}/(a\beta))^{64}$ on the constants. All these estimates hold simultaneously for an arbitrarily fine grid, independently of the number of cells.

## 2. A truncated dual function

Let $\xi_c(t)=\min(1,(t/c-1)_+)$ for nonnegative $t$. Write $u,v$ for unit vectors and use normalized angles for their measures. For a real angular test $|\phi|\le1$ push forward

$$
 \phi(u)\xi_\lambda(|u\times v|)\,d\sigma(u)\,d\sigma(v)
 \quad\text{by}\quad z=x+u+v.
$$

Here the cross denotes the determinant of the two columns. This measure has density

$$
 g_{x,\phi}(z)=
 \sum_{u+v=z-x}
 \frac{\phi(u)\xi_\lambda(|u\times v|)}
      {4\pi^2|u\times v|}.
\tag{X3}
$$

The two summands come from the two intersections of circles, with terms of zero determinant taken as zero. The density vanishes outside the radius-two disk and has $L^2$ norm at most $1/\lambda$ by its pointwise bound $1/(2\pi^2\lambda)$.

If (X2) fails, take $\phi$ to be the sign of $S(f-b)(x+u)$. For step data we can equally take a step test whose integral pairing still exceeds $\beta$, by continuity of circle averages. Truncation costs at most $2\lambda$, since $|f-b|\le1$ and $|\sin t|\le 2\lambda$ has probability at most $2\lambda$. Self-adjointness of $A_r$ now gives

$$
 \langle f,h_x\rangle>\beta/2,\qquad
 h_x=(1-A_r)g_{x,\phi},\qquad \|h_x\|_2\le2/\lambda .
\tag{X4}
$$

We will bound the inner products of these functions for separated $x$, allowing **unrelated** choices of the test at every such point.

## 3. Comparing two poles

Let $|x-y|\ge a/2$. For $|s|\le3r$ set $Y=y-s$ and

$$
 K(s)=\int g_{x,\phi}(z)g_{y,\psi}(z+s)\,dz
     =\int g_{x,\phi}(z)g_{Y,\psi}(z)\,dz .
$$

For a term of the product write

$$
 z=x+u+v=Y+u'+v'.
$$

Multiply that term by $\xi_\theta(|v\times v'|)$, and denote the modified integral by $K_\theta(s)$.

### 3.1. Lost terms

For a fixed first pair $(u,v)$ the sum of absolute second weights in (X3) is at most $1/\lambda$. If some second pair has $|v\times v'|\le2\theta$, then $v'$ is within $4\theta$ of either $v$ or $-v$. Thus at least one of the following lengths is within $4\theta$ of one.

$$
 |x+u-Y|,\qquad |x+u-Y+2v|.
$$

In the first case write $d=|x-Y|\ge a/4$. Squaring gives $|d^2+2d\cos t|\le12\theta$ for the angle between $x-Y$ and $u$. The cosine lies in an interval of length at most $48\theta/a$. In the second case first fix $u$. We must have $|x+u-Y|\ge1-4\theta\ge1/2$. The cosine between this vector and $v$ then lies in an interval of length at most $12\theta$.

An interval of cosine values of length $l$ has angular probability at most $\sqrt l$. Indeed, if $0\le b\le c\le\pi$ then $\cos b-\cos c\ge 2\sin^2((c-b)/2)\ge 2(c-b)^2/\pi^2$. Returning to the first pair of angles in (X3) thus bounds the lost terms, for every shift in the range, by

$$
 |K(s)-K_\theta(s)|\le 16\lambda^{-1}\sqrt{\theta/a}.
\tag{X5}
$$

### 3.2. Keeping the tests fixed in angle

Instead of comparing the two tests at nearby arguments, use their own arguments $u,u'$ as variables. If $J$ is a quarter turn and $u=e(t)$, differentiating $z=x+u+v$ gives $dt=(v\cdot dz)/(v\cdot Ju)$. The analogous formula for $u'$ shows that the absolute determinant of the map from $z$ to the two first angles equals

$$
 \frac{|v\times v'|}{|u\times v|\,|u'\times v'|}.
$$

After cancellation, for $D=Y-x+u'-u$ we obtain

$$
 \begin{aligned}
 K_\theta(s)&=\iint\phi(u)\psi(u')\,L(u,u',D)
                         \,d\sigma(u)\,d\sigma(u'),\\
 L(u,u',D)&=\frac1{4\pi^2}
 \sum_{v-v'=D}
 \xi_\lambda(|u\times v|)\xi_\lambda(|u'\times v'|)
 \frac{\xi_\theta(|v\times v'|)}{|v\times v'|}.
 \end{aligned}
\tag{X6}
$$

Use zero if $|D|=0$ or $|D|\ge2$. For $0<|D|<2$ the two branches are

$$
 v=\frac D2\pm\frac{JD}{|D|}\sqrt{1-|D|^2/4},\qquad v'=v-D.
$$

Thus both sides of the change of variables count exactly the same decompositions with nonzero weights. One can split into one-to-one pieces by the signs of the three determinants, splitting angular charts at their cuts. No choice of branch requires knowing either test.

For fixed $u,u'$ the kernel $L$ is Lipschitz in $D$, with constant at most $16/(\lambda\theta^3)$. To see this let $q=|v\times v'|$. On $q\ge\theta$ along a segment of unit speed, differentiation of $v-v'=D$ gives speeds of both vectors at most $1/q$, by solving against their two tangent columns. Thus $|q'|\le2/q$. Each first cutoff has speed at most $1/(\lambda\theta)$. The final ratio has size at most $1/\theta$ and speed at most $4/\theta^3$. The product rule suffices. The extension by zero is continuous across the cutoffs, and $q^2=|D|^2(1-|D|^2/4)$ splits a line segment into finitely many active intervals. This proves the global bound, including shifts that lose one of the two circle intersections.

By (X5)–(X6), without differentiating $\phi$ or $\psi$,

$$
 |K(s)-K(0)|\le 32\lambda^{-1}\sqrt{\theta/a}
                  +\frac{16|s|}{\lambda\theta^3}
 \le (2^{-40}+2^{-69})\beta^2.
\tag{X7}
$$

Here we used (X1), $|s|\le3r$ and $\beta\le1$. Expanding $(1-A_r)$ on both sides, each of the three nontrivial averages uses shifts of size at most $2\sqrt2 r<3r$. Thus

$$
 |\langle h_x,h_y\rangle|\le3\sup_{|s|\le3r}|K(s)-K(0)|
                  <2^{-32}\beta^2.
\tag{X8}
$$

## 4. The packing count

For $m$ exceptional centres mutually separated by at least $a/2$, apply Cauchy–Schwarz to the sum in (X4). Equations (X4) and (X8) imply

$$
 m^2\beta^2/4
 < 2^{26}\big(4m/\lambda^2+2^{-32}m^2\beta^2\big).
$$

For $m>0$ this gives $m<2^{41}\beta^{-4}$. Hence even the union for five functions has fewer than $2^{44}\beta^{-4}$ mutually separated centres, by assigning each failure to one function. Pick successive failures outside the balls of radius $a/2$ already chosen. The bound shows these balls cover all failures after finitely many choices. Translating the square of averaging proves the stated Lipschitz bound.

For finite cell data all choices have a uniform arithmetic interpretation. For example, a grid of $n$ horizontal and vertical boundary lines gives an explicit modulus for the left side of (X2). A displacement of length $t\le1/4$ changes the angular integral of $f$ by at most $4n\sqrt t$ by the cosine estimate in §3.1, and that of $b$ by at most $2t/r$. On a bounded square take a finite net within $a/4$ with oscillation below $\beta/8$. Approximate the five left sides at its points to error less than $\beta/32$. Mark values above $13\beta/16$. Any violation of (X2) has a marked point within $a/4$. At marked points the left side exceeds $3\beta/4$, sufficient for (X4) and all the same counts. Pack the marked points greedily at separation $a/2$ and use balls of radius $a$ in the conclusion. On the whole plane one may restrict to the support square enlarged by four.

For (X3) and (X6), after the cutoffs all active charts have explicit derivative bounds by solving two by two systems with determinants bounded away from zero. For a step test in angle the discontinuities are contained in finitely many circle arcs in the $z$-plane, with vanishing area of their grid neighbourhoods by the annulus area bound. The identities also follow using continuous piecewise linear tests, since those suffice for (X4). These changes of variables require no uniform bound on derivatives of the angular tests.
