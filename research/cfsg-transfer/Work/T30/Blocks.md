# A short block exclusion with two local fixed-group tests

## 1. Statement

Let $G$ be finite nonabelian simple. Let $J$ be an actual quasisimple subgroup with $Y=C_G(J)$ even. Assume that for **every** involution $t$ of $Y$, $J$ is a component of $H_t=C_G(t)$. Use two tests on $J$.

* (I) Every automorphism of order dividing two fixes a four pointwise and fixes a noncentral involution. The noncentral involution may be in the four.
* (F) If a four $V$ acts on $J$, then $J=\langle C_J(v):v\in V^\#\rangle$. An action with nontrivial kernel satisfies this automatically.

**D1.** Distinct conjugates of $J$ cannot commute. Consequently $Y$ has odd intersection with the centralizer of every other conjugate, $N_G(Y)=N_G(J)$, and $r_2(Y)=1$.

The proof uses the setup of [Blocks §§1,4](../../B5/Blocks.md) and the dihedral method of [SharedCentres](../../B5/SharedCentres.md), [EvenPairs](../../B5/EvenPairs.md) and [Crossings](../../B5/Crossings.md). It uses neither two prescribed automorphism classes of involutions nor restrictions on automorphisms of $Z(J)$. The final rank step uses [StrongCross](../../HighRank/lifting/StrongCross.md). Section 7 gives a separate selection step in odd-core quotients.

## 2. Factors and their stabilizers

On the set of conjugates, equality or commutation is an equivalence relation. Indeed if two members both commute with a third, both are components of the centralizer of an involution of the third by (I), so agree or commute by the component lemma. Call the classes blocks, their members factors, their products $D_i$ and their setwise stabilizers $N_i$. All blocks have the same size $k$. Each $D_i$ is a central product, and modulo its centre it is the direct product of the simple coordinates. Indeed a factor meets the product of the others only centrally, and a product centralizes each factor exactly when its coordinate there is central.

Assume $k\ge2$. There must be more than one block, since otherwise the nontrivial normal product would be $G$ and its factors would be proper nontrivial normal subgroups. Thus the transitive permutation action on blocks is faithful by simplicity.

An involution centralizing a factor is **attached** to that block. This is unique, since all factors it centralizes occur as components of its centralizer. Attachment transports under conjugation, so the centralizer of an attached involution stabilizes its block. In particular an involution belonging to one factor is attached to its block via another factor. Call this a factor involution. The same attachment applies to involutions that are products from a proper subset of a block. If $x$ is noncentral in a factor $A$ of $i$ and is an involution, $C_G(x)$ even normalizes $A$, since different factors of $i$ intersect only centrally.

**No factor $A$ of $i$ is contained in $N_j$ for $j\ne i$.** Otherwise take a noncentral involution $x$ of $A$ by (I). Its permutation of the factors of $j$ has a nonempty proper orbit. For $k\ge3$ use orbit size at most two, and for $k=2$ use perfectness of $A$. The product of that orbit is even and has an involution $y$ fixed by $x$, by parity of the number of involutions. Thus $y$ is attached to $j$ and normalizes $A$ by the preceding paragraph. It cannot centralize $A$ by uniqueness of attachment. Since $A$ is perfect, a central displacement would be trivial. Hence $[A,y]$ is noncentral in $A$. As $A$ normalizes $D_j$, the normal subgroup $A\cap D_j$ of $A$ contains $[A,y]$. This gives $A\le D_j$ by quasisimplicity. Now $A$ normalizes each single factor $K$ of $j$. Choose $y$ in $K$ fixed by $x$ and repeat with $K$ in place of $D_j$. We obtain $A\le K$, hence equality by order, impossible.

**A noncentral factor involution $x\in A$ of $i$ stabilizes only $i$.** First, it cannot normalize any factor $K$ of another block $j$. Otherwise a four $F\le C_K(x)$ from (I) normalizes $A$. Every $C_A(f)$, $f\in F^\#$, is contained in $N_j$ by attachment of $f$. By (F) this gives $A\le N_j$. Next, if $x$ stabilizes $j$ and interchanges $K,K^x$, take any noncentral involution $y\in K$. The two elements $y,y^x$ commute. Hence $x^y=x(y^x y)$ centralizes $x$ and normalizes $A$. The first step applied to $x^y$ gives $i^y=i$. This holds for every such $y$, so $K\le N_i$ since the conjugates in $K$ of one noncentral involution generate $K$. Again this is impossible.

Finally **no factor involution at all normalizes an individual factor of another block**. For if $y$ of $j$ normalized $A$ of $i$, (I) would give a noncentral involution of $A$ centralizing $y$, hence stabilizing $j$.

## 3. Even centre

The following dihedral calculation will also be used in §§4–5. Involutions $x,y$ with $xy$ of odd order are conjugate by a power of $xy$. If $|xy|=2d$, set $v=(xy)^d$. This involution commutes with $x,y$. When $d$ is even, $xv,yv$ are conjugate respectively to $x,y$ in the dihedral group, and when $d$ is odd they are conjugate respectively to $y,x$. These claims follow by changing the exponent of a rotation multiplying a reflection by an even integer. They include $d=1$.

Suppose $y$ is a central involution of a factor of $j$. For any other block $i$ take a noncentral involution $x$ of $A$ in $i$. The two cannot be conjugate, since their attached blocks would correspond while $y\in Z(D_j)$ and $x\notin Z(D_i)$. In the even-order case of the calculation, $xv$ is a factor involution centralizing $x$. Thus $x$ stabilizes its attached block, necessarily $i$ by §2. So $v=x(xv)$ is a product from at most two factors of $i$. If $k\ge3$, then $v$ is attached to $i$ and $y$ stabilizes $i$. This holds for every $i\ne j$ and contradicts faithfulness.

For $k=2$ a central factor involution $y$ of $j$ cannot interchange the two factors $A,A^y$ of $i$. Indeed the diagonal $\{aa^y:a\in A\}$ is a perfect homomorphic image of $A$ in $C_G(y)\le N_j$, hence normalizes the two factors of $j$ individually. Therefore $y^x=y(x^y x)$ normalizes them too, since $y$ itself does. But $y^x$ is a factor involution of $j^x\ne j$, contrary to §2. Together with §2 this proves that every factor involution stabilizes only its own block.

In particular $yv$ belongs to a factor of $j$, as $y$ centralizes it. For even $d$ it belongs to $Z(D_j)$, so $v=y(yv)$ centralizes $D_j$. Its attachment to $j$ would force $x\in N_j$. For odd $d$, $xv\in Z(D_i)$, so $v=x(xv)$ centralizes the mate of $A$ and its attachment to $i$ forces $y\in N_i$. Both are impossible.

## 4. Odd centre and products across blocks

Suppose the centres are odd. Now every factor involution stabilizes only its own block by §2. Every involution of $D_i$ has a unique expression as a product of involutions or identities, one per factor. Indeed the simple coordinates have unique such lifts in the factors, since their kernels are central odd groups on which squaring is bijective. The lifted product differs from the original by a central odd element and both have square one. Call the number of nonidentity coordinates its support size. Conjugation taking one block to another preserves this number.

In each factor, every involution $x$ commutes with a different involution $c$. Choose a Sylow $2$-subgroup through $x$. It has a four by (I) and Sylow conjugacy. If a central involution of this Sylow group differs from $x$, use it. Otherwise $x$ itself is central in the Sylow group and we can choose $c$ in the four.

**Any two factor involutions $x\in A$ of $i$ and $b\in K$ of $j\ne i$ have product of odd order.** Otherwise the dihedral involution $v=(xb)^d$ fixes both blocks. The factor involutions $xv,bv$ belong to $i,j$ respectively, since they commute with $x,b$ respectively. Thus $v$ has support at most two in each. For $k\ge3$ this gives double attachment. For $k=2$ its support in each is exactly two, since a factor involution stabilizes only its own block. In particular $xv$ is in the mate of $A$ and $bv$ is in the mate of $K$.

Take $c\ne x$ in $A$ as above. It centralizes $v$ and $cv$ still has support two in $i$. It cannot be a factor involution anywhere, as it commutes with $x$ and its block would have to be $i$. Since $bv$ is a factor involution, $c,b$ cannot be conjugate in $C_G(v)$, so $cb$ has even order. The same dihedral calculation for $c,b$ gives $u$ of full support in $i,j$ having first coordinates $c,b$ respectively. It commutes with $v$ since $c,b$ do. Then $uv$ is a nonidentity involution by the different coordinates $c,x$ at $A$. It belongs to the mate of $K$ by cancellation of $b$ and stabilizes $i$, a contradiction.

## 5. Arbitrary involutions in an odd-centre block product

**No involution $w\in D_i$ centralizes a factor involution $b$ of another block.** Its support size $r$ would be at least two by §4. Choose a nonzero coordinate $x$ of $w$, and $c$ as in §4 in the same factor. Both commute with $w$. Both are conjugate to $b$ in $C_G(w)$ by §4, since the dihedral conjugators lie in this centralizer. Thus $wx$ and $wc$ are conjugate. Now $wx$ has support size $r-1$ and is attached to $i$. Consequently $wc$ has an attachment, which is stabilized by $x$ since $x$ centralizes $wc$. It must be $i$. Any conjugation from $wx$ to $wc$ therefore preserves $i$, contrary to support size $r$ for $wc$.

As a consequence $C_G(w)\le N_i$ for every such $w$, since a centralizing element sends a nonzero coordinate of $w$ to a factor involution commuting with $w$.

**Every involution $w\in D_i$ stabilizes only $i$.** Otherwise choose one with smallest support size over all counterexamples and let $j\ne i$ be a second stabilized block. It cannot normalize any single factor of $j$, by parity and the preceding exclusion. For an interchanged pair $K,K^w$ of $j$, the perfect diagonal $\{aa^w:a\in K\}$ lies in $C_G(w)\le N_i$. For an involution $a\in K$, $u=aa^w$ has support size two in $j$ and fixes $i$. Minimality implies that $w$ has support size two as well. The diagonal preserves the support of $w$ as a set and thus fixes the two factors in that support individually by perfectness. In particular $u$ fixes a factor of $i$, impossible by parity and the first exclusion of this section applied to $u\in D_j$.

Finally take $w$ the product of involutions in two distinct factors of $i$ and $b$ a factor involution of $j\ne i$. They are not conjugate, since each has a unique fixed block and their support sizes there differ. Hence the dihedral involution $v=(wb)^d$ fixes $i,j$. For even $d$, $bv$ is a factor involution commuting with $b$ and thus lies in $D_j$, giving $v\in D_j$. For odd $d$, $wv$ is a factor involution commuting with $w$, so stabilizes $i$ and lies in $D_i$, giving $v\in D_i$. Either conclusion contradicts the preceding paragraph. This finishes the block exclusion.

## 6. Rank

We now have $k=1$. A common involution of the centralizers of distinct conjugates would exhibit both as components in its centralizer and force commutation. This proves the odd intersection and, since $Y$ is even, the normalizer equality.

If $r_2(Y)\ge2$, apply [StrongCross §1](../../HighRank/lifting/StrongCross.md). The group $J/O(J)$ is quasisimple and the component hypothesis supplies subnormality at every required involution. Thus, after conjugation, there is a four $F\le Y$ normalizing $K\ne J$ conjugate to $J$. For every $f\in F^\#$, $C_K(f)\le N_G(J)$ by uniqueness of the conjugate centralized by $f$. By (F), $K\le N_G(J)$, so $[K,F]\le K\cap Y$ and the latter is normal in $K$. No $f$ acts trivially on $K$, by odd intersection. Perfectness of $K$ rules out a nontrivial central displacement, so $K\cap Y$ is noncentral and equals $K$. This contradicts the block exclusion and proves D1. $\square$

## 7. Selection with only one cover type

Use [T08 Theorem P](../T08/01-ProjectedSelection.md) with its notation. Fix a simple type $S$ of maximum simple quotient order among all components at involutions. Fix **one** largest-order occurring cover type $M$ over this $S$. Assume $r_2(M)\ge2$. Suppose just for occurrences $(a,M_a)$ of this cover type with $r_2(Q_a(M_a))\ge2$ that the canonical lift $K_a$ centralizes $U_a$ and satisfies (I), (F).

**D2.** Some occurrence of the chosen cover has $r_2(Q_a(M_a))=1$, and $M_a\triangleleft X_a$ there.

Indeed, suppose all the ranks are at least two. For each of these occurrences $K_a$ is perfect with central odd kernel over $M_a$, hence quasisimple. The inverse image of $Z(M_a)$ in it is central by perfectness and central displacement. Moreover
$$
                     R_a=C_{H_a}(K_a).
$$
In fact $R_a$ normalizes $K_a$ and acts trivially modulo $K_a\cap U_a\le Z(K_a)$, and the converse is immediate. As $U_a$ is odd, $r_2(R_a)=r_2(Q_a)$ by Sylow lifting.

Choose $t,M_t$ maximizing this last rank $d$, and put $K=K_t$, $Y=C_G(K)$. Choose $P\in\operatorname{Syl}_2(Y)$ through $t$, then an involution $z\in Z(P)$. Now $z\in R_t$, so (P1) gives a component $M_z$ of the same cover type with $t\in R_z$ and
$$
                  K=C_K(z)^{(\infty)}=C_{K_z}(t)^{(\infty)}=K_z.
$$
The last equality uses actual centralization at the new occurrence. Thus $P\le C_Y(z)=R_z$, and
$$
              d\le r_2(Y)=r_2(P)\le r_2(R_z)\le d .
$$
Apply (P1) **at $z$**, now also maximal, to every involution of $P$. The same equality of lifts shows that $K$ is subnormal and quasisimple in the centralizer of each such involution. Sylow conjugacy inside $Y$ extends this to every involution of $Y$. D1 now contradicts $r_2(Y)\ge2$.

At a rank-one occurrence a different $X_a$-conjugate of $M_a$ would be a commuting component of rank at least two. This proves normality and D2. There is no claim of actual lifting at the final rank-one occurrence. $\square$

## 8. Odd classical inputs

**D3.** Tests (I), (F) hold for any quasisimple group over a simple odd-parameter projective classical group in the following natural dimensions.

| Type | Natural dimension |
|---|---|
| Linear or unitary | $n\ge5$ |
| Symplectic | $n\ge10$ |
| Orthogonal, either sign where applicable | $n\ge11$ |

Use [FixedGeneration §1](../../HighRank/outer/FixedGeneration.md) for (F). For (I) use the **constructions** of [FixedInvolutions §§1–4](../../HighRank/outer/FixedInvolutions.md), without its unique central involution hypothesis. Given any automorphism $x$ of order dividing two, work in the simple quotient and find two disjoint commuting invariant copies of $\mathrm{SL}_2(b)$ for odd $b$, leaving nonzero unused space.

* In the linear case choose two separate planes from the fixed basis, the eigenbasis or the quadratic-field decomposition of §2, according to the semilinear action. In the dual case use two orthogonal nondegenerate planes for the associated symmetric, alternating or hermitian form. In the unitary case use two such planes on the descended space, two disjoint pairs of orthogonal nonsingular eigenvectors, or two paired hyperbolic planes as in §2. The same constructions include the identity.
* In the symplectic case the plane choices in §§2–3 repeat in the invariant perpendicular complement. In the self-adjoint nonsquare case take two symplectic planes over the quadratic extension. Then $4\mid n$ and $n\ge12$, so there is a complement even in that case.
* In the orthogonal case apply the split four-space construction of §4 twice. After the first choice the invariant perpendicular complement has dimension at least seven. The formulas there depend only on the inducing map, its square and multiplier, so still apply to its restriction, including a scalar action. On each four-space choose one of the two supported determinant-model copies of $\mathrm{SL}_2(q)$. Preservation of the two families on that space is exactly what is needed for invariance.

Each copy projects injectively since there is room outside it. Choose in each an $x$-invariant Sylow $2$-subgroup by parity. In its full inverse image in the given quasisimple group, the cyclic derived subgroup projects isomorphically onto the derived subgroup of the generalized quaternion Sylow group by the lift calculation of §1. Its unique involution is fixed by $x$ and projects to the supported negative sign. These two involutions commute, since the two inverse images commute modulo the centre and therefore each centralizes the derived group of the other. Each sign and their product have nonzero support and nonzero complement, so project nontrivially. This proves (I).

Consequently, in these dimensions the only further input to D2 is centralization of the odd kernel for the indicated cover at ranks at least two. For the ranges of [T14 Smaller](../T14/Smaller.md), [T14 Maximum §2](../T14/Maximum.md) checks this using [T06 T1](../T06/Maximum.md) and [T07 TwoStep](../T07/TwoStep.md) with their respective hypotheses. D2 then supplies the normal rank-one occurrence required there. This is an alternative selection proof. Improving just D3 does not extend the dimension range of either lifting or ambient recognition.

All tests here use subgroup and permutation masks, normalizer and centralizer masks and simple quotient isomorphisms. The block relation uses at most $|G|$ conjugates indexed by conjugating elements. A dihedral calculation uses powers through $|G|$, an orbit or support is a sublist of the conjugates, and generation or terminal derived series uses at most $|G|$ strict changes. The centralizer and component maxima range over involutions and subgroup masks. Thus the two maximum selections, choice of a central Sylow involution and all new transports are bounded as in [Assembly](Assembly.md).
