# The normalized action on the abelian layer

This additional result gives an explicit value of the constant left undetermined by the comparison in [Conjugacy](03-conjugacy.tex). The comparison alone suffices for the catalogue argument. The computation below uses only the action hypotheses and the [exponent theorem](02-exponent.tex). The change of coordinates is suggested by the comparison of two group laws in [M. Enguehard, Astérisque 142–143 (1986), p. 109](https://www.numdam.org/item/AST_1986__142-143__49_0.pdf#page=62). All identities needed here are checked directly.

## Statement

Use the notation of [Nine points](01-thompson.tex). In particular $Y=Y(1)$, $\eta=(b,0,1)$ and $F(x)=s(m(x))$ with $m(x)=(1,x,0)$. Then $b=0$ and, for all $x\in K$,

$$
 \Phi(F(x))=\frac{(1+x,x^\sigma,-1)}{1+x^{\sigma+1}},\qquad
 \Phi(r,v,z)=(-z,-v-z^{\sigma+1},r+vz).
$$

The denominator is nonzero since $-1$ is a nonsquare. The map $\Phi$ is triangular in the reverse order of the coordinates, hence invertible. The formula determines the exchange on $M-X$ by covariance and on $X$ by the reciprocal formula. This argument says nothing by itself about existence of a model.

## Why a trial function suffices

The first two sections of [Conjugacy](03-conjugacy.tex) compare solutions to a collection of identities. After the exponent is known they use only

* the three initial values for $F$ at $1,0,-1$,
* the two recurrences involving $\zeta$,
* the vector identity $D_yF(-u)=\eta^2D_zF(u)$ when $yz\ne0$.

In fact the third coordinate already follows from the three values and the two recurrences by the linear lemma in [Nine points](01-thompson.tex). The comparison of the second and first coordinates and the obstruction at $q=27$ or $q\ge243$ apply to **any** two pairs $(b,F)$ satisfying these tests. It is therefore enough to exhibit one such pair. No permutation on the remaining points needs to be constructed for the trial.

## Substitution

Write the image of $\Phi$ in coordinates $(p,h,r)$. The product becomes

$$
 (p,h,r)(p',h',r')=
 (p+p',\ h+h'+p^\sigma p',\
 r+r'-ph'+hp'-p^{\sigma+1}p').
$$

For verification, if the original triples are $(x,y,z)$ and $(x',y',z')$, subtracting $(z+z')^{\sigma+1}$ from the negated middle coordinate of the product adds the cross term $-2z^\sigma z'=z^\sigma z'$. Adding the product of its last two coordinates to its first gives, beyond the sum of the two individual new last coordinates,

$$
 yz'-zy'-z^{\sigma+1}z'-z(z')^{\sigma+1},
$$

which is the stated cross term. The scalar $D_w$ now acts with weights $1,\sigma+1,\sigma+2$ in order. Put $b=0$. Then $\Phi(\eta^2)=(1,-1,1)$, so left multiplication by $\eta^2$ acts by

$$
                (p,h,r)\longmapsto(1+p,-1+h+p,1+r-h+p).
$$

Take the trial function given in the statement. Its original triples at $1,0,-1$ are $(1,0,-1),(1,-1,-1),(1,-1,0)$, respectively, as required.

For $x\ne1$ put $W=x^\sigma$, $V=1+xW$, $d=x-1$ and $v=\zeta(x)=(x+1)/d$. We have $1+v^{\sigma+1}=-V/(d(W-1))$ and therefore

$$
\begin{aligned}
 V\Phi(F(v)) &= \big(x(W-1),-(W+1)d,d(W-1)\big),\\
 V\Phi(F(-v)) &= \big(-(W-1),(W+1)d,d(W-1)\big).
\end{aligned}
$$

Apply $D_{-1}$ and then left multiplication by $\eta^2$ to $\Phi(F(v))$. Multiplying the result by $V$ gives $(1+x,W,-1)$. For the second line, $D_{d^{-e}}$ has scalars $d/(W-1),d^{-2},1/(d(W-1))$ and left multiplication by $Y(1/d)$ sends $(p,h,r)$ to $(p,h-1/d,r-p/d)$. Applying these operations in order to $\Phi(F(-v))$ and multiplying the result by $V$ gives $(1-x,-W,-1)$. These are the two required recurrences.

For the vector identity, use $a=z^{\sigma+1}$, $c=y^{\sigma+1}$, $u=a-c$, $s_0=u^\sigma$ and $P=1+u s_0$. In this paragraph $y,z$ are nonzero and $yc-za=1$. Multiplying the two proposed sides in $\Phi$ coordinates by $P$ gives

$$
\begin{aligned}
 P\Phi(D_y F(-u)) &= \big(y(1-u),-c s_0,-yc\big),\\
 P\Phi(\eta^2D_z F(u)) &=
      \big(P+z(1+u),-P+a s_0+z(1+u),P-za-a s_0+z(1+u)\big).
\end{aligned}
$$

Both sides agree by

$$
       c s_0=z(1+u)-1,\qquad
       a s_0=y(1-u)+1.
$$

To check the first equality put $V_0=1+za$. As in the scalar obstruction, $c=V_0^{\sigma-1}$ and $u=(a-1)/V_0$, so

$$
      c s_0=\frac{z^2a-1}{V_0}=z(1+u)-1 .
$$

Use the same identity on $(-z,-y)$ in place of $(y,z)$ to get the second. This proves all the tests and hence the explicit formula. The proof is uniform in $I\Sigma_1$, using only the previous comparison and a fixed number of field operations and powers with exponents reduced as in the main proof.

## Independent smallest-field check

[small_action.py](small_action.py) reconstructs a trial $F$ at every possible $b$ in $\mathbf F_{27}$, without using the above explicit formula to choose the trial. The two recurrences give a map from $F(-x)$ to $F(1/x)$ when $x\notin\{0,\pm1\}$. In order, apply left multiplication by $Y(-1/d)$, then $D_{d^e}$, then $D_{-1}$, then left multiplication by $\eta^2$. Applying the same map with $-1/x$ in place of $x$ must return the starting triple. The last coordinate is already $Q_e(-x)$. The middle equation does not involve the first coordinate, so trying the 27 labels for the middle coordinate and then for the first suffices. The checker requires uniqueness each time. It then checks both recurrences at every allowed input, the first-coordinate difference, and the vector identity on all 25 eligible pairs.

All 27 choices satisfy the recurrences. Only $b=0$ satisfies all the vector identities, and the explicit expression above passes at every argument. A preliminary test expected every nonzero $b$ to fail at all 24 non-prime-field pairs. The actual number is 18 for each $b\ne0$. The proof uses a specific failed pair, and never needs failure on that entire set. The [replay record](COMPUTATIONS.md) gives the command and output.

## Reconstructing the entire permutation from this formula

Here is a constructive consequence of [the line argument](03-conjugacy.tex). Given that an action with the hypotheses exists, its normalized exchange can be written down from the field operations alone. This is also a test of the comparison against a model whose coordinates have been computed independently.

1. Set $s(0)=\infty$ and $s(\infty)=0$. On $Y(c)$ for $c\ne0$ use $s(Y(c))=Y(-1/c)$ by `t03:root`. For each $v\ne0$ and $r\in K$, set $s(D_v m(r))=D_{1/v}F(r)$ using the formula above. This gives exactly $q^2+1$ images, since the weight $\sigma+2$ permutes the units.
2. For each $a\in M-X$, put $p=s(a)$. The value of $s$ at $Y(c)p$, for $c\ne0$, is
   $$
   Y(-1/c)\, s\big(D_{c^e}(Y(-1/c)a)\big)
   $$
   by `t03:root`. The inner argument remains in $M-X$. Use $s(p)=a$ for $c=0$. The known set now has $q+1+(q^3-q)/2$ points by `t03:orbits`. These steps use the group law for left translation. The notation $0$ for a finite point means the identity triple.
3. Write $L_t,L_s,L_{ts}$ for the three lines. Use $L_t=X\cup\{\infty\}$, the fixed points of $s$ among the known points for $L_s$, and $\{w\}\cup\{w\,s(m(x)^{-1}):x\in K\}$ for $L_{ts}$, where $w=Y\eta=(0,1,1)$ as a point. The proof of `t03:conjugacy` shows these sets are complete. All lines arise from these three by scalars and translations.
4. The set of lines through zero can be indexed without listing all involutions. Use $L_t$ itself and, for $L=L_s,L_{ts}$, take
   $$
                  a^{-1} D_v(L),\qquad
                  v\in (K^\times)^2,\quad a\in D_v(L).
   $$
   Each such $L$ is finite and invariant under $t=D_{-1}$. The squares represent the cosets of $\{1,-1\}$, since $-1$ is a nonsquare. A translated and scaled finite line through zero has exactly the displayed form, and a line through zero containing infinity is $L_t$. This list covers the $q^2$ lines through zero and has length $1+2n(q+1)=q^2$, so there are no repetitions. Its sets with zero removed partition all other points.
5. For a pair of different points choose a finite member $a$ first and denote the other by $b$. Look up the line in the preceding list containing $a^{-1}b$, taking $a^{-1}\infty=\infty$. Left translation by $a$ gives the desired line. For an unknown point $p$, translate the whole preceding list by $p$ and find two different lines each containing two known points. The count in [the comparison](03-conjugacy.tex) proves existence on the original known set. Look up the two image lines from those pairs of known images. Their unique intersection gives $s(p)$.

This is a bounded construction in $I\Sigma_1$. After the initial $q^2+1$ images, the recurrence is tried on at most $q^3$ inputs. The lines through zero are $q^2$ lists of length $q+1$. Each of fewer than $q^3$ unknown points uses at most one pass for its two source lines, two lookups in that list, and an intersection of two lists of length $q+1$. No unknown image is used to obtain another one. Under the hypotheses the initial values and all later searches succeed by the comparison. The construction alone makes no existence assertion.

For $q=27$ the [independent seven-space check](check_model.py) uses these steps without reading the matrix permutation at any point until the final comparison in `reconstruct`. The 730 initial images become 9,856 known images. All 729 lines through zero give the required partition. The recovered 9,828 images and the earlier 9,856 agree with the matrix permutation. See the [model review](Review-T04.md) for the check and its scope.
