# Calculations on possible smaller semidihedral models

This note records model facts for the comparison in [sd-cover.md](sd-cover.md). It is independent of the classification of the ambient group and uses the arithmetic framework of [v2 §27](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex).

## 1. Involution centralizers

Let $Q$ be $\operatorname{PSL}_3(t)$ for odd $t\equiv3\bmod4$, or $\operatorname{PSU}_3(t)$ for odd $t\equiv1\bmod4$. Put $\delta=1$ or $-1$ respectively and $d=(3,t-\delta)$. Write $J=C_Q(i)$ for any involution $i$. Then
$$
 |Q|=\frac{t^3(t^3-\delta)(t^2-1)}d,\qquad
 |J|=\frac{(t-\delta)t(t^2-1)}d,\qquad
 [Q:J]=t^2(t^2+\delta t+1).
\tag{1}
$$
The odd core of $J$ is central of order $(t-\delta)/(2d)$, and the quotient by this core has order $2t(t^2-1)$. Modulo its center of order two the latter group is $\operatorname{PGL}_2(t)$.

Here is a verification. The projective kernel on the special matrices consists of the scalars of cube one, with norm one also required in the unitary case. Its order is $d$. There is a unique involution over each projective involution, by changing the lift by a scalar to correct its square in the odd kernel. Its two eigenspaces have dimensions two for $-1$ and one for $1$ by the determinant, and they are orthogonal nondegenerate summands in the unitary case. Thus its centralizer upstairs is given by the whole linear or unitary group on the plane, acting by inverse determinant on the line. Projective commuting preserves this involution lift by uniqueness.

The linear counts follow by counting independent columns. For the unitary counts one may diagonalize each nondegenerate Hermitian form by successively choosing a vector of nonzero norm and scaling it by surjectivity of the field norm. If every norm vanished, testing $u+a v$ for all field scalars would force all pairings zero by the nonzero trace map. In an orthonormal basis, the number of unit vectors in dimension $j$ is $t^{j-1}(t^j-(-1)^j)$. Indeed writing $b_j$ for the count, the norm fibers of sizes one and $t+1$ give $b_j=(t+1)t^{2j-2}-t b_{j-1}$ with $b_1=t+1$. Count orthonormal bases by successive orthogonal complements, and divide by the determinant group of size $t+1$ for the special unitary group. Surjectivity follows from diagonal matrices. This proves (1).

The linear group on the plane modulo its scalars gives $\operatorname{PGL}_2(t)$. For the unitary assertion use the Hermitian Gram matrix
$c\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$ with $c\ne0$ of trace zero. A matrix $A$ preserving it satisfies
$\overline A=(\det A)^{-1} A$ by comparing with the alternating identity $A^{\mathsf T} J_0 A=(\det A)J_0$ for the alternating matrix $J_0$. The bar is the $t$-power map. Scaling $A$ by a scalar $b$ with $\bar b/b=\det A$ makes it rational over $\mathbf F_t$, by cyclicity and norm one of the determinant. Conversely a rational invertible matrix can be scaled to a unitary one by using a norm preimage of the inverse determinant. This proves the projective assertion and also identifies the determinant-one subgroup with $\operatorname{SL}_2(t)$.

The resulting $\operatorname{PGL}_2(t)$ has trivial odd core and trivial center. At $t=3$ this is $S_4$. For $t\ge5$, $\operatorname{PSL}_2(t)$ is simple and perfect. Indeed diagonal conjugation scales the shear parameter by a square distinct from one, giving all shears as commutators, and elementary shears generate. The projective action is faithful and doubly transitive by translations in a point stabilizer. Any nonidentity normal subgroup is therefore transitive, since its orbits are blocks. In the quotient by it, all conjugate translation groups have the same image by transitivity and normality in the point stabilizer. They generate, so the quotient is abelian and hence trivial. The centralizer of this simple subgroup in the permutation action is trivial since a point stabilizer fixes just that point. These facts give the asserted core and center properties.

The scalar subgroup in $J$ has order $(t-\delta)/d$, twice an odd number. Its odd part is therefore the entire odd core by the preceding paragraph. Modulo this odd part the remaining center has order two with projective quotient as claimed. All involutions above are conjugate in $Q$ by adapted bases, correcting the determinant on one summand of the target to use a special matrix.

For the other possible model, native $M_{11}$, the centralizer of the generating involution has order 48. One bounded verification starts with the identity permutation of $0,\dots,10$ and closes by right multiplication by
$$
      (1\ 9)(3\ 10)(4\ 6)(7\ 8),\qquad
      (0\ 3\ 2\ 7)(1\ 4\ 5\ 8).
$$
This gives 7920 permutations, 48 commuting with the first generator. For an exact replay see [sd-check.mjs](sd-check.mjs). The generators are those of the native group in [B3](../../B3/B3.md). Where this count is used, conjugacy of all involutions in the quotient has already been proved.

## 2. A projective degree bound for the unitary sign

Suppose $Q=\operatorname{PSU}_3(t)$ is simple, $t=p^f\ge5$ odd. Any nontrivial projective representation of $Q$ in characteristic zero has degree at least $2(t-1)$. This small bound suffices here.

Use the Hermitian form with antidiagonal matrix of ones. Upper unitriangular matrices in the special group have the form
$$
     u(a,b)=
       \begin{pmatrix}1&a&b\\0&1&-\overline a\\0&0&1\end{pmatrix},
         \qquad b+\overline b=-a\overline a .
$$
They give a subgroup $U$ of the projective group without a scalar kernel. Its center $D$ is given by $a=0$, additive of order $t$, and $[U,U]=D$ since the commutator parameter spans all trace-zero scalars already by fixing one first parameter at one. The quotient $U/D$ is the additive group of $\mathbf F_{t^2}$.

The diagonal matrices
$$
       \operatorname{diag}(s,\bar s/s,1/\bar s)
                    \qquad(s\in\mathbf F_{t^2}^{\times})
$$
act on $U/D$ by $s^2/\bar s$ and on $D$ by the norm $s\bar s$. These are written for conjugation by the matrix on the left. In particular the norm-one subgroup acts trivially on $D$ and some member acts by a scalar distinct from one on $U/D$, since $t+1>3$.

Choose arbitrary invertible matrix lifts of the projective representation. The commutator of lifts of members of $U$ and $D$ is scalar, independent of these choices. Hence it is multiplicative in both entries, factors in the first argument through $U/D$, and is invariant under the displayed torus. The indicated norm-one element forces this pairing trivial since its multiplier minus one maps $U/D$ onto itself. All lifts of $D$ therefore commute with the lifts of $U$. By rescaling lifts of an elementary abelian basis of $D$ to have $p$-th power one, we may represent $D$ by an ordinary commuting group of matrices.

The diagonal torus permutes the simultaneous weight spaces for $D$. Its action on all possible weights is affine, with linear part induced by multiplication by norms. Indeed conjugation carries each chosen lift into the lift of its conjugate times a scalar character of $D$. The torus has order prime to $p$, so this affine action has a fixed origin by averaging its orbit on the additive weight space over $\mathbf F_p$. Relative to that origin the torus acts transitively on the $t-1$ nonzero weights. For example a nonidentity multiplier fixes no nonzero additive character since its difference from one is invertible. These weights have equal multiplicities, and occur since simplicity makes the projective representation injective, so $D$ is not represented by scalars alone.

If those multiplicities were one, every one of these lines would be preserved by the lifts of $U$. Their commutators would be the identity on every such line. Since $D=[U,U]$, its chosen lifts would then have the same scalar values on all these lines, contrary to their distinct weights. This proves the bound.

## 3. Vanishing over a normal kernel

Let $M$ have a normal subgroup $B$ with $M/B=Q$ as in §2. Suppose a nonzero ordinary character $\chi$ of $M$ vanishes on a full coset $gB$. Then
$$
                              \chi(1)\ge2(t-1).
\tag{2}
$$
Indeed otherwise the permutation on the isotypic spaces of the restriction to $B$ is trivial. It factors through $Q$, and any nontrivial such permutation representation would give a nontrivial projective representation of degree at most $\chi(1)$. Thus each isotypic space is invariant. On it write the $B$-action as $\rho\otimes 1_W$ for an irreducible $\rho$. A group element acts by a tensor product of an intertwiner on $\rho$ and a matrix on $W$, by uniqueness of the intertwiner up to scalar. The latter matrices give a projective representation factoring through $Q$, necessarily trivial by §2. Therefore the action of $g$ on that space is $A_\rho\otimes1_W$ for an invertible matrix $A_\rho$. Vanishing on $gB$ says
$$
            \sum_\rho (\dim W_\rho)
                      \operatorname{tr}(A_\rho \rho(b))=0
                      \qquad(b\in B).
$$
The matrix coefficients of inequivalent irreducibles are linearly independent by the ordinary averaging calculation on intertwining maps. Explicitly multiply by each entry of $\rho_0(b^{-1})$ and average over $B$ to isolate a corresponding matrix entry of $A_{\rho_0}$ multiplied by $\dim W_{\rho_0}/\dim\rho_0$. This forces every such matrix zero, a contradiction.

Only finitely many ordinary modules are used, chosen simultaneously as in v2 §27 with all needed subgroups and quotients. For §2 one can adjoin the needed scalar $p$-th roots by monic extensions and reduction by a maximal proper ideal in a finite-dimensional rational algebra, as in the same section. There are at most $|G|$ such roots of degree at most $|G|$ each and the subsequent simultaneous weight spaces use finite linear algebra. All counts in §1 use a field of size at most $|G|^2$ when applied to a simple section of $G$, and the displayed finite permutation computation has bound $11!$.
