# Generation by the normalizers through a Sylow subgroup

We use the notation of [U2](../../HighRank/quasithin/Unique-escape.md). Thus $G$ is finite nonabelian simple with $K_C(G)$, all its full 2-locals are of characteristic two, the elementary 2-rank is at least three, and there is no strongly embedded subgroup. For $T\in\operatorname{Syl}_2(G)$ set
$$
 M=\langle N_G(A):1\ne A\triangleleft T\rangle .
$$
Here we study the possibility $M<G$. It is essential that we do not assume $O_2(M)\ne 1$.

**Generation theorem.** Under these hypotheses the join is $G$ whenever $e(G)\le 2$. More generally, if $M<G$, then there is a nonidentity $P\le S<T$ and a group $J\le N_G(P)$ with
$$
 P=O_2(J)=O_2(N_G(P)),\qquad S\in\operatorname{Syl}_2(N_G(P)),
 \qquad N_T(P)=S,\qquad J\not\le M ,
$$
such that some odd prime has elementary rank at least three in $J$. The argument uses the internal production results cited in [Unique §§3–5](../../HighRank/quasithin/Unique.md). The new assertion in §§2–8, that the natural case forces every full local through $T$ into $N_G(R)$, does not require those results.

## 1. Maximal intersections

Since $N_G(T)\le M$, a conjugate $M^g$ with $g\notin M$ has intersection with $M$ of 2-part strictly smaller than $|T|$. Indeed if the Sylow subgroups coincide after conjugation in the respective copies of $M$, then $g\in M N_G(T)M$. Choose the largest such 2-part, which is greater than one by the strong embedding hypothesis, and take $P_*$ Sylow in the intersection. The normalizers on the two sides are larger at 2 by the normalizer condition. Hence $N_G(P_*)$ escapes $M$ and the image of $N_M(P_*)$ modulo $P_*$ is strongly embedded in $N_G(P_*)/P_*$ by the choice of intersection. Thus $P_*=O_2(N_G(P_*))$ and $C_G(P_*)\le P_*$.

Write $m=|P_*|$. For every 2-subgroup $A\le M$ with $|A|>m$, $N_G(A)\le M$. Otherwise the intersection with a conjugate of $M$ contains $A$. Also every 2-overgroup of $A$ in $G$ is contained in $M$, by applying the normalizer condition to its intersection with $M$. Choose $S$ of largest order among the 2-subgroups of $M$ contained in a full 2-local that escapes $M$. Its order exceeds $m$ by the Sylow subgroup of $N_M(P_*)$ in $N_G(P_*)$. Thus **any** subgroup of $M$ of order $|S|$ in an escaping full local is Sylow there. Conjugate $S$ into $T$ within $M$ and let $H$ be a maximal such local containing it. We have $S<T$ by definition of $M$. Take $J\le H$ minimal over $S$ escaping $M$. Then $1<O_2(H)\le O_2(J)=P$ and $C_J(P)\le P$ by characteristic two of $H$. For every nontrivial $A\le S$ normal in $J$, the full local $N_G(A)$ escapes. Consequently
$$
 P=O_2(J)>1,\qquad
 S\in\operatorname{Syl}_2(N_G(A)),\qquad N_T(A)=S
 \quad(1\ne A\le S,\ A\triangleleft J).
$$
Taking $A=P$ gives $O_2(N_G(P))=P$, since this core lies in $S\le J$. Also $M\cap J$ is the unique maximal proper subgroup of $J$ over $S$, by minimality. For $C=\operatorname{core}_J(M\cap J)$ we have $J=C N_J(S\cap C)$ by Sylow conjugacy, hence $N_J(S\cap C)=J$ by the same minimality. Thus $S\cap C=P$ and $C/P$ is odd.

Suppose all elementary ranks of $J$ at odd primes are at most two. The production argument of [Unique §§3–5](../../HighRank/quasithin/Unique.md) through [Natural](../../B6/Natural.md) applies. In detail, the odd ranks are needed on $J$ alone as explained in [U2](../../HighRank/quasithin/Unique-escape.md). The bound for sections at odd primes is three. The elementary displacement test uses the unique maximal subgroup over $S$ and the normalizer property above. The catalogue is applied to simple factors of $J/C$, hence to simple sections of a proper subgroup. In the soluble, paired and deleted cases, [Double §3](../../B6/Double.md) and [Blocks §§3–4](../../B6/Blocks.md) require that certain subgroups of $T$ of order $|S|$ be Sylow in escaping full locals. This follows from the maximality just proved, without a further test on $O_2(M)$. This leaves the single natural case. The step of [Fusion §1](../../B6/Fusion.md) that assumes characteristic two in $M$ is replaced below.

## 2. Natural data and a fusion restriction

Assume the conclusions of [Natural](../../B6/Natural.md). Write $q=2^d>2$, $F=\mathbb F_q$, $R=UV$, $B=Z(R)=U\cap V=R'$, $J=LS$, $S\cap L=R$, $L/U=\mathrm{SL}_2(F)$, $[T:S]=2$. The largest elementary abelian subgroups of $T$ are precisely $U,V$. The quotient $R/B$ has axes $U/B,V/B$ identified with $F,F$. The square of a lift of $(u,v)$ and the commutator of the corresponding pure lifts are
$$
 uv\in F=B\quad\text{(I)},\qquad
 (uv,u\sqrt v)\in F^2=B\quad\text{(II)}.
$$
The group $S/R$ is cyclic, acting faithfully through field components on each axis of $R/B$ and each indicated coordinate of $B$. Elements of $T-S$ interchange the axes of $R/B$, and in II those of $B$ as well. In II, $T/R$ is cyclic of order $2d_2$. In I, the component in the field group together with the permutation of the axes embeds $T/R$ into $\operatorname{Gal}(F/\mathbb F_2)\times C_2$. In fact $T/R$ is abelian, the kernel on $S/R$ is trivial and a 2-group of scalars is trivial.

The diagonal torus lift $\Theta$ of $L$ is in $N_G(R)\le M$. In I it is transitive on $B^\#$. Thus
$$
 C_G(b)\le M\quad(b\in B^\#),\qquad
 (B^\#)^M\cap(R-B)=\varnothing .                                      \tag{1}
$$
For the first assertion use a nonidentity element of $Z(T)$, which lies in $B$, and conjugate its centralizer by the torus. For the second, any involution in $R-B$ lies in $U$ or $V$, so we can put it in $U$ by an element of $T$. If $b^m$ is such an element, take $\ell\in L$ with $b^\ell=b^m$ using transitivity on the nonzero natural vectors. Then $\ell\in M$ by the centralizer assertion. But $L\cap M$ contains $R\Theta$ and is proper because $LS$ escapes. The subgroup $R\Theta$ is maximal in $L$ by the doubly transitive action on the projective line, so $L\cap M$ preserves $B$, a contradiction.

## 3. A criterion for an individual local

For any full 2-local $Y\ge T$ let $Q=O_2(Y)$, $K=Q\cap R$, $B_0=Q\cap B$, and $W=KB/B$. Then $C_T(Q)\le Q$. If $K,B_0$ are normal in $Y$, then $R\le Q$. Indeed $R$ centralizes the factors of
$$
 1\le B_0\le K\le Q .
$$
The kernel in $Y$ on these factors is a normal 2-group. An odd prime order element in it fixes the bottom group, and if it fixes a term pointwise its displacement on the next term is fixed and has odd order, so is trivial. Now use $C_Y(Q)\le Q$. As $R$ is generated by the two largest elementary subgroups of $Q$ once $Q\ge R$, it follows that $Y\le N_G(R)$.

Suppose $B_0=B\triangleleft Y$. In II, $K=C_Q(B)$ by faithfulness. In I put $D=C_Q(B)$. Either $K=D$ or $|D:K|=2$, with the other coset inducing a linear interchange $s$ of the axes, since it centralizes $B$. By rescaling coordinates take $s(u,v)=(v,u)$. We prove $K\triangleleft Y$.

If $s$ acts nontrivially on $W$, there are at most two elementary subgroups of $D/B$ of order $|W|$. Indeed one other than $W$ must meet $W$ in a hyperplane fixed pointwise by $s$. The fixed space then has exactly this dimension. Outside $W$, the two cosets modulo this hyperplane have different squares, so at most one works. The $Y$-orbit of $K$ has odd length since $T$ normalizes $K$, proving the assertion.

Otherwise $W$ equals the diagonal, since it contains $(1-s)(R/B)$ by normality of $Q$ in $T$. Now $K$ is abelian, with squaring inducing the bijection $u\mapsto u^2$ onto $B$. If $g\in D-K$ and $g^2\notin B$ then $K/B$ consists of all elements of square one in $D/B$. Otherwise $g^2\in B$ and for any $a\in U$ the product $a a^g$ is inverted by $g$. Such products represent every coset of $B$ in $K$ and have nontrivial square off $B$. Therefore $C_K(g)=B$, also for every member of $gK$. No other abelian subgroup of index two in $D$ is possible since $|K:B|=q>2$. This gives normality in all cases.

## 4. When the centre of $R$ is determined by the core

If $Q\le R$ then $B\le Q$ by self-centralization. All involutions of $Q$ lie in $U$ or $V$. The two intersections have the same order by the interchange in $T$. They either coincide in $B$ or are precisely the two maximal elementary abelian subgroups of $Q$, again with intersection $B$. Thus $B$ is characteristic in $Q$.

Suppose $Q\not\le R$. Let $b=\dim B$ and $a=\dim(W\cap(U/B))=\dim(W\cap(V/B))$, with dimensions over $\mathbb F_2$. For each $y\in Q$, $W$ contains $(1-y)(R/B)$. An interchange forces both projections of $W$ onto. A nonidentity member of $(Q\cap S)R/R$ forces $a\ge d/2$ by the fixed-field bound, applied to each axis separately. Commutators $[K,R]$ now give $B_0=B$ in I. In II the same holds if the first projection of $W$ has dimension at least two. Indeed for two distinct nonzero $u$ the subspaces $\{(uv,u\sqrt v):v\in F\}$ have zero intersection and together span $B$. The only possible exception is II with $d=2$, $Q/K$ a field involution group, $W$ a sum of two lines. We address it separately below.

Assume $B_0=B$. Inside $K$ the largest elementary dimension is $b+a$, and $B$ is the intersection of all elementary groups there of that dimension. Consider an elementary group $E\le Q$ outside $K$.

* If $E\le S$, then $\dim E\le 1+(b+d)/2$. Its image in $S/R$ has order two, and on the possible axis and on $B$ at most half the dimension is fixed.
* If $E$ contains an interchange then $E\cap K\le B$. In II the bound is $1+b/2$, by cyclicity and the interchange on $B$. In I it is $1+b$ for interchange alone and $2+b/2$ if there is also a field element. For interchange alone with nontrivial field component it improves to $1+b/2$.

In II these are strictly smaller than $b+a$ whenever the respective cases occur. In I the same is true for $d\ge4$ with $(Q\cap S)>K$. If $Q/K$ consists of an interchange and the identity, then a nontrivial field component gives strict inequality except possibly at $d=2,a=0$. For a linear interchange the displacement space in $W$ contains a diagonal after rescaling. Squares of its lifts give all $B$. Consequently
$$
 B\le\Phi(Q)\le K,
$$
using $|Q:K|=2$. This implies $B\triangleleft Y$ by (1), since $Y\le M$. In particular this treats odd $d$ as well, for which no field involution occurs.

In I with $d=2$ and $(Q\cap S)>K$, $W$ contains a nonzero pure vector in each coordinate. If either projection is full, $[K,K]=B$ by pairing a pure vector with the opposite projection. Then $B\le Q'\le K$ since $T/R$ is abelian, and (1) applies again. Otherwise $W$ is the sum of the two lines and there is no interchange in $Q$.

## 5. The field involution over the field of four elements

There remain two field cases with $|Q:K|=2$ and $W$ the sum of two lines. One is I, the other II with $B_0<B$. Rescale the axes to put the lines at $\mathbb F_2$ and the field action of $g\in Q-K$ at Frobenius. The coordinates in $B$ rescale by the commutator formula, so $g$ acts there by Frobenius as well. Choose involutions $e,f\in K$ lifting the two unit vectors. Write $z=[e,f]$, namely $1$ in I and $(1,1)$ in II, and $D=C_B(g)$. In I, $B_0=B$, $D=\langle z\rangle$. In II, $[K,R]$ contains the two subspaces $(t,\sqrt t)$ and $(s,s)$ meeting in $\langle z\rangle$. Their sum has dimension three and is the equal-trace hyperplane, hence equals $B_0$. It contains $D=\mathbb F_2^2$. In either case take $c\in B_0-D$. We have $[c,g]=z$.

If $g^2\notin B$, no involution lies outside $K$, since $g$ fixes $W$ pointwise. Thus $K$ is generated by the involutions of $Q$ and $B_0=Z(K)$. Section 3 applies. Otherwise $g^2\in D$ and $[e,g],[f,g]$ belong to $D$, since $g^2$ centralizes $K$. We have $Z(Q)=D$ by commuting successively with $c,e,f,g$, and $Q/D$ is a four-space with basis given by $e,f,c,g$. Every functional on $D$ nonzero at $z$ gives a nonsingular alternating commutator form on this space, using the pairs $e,f$ and $c,g$.

In II the unique nonzero functional killing $z$ has rank at most two, since $K/D$ is totally isotropic. Hence $\langle z\rangle$ is invariant, and the action on $D$ is a 2-group. In I this is automatic. The kernel of the action of $Y$ on $Q/D$ is exactly $Q$, by the odd element argument of §3. In particular $Y/Q$ has trivial normal 2-core and acts faithfully on the four-space.

In II we have $|T/Q|=16$. If the exceptional alternating form has rank two, its radical is an invariant plane. The action on this plane and its quotient is faithful, since the kernel on both is a normal 2-group. But $\mathrm{GL}_2(2)^2$ has 2-part four. If the form is zero, then squaring projected by the same functional is linear. A nonzero such map gives an invariant hyperplane and the same argument bounds the 2-part by eight via $\mathrm{GL}_3(2)$. In the remaining case squares take values in $\langle z\rangle$.

In this last case and in I the resulting quadratic form is nonsingular and split, since $e,c$ span a singular plane. It can be written as determinant on two by two binary matrices. Indeed choose dual vectors to a basis of the plane, changing them by plane vectors to cancel their squares and their mutual polar product. The nine nonzero singular vectors are the products of a nonzero column and a nonzero row. Two distinct ones have singular sum precisely when they agree in one coordinate. Their six maximal triples are the rows and columns of this grid, so the isometry group embeds into $(S_3\times S_3)\rtimes C_2$ of order $72$. This excludes II. In I, $|T/Q|=8$, since a field involution is present and $T$ contains an interchange. A subgroup of this grid group of order eight or twenty-four has a nontrivial normal 2-subgroup by its action on the at most three Sylow 2-subgroups. Thus the image has order $72$ and is transitive on the nine points. The cosets represented by $c$ and $e$ are conjugate, contradicting (1).


## 6. The semilinear interchange

It remains to consider I with $d=2$, $|Q:K|=2$, $W$ meeting neither axis nontrivially, and the interchange on the axes in $Q/K$ having nonidentity field component. Let $g\in Q-K$. After rescaling, its action on $R/B$ is $(u,v)\mapsto(\bar v,\bar u)$ where $\bar u=u^2$. Here the two multipliers are compatible because $g^2\in R$. The induced action on $B$ is Frobenius. The displacement space is the graph $(u,\bar u)$, so equals $W$. Every lift of a nonzero point of $W$ has square $z=1_F\in B$ in additive coordinates. The group $K$ has order sixteen, its involutions together with the identity give $B$, and $K'=\langle z\rangle$. The latter assertion follows by polarizing the norm $u\bar u$. If there is no involution outside $K$ in $Q$ then $B$ is characteristic and §3 applies.

Otherwise choose $g$ to be an involution. Then $[K,g]\le\langle z\rangle$ since displacements in $B$ are fixed by $g$, and $[c,g]=z$ for $c\in B-\langle z\rangle$. Thus $Q$ is extraspecial of order $32$ with centre $\langle z\rangle$. The square form on $Q/\langle z\rangle$ is nonsingular of minus type. More explicitly the plane spanned by $c,g$ is hyperbolic, and one may make two independent lifts from $W$ perpendicular to $g$ by multiplying by $c$, obtaining a perpendicular plane with every nonzero vector nonsingular. There are five nonzero singular vectors. The isometry group acts faithfully on these five, since they span the space. In the indicated decomposition they are $c,g$ and $c+g+w$ for the three nonzero vectors $w$ of the perpendicular plane.

Suppose some $Y$ through $T$ does not normalize $R$. The preceding alternatives show that it is of the present type and is contained in $H=C_G(z)$ because $Z(Q)=\langle z\rangle$. Hence $T\le H$ and $H$ does not normalize $R$ either. Apply the whole argument to the full local $H$, now writing $Q=O_2(H)$, $K=Q\cap R$ and $g,c,z$ as above. The central involution is the same, since $Z(T)\le B$ and the nonidentity field action on $B$ leaves just one nonzero fixed point.

The action of $H/Q$ on the five points is faithful by §3 applied to $1<Z(Q)<Q$. The image $RQ/Q$ is a four-group fixing the point of $c$ and regular on the other four. Indeed its displacements on the projection of $g$ to $Q/B$ give all $W$ by the interchange formula. This is the normal four-group on the remaining four letters. Since $O_2(H/Q)=1$ the fifth point is moved. The image is transitive and contains all five conjugate four-groups, hence contains $A_5$ (all double transpositions are present, and their products include all 3-cycles). Thus
$$
 H/Q=A_5\quad (S=R),\qquad H/Q=S_5\quad (|S:R|=2)
$$
by the 2-parts. In both cases the ten noncentral involutions of $Q$ form one $H$-class, since conjugation in $Q$ exchanges the two lifts of any nonzero singular point. Every involution of $RQ$ is conjugate in $G$ to $z$. In fact all involutions of $R$ are conjugate by $L$ and the interchange in $T$. In $gR$ there are at most eight involutions, since their projections relative to $g$ must be in the fixed two-space $W$ and there are at most two lifts for each by the action on $B$. They already occur in $Q-K$, by the count of singular points. In particular every involution of $RQ$ outside $Q$ lies in $R$.

## 7. The case of the symmetric group

Let $H/Q=S_5$. Choose an involution $f\in S-R$. To do this, on each axis of $R/B$ and on $B$ the displacement of a member of that coset is onto its fixed group by the field involution calculation. Adjust first by a member of $R$ to make the square belong to $B$, then by a member of $B$ to make the square one. Similarly fixed projections on the axes have fixed lifts. The commutator of two such lifts of nonzero vectors is the nonzero fixed point $z$, so
$$
 z\in C_R(f)' .
$$
The element $f$ maps to a transposition, since $RQ/Q$ is the intersection of $T/Q$ with $A_5$. Transfer to $T/RQ$ gives a conjugate of $f$ in $RQ$. Indeed fixed cosets contribute conjugates in $T$, an odd number, two-cycles contribute trivially and $G$ is perfect. Hence $f$ is conjugate to $z$.

Set $D=C_H(f)$. Conjugating $f$ to $z$ carries $z$ to an involution $y\ne z$ in $H$, and $D$ to $C_H(y)$. We have $y\in C_H(y)'$, so $y$ maps into $A_5$. It cannot belong to $Q$. Otherwise $|C_H(y)|=3840/10=384$, whereas $|D|\le16\cdot12$ by the nontrivial action on $Q$ and the centralizer of a transposition. Thus $y$ maps to a double transposition. Conjugate $y$ into $T$ in $H$. Then it lies in $RQ-Q$, hence in $R$, and $C_H(y)$ contains an elementary group of order sixteen, namely $U$ or $V$.

But $C_H(f)$ contains no such group. If it did, adjoining $f$ and putting the resulting elementary group in $T$ inside $H$ would put a transposition lift into $U$ or $V$, since these are the only largest elementary groups. Both map inside $A_5$. This excludes the symmetric case.

## 8. The case of the alternating group

Here $|T|=128$ and $|H|=1920$. We work inside $M$. The involutions in $T$ lie in exactly two $M$-classes. The first includes $B^\#$ and all involutions in $T-R$ by the torus and the $H$-action on $Q$. The other consists in $T$ of $(U-B)\cup(V-B)$, by (1), interchange, the torus on $U/B$ and conjugation by $R$ giving all translations by $B$ on each nonzero coset. Write $u\in U-B$.

We have $|C_M(u)|_2=16$. In fact the centralizer in $T$ of any representative of this class in $T$ is exactly $U$ or $V$, by the commutator formula and interchange. A Sylow subgroup of $C_M(u)$ can be chosen to contain $u$ and conjugated into $T$ inside $M$. In particular $U$ is Sylow in $D=C_M(u)$.

Take $\ell\in L$ with $z^\ell=u$. Then $D\le H^\ell$ and $D\cap Q^\ell=U\cap Q^\ell=B^\ell$, since a normal 2-subgroup lies in every Sylow subgroup, $U^\ell=U$ and $W$ misses the axes. Hence the image of $D$ in $H^\ell/Q^\ell$ fixes the singular point given by $B^\ell/\langle u\rangle$ and lies in $A_4$. Its Sylow four-group is normal. Thus $U\triangleleft D$, and $|D|$ is $16$ or $48$.

For clarity, the two-class order formula used here follows by counting ordered pairs of involutions from the first and second classes, in that order. Their product has even order, since reflections with product of odd order are conjugate in their dihedral group. Its unique involution $w$ centralizes both factors. Write $a(w)$ for the number of such pairs with this middle involution. Counting first by the pair, then by $w$, and using $C_M(z)=H$ gives
$$
                     |M|=a(z)|D|+a(u)|H| .                         \tag{2}
$$
For $w=u$ both factors must be in $U$, since $U\triangleleft D$. Thus $a(u)=3$, choosing the first factor in $B^\#$ and the second by multiplication by $u$.

We next compute $a(z)$, the coefficient of $|D|$ in (2).


The first class in $H$ consists precisely of the eleven involutions of $Q$. Indeed put any involution of $H$ into $T$ inside $H$ and use the description above. All remaining involutions belong to the second class. There are $120$ of them. Each of the fifteen double transpositions in $A_5$ has eight involution lifts, since for the three in $T/Q$ the total is $24$ (the two sets $U-B,V-B$), and all double transpositions are conjugate.

Fix such a lift $v$. On the five singular points its image fixes one, so among the ten noncentral involutions $x$ of $Q$, eight have $x^v$ over a different point. Then $(xv)^2=xx^v$ projects to a nonsingular vector, as the sum of two distinct nonzero singular vectors in this minus space. Hence $(xv)^4=z$. The two lifts of the fixed point commute with $v$, as may be seen by putting $v$ into $T$ in $H$ and using $B$. Neither they nor $z$ give middle involution $z$. Thus $a(z)=120\cdot8=960$, and
$$
                  |M:H|=|D|/2+3\in\{11,27\}.
$$

The eleven involutions commuting with $z$ in its class already generate $Q$. If the index is eleven, $Q$ is therefore normal in $M$, impossible since $Z(Q)=\langle z\rangle$ and $M$ moves $z$. Otherwise there are sixteen class members not commuting with $z$. On this set a point stabilizer in $Q$ avoids $z$, so has order at most two. Indeed it has exponent two, injects into the quadratic space, and any two distinct singular points have nonsingular sum. Hence $Q$ is transitive and a point stabilizer has order exactly two. Its nonidentity element gives a singular point invariant under the stabilizer in $H$. But this latter stabilizer maps onto $H/Q=A_5$ by transitivity of $Q$, a contradiction.

Thus every full local through $T$ normalizes $R$ in the natural case. Since $N_G(R)$ itself is one of them, $M=N_G(R)$. The argument of [Fusion §§2–6](../../B6/Fusion.md) then excludes this case. In particular the proof has made no recognition assumption from the order $1920$ or from the structure of an involution centralizer.

## 9. Arithmetic scope

All the calculations after the local reduction are on subgroups, conjugates, spaces of cosets or maps between finite sets bounded in terms of the group table. Selecting maximal subgroups of a given kind only involves bounded maximization. The divisibility and counting identities in §8 can be written after clearing denominators. No uniform search for a presentation, or inference from the possible enumeration of all groups of a given order, is used.

