# Semidihedral global degrees from small virtual characters

Continue [sd-local.md](sd-local.md), using its ordinary local isometry $I$ and notation $Y,h,m$. Let
$$
                  e=[O:C_O(y)],\qquad r=[G:H].
$$
No assumption is made here about $O$, its action, or the field factor. In particular the index $e$ must be retained.

We obtain two odd signed degrees $X,Y_1$ with $|X|,|Y_1|>1$ and
$$
 \boxed{\quad Y_1=\frac{X(X-1)}{h^2-X},\qquad
        r=e^2 h(h-1)(h+1)^2\frac{X(X-1)}{(X-h)^2}.\quad}
\tag{1}
$$
The derivation is by ordinary class products, as in [B3.12](../../B3/DihedralColumns.md). The identities retain the exceptional solution $h=3,\ X=11,\ Y_1=-55,\ r=165 e^2$, as well as $X=h^3,\ Y_1=-h(h^2+h+1),\ r=e^2 h^2(h^2+h+1)$.

## 1. The isometry on integral virtual characters

In the notation of [sd-local.md §3](sd-local.md), set
$$
     F_i=A_0-B_0+C_i,\quad F'_i=A_1-B_1+C_i,\quad
     D=A_0+B_1-P,\quad D'=B_0+A_1-P,\quad 1\le i\le m-1.
$$
These belong to $\mathcal L$ by the table there. They span it. Indeed a linear combination of the selected rows with coordinates $(a_0,a_1,b_0,b_1,p,c_i)$ vanishes on the odd elements and the section of $v$ exactly when
$$
 a_0+b_0=a_1+b_1=-p,\qquad \sum_i c_i=a_0+a_1+p .
$$
Necessity follows by evaluation on $1,u,v$ from the local table, using $h\ne0$. Sufficiency follows on all the local classes with the two prescribed types of 2-parts. These three independent equations leave dimension $m+1$, achieved already by the $F_i,D,D'$.

We prove there are distinct signed irreducibles of $G$, denoted by the same row labels with hats, with $\widehat A_0=1_G$, such that $I$ acts by placing hats on these four families of combinations. For example $I F_i=1_G-\widehat B_0+\widehat C_i$. All of them are selected by the isometry. Their signs refer to the convention for which the formulas hold.

The principal coefficient is the coefficient of $A_0$ by reciprocity, since the unique selected extension of $A_0$ is principal. Each $I F_i$ has norm squared three, so after subtracting $1_G$ two distinct signed irreducibles remain. Their pairwise inner products for different $i$ equal one. Two size-two supports must therefore meet in one position with matching sign. A family of at least three such supports is a star or a triangle. A triangle forces the three signed degrees on its vertices to have pairwise sums $-1$ since every induced function used here vanishes at the identity. This would force nonintegral degrees. Thus write the common row as $-\widehat B_0$ and the other rows as $\widehat C_i$.

The two nonprincipal positions of $I D$ are orthogonal to all $-\widehat B_0+\widehat C_i$. Hence neither overlaps these positions since $m-1\ge3$. The vector $I D'$ has squared norm three and no principal component, and has inner product $-1$ with each $I F_i$. Thus its coefficient at $\widehat B_0$ is one and it avoids the $\widehat C_i$. The only alternative, three coefficients $-1$ at all $\widehat C_i$ for $m=4$, is excluded by $\langle I D,I D'\rangle=1$. Hence the two new positions of $I D'$ share exactly one place of matching sign with $I D$. Call that common term $-\widehat P$. Call the other two terms $\widehat A_1$ in $I D'$ and $\widehat B_1$ in $I D$.

Finally $I F'_i$ has norm squared three, no principal coefficient and inner products $[i=j]$ with $I F_j$. Thus its coefficients at $\widehat C_j$ equal its coefficient at $\widehat B_0$ plus $[i=j]$. The latter coefficient at $\widehat B_0$ must be zero. Its only possible nonzero alternative is $-1$ when $m=4$, using up all three places and contradicting $\langle I F'_i,I D\rangle=-1$. The two positions left after $\widehat C_i$ have inner products $-1,1$ with $I D,I D'$. They must be $-\widehat B_1,\widehat A_1$ since the common term $-\widehat P$ in those two vectors has the same sign. This proves the assertion on the spanning set, hence on $\mathcal L$.

## 2. Involution values and products

Set $X=\widehat B_0(1)$, $Y_1=\widehat A_1(1)$. The signed degrees follow from §1 by evaluating at one. The actual involution values follow from [sd-local.md (3)](sd-local.md), since the vector of local involution values belongs to the space on which the isometry acts by placing hats. We get
$$
\begin{array}{c|rrrrrr}
       &\widehat A_0&\widehat A_1&\widehat B_0&\widehat B_1&\widehat P&\widehat C_i\\\hline
 1     &1&Y_1&X&X+Y_1-1&X+Y_1&X-1\\
 z     &1&1&h&h&-(h+1)&(-1)^{j_i}(h-1).
\end{array}
\tag{2}
$$
Here $j_i$ is the actual torus exponent for $C_i$. All degrees apart from the first have absolute value greater than one by simplicity. The first two signed parameters are odd since trace and dimension agree modulo two at an involution.

In $Y$ let $\mathcal J$ be the single class of noncentral involutions, represented by $v$. Its size is $n=q(q+\delta)=h(h+1)$ by the centralizer order in [sd-local.md §1](sd-local.md). Each member of $\mathcal J$ has exactly $e$ involution lifts in $H$. In a coset of the odd kernel all involution lifts form one orbit of that kernel by Sylow conjugacy, and all these cosets are conjugate in $H$. There are no other noncentral involutions in $H$ since the field quotient has odd order.

Let $f\in\mathcal L$ have coefficients $f_\rho$ on the selected local rows. In the class algebra of $G$ take the trace in $I f$ of the square of the average of the $r$ involutions. The scalar on any irreducible of degree $d$ is the square of its involution value divided by $d^2$. For a signed row the trace is still its involution value squared divided by its signed degree. Alternatively count the ordered involution pairs according to the unique involution power of their product where $I f$ is supported. If this power is $z$, both factors centralize it because they invert the product. Neither can be $z$, since multiplying $z$ by any other involution of $H$ gives an involution distinct from $z$. Both therefore map to $\mathcal J$. On these products $I f$ has value $f$ at their image, by the selected extensions of [sd-local.md §4](sd-local.md) and the isometric induction in §5. Products with image of odd order contribute zero. Those with image of even order have involution power $z$ whenever $f$ is nonzero. Thus the sum is $r e^2$ times the analogous unnormalized sum over the ordered pairs of $\mathcal J$. Applying the local class algebra gives
$$
 \sum_\rho f_\rho\,\frac{\widehat\rho(z)^2}{\widehat\rho(1)}
  =\frac{e^2 n^2}{r}\sum_\rho f_\rho\,\frac{\rho(v)^2}{\rho(1)} .
\tag{3}
$$

## 3. Solving the equations

Apply (3) to $F_i,F'_i$ to obtain
$$
 1-\frac{h^2}{X}+\frac{(h-1)^2}{X-1}
   =\frac1{Y_1}-\frac{h^2}{X+Y_1-1}+\frac{(h-1)^2}{X-1}
   =\frac{e^2 n^2}{r}\left(1-\frac1h\right).
$$
The first expression is $(X-h)^2/[X(X-1)]$, which proves the index formula and $X\ne h$. The first equality cancels to
$$
        \frac{Y_1-1}{Y_1}=
        \frac{h^2 (Y_1-1)}{X(X+Y_1-1)}.
$$
Since $Y_1\ne1$ this gives $X(X+Y_1-1)=h^2Y_1$. Consequently $Y_1=X(X-1)/(h^2-X)$ as claimed. Equations (3) for $D,D'$ follow by substitution. In particular, at $X=h^3$ the first fraction is $-h(h^2+h+1)$, and $X+Y_1-1=-(h^2+h+1)$. These are the signed degrees with the convention of §1.

## 4. Further divisibility tests

Every parameter in (1) satisfies
$$
   h^2-X\mid h^2(h^2-1),\qquad
   X\mid rh,\quad Y_1\mid r,\quad X+Y_1-1\mid rh,\quad
    X+Y_1\mid r(h+1),\quad X-1\mid r(h-1).
\tag{4}
$$
The first follows by reducing $X(X-1)$ modulo $h^2-X$ and the rest by algebraic integrality of the rational eigenvalues of the involution class sum acting in (2).

We also have
$$
               X-h\equiv Y_1-1\equiv2m\bmod4m.
\tag{5}
$$
For this, evaluation at every power $a$ of $x$ of order at least four can be used in place of $z$ in [sd-local.md (3)](sd-local.md). Indeed $C_G(a)\le H$, so apply [sections.md (1)](sections.md) first in $G$ and then to the restriction to $H$. The conjugated evaluation vector belongs to $\mathcal L$ by the section support lemma. Thus all the rows of (2) take at these powers their indicated local values. All order-four elements of $S$ outside $\langle x\rangle$ are fused in $H$ to $x^{m/2}$ by [fusion.md §2](fusion.md). On restriction to $S$, the difference of $\widehat B_0$ and $B_0$ hence vanishes except at the identity, where it is $X-h$, and on the $m$ noncentral involutions, where it is $h-1$. The analogous differences for $\widehat A_1,A_1$ are $Y_1-1,2$. The sums over $S$ must be divisible by $4m$ by the trivial multiplicity. Since $h\equiv-1\bmod4$, this is (5).

The choices of rows, inner product tests and class products are bounded by the group table and its ordinary character list. The parameter $X$ itself is bounded by the group order, and the first divisibility of (4) gives a separate bound in terms of the centralizer parameter. This proves only the stated character restrictions. Further work is needed to force the allowed parameters and identify the ambient group.
