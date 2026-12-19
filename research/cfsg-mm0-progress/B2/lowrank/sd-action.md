# The unitary action on the Sylow subgroups

Assume the negative sign of the [semidihedral reduction](README.md) with $q=p^f\ge9$. By [sd-scalar.md](sd-scalar.md),
$$
  h=-q,\qquad d=(3,q+1),\qquad
  H=C_G(z)\cong\operatorname{GU}_2(q)/C_d,\qquad
  |G|=q^3(q^3+1)(q^2-1)/d .
$$
The center $Z$ of $H$ is cyclic of order $(q+1)/d$ with unique involution $z$. Every nonidentity $c\in Z$ has centralizer exactly $H$. For an element of even order use its involution power, and for an odd one use [sd-confine.md](sd-confine.md).

We prove that $G$ has a faithful doubly transitive action of degree $q^3+1$ with point stabilizer
$$
                       P\rtimes X,\qquad
          |P|=q^3,\qquad X=C_{(q^2-1)/d} .
\tag{1}
$$
Here $P$ is Sylow at $p$ and acts regularly on the remaining $q^3$ points. We give the character and group calculations separately to specify what is needed from the semidihedral shape. The comparison points are the [mixed-order exclusion](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CharacterTheory/Semidihedral/UnitaryBranchLemmaOne.lean) and [unitary centralizer argument](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CharacterTheory/Semidihedral/UnitaryBranchCore.lean).

## 1. The character bounds

Abbreviate the global signed rows of [sd-columns.md](sd-columns.md) by their labels without hats. The ordinary irreducibles
$$
                    \chi=-B_0,\qquad \psi=-C_i
$$
have degrees $q^3,q^3+1$ respectively, and $\psi=1+\chi$ on odd-order elements by the support of $I F_i$. Every real-valued odd-degree irreducible belongs to the selection at two. Indeed the sum of its values on odd-order elements is its odd degree plus twice an algebraic integer by inverse pairing and reality. Thus the integer eigenvalue of [B3.2](../../B3/SectionAverages.md) is odd. The full selected list of [sd-twist.md §1](sd-twist.md) leaves only
$$
                  1_G,\quad A_1,\quad -B_0,\quad -B_1
$$
as possible real-valued odd-degree rows, of distinct degrees $1,q(q^2-q+1),q^3,q^2-q+1$. In particular the degree hypothesis of [defect.md §2](defect.md) holds.

Let $X$ be the cyclic torus of order $(q^2-1)/d$ in $H$, the product of $A_z$ and $V$ in [sd-local.md §1](sd-local.md). It contains $Z$ and its Sylow subgroup at two has order $2m$, $m=(q-1)_2$. For every odd prime $\ell\mid q-1$, the Sylow $\ell$-subgroup $R$ of $X$ is Sylow in $G$ by the displayed order. The normalizer in $G$ induces precisely identity and inversion on $R$. Here are the details. Each $v\in R^\#$ has $C_H(v)=X$. In a Sylow subgroup of $C_G(v)$ at two containing $z$, a central involution must belong to $X$, hence equal $z$. Thus that whole Sylow subgroup is inside $X$ and equals its Sylow subgroup at two. The same holds for $C_G(R)$. Each normalizer element of $R$ can therefore be adjusted by a member of $C_G(R)$ to normalize this cyclic Sylow subgroup, hence centralize $z$. Now use the torus normalizer inside $H$, with swap action inversion on $R$.

By [defect.md §2](defect.md), some nonprincipal real-valued odd-degree irreducible is a fixed sign on all $\ell$-singular elements. This must be $\chi$. Indeed if $x$ generates the Sylow subgroup of $X$ at two and $v\in R^\#$, then $xv,x^2v$ have different values under $A_1$ and also under $-B_1$. Their unique involution power is $z$, so use the local values by [sd-twist.md §1](sd-twist.md). On the cyclic torus $A_1$ is the nontrivial determinant class character, while $B_1=-A_1$ there on the regular elements. Both elements are regular since the 2-parts have order at least four.

But $\chi$ vanishes on every $p$-singular element by [defect.md §1](defect.md). Thus no element has order divisible by $p\ell$. For any nonidentity $p$-element $u$ we have $\psi(u)=1$, so the integral class eigenvalue gives
$$
                 |C_G(u)|\ \mid\ |G|/(q^3+1)=q^3(q-1)|Z|.
$$
The odd prime factors of $q-1$ have just been excluded. If the centralizer is even, conjugate an involution commuting with $u$ to $z$. Then $u$ lies in $H$ where it is a translation, with centralizer of order $q|Z|$ by the projective translation calculation. The Sylow subgroup at two in that centralizer is cyclic, the 2-part of $Z$. As for $C_G(v)$ above, any Sylow subgroup at two of $C_G(u)$ containing $z$ has central involution $z$, so lies in $H$. We conclude
$$
                       |C_G(u)|\mid q^3|Z| .
\tag{2}
$$

## 2. An invariant Sylow subgroup at $p$

In $H$ take the translation group $U$ of order $q$, an elementary abelian Sylow $p$-subgroup, with $X$ chosen to be the full diagonal torus in translation coordinates. Then
$$
              N_H(U)=U X,\qquad C_H(U)=U Z .
\tag{3}
$$
For these coordinates use the rational projective plane description in [sd-models.md §1](sd-models.md). The image of $X$ in $\operatorname{PGL}_2(q)$ is the split torus of order $q-1$ acting by all nonzero field multipliers on $U$. Its full preimage has order $(q-1)|Z|$, cyclic as above.

Set $M=C_G(U)$. By (2), $[M:Z]$ is a $p$-power. No distinct elements of $Z$ are fused in $G$. A conjugator between nonidentity members must normalize their common centralizer $H$, hence fix the unique involution in its center, so lies in $H$. Thus transfer to the abelian group $Z$ in $M$ restricts on $Z$ to the index power. Indeed for every orbit of a member of $Z$ on the cosets, its return power is conjugated to a member of $Z$, necessarily unchanged. The power is an automorphism, so its kernel on $M$ supplies the normal Sylow $p$-subgroup $P$ with
$$
                       M=P\rtimes Z,\qquad C_P(z)=U.
\tag{4}
$$
In particular $X$ normalizes $P$ and $U\le Z(P)$. The involution $z$ is Sylow at two in $M$ for the semidihedral sign, and in general the Sylow subgroup at two of $Z$ is Sylow there. Its normalizer centralizes $z$, so the Sylow adjustment gives $N_G(U)=M N_H(U)=P X$. If $P=U$, this contradicts the normalizer condition for $U$ in a Sylow $p$-subgroup of $G$, whose order is $q^3$.

The cyclic group $X$ acts freely on $P\setminus U$. Indeed by (2) any member of $X$ centralizing such an element has order dividing $(q^3|Z|,(q-1)|Z|)=|Z|$, hence lies in $Z$. A nonidentity member would force the element into $H$ by the centralizer of that member, contradicting (4). Write $|P|=p^b$ with $f<b\le3f$. Then
$$
                 (p^{2f}-1)/d\mid p^{b-f}-1 .
$$
If $b-f<2f$, the common divisor of $p^{2f}-1$ and $p^{b-f}-1$ is at most $p^f-1$ by the Euclidean algorithm on the exponents. Yet $(q^2-1)/d>q-1$. Thus $P$ has order $q^3$.

## 3. The action

By [defect.md §1](defect.md) applied to $\chi$, there is a Sylow $p$-subgroup $P_1$ with $P\cap P_1=1$. In the conjugation action of $P$ on Sylow $p$-subgroups, its stabilizer of $P_1$ is trivial, since any $p$-element normalizing $P_1$ lies in $P_1$. Hence the number of Sylow $p$-subgroups is at least $1+q^3$, counting $P$ and that orbit. On the other hand $N_G(P)$ contains $P X$ so the order gives the opposite bound. Equality gives (1) and double transitivity. Simplicity gives faithfulness. In particular distinct Sylow $p$-subgroups have trivial intersection.

Finally $P/U$ is abelian, inverted by $z$, since $z$ has no nonidentity fixed coset by (4) and odd-size lifting. The group $X$ acts freely on its nonzero elements. Indeed the fixed subgroup of any member $x\ne1$ on the quotient lifts to fixed points in $P$. For a fixed coset, the map by conjugation on its $U$ coordinates is affine with linear part the multiplier by $x$ on $U$. If this multiplier differs from one there is a fixed point by field division. Otherwise the action is a translation whose order divides $|X|$, prime to $p$, so is trivial. Both conclusions would contradict freeness on $P\setminus U$.

The order estimates here are integer identities. The only existence of a disjoint pair comes from the finite group-algebra calculation of [defect.md](defect.md). No list of possible doubly transitive groups is used.
