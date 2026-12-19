# The half $G_2$ row in odd characteristic

Use the seven-dimensional row of [FixedCells](FixedCells.md) with $q=3^{2a+1}$, $\theta=3^a$, $a\ge1$, and $F=\tau^{2a+1}$. In this row we prove the stronger individual assertion
$$
       O_{2'}(C_J(t))=1
       \quad\text{for } S\le J\le\operatorname{Aut}(S)
       \text{ and every involution } t\in J.                  \tag{18}
$$
Here $S=H'/Z(H')$ is the given simple input for $H=\mathbf G^F$. We use $s,l$ for the short and long simple roots.

## 1. The fixed torus involution

Let
$$
                     t=h_s(-1)h_l(-1) .
$$
It belongs to $T_0=\mathbf T^F$, has both simple characters $-1$ and is an involution. The full geometric group has trivial centre since the Cartan determinant is one. Every geometric involution is conjugate to $t$: first conjugate to the torus by [OddGeometry §1](OddGeometry.md), and then observe that the two simple reflections on sign lists modulo two connect all three nonzero lists. Thus the stabilizer in the Weyl group has order four, since the product of the two simple reflections has order six by the two Cartan rows, and the group is dihedral.

The positive roots trivial on $t$ are
$$
                     \alpha=s+l,\qquad \beta=3s+l .
$$
They are orthogonal, and neither sum nor difference is a root. Their two reflections generate the entire Weyl stabilizer of $t$. Hence the geometric centralizer is the connected subsystem group on them and $\mathbf T$, by the cell comparison of OddGeometry §2. It is $F$-invariant. The positive fixed unipotents there have parameters
$$
        X(z)=x_\alpha(z)x_\beta(c z^{3\theta}),\qquad
        z\in\mathbb F_q,                                      \tag{19}
$$
where $c=\pm1$ depends on the root signs. Indeed the short direction is carried to the long one with the indicated power and $F^2$ is the $q$-power. Negative parameters have the analogous form.

All involutions of $H$ are conjugate in $H$. If $g t g^{-1}$ is fixed, then $d=g^{-1}F(g)$ is in the connected centralizer. Solve $d=c_0^{-1} F(c_0)$ in that centralizer by the Lang lemma of v2. The conjugator $g c_0^{-1}$ is fixed. The power hypothesis of Lang here is the square $F^2=\operatorname{Fr}_q$.

By (6) of FixedCells, $H'$ contains $U_0$ and $T_0^2$ and $H=H' B_0$. Since $H'$ has a nonabelian simple quotient it has even order by I, so it contains an involution. All involutions are conjugate and $H'$ is normal, whence $t\in H'$. Now $|T_0|=q-1\equiv2\pmod4$, so $t$ and the squares generate $T_0$. Thus $H'=H$. A central element lies in $T_0$ by the opposite chamber calculation and has trivial value on both simple characters, by the first fixed coordinate. Hence $Z(H)=1$ and $S=H$.

## 2. Automorphisms on the two-point stabilizer

Write $U=U_0$ with filtration $U>U_2>U_3>1$ from FixedCells §3. All three layers have order $q$ and irreducible scalar action. We check the intrinsic subgroups used in the automorphism calculation.

The last layer is central by normality, the nonzero intersection with the centre of a 3-group, and torus irreducibility. We have $[U,U_2]\le U_3$ by projecting to the $s+l$ coordinate of the second layer, where no commutator with a nonsimple start contributes. The commutator has a nonzero $2s+l$ coordinate for suitable parameters, namely $\pm2uv$ from the $s$ parameter $u$ and the $s+l$ parameter $v$. This is the triple string coefficient calculated in [Crossing §3](Crossing.md) before reduction, with the same divided-string proof in the seven-space. To spell out the latter point, the adjoint operators for the rank-one action on derivatives are the brackets with $E_s,F_s$. Their string beginning at $E_l$ has four positions, the first interior vector is primitive by reflection in $l$, and its reflection in $s$ gives the other interior vector up to sign. The bracket at that step has coefficient two. All other contributions to this coordinate are excluded by the two simple degrees. Thus $[U,U_2]=U_3$ by irreducibility. The first-layer commutator computed at the end of FixedCells §3 projects nontrivially into $U_2/U_3$, so $U'=U_2$ and $[U,U']=U_3$.

Each automorphism of $S$ is inner times one stabilizing the base and opposite chamber, by the rank-one action. Such a stabilizer normalizes $T_0$ and $U$. On $U/U'$ the torus is all nonzero scalars, faithfully, by exponent $2-3\theta$ in (5) of FixedCells. Therefore the automorphism acts on this quotient by a scalar times a field power. These actions are realized by $T_0$ and entrywise field powers, the latter commuting with the given $F$ by its formula on the simple letters. Remove them. The remaining automorphism fixes $U/U'$ pointwise and centralizes $T_0$ by faithfulness.

The displacement into $U_2/U_3$ is now a homomorphism on $U$, since this is a central section in $U/U_3$. It factors through $U/U'$ and is torus equivariant. The scalar exponents $2-3\theta$ and $-1+3\theta$ have different gcds with $q-1$ (one and two), so this map vanishes. The remaining displacement into $U_3$ is likewise a homomorphism, and is zero too. Indeed $2-3\theta$ is not a power of three modulo $q-1$, whereas the third exponent is one. Its positive residue $q+1-3\theta$ exceeds $q/3$ and is less than $q-1$, excluding all $3^j$ with $0\le j<2a+1$. An intertwining bijection would normalize the full algebra of multiplication maps and hence identify the two exponents up to just such a field power. The automorphism consequently centralizes $U$. Since it fixes the opposite point and $U$ is regular on the other points than the base point, it acts trivially. The chamber action of the automorphisms is faithful as before.

We have proved that $\operatorname{Aut}(S)$ is generated by $S$ and the field powers. The latter induce a cyclic group of odd order dividing $2a+1$, so every involution lies in $S$ and is conjugate to $t$.

## 3. The odd-core calculation

Let $R=O_{2'}(C_J(t))$ and $N=R\cap S$. By OddGeometry §4 in the commuting two-node subsystem of §1, $N$ is toral and centralizes (19) and its opposite. Thus both $\alpha$ and $\beta$ are trivial on $N$. For the simple values $u,v$ of such a torus element we have $uv=u^3v=1$, implying $u^2=v^2=1$. The torus characters on the two simples determine the element by the Cartan determinant. Hence $N=1$, and $R$ centralizes $C_S(t)$.

An element of $R$ acts by a matrix conjugation times entrywise $3^e$-power. In (19) the two separate parameters have individual degrees at most two in the seven-space. The possible monomial exponents on $z$ are
$$
                i+3^{a+1}j,\qquad 0\le i,j\le2.
$$
They are distinct and $2+2\cdot3^{a+1}<q$ for $a\ge1$. The two single-digit exponents $1,3^{a+1}$ have nonzero coefficients, the corresponding root derivatives times nonzero constants. Multiplication of positive exponents modulo $q-1$ by $3^e$ cycles their ternary positions. Equality on the whole field forces this shift to preserve the pair of positions $\{0,a+1\}$, by polynomial independence exactly as in OddCoordinates §3. Such a shift is identity, since the cycle length $2a+1$ is odd. Thus the element acts on $S$ by an inner automorphism, and lies in $N=1$. This proves (18).

The smallest parameter here is $q=27$ and the largest tested monomial exponent there is 20. All rank-one parameters and displacements are finite operations over the specified fields. The geometric input is the explicit subsystem and the two bounded applications of the v2 torus and Lang results described in OddGeometry. Neither the automorphism group of a named Ree group nor a published involution centralizer calculation is an input.
