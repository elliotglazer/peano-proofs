# Elementary groups in the two positive hexagons

Use [MS-hexagon](MS-hexagon.md) with $K=\mathbb F_q$, $q=2^k$ and $F=K$ or $\mathbb F_{q^3}$. The arguments about the positive group and the rank-one conjugations are valid also over the subfields fixed by a field involution, including a split positive group with $q=2$. Put
$$
    N=A C D E L,\qquad H=B C D E L,\qquad
    \tau(u)=u\quad(F=K),\qquad
    \tau(u)=\operatorname{Tr}_{F/K}(u^{q^2})\quad(F\ne K).
$$
The last expression equals $\operatorname{Tr}_{F/K}(u)$. Use the commutator orientation $xyx^{-1}y^{-1}$ for the root formulas.

## 1. A mixed bracket

For $a,c\in K$ the commutator rule is
$$
                [A(a),C(c)]=E(a^2c)L(ac^2).                      \tag{391}
$$
Here is a derivation requiring only the leading coefficients in [RankTwo §§1,5](../../B6/RankTwo.md). In the folded row restrict all three outer parameters to be equal, so the formula there for the $D$-component of $[A(a),C(c)]$ vanishes. The conjugate of $B(v)$ by $A(a)$, in $BCDEL$ order, is
$$
                B(v) C(av) D(a^2v) E(h a^3v) L(h' a^3v^2)
                 \qquad (a,v\in K)
$$
for constants $h,h'$. The terms have these degrees by (50), projecting the ordinary simple labels to relative labels by adding the outer coefficients. In triality the coefficient of $D$ follows by conjugating the middle letter successively by the three outer letters. Each pair of distinct outer nodes produces its root with the middle by one successive adjacent bracket, once for that unordered pair. Corrections on collection beyond that height enter only $E,L$. The three coefficients are therefore all one. Equivalently the $D$-label from legs $i,j$ is formed when the later of these conjugations acts on the middle-plus-earlier-leg term.

The $E$ coefficient of $[A(a),C(c)]$ is $e a^2 c$ by the same degrees. Conjugate $B(v)$ first by $A(t)$ and then by $A(a)$, and compare the $E$ component with conjugation by $A(t+a)$. Modulo $L$ the terms in $C,D,E$ commute with $B$ and with one another. By the $AD$ entry in RankTwo, with trace of a base scalar equal to itself in the cubic case, the comparison gives
$$
                    h(a^2t+at^2)v=(e a^2t+at^2)v.
$$
Thus $h=e=1$. This is an identity in the ordinary root polynomials over characteristic two. In particular the same constants are obtained at two, by making the computation with equal leg parameters over a larger field before specialization. Finally reflect by $r$, which exchanges $A,C$ and $E,L$. Since $E,L$ centralize $N$, this gives the asserted $L$ coefficient as well.

## 2. Moving an elementary group

Every elementary abelian subgroup of $U$ is conjugate into $H$.

In fact the $C$ parameter of the square of a positive word, modulo $DEL$, is the product of the $A,B$ parameters. Thus the group lies in $H$ or in $N$. For the latter conclusion if some $A$ parameter is nonzero, its $B$ parameter is zero and multiplying by any member with $B$ nonzero would contradict the square test.

The group $\langle B,X_{-B}\rangle=\mathrm{SL}_2(K)$ normalizes $N$ and acts on $N/DEL$ as the ordinary two-coordinate operations with coefficients in $K$ on $(a,c)\in F^2$. Indeed $B$ adds a multiple of $a$ to $c$ by the leading bracket, and $r$ exchanges them and normalizes $DEL$. The square of a word in $N$ has $D$ component $a c^{q^2}+a^{q^2}c$ in triality. Therefore in both rows each nonzero projected pair is $u(x,y)$ with $u\in F^\times$ and $(x,y)\in K^2$. In triality this uses that the $q^2$-fixed field in $F$ is $K$.

If two projected pairs have independent $K$-directions, apply the two-coordinate group to take them to $(u,0),(0,v)$. Their sum must again have a $K$-direction, so $v/u\in K^\times$. The torus of the first simple root can make $u=1$ while keeping the second parameter in $K^\times$. Indeed $h_A(t)$ scales the $A$ parameter by $t^2$, and the ratio of the scalings on $C,A$ is the character of $B$, hence lies in $K^\times$. Write $c\in K^\times$ for the resulting second parameter.

Modulo the central $EL$ of $N$ the two involutions are then $A(1)D(d)$ and $C(c)D(d')$. Their squares force $\tau(d)=\tau(d')=0$ by the $AD$ and $CD$ rows. Thus both $D$ corrections commute with both other letters, using $c\in K^\times$. Formula (391) contradicts commutation of the involutions. This proves there is at most one $K$-direction. The two-coordinate group can carry it to the second coordinate, giving the claim.

## 3. The central subgroup test

The group $H$ has center $L$. Its quotient by $L$ is the additive $K$-space of $(b,c,d,e)\in K\oplus F\oplus F\oplus K$ with squaring and commutation given by
$$
   p(b,c,d,e)=be+\langle c,d\rangle,\qquad
   [x,y]=L\big(p(x+y)+p(x)+p(y)\big),
$$
where $\langle c,d\rangle=cd$ in the split case and $\operatorname{Tr}_{F/K}(c d^{q^2})$ in triality. These are exactly the $BE,CD$ entries of RankTwo. The polar form is nondegenerate. In particular, for any $x\in H\setminus L$, the commutators with $x$ fill $L$.

For an elementary subgroup $S\le H$, its image in $H/L$ spans a totally isotropic $K$-space, even though $S$ itself is only binary. Put $f=\log_2 |F|$ and write $r$ for binary rank. We obtain
$$
        r(S)\le f+2k,\qquad
        S\cap L=1\ \Rightarrow\ r(S)\le f+k .                    \tag{392}
$$
Now suppose $G$ acts on a binary space $V$ and let $c_0$ denote the rank of a nonidentity element of $L$ on it. This is independent of that element since torus scalars act transitively by (390) and its proof. For every noncentral $x\in H$, the product of $x$ with a conjugate of $x^{-1}$ can be chosen in $L\setminus1$. Hence
$$
                            d_V(x)\ge c_0/2.                      \tag{393}
$$
If $S\cap L=1$, $r(S)>k$, and $d_V(S)\le r(S)$, there is the stronger estimate
$$
                             3c_0\le4r(S).                        \tag{394}
$$
Choose $h\in H$ with some commutator with $S$ nonidentity. The kernel on $S$ of commutation with $h$ has rank at least $r(S)-k>0$, so $S$ and $S^h$ share a nonidentity member. Their fixed spaces both lie in its fixed space, of codimension at least $c_0/2$ by (393). On the other hand their intersection centralizes a nonidentity element of $L$, since $S,S^h$ generate such an element. The sum and intersection dimension formula gives $c_0\le2r(S)-c_0/2$, as required. This estimate does not require a quadratic module action.

## 4. Scope and input records

* The two axes argument in §2 uses an ordered pair with independent directions and then its **sum**. It does not assume that the projected binary subgroup is closed under $K$-multiplication.
* In (392) the image dimension is bounded over $K$ by half the dimension of the symplectic space, namely $1+[F:K]$. The central part of rank at most $k$ is counted separately.
* The full group with the exceptional split parameter two is not used in §2. Only the positive and rank-one subgroups and the torus are needed, with the same coefficient identities as at the larger parameters.
* The calculations are uniform finite-field identities. The collection and height bounds of RankTwo suffice, with no fresh search.

SHA-256 inputs follow.


```
RankTwo.md D78B2E70C06B6ED21A897D3EDBF259938FEF61B27F6FF32FD44E75BCC6A13EE3
MS-hexagon.md CBA4D1C1E9A819376F5A50ED84CB560B0D3A5CBB3608C6DCD936A7715B56B779
```
