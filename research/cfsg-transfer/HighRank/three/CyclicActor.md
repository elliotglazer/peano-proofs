# Extracting the rank-three actor when the Sylow 2-subgroup is cyclic

Assume the hypotheses of [TwoPart](TwoPart.md), and write $D=H/O_{3'}(H)$. Suppose a Sylow 2-subgroup of $D$ is cyclic of order $m=2^a$. By that theorem $m\ge4$. Write $t$ for a generator and $s=t^{m/2}$ for its involution.

**Proposition.** There exists a $t$-invariant 3-subgroup $P$ of elementary rank three such that
$$
      [P,s]=P,\qquad C_P(s)\ne1.
$$
Every element of order three in $C_P(s)$ has no involutory inverter in $D$. The group $P$ is nonabelian.

## 1. The rank-two calculation

Suppose $L\ne1$ is a 3-group of elementary rank at most two, $t$ induces a 2-power automorphism with $t^m=1$, and $s$ inverts $L/\Phi(L)$. Then $L$ is abelian of rank two or extraspecial of order $27$ and exponent three.

Indeed $s$ is the square of a power of $t$, so $L/\Phi(L)$ is a vector space over $\mathbf F_3[X]/(X^2+1)$ by that power, and its ternary dimension is even. It is at most three by [B6, Lemma 2](../../B6/B6.md), hence exactly two. There is no invariant ternary line for $t$, and its order on the plane is $m$, necessarily four or eight by the order of the multiplicative group of $\mathbf F_9$.

If $\Omega_1 Z(L)$ has rank two then it contains every three of $L$, since another would give an elementary subgroup of rank three. Use the successive characteristic layers of elements killed by three from [Three, §3](Three.md). Each embeds equivariantly in the first by iterating the cube embeddings of [Intersections, §3](../../B7/Intersections.md). Intersecting and projecting this series on $L/\Phi(L)$ shows that its irreducible plane occurs in the first layer. Thus all nonzero layers are copies of this plane. If $L$ is nonabelian the commutator gives a surjection
$$
       \bigwedge^2(L/\Phi(L))\longrightarrow
                       L'/([L',L](L')^3)\ne0
$$
as in Three. This would give a one-dimensional section stable under $t$, impossible by the series. Hence $L$ is abelian in this case.

Otherwise $Z=Z(L)$ is cyclic and $L$ is nonabelian. The element $s$ centralizes $Z$, since a 2-element of its automorphism group has square one. Put $Y=\Omega_1 Z(L/Z)$. Each element $yZ$ of $Y$ determines the functional
$$
                  u\Phi(L)\longmapsto [y,u]\in Z[3].
$$
The values are central and killed by three since $y^3\in Z$. The map from $Y$ into the dual plane with this coefficient line is injective and equivariant. The dual plane is irreducible even after the sign twist on $Z[3]$, so $Y$ is the whole plane and $s$ inverts it. Each coset in $Y$ has an $s$-inverted representative, by taking $v^{-1}v^s$ for a representative of a suitable power of the coset. Its cube is both inverted and centralized by $s$, hence trivial. The preimage of $Y$ has class at most two with commutators killed by three, so its elements killed by three form a subgroup $F$. It is characteristic in $L$, has order $27$ and exponent three, and is nonabelian by rank. Thus $Z(F)=Z[3]$.

The action of $L$ on $F/Z(F)=Y$ is trivial by the definition of $Y$, so its action on $F$ is inner by the commutator pairing. Thus $L=F C_L(F)$. The centralizer is cyclic, since any further three outside $Z(F)$ commuting with $F$ would give rank at least three. Here one may use the rank-one argument in [B6, Lemma 2](../../B6/B6.md). The element $s$ centralizes this cyclic group. Thus $[L,s]\le F$, and inversion on the top gives $L=[L,s]=F$ by the Frattini test. This proves the calculation.

For later use, on an extraspecial $L$ the multiplier on $Z(L)$ is the determinant on $L/\Phi(L)$. It is $+1$ if $m=4$ and $-1$ if $m=8$, since the eigenvalues are $\lambda,\lambda^3$ for a primitive $m$th root $\lambda$.

## 2. The primes other than two and three

By [Dihedral, §3](Dihedral.md) one has $D=J\rtimes\langle t\rangle$ with $J$ odd, and
$$
                             J/J'J^3                                \tag{1}
$$
has no one-dimensional $t$-quotient. In particular $D$ is solvable by Odd Order and $R=O_3(D)$ is self-centralizing, since $O_{3'}(D)=1$. Its Sylow 3-subgroups have elementary rank three.

If $r\ne3$ is an odd prime dividing $|D|$, apply the moved-subgroup and action-kernel arguments of [TwoPart, §1](TwoPart.md). They use only self-centralization, the elementary rank bound and the action of a single element $\alpha$ of order $r$. They give either $r=13$, $D/R\le{\rm GL}_3(3)$ on $\Omega_1(R)$, or $r=5$, $D/R\le{\rm GSp}_4(3)$ on $U/Z(U)$ for a characteristic extraspecial subgroup $U$ of $R$ of order $3^5$ and exponent three. In both cases the indicated representation of $\alpha$ is irreducible. The normal odd subgroup $J/R$ of $D/R$ has trivial 3-core, and its order divides $3^j r$ for a suitable $j$ by the basis counts there. A minimal normal subgroup of $J/R$ is therefore its Sylow $r$-subgroup of order $r$. This is characteristic in $J/R$ and normal in $D/R$.

At thirteen, $t$ centralizes the image of $\alpha$, since the permitted exponents $1,3,9$ form an odd group. The centralizer is $\mathbf F_{27}^\times$, whose 2-part has order two, impossible. At five, $s$ cannot invert the image of $\alpha$. On each pair of mutually inverse eigenlines this would give determinant $-1$, so multiplier $-1$ by [TwoPart, §2](TwoPart.md), whereas $s$ is a square. Thus $s$ centralizes the image and acts by $-1$ in its field centralizer. Take $P=U$. Then $[P,s]=P$ by the Frattini test.

## 3. The two ranks cannot share a centre

It remains to take $J$ a 3-group. Put
$$
                  P=[J,s],\qquad B=C_J(s).
$$
The subgroup $P$ is normal in $J$, stable under $t$, nontrivial by self-centralization of $J$, and generated by the inverted differences $x^{-1}x^s$. Thus $[P,s]=P$ and $s$ inverts its Frattini quotient. Also $J=P B$ by odd fixed-point lifting. If $P$ has rank three, the construction is complete. Otherwise §1 applies to $P$ and $B\not\le P$.

If $P$ is abelian, $s$ inverts $P$ and $P\cap B=1$. On $\Omega_1(P)$ the action of $t$ is irreducible by the same square argument. The nonzero fixed space of $J$ is $t$-invariant, so $J$ centralizes this plane. Hence $B$ has rank at most one and is cyclic. The nontrivial cyclic quotient $J/P$ contradicts (1).

Suppose instead $P$ is extraspecial of order $27$. Now $Z=Z(P)=P\cap B$ has order three. The action of $J$ on the Frattini plane of $P$ is again trivial by the nonzero fixed space. Thus $B$ acts by inner automorphisms of $P$ commuting with $s$. Since $s$ inverts the inner automorphism group, $[P,B]=1$. Adjoining any noncentral three of $P$ to an elementary subgroup of $B$ gives $r_3(B)\le2$.

The nontrivial quotient $B/Z=J/P$ has no invariant one-dimensional quotient by (1), and the action of $t$ there has order dividing $m/2$. Thus $m=8$, since for $m=4$ all the irreducible factors would be one-dimensional. If $Z\not\le\Phi(B)$ then a maximal subgroup missing $Z$ splits $B$ as its direct product with $Z$. This subgroup has rank at most one, so $B/Z$ is cyclic, impossible. Therefore $B/\Phi(B)$ is the Frattini quotient of $B/Z$. The action of $t$ on $B$ has fourth power one, and its square inverts $B/\Phi(B)$ since neither linear character occurs.

Apply §1 to $B$, this time with order four. The abelian possibility is impossible because $t^2$ would invert $B$ while centralizing $Z$. If $B$ is extraspecial, $Z=Z(B)$ and the multiplier of $t$ on $Z$ is $+1$. But its multiplier on the same line as $Z(P)$ is $-1$ by order eight on the plane of $P$. This eliminates the final possibility of rank less than three.

## 4. The involution class

For the $P$ just constructed the ternary dimension of $P/\Phi(P)$ is even, by the square argument. An abelian 3-group of rank three has dimension three there. Thus $P$ is nonabelian. The involution $s$ has a nontrivial fixed point on $P$, since otherwise the map $x\mapsto x^{-1}x^s$ is bijective and every element is inverted, forcing commutativity. Choose a three $z\in C_P(s)$.

All involutions in $D$ are $J$-conjugates of $s$, so each preserves the $J$-class of $z$. This class omits $z^{-1}$ by oddness. In particular there is no involutory inverter, even though an element of order four or eight could invert $z$. An involution in $G$ inverting any lift of $z$ of order three would be in $H$ by strong embedding and have a nontrivial involution image in $D$, impossible.

The argument involves only finite subgroups, stabilizers, fixed-point lifting, the indicated field extensions and the finite inductions already specified in the references. In particular no bound on the exponent of a rank-three Sylow 3-subgroup is used.
