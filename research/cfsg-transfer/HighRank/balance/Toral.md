# Odd cores under torus inversion

## 1. The criterion

Let $S\le X\le\operatorname{Aut}(S)$, with $S$ nonabelian simple, and write $O$ for the largest normal odd-order subgroup. Put $C=C_X(h)$ for an involution $h\in X'$.

**Theorem T.** For an alternating or classical simple table in the catalogue, every 2-subgroup of $C'$ centralizes $O(C)$. This also holds for every presentation row satisfying the two tests
$$
             |\operatorname{Out}(S)|\le2,\qquad
             O(C_S(f))=1\quad(f\in S,\ |f|=2).               \tag{T1}
$$
The latter tests are direct for [the small images](SmallImages.md#1-what-is-established) and conditional as recorded in [the sporadic calculations](Sporadic.md#5-evidence-transfer-and-remaining-source-obligations).

In particular suppose $X$ contains
$$
  R=T\rtimes\langle v\rangle,\qquad T=C_{2^a}\times C_{2^a},\quad
  a\ge2,\quad v^2=1,\quad x^v=x^{-1}\ (x\in T).
$$
Put $E=\Omega_1(T)$. For every $h\in E^\#$,
$$
                      [E,O(C_X(h))]=1 .                    \tag{T2}
$$
Indeed $R\le C_X(h)$ and $E\le T^2=[T,v]\le C_X(h)'$. Thus if $Y\le O(C_X(h))$ and $C_Y(E)$ has order prime to $p$, so does $Y$. This applies in particular to an $R$-invariant $Y$. No bound on 2-rank is needed in these assertions.

We prove the theorem on the almost simple table itself. It asserts nothing about permutation of several simple factors, or the kernel of a map to this table. For the actual rotation application the [direct rank test](Rotation.md#2-application-to-the-subgroup-used-in-rotation) supplies (T1) on every possible presentation row without a published-model assumption.

## 2. The cyclic subgroups that suffice

Write $J=O(C)$. If $J$ is cyclic, $C'$ acts trivially on it since automorphisms of a cyclic group commute. More generally suppose $D\triangleleft C$, $D\le J$, $D$ cyclic, and $C'$ centralizes $J/D$. For a 2-subgroup $P\le C'$ we have $D\le C_J(P)$ by the cyclic case. Also $J=C_J(P)D$ by fixed-point lifting, so $J=C_J(P)$. Directly, for $x\in J$, the group $P^x$ lies in $DP$ by the quotient condition. Conjugate it to $P$ there by an element of $D$ using Sylow conjugacy. Thus $x$ after this correction normalizes $P$, and centralizes it since $P\cap J=1$ and $P$ normalizes $J$.

For any $y\in J$ we have
$$
        [C_S(h),y]\le O(C_S(h)),\qquad
        [L,y]\le O(L)\quad(L\le C,\ L^y=L).                 \tag{T3}
$$
This uses $S\triangleleft X$ and $J\triangleleft C$. In particular the individual involution tests in the balance calculations apply with this single $h,y$ whenever their chosen representation of $h$ is available. In the following verifications we specify those representations and separate the individual tests from any subsequent argument requiring a four.

* **Alternating.** By [Alternating §1](Alternating.md#1-the-full-intersection), the outer group has order at most four and hence is abelian, including at degree six. Thus $h\in S$, and $J\le S$ by oddness and the same 2-power bound. By (1) there $J$ has order one or three.
* **Projective special linear.** The quotient of the automorphism group by projective linear maps is abelian by [Linear §1](Linear.md#1-the-automorphisms-used-here). The graph and field maps commute. Thus $h$ is linear. By the linear-involution tests of [§2](Linear.md#2-three-tests-at-individual-involutions), $J=1$ in characteristic two. In odd characteristic and dimension at least three, every $y\in J$ lies in the same cyclic projective torus. This consists of the ratios of the two block scalars for a split involution, or of the units of the same quadratic field modulo the ground-field scalars otherwise. In dimension two in odd characteristic put $D=J\cap\operatorname{PGL}_2(q)$. By [Linear §4](Linear.md#4-dimension-two) a projectivity centralizing $h$ preserves or negates a fixed traceless representative. In the former case it is in the cyclic torus of units modulo scalars. The sign homomorphism kills the odd group $D$. Thus $D$ is cyclic. The quotient $J/D$ injects into the cyclic field group, equivariantly for conjugation by $C$, so it is centralized by $C$. Apply the preceding lifting argument.
* **Unitary.** The field quotient is cyclic by [Unitary §§1–3](Unitary.md#3-recovering-the-coordinates-including-the-small-fields), so $h$ is projectively linear. Apply [§4](Unitary.md#4-a-linear-member-of-the-four) through the conclusion on the two scalars. The even-characteristic case gives $J=1$. In odd characteristic the two eigenspaces of $h$ are fixed and the ratio of their two scalars embeds $J$ into the multiplicative field group. This applies also to the two totally isotropic dual blocks.
* **Symplectic.** By [Symplectic §1](Symplectic.md#1-how-much-of-the-automorphism-group-is-needed), projective semilinear similitudes have index at most two, including the possible exchange of root lengths in characteristic two. Hence $h$ is one. If its field part is nontrivial, or the characteristic is two, [§2](Symplectic.md#2-two-odd-core-tests) gives $J=1$. Here the odd $y$ also preserves root lengths. Otherwise [§3](Symplectic.md#3-the-linear-test-in-odd-characteristic) gives $J=1$ or embeds it in the units of the quadratic algebra generated by a representative of $h$, modulo scalars. These are cyclic whether the algebra is a product or a field.
* **Orthogonal.** Use the model identifications of [Symplectic §5](Symplectic.md#5-matching-the-indexed-classical-models) for the overlapping rows. By [OrthogonalGeometry](OrthogonalGeometry.md), $h$ acts by a semilinear similitude in all remaining rows. In the split eight-space, its permutation of the three families belongs to the derived subgroup of $S_3$ and has order dividing two, hence is trivial. The individual tests of [Orthogonal §§1–5](Orthogonal.md#1-centralizer-tests) now apply. More precisely (1) there is (T3), including the normal 2-subgroup and homomorphism consequences obtained there. A field change of $h$ gives $J=1$ by §2. Otherwise the linear test in characteristic two gives $J=1$ by §3. For an odd-characteristic linear $h$, §4 excludes a three-cycle by the odd $y$ using only (T3) and $yh=hy$, without assuming $y$ fixes any other involution. The list in §5 leaves a subgroup of the quadratic projective units, or the rotations of the uniquely specified plane eigenspace of $h$. Rotations are cyclic by the reciprocal-scalar or norm-one description in §4. The cases are fixed by the adjoint type, square and block sizes of a representative of $h$.
* **The two tests (T1).** The outer projection kills $h$ by its commutator condition and kills $J$ by oddness. Thus $J\le O(C_S(h))=1$.

This proves T. All operations are bounded subgroup and quotient tests and the same individual calculations as in the linked proofs.

## 3. Why a stronger shortcut would fail

One cannot in general replace the conclusion by nilpotence of $J$, even in 2-rank two. Use
$$
    S=\operatorname{PSL}_2(27),\qquad
    X=S\rtimes\langle\sigma\rangle,\quad \sigma(x)=x^3
$$
on field coefficients. Let $h$ be represented by multiplication by $i$ with $i^2=-1$ in the basis $1,i$ of $\mathbf F_{27^2}$ over $\mathbf F_{27}$. This representative has entries in the prime field. The proof in [Fixed F4a](../transfer/Fixed.md#f4-a-uniform-bound-from-an-involution) gives simplicity, perfectness and a centralizer in $S$ of order 28 consisting of the torus of order fourteen extended by an inversion. In particular $h\in X'$ and a Sylow 2-subgroup of $X$ has order four and is elementary abelian.

The subgroup $D$ of order seven in the torus is normalized by $\sigma$. On a norm-one multiplier $a+bi$ the action is $a^3+b^3i=(a+bi)^{-3}$, since conjugation $i\mapsto-i$ inverts that multiplier. The action on $D$ has order three. The induced action on $C_S(h)/D$ of order four fixes the nonidentity element $hD$, hence is trivial. Thus $D\rtimes\langle\sigma\rangle$ is normal in $C_X(h)$ with 2-power index, so it is the odd core. It is not nilpotent by the nontrivial action. The commutator and cyclic-kernel tests above still apply.
