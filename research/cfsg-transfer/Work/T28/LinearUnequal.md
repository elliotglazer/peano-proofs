# Only unequal mixed scalings are needed

## U1. Improved linear criterion

Assume [P1](LinearLayer.md) with these changes.

* Allow $d=k+2\ge5$, excluding $(k,p)=(3,3)$.
* In (14) and (15) require the mixed tests only for $a,b\ne0$ with $a\ne b$ in $\mathbf F_p$.

Then the same indexed conclusion holds. The convention in [A1](LinearRoots.md) matters here. The endpoint generators $x,y$ both act by the **same** scalar $\lambda$ in their respective opposite charts. After an independent change of generator for one of the two lines, “unequal” must refer to the resulting multipliers, not the original exponents.

This proof does not first establish the omitted tests. We give the changes to P1–P7, F1–F9 and X1–X6 explicitly. The last part uses an equality case for commutative matrix algebras.

### U2. Torus generation

Use $z_1=y,z_d=x,z_i$ of A3. Permutations in $H$ permute the $z_i$ as indicated there. They therefore commute in pairs and all have order $p$. Their product induces trivial action on $H$ by A4. Since $p\nmid|C_G(H)|$ by the first paragraph of X2, this product is one. No other independent relation is possible by their scaling actions. Thus $B_0=\langle z_i:i\in S\rangle$ has rank $d-1$ and any proper subset of the coordinates gives independent generators. This is stated in the original table before proving that $C_G(H)=1$.

Call an element **selected** here if it is a nonidentity power of one $z_i$ or a product $z_i^a z_j^b$ on two distinct coordinates with $a,b$ nonzero and unequal. Use this condition also in any basis obtained by conjugation by an element of $H$. The one-coordinate powers and the unequal two-coordinate elements are transported from the original endpoints by permutations.

Let $F$ be the subgroup on at least three and fewer than $d$ coordinates of one such basis. If $F$ normalizes a $2$-group $P$, then

$$
                      P=\langle C_P(e): e\in F\text{ selected}\rangle .
                      \tag{18}
$$

On $P/(P^2[P,P])$, extend scalars to $\mathbf F_q$. The commuting linear actions of the generators diagonalize simultaneously, since their polynomials divide $X^p-1$ with $p$ distinct roots. Every character has a selected element in its kernel. If some coefficient is zero, use that coordinate. Otherwise some pair $c_i,c_j$ has $c_i\ne-c_j$, since three nonzero coefficients cannot be pairwise negatives at odd $p$. Use exponents $c_j,-c_i$. Thus the fixed spaces of the selected elements span. This descends to $\mathbf F_2$ by the equality of matrix ranks under field extension, applied to the fixed-space kernels and to the span of their bases. As in L2, fixed cosets lift by counting and the Frattini quotient suffices. This proves (18).

## U3. The actual components for unequal pairs

Run P2–P5 only for unequal pairs. They apply unchanged at $k=3,p\ge5$. For the endpoint normality the rank estimate is $2(d-2)-1>d-1$. For the moved-orbit argument $h=k-2-\delta=1$ at $k=3,p\ge5$, so $ph>k+1$. Thus (17) holds for unequal pairs. Conjugating transports this assertion and the odd commutator condition to every unequal pair of coordinates, with the subgroup on the complementary $k$ positions. There is no need for $B$ to be fixed by the transporting permutation, since the whole statement is transported.

For P6 use $V$ and $r$ as there, with the torus $F$ on **all** $d-2$ coordinates avoiding the two positions of $V$. It centralizes $V$ and normalizes $Q_r$. For every selected $e\in F$, the corresponding complementary matrix group contains $V$. In the one-coordinate case $C_{Q_r}(e)$ centralizes $V$ by the endpoint argument of P6, since $d-1\ge4$. For an unequal pair it at least normalizes $V$, also when $k=3$. Indeed its induced action on the projected component of (17) fixes the transvection and hence preserves its parameter group by (9) of X3. This last fact follows since linear and field transformations send scalar multiples of a matrix unit to scalar multiples of its transform, and the same holds for inverse transpose of a transvection. Lift the automorphism to $K$ as in P6 and apply the perfect-group observation of P2. The resulting action on $V$ agrees with the lift modulo $O=O_{2'}(R)$. In detail, for $c\in C_{Q_r}(e)$ and $v\in V$ there is $v'\in V$ with $v^c\in v'O$. But $c\in Q_r$ and $V$ normalizes $Q_r$, so $v'^{-1}v^c$ also lies in the $2$-group $V Q_r$. It is therefore trivial.

By (18), $Q_r$ normalizes $V$. The action of $F$ on $Q_r/C_{Q_r}(V)$ is trivial because $F$ centralizes $V$ pointwise. Each coset here has size a power of two and is $F$-invariant, so contains an $F$-fixed element by orbit counting. Thus

$$
                      Q_r=C_{Q_r}(F)\,C_{Q_r}(V).
$$

The first factor centralizes $V$ by the one-coordinate case. This proves P6 in the required range. P7 now makes the complementary group $K_{ij}$ an actual component at every unequal pair.

### U4. Odd centralizer containment

Use F8 for the selected elements. At $k=3,p\ge5$, if two different copies of $\mathrm{SL}_3(q)$ occurred as conjugate components in $C_G(e)$, they would commute, have centers of order prime to $p$, and their diagonal tori would give elementary rank four. The element $e$ centralizes both and has trivial intersection with the product of these tori, since the product of the two component centers has order prime to $p$. More explicitly, if a product of the two component elements centralizes both components, each factor is central in its own component. Including $e$ therefore gives rank five in the normalizer of a nontrivial upper unitriangular group, a contradiction. All the complementary components are thus normal in their corresponding centralizers in the extended range as well.

For clarity, the normalizer in the last paragraph of F8 also works when the smaller block has only three positions. The paired scalings $b_{ij}$ with parameters $\lambda,\lambda^{-1}$ are selected since $p$ is odd. The complementary $K_{ij}$ is normal in $C_G(b_{ij})$. In fact it is the **unique** component there of its isomorphism type by the same rank argument. Consequently an adjusted element preserving $\langle b_{ij}\rangle$ normalizes $K_{ij}$ even without a root in the overlap. Together the initial block $A$ and all $K_{ij}$ for pairs inside that block generate $H$. A root on two positions in $A$ is already in $A$, and a root involving at most one of them omits at least two of its positions. This proves $C_G(e)\le N$ for every selected $e$.

## U5. Fusion and the full transvection centralizer

Here and below the two tests of X1 are used in modified form. The first places a $2$-group in $N$ when it is normalized by a coordinate torus of rank at least three as in U2. The second gives $e^g\in N\Rightarrow g\in N$ for a selected element and its $N$-conjugates.

The first test follows from (18) and U4. Apply X2 with $F$ on $d-2$ coordinates avoiding $r$ in place of $E$. Since $p\nmid|C_G(H)|$, the Sylow subgroup of that centralizer can be taken $F$-invariant. The resulting local core is normalized by $F$, as is $Q_r$. Thus X2 gives $C_G(H)=1$. In F3 a conjugate root group normalized by $B_0$ is normalized by such an $F$, so $N_G(B_0)\le N$ still follows. F4–F6 now apply to each selected $e$, using precisely $C_G(e)\le N$. This proves the modified second test.

In X4 and L3–L5 keep the torus on the entire middle block of size $m=d-2\ge3$. It normalizes $Q$, $U$, $Z$, $N_C(U)$ and the kernels of the indicated actions whenever they arise. The first test applies to each of those kernels shown to be a $2$-group. In the zero-pairing case of L4 choose this torus in a basis adapted to $W$ as in that proof. In the nonzero-pairing case the two multipliers $\lambda,\lambda^{-1}$ are unequal, as are those of the final nonidentity element of $L_0\cap E$ used there. L5 uses just one varying entry to fix the chosen vector or covector. Thus all these proofs apply with the modified tests, and

$$
                           C_G(r)\le N
                           \tag{19}
$$

holds for every transvection of $H$ by conjugation.

## U6. The equality case for a commuting matrix space

Suppose $A$ is an elementary abelian $2$-subgroup of $\mathrm{PSL}_{2m}(q)$ of order $q^{m^2}$ with $m\ge3$. Then $A$ is the full group of shears $1+T$ on a fixed $m$-space $W$, with $T$ killing $W$ and having image in $W$.

Indeed the preimage in the special linear group has central kernel of odd order. A Sylow $2$-subgroup maps isomorphically to $A$ and the lift of each involution is unique among involutions. Write $\mathcal A$ for the $\mathbf F_q$-span of the lifted elements minus the identity. Its members commute and have square zero by characteristic two. Its dimension is at least $m^2$ by counting. Extend scalars temporarily to a finite field of size greater than $2m+1$. Write $M$ for the natural space, choose $v$ maximizing $a=\dim\mathcal A v$, and put $W=\mathcal A v$ and $\mathcal B=\{b\in\mathcal A:bv=0\}$. Here $v\notin W$, since no square-zero map sends $v$ to itself and $a>0$. The elements of $\mathcal B$ kill $W$ by commutation and send $M$ into $W$. For the latter assertion take $a_i\in\mathcal A$ giving a basis $a_i v$ of $W$. For any $w$ and $b\in\mathcal B$, all minors of size $a+1$ of the columns

$$
                  a_i(v+t w)\quad(1\le i\le a),\qquad b(v+t w)
$$

vanish for every $t$. As polynomials they vanish by the size of the extension field. The coefficient of $t$ gives the corresponding minor of the columns $a_i v,bw$, as $bv=0$. This proves the assertion. Therefore

$$
 m^2\le\dim\mathcal A=a+\dim\mathcal B
        \le a+a(2m-a-1)=a(2m-a)\le m^2 .
$$

We have $a=m$ and $\mathcal B$ consists of all maps $M/(W+\langle v\rangle)\to W$. Every element of $\mathcal A$ commutes with this full space of maps. It must preserve the common kernel and the span of the images, and must act by the same scalar on $M/(W+\langle v\rangle)$ and $W$. For the scalar assertion, commuting with every rank-one map forces each individual image line to be invariant and the scalar is then read on every input by the covectors. The scalar is zero by square-zero. Hence for $c\in\mathcal A$ the image is in $W+\langle v\rangle$ and $c$ kills $W$. If $cv\ne0$, applying $c^2=0$ shows its image is in $W$. The same holds for $cv=0$ by definition of $\mathcal B$. Thus $\mathcal A$ is the full space of shears after subtracting one. The space $W$ descends, since it is the sum of the images of the original spanning matrices after extension. Matrix ranks are unchanged by field extension. This yields the same description over $\mathbf F_q$, and counting gives every shear in $A$.

## U7. Fusion of transvections

Every involution in $N$ commutes with a selected element in a suitable conjugate basis, with one possible exception. In X5 an inner involution with a one-dimensional Jordan block centralizes the scaling on just that block. For a pure field action the proof there uses a single scaling or inverse multipliers. In the graph case the hyperbolic pair in X5 uses unequal multipliers unless $\sigma\ne1$ and $\lambda^\sigma=\lambda^{-1}$. In that case scaling any one line of an orthonormal basis by $\lambda$ preserves the Hermitian form. Thus the only remaining case is an inner involution whose Jordan blocks all have size two.

Suppose $r$ is a transvection and $s=r^g\in N$ for $g\notin N$. By (19) and the modified second test, $s$ must have the exceptional shape, as in X5. Thus $d=2m$ with $m\ge3$. In two blocks of size $m$ choose coordinates where

$$
 s=\begin{pmatrix}1&I\\0&1\end{pmatrix},
 \qquad
 A=\left\{\begin{pmatrix}1&D\\0&1\end{pmatrix}:D\in\operatorname{Mat}_m(q)\right\},
 \qquad
 L_1=\{\operatorname{diag}(P,P):P\in\mathrm{SL}_m(q)\},
$$

using projective images. Both $A$ and $L_1$ centralize $s$ and $L_1$ normalizes $A$, acting nontrivially. Hence their conjugates by $g^{-1}$ lie in $N$ by (19). The perfect group $L_1^{g^{-1}}$ lies in $H$ since $N/H$ is solvable. Each transvection $t\in A$ has $t^{g^{-1}}\in N$. If this last involution commuted with a selected element in a conjugate basis, (19) for $t$ and the modified second test would force $g\in N$. Hence all those images are exceptional and in particular lie in $H$. Rank-one matrices span the additive matrix group, so $A^{g^{-1}}\le H$.

Apply U6 to $A^{g^{-1}}$. Its associated space $W$ is intrinsic as the sum of the images after subtracting one on involution lifts. Thus $L_1^{g^{-1}}$ preserves $W$ and the quotient by $W$. In the shear description $r=s^{g^{-1}}$ corresponds to a rank-one map $M/W\to W$. Its image line and its kernel hyperplane are therefore preserved by the respective projective actions of $L_1^{g^{-1}}$. Each action is trivial. In fact a nontrivial image of this central quotient of $\mathrm{SL}_m(q)$ has order at least $|\mathrm{PSL}_m(q)|$ by A2. Each line or hyperplane stabilizer in $\mathrm{PGL}_m(q)$ has order

$$
       \frac{|\mathrm{PGL}_m(q)|}{(q^m-1)/(q-1)}
                 <|\mathrm{PSL}_m(q)|
$$

since the projective special linear index is at most $q-1$. Thus the action on the whole shear space is by scalar multipliers, the ratio of the two block scalars. This action is trivial by perfection. It contradicts the original nontrivial action of $L_1$ on $A$. The exception is eliminated.

We now have $r^g\in N\Rightarrow g\in N$. The last paragraph of X5 gives $N=G$ and $G=H$, and A6 gives the specified witness.

## U8. Arithmetic and interface

The modifications use tori of at most $d$ generators, ordinary fixed-space computations and subgroup masks as in P8. The extension in U6 can have degree $2m+2$ by F9. The determinant argument tests polynomials of degree at most $2m+1$, and the maximizing vector can be chosen by a scan in the indicated finite natural space. The proof and all witness constructions thus hold uniformly in $I\Sigma_1$.

For the reduced input, it is enough to prove $\bar K\le E(\bar Y)$ for unequal nonzero multipliers only, together with the chart, mark and coverage hypotheses of U1. No assertion about $O_{p'}(C_G(xy))$ or a component in this centralizer has been used. The exception $(k,p)=(3,3)$ is genuine in the **rank estimates** of this proof, without any assertion that the corresponding standard configuration exists.
