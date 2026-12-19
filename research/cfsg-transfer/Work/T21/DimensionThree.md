# The projective three-space calculation at three

Assume [Three](Three.md) and $F=\operatorname{PSL}_3(q)$ or $\operatorname{PSU}_3(q)$ with $q$ prime to three. Write $\epsilon=1,-1$ respectively. We prove these cases are impossible. This note concerns a natural module of dimension three. Use [Nine §2](Nine.md) for the models and orders, [Linear §1](../../HighRank/balance/Linear.md) and [Unitary §§1–3](../../HighRank/balance/Unitary.md) for the automorphism descriptions. In the unitary case use an orthonormal basis. Write $D_*$ for the full projective linear or projective unitary group in the automorphism group. The field and, in linear type, inverse-transpose labels modulo $D_*$ form an abelian group. The multiplier group for diagonal entries is cyclic of order $q-\epsilon$, by norm in unitary type.

## 1. A field direction is necessary

Even the full projective group $D_*$ has 3-rank at most two. If $q\equiv-\epsilon\bmod3$ a Sylow 3-subgroup is cyclic by [Nine §2](Nine.md), since the diagonal outer degree is prime to three. If $q\equiv\epsilon\bmod3$, put $3^a=(q-\epsilon)_3$, choose a primitive $3^a$-th root $\zeta$ in the diagonal multiplier group and take the projective diagonal group $B_*$ on its powers. Then
$$
 B_*=(\mathbb Z/3^a)^3/\langle(1,1,1)\rangle,\qquad
 B_*\langle s\rangle\in\operatorname{Syl}_3(D_*),
$$
where $s$ cyclically permutes the three coordinates. Indeed the order of $D_*$ equals the determinant-one order $q^3(q^2-1)(q^3-\epsilon)$ by determinant and projective scaling, whose 3-valuation is $2a+1$. The fixed group of $s$ on $B_*$ has order three. A tuple fixed modulo constants has successive differences all equal to a $c$ with $3c=0$, each such $c$ giving a unique class. Thus an elementary subgroup outside $B_*$ intersects it in rank at most one, proving the assertion.

Since $W$ has 3-rank three, $3$ divides the field degree $f$ of $q$ over its prime field. Indeed the field label at most doubles that degree, and its 3-part is cyclic. The coefficient case $q\equiv-\epsilon$ is excluded too, since a cyclic linear image and cyclic field part allow at most rank two.

Suppose $q=r^f$ for an odd $r\ge5$. The lift test of [Three §1](Three.md) gives $f\le1$. In linear type use the two entries in the top row of the upper unitriangular subgroup, giving rank $2f$ with differences covered by a diagonal multiplier. For example the diagonal $(t^{-2},t,t)$ gives multiplier $t^{-3}\ne1$ for a generator $t$ since $q-1\ge4$. In unitary type use the coordinates $r(v,z)$ of [Unitary §1](../../HighRank/balance/Unitary.md) on a hyperbolic pair and one norm-one vector. Take $v\in\mathbf F_q$, $z+\bar z=-v^2$. The parameters $(v,z+v^2/2)$ add by the product law and have rank $2f$. An element scaling the first hyperbolic vector by $t$, its partner by $t^{-1}$, fixes the norm-one coordinate and acts on these two parameters by $t^{-1},t^{-2}$. A generator has neither multiplier one, so the power obstruction in Three §1 vanishes. This proves the bound in both cases. Thus $q=2^f$, $3\mid f$ and
$$
                       a=1+v_3(f)\ge2 .
$$
For the valuation start with $q\equiv\epsilon\bmod3$ giving $\epsilon=(-1)^f$. Write $2^f-\epsilon$ up to sign as $(-2)^f-1$. A prime-to-three power keeps the valuation of $-2-1$ and cubing increases it by one by binomial expansion.

## 2. The maximizing Sylow group

The commutator with $-I$ in [Three](Three.md) puts $J$ inside $D_*$, using the abelian quotient by $D_*$. If $V_1\ne1$, its inverse image in the linear determinant-one group has a unique Sylow 2-subgroup mapping onto it, by centrality and oddness of the scalar kernel. This nontrivial 2-group has a nonzero proper fixed space on the three-dimensional natural module in characteristic two. The space is invariant under a linear lift of $J$ by its normalization of $V_1$. Take a Sylow 3-subgroup in its full inverse image so it maps onto $J$. This 3-group acts completely reducibly, and a nonabelian irreducible constituent would have dimension at least three by [Commutator §1](Commutator.md). The proper fixed space forces all constituents to have smaller dimension, contradicting the nonabelian quotient $J$.

Therefore $V_1=1$ and $T$ is Sylow in $W$ by [Three](Three.md). In particular every 3-subgroup of $W$ has elementary derived group of order at most nine by [Constrained (1)](Constrained.md).

The determinant modulo cubes gives $D_*/F$ cyclic of order three. We must have $W\cap D_*=F$. Otherwise $W$ contains $B_*\langle s\rangle$, whose derived group has order $3^{2a-1}\ge27$ by the fixed group calculation. In the remaining case put
$$
              B=B_*\cap F,\qquad S=B\langle s\rangle .
$$
Thus $B$ consists of those tuples whose sum is divisible by three, and $|B|=3^{2a-1}$. It contains the three fixed classes of $s$, represented by $(0,c,2c)$. Hence $|[B,s]|=3^{2a-2}$, forcing $a=2$. Now $B\simeq C_9\times C_3$, by taking the first two coordinates with the third zero and testing the sum. Moreover $v_3(f)=1$.

## 3. Removing a possible diagonal twist

Take the order-three field label $\phi$ acting by entrywise $q^{1/3}$-power in linear type and $q^{2/3}$-power in unitary type. It lifts into $W$ up to an element of $D_*$. Since $F\le W$, a lift can be taken of the form
$$
                    d\phi,\qquad d=\operatorname{diag}(\zeta^j,1,1)
                            \quad(j=0,1,2)
$$
in projective coordinates. Indeed these are the three determinant classes. The generated group $\langle S,d\phi\rangle$ is a 3-group. Both operations normalize $S$, since $\phi$ fixes $s$ and $[d,s]$ is in $B$, and $(d\phi)^3$ is in $B$ by the scalar power on the exponent tuples, congruent to one modulo three. If $j\ne0$, the difference of $d$ with its cycle translate has projective order nine, by the coordinate exponents $j,-j,0$. This is a commutator of $d\phi$ with $s$, impossible by §2. Thus $\phi\in W$.

We may now take $T=B\langle s,\phi\rangle$ by conjugacy, since this group has the full 3-part in $W$. It has order $3^5$, with
$$
                    A=T'=[B,s]=\Omega_1(B),\qquad
                    C_T(A)=B\langle\phi\rangle .
$$
For the first equality use $|[B,s]|=9$, the elementary derived group and $|B[3]|=9$. For the second note that $\phi$ acts on $B$ by a scalar congruent to one modulo three, and $|C_B(s)|=3$. In particular $B^3=C_B(s)=[A,s]$, since $B^3$ is characteristic of order three and $s$ acts nontrivially unipotently on the plane $A$.

By [Constrained §1](Constrained.md) the group $Z(O_3(Y))$ in $T$, using the identification from there, is cyclic of order nine and centralizes $J$. Its generator has the form $b\phi^i$ with $b\in B$ since it centralizes $A$. Choose an element of $J$ outside $C_T(A)$, of form $c s^j\phi^k$ with $c\in B$, $j\not\equiv0\bmod3$. Commutation modulo $B^3$ gives $[b,s^j]\in B^3$ since $\phi$ acts trivially in that quotient. But the inverse image of $B^3$ under this difference map has size nine and contains $A$ by the preceding identities. Thus $b\in A$. The element $b\phi^i$ has order dividing three, the final contradiction.

The argument uses the input direction on the projective matrix carriers, and elementary field orders, tuple differences and subgroup lifts on the bounded finite tables. The only variable valuations are obtained by successive integer powers or divisions up to those orders. Together with the cited point-recovery proofs these operations give the indicated uniform $I\Sigma_1$ implication.
