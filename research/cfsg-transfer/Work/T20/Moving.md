# Preserving movement of the Sylow center in the descent

This strengthens [Theorem K](Kernel.md). Keep $Z=\Omega_1 Z(T)$ and $V_X=\langle Z^X\rangle$ with $X=\langle T,L\rangle$ as in [A §1](Normalizer.md#1-terminology-and-elementary-tests).

**Theorem D.** Suppose $[Z,L]\ne1$. In the noncentral radical case of K, the smaller witness $K$ constructed in [K §4](Kernel.md#4-reducing-a-noncentral-radical) satisfies
$$
                       [Z,K]\ne1 .
$$
In particular, for each simple radical quotient appearing in a local c-component moving $Z$, there is such a component for the same $T$ and simple radical quotient for which the first or quasisimple alternative of K holds. Its $X$ is reduced and the kernel bound (C1) in [Components](Components.md) holds on the actual $V_X$.

The proof uses two small representations. We include the arguments for them, including the case of a group of order $120$ acting on a module of odd prime dimension in characteristic two.

## 1. The odd radical on the actual module

In the exceptional case use the notation of K with $D=L/O_2(L)$, $R=\operatorname{rad}(D)$, $A=O_{2'}(D)$, $U$ the $T$-invariant Sylow 2-subgroup of $R$ and $K_0$ the image of $K$ in $D$. Recall
$$
 R=AU,\quad U\text{ elementary abelian},\quad
 R/A\le Z(D/A),\quad [K_0,U]=1,\quad D=K_0R .
$$
Thus $D=AK_0$ by perfectness modulo $A$. Also $K_0$ is perfect and is normalized by $T$.

In fact $A=F(R)$. For the proof put $F=F(R)=\prod_p P_p$ with $P_p=O_p(R)$. By [K §3](Kernel.md#3-the-radical-in-d) the action of $A$ on each $P_p$ has $p$-group image and the common kernel is $Z(F)$. Indeed $A$ is the common kernel of the nontrivial plane actions there. Hence $A/F$ is a quotient of a subgroup of a product of $p$-groups for distinct primes, with normal Sylow subgroups. To see the latter property directly for the subgroup, take powers that are one modulo the order of a selected factor and zero modulo the other orders to separate the coordinates. For a Sylow $p$-subgroup $P$ in $A$, $FP$ is then normal in $A$. Since $P$ contains $P_p$ and centralizes the $P_q$ at other primes, $P$ is the unique Sylow $p$-subgroup in $FP$. Thus $P$ is normal in $A$, hence characteristic as its unique Sylow subgroup. This gives $P\le P_p$ by normality in $R$, proving the claim.

Use bars for the action of $D$ on $V_X$, which is defined since $V_X\le\Omega_1Z(O_2(X))$ and $O_2(L)\le O_2(X)$. The actions on this space are normalized by the indicated action of $T$. We have
$$
                             C_{V_X}(T)=Z.
 \tag{D1}
$$
If $\overline K_0$ centralizes $\overline A$, it is normal in $\overline D$ with solvable quotient by the product above. Then $\overline D=\overline K_0$ by perfectness, proving Theorem D in this case. Otherwise $\overline K_0$ moves some $\overline P_p$.

Choose $P_0$ of least order among **characteristic subgroups of this $\overline P_p$** on which $\overline K_0$ acts nontrivially. It is invariant under $T$ and $\overline D$. The group $\overline D$ centralizes every proper characteristic subgroup of $P_0$, since the action there kills $\overline K_0$ and thus has solvable perfect image. We record two bounds that remain valid even if $\overline P_p$ is merely a section. Every elementary abelian section has dimension at most three by [K §2](Kernel.md#2-input-and-two-bounds). For a $D$-invariant elementary abelian quotient of $P_0$ the action cannot be irreducible of dimension three. Indeed take the preimage of $P_0$ in $P_p$. A three-dimensional quotient of the specified kind is already the entire Frattini quotient of this preimage by the sectional bound, so (K1) applies to the actual $D$-invariant subgroup in $D$.

## 2. A plane or a group of order $p^3$

We show that $P_0$ contains a subgroup $Y$ normalized by $T$ and $\overline K_0$ of one of the following forms.

1. An elementary abelian plane on which $\overline K_0$ induces a nontrivial perfect group $H\le\mathrm{SL}_2(p)$.
2. A nonabelian group of order $p^3$ and exponent $p$. The group $\overline K_0$ fixes $Z(Y)=Y'$ pointwise and induces such an $H$ on $Y/Z(Y)$. On $Y$ an involutory automorphism $\iota$ acting by $-I$ modulo $Z(Y)$ and fixing $Z(Y)$ pointwise commutes with both the $T$-action and the $\overline K_0$-action.

If $P_0$ is abelian it is elementary abelian. Otherwise its elements killed by $p$ form a proper characteristic subgroup, fixed pointwise by $\overline D$. Then $\overline D$ fixes each successive layer of the filtration by elements killed by $p^i$ via the power maps into that subgroup. The resulting automorphism group is a $p$-group by taking successive displacement maps, contradicting perfectness and nontriviality.

If $P_0$ is nonabelian then $\Phi(P_0)\le Z(P_0)$. Indeed $\overline D$ centralizes $\Phi(P_0)$, so it acts trivially on $P_0/C_{P_0}(\Phi(P_0))$ by conjugation on $\Phi(P_0)$. If that centralizer were proper it too would be fixed pointwise. An automorphism acting trivially on a normal subgroup and its quotient gives an abelian action in this situation. More explicitly, each displacement in the subgroup centralizes it, by comparing conjugation on it before and after the automorphism. The displacements thus lie in its center and multiply pointwise for compositions. This contradicts perfectness. We now have class two. Elements killed by $p$ form a subgroup by the class-two power identities at odd $p$. If it were proper the same centralizer argument would put it in $Z(P_0)$. Then
$$
     P_0/Z(P_0)\longrightarrow Z(P_0)/Z(P_0)^p,\qquad
                 gZ(P_0)\longmapsto g^p Z(P_0)^p
$$
would be an equivariant injection. Indeed $P_0^p$ is central, the commutators have exponent dividing $p$ by $[g,h]^p=[g^p,h]$, and a central adjustment kills the power of an element in the kernel. The injection would force trivial action on $P_0/Z(P_0)$ and then on $P_0$ by perfectness again. This proves exponent $p$.

Let $B$ be $P_0$ in the abelian case and $P_0/Z(P_0)$ otherwise. The action of $D$ on $B$ is nontrivial by the preceding proof. By §1 and perfectness a composition series of $B$ has just one nontrivial constituent, a plane. On it $D$ induces $H$ as in (K2). The determinant is one and the center is $\{I,-I\}$. The preimage of this center is $R$ by the same argument as in K, since the kernel is a proper normal subgroup of $D$, hence solvable. Thus $U$ induces the two scalars, and $K_0$ induces all of $H$ since $A$ acts trivially on the plane and $D=AK_0$.

The commuting involutions of $U$ diagonalize simultaneously on $B$. Consequently $B_1=[B,U]$ is two-dimensional and $B=B_1\oplus C_B(U)$, with $U$ inducing the two scalars on $B_1$. Indeed a simultaneous eigenspace of nontrivial sign can only occur on the plane in the composition series. Both summands are invariant under $T$ by normalization of $U$ and under $K_0$ by commutation. The plane $B_1$ affords the stated action of $H$, since its projection to the one nontrivial constituent is an isomorphism by the signs. In the abelian case take $Y=B_1$.

In the nonabelian case the commutator pairing on $B$ has values in the central subgroup fixed by $D$. Thus $B_1$ pairs trivially with $C_B(U)$ by the opposite signs. Since $\dim C_B(U)\le1$, this latter space pairs trivially with itself too, so vanishes by the definition of $B$. The commutator image is now a line, since it is the nonzero image of the exterior square of a plane. Take $Y=[P_0,\overline U]$. It maps onto $B$, so $Y'=P_0'$. Its image modulo $P_0'$ has dimension two by the same sign decomposition, since $Z(P_0)$ is fixed. Hence $Y$ has order $p^3$ and $Z(Y)=Y'$ since the pairing is nondegenerate. All elements of $U$ acting by $-I$ on $B$ induce the same automorphism $\iota$ on $Y$. Indeed an element acting trivially on both center and quotient has a central displacement of $p$-power order, impossible for a nonidentity involutory action. Normalization by $T$ and commutation with $K_0$ prove the last assertions of case 2.

## 3. The small linear groups needed

Let $1\ne H\le\mathrm{SL}_2(p)$ be perfect, $p$ odd. Then $p\ge5$, since $\mathrm{SL}_2(3)$ has solvable projective image on four points and scalar kernel. If $p\mid |H|$, then $H=\mathrm{SL}_2(p)$. A subgroup of order $p$ is the whole group of determinant-one shears with a specified fixed line, by the Jordan form over the prime field. Some conjugate has a different line since $H$ cannot be triangular. Upper and lower shears generate by elimination after choosing these two lines as axes.

If $p\nmid |H|$, we prove
$$
         |H|=120,\qquad H/\{I,-I\}\simeq A_5,\qquad
         N_{\mathrm{SL}_2(p)}(H)=H,\qquad p\ge11 .
 \tag{D2}
$$
The two scalars lie in $H$ by (K2). For a nontrivial projective group $J\le\mathrm{PGL}_2(p)$ of order prime to $p$, count pairs of a nonidentity element and a fixed projective point over the quadratic field. Each such element fixes exactly two points by diagonalization. Every point stabilizer there is cyclic since it lies in the affine group and has trivial intersection with translations. With $e_i>1$ the stabilizer orders on the orbits with nontrivial stabilizers this gives
$$
                  \sum_i (1-1/e_i)=2-2/|J|.
$$
There are two or three terms. With two, both stabilizers are the whole group. With three, in increasing order they are $(2,2,n)$ with $|J|=2n$, or $(2,3,n)$ for $n=3,4,5$ with $|J|=12,24,60$ respectively, by summing the reciprocals. In the first case a cyclic subgroup has index two. A perfect group of order $12$ or $24$ is impossible by its action on the one or four Sylow threes. Its image in $S_4$ is trivial and the normal Sylow three would have a 2-group quotient.

Apply this to the projective image of $H$. It has order $60$ with the triple $(2,3,5)$. There are fifteen involutions, counted on the single orbit of thirty points with stabilizer of order two. They are conjugate and have centralizers of order four. Every Sylow 2-subgroup is a four, since no point stabilizer admits an element of order four, so each involution is in exactly one such subgroup. Thus there are five Sylow 2-subgroups and the permutation image is perfect and transitive in $A_5$. It equals $A_5$. Indeed $A_5$ is simple by its class sizes $1,15,20,12,12$ from the cycle types and centralizers, as no proper union containing the identity and another class has size dividing $60$. Thus no proper subgroup has index two, three or four by the coset action, and a proper transitive subgroup on five letters would have order five or ten by divisibility, impossible by perfectness. This proves the first two assertions of (D2). Since $120$ divides $p^2-1$ by the order of $\mathrm{SL}_2(p)$ and the prime-to-$p$ hypothesis, we have $p\ge11$.

A $p$-element in the normalizer would act trivially on the five Sylow 2-subgroups of the projective image. By faithfulness of the preceding permutation action it would centralize that image and thus $H$ itself by the central commutator argument. This is impossible for a nonidentity $p$-element since the centralizer of $H$ is scalar by (K2). Thus the projective normalizer arising in $\mathrm{SL}_2(p)$ also has order prime to $p$. The same orbit calculation bounds its order by sixty since it contains $A_5$ and cannot be cyclic or have a cyclic subgroup of index two. This finishes (D2).

## 4. The binary module for $Y$ of order $p^3$

We now prove the representation assertion needed for case 2 of §2. Work over a finite field $k$ of characteristic two with a primitive $p$th root $\zeta$. Choose the generator of the center of $Y$ so its prescribed nontrivial eigenvalue is $\zeta$. In coordinates $Y$ has the law
$$
 (a,b,c)(a',b',c')=(a+a',b+b',c+c'+(ba'-ab')/2)
                   \quad(a,b,c\in\mathbb F_p).
$$
Indeed choose two generators modulo the center with commutator of the required sign, adjusting by central factors so $\iota$ inverts each. The adjustment solves a square equation in the center, which has odd order. The section of the first two coordinates obtained from the ordered product of the generators to the powers $a,b$ with central correction $ab/2$ gives the formula, taking the commutator of the second generator with the first equal to the central generator. Thus $\iota:(a,b,c)\mapsto(-a,-b,c)$. Automorphisms centralizing $\iota$ and fixing the center act by determinant-one matrices on $(a,b)$ with unchanged $c$. Indeed the determinant specifies the action on commutators, all these matrices give automorphisms, and any remaining central displacement is a linear function on the plane unchanged by negation, hence zero.

Define the space $W$ with basis $e_j$ for $j\in\mathbb F_p$, with the action
$$
              (a,b,c)e_j=\zeta^{c+bj+ab/2}e_{j+a}.
 \tag{D3}
$$
This gives the indicated product by substitution. Every module with the prescribed central action is $W\otimes M$ with $Y$ trivial on $M$. Indeed the eigenvalue-one space of $(0,1,0)$ gives $M$, and its translates by $(a,0,0)$ give all the eigenvalue spaces, since that operator is diagonalizable and translations shift the labels transitively. This proves also that the commutant on $W$ is scalar, and on $W\otimes M$ consists of maps $1\otimes m$.

For $h\in\mathrm{SL}_2(p)$ an intertwiner on $W$ inducing this automorphism of $Y$ exists by applying the preceding decomposition to the action twisted by $h$. It is unique up to a scalar. Write $I_0 e_j=e_{-j}$, inducing $\iota$. Every intertwiner commutes with $I_0$, since the scalar ambiguity in its conjugate of $I_0$ has square one. The space
$$
                    C_W(I_0)/(1+I_0)W
$$
is a line with generator the class of $e_0$. Normalize each intertwiner to act identically on this line. Products satisfy the same condition, so we obtain an actual representation $\rho$ of $\mathrm{SL}_2(p)$, with $\rho(-I)=I_0$.

**Lemma.** For either $H$ from §3 and $S_2\in{\rm Syl}_2(H)$,
$$
                         C_W(S_2)\ne C_W(H).
 \tag{D4}
$$

If $H=\mathrm{SL}_2(p)$ there is no nonzero $H$-fixed vector. The shear $(a,b)\mapsto(a,b+ta)$ acts by $e_j\mapsto\zeta^{tj^2/2}e_j$ by (D3) and normalization. The common fixed space is $\langle e_0\rangle$. The interchange $(a,b)\mapsto(-b,a)$ sends this line to the line of constant vectors, since it conjugates the pure $b$ group into the pure $a$ group. The lines are distinct. But $S_2$ has nonzero fixed vectors by orbit counting, proving (D4).

## 5. The group of order $120$

Assume (D2). The space $W_1=(1+I_0)W$ has dimension $(p-1)/2$ and is an $A_5$-module. Also $W/C_W(I_0)\simeq W_1$ and the intervening quotient $C_W(I_0)/W_1$ is a trivial line.

Under conjugation by $\rho(H)$ the space of endomorphisms of $W$ has a permuted basis given by the $p^2$ operators $(a,b,0)$ in (D3). Indeed for each shift $a$ the $p$ coefficient rows for $b$ are independent by the geometric sum on $\mathbb F_p$, and different shifts have disjoint support. Every nonidentity element of $H$ is semisimple of determinant one with no eigenvalue one in the plane. Thus it moves every nonzero label.

For $\ell=3,5$, take an element of order $\ell$ in $H$ and count its eigenvalue multiplicities $m_i$ on $W$ over a field also splitting $X^\ell-1$, indexed by the powers of a primitive $\ell$th root with $m_0$ at one. Its commuting endomorphism space has dimension
$$
             \sum_i m_i^2=1+(p^2-1)/\ell,\qquad \sum_i m_i=p .
$$
The first equality uses the permuted basis. Thus $\sum_i(m_i-p/\ell)^2=1-1/\ell$. The minimum over integer lists of the prescribed sum is $r(\ell-r)/\ell$ for $r=p\bmod\ell$, attained only with all entries differing by at most one. Indeed moving a unit from a larger to a smaller entry strictly reduces the sum whenever the gap is at least two. Since $r\ne0$, equality with the minimum is forced and $r=1$ or $\ell-1$. The unique exceptional entry is $m_0$, since the element is conjugate to its inverse. This follows in $A_5$ by the even permutations reversing a 3-cycle or a 5-cycle, and lifts by uniqueness of the odd-order lift across the two scalars. It follows that
$$
   m_0=\frac{p+(\ell-1)\epsilon_\ell}{\ell},\qquad
   \dim C_{W_1}(C_\ell)=\frac{m_0-1}{2},
   \qquad p\equiv\epsilon_\ell\bmod\ell,\quad\epsilon_\ell=\pm1 .
 \tag{D5}
$$
The second formula follows by taking fixed spaces of the odd cyclic group on the three layers above, using averaging. Scalar extension preserves all fixed dimensions.

For $p=11$ the dimension at $\ell=3$ is one, whereas $S_2$ acts on the five-dimensional $W_1$ through a four. The fixed space of that four has dimension at least two, since the kernel of the displacement of an involution has at least half the dimension and one can successively take fixed spaces for the two generators. Thus (D4) holds.

For $p>11$ formula (D5) gives
$$
                     \dim C_{W_1}(C_3)>\dim C_{W_1}(C_5)
$$
since $(p-2)/3>(p+4)/5$. We give the permutation-module comparison that turns this into (D4). On five letters let $R_4$ be the even-sum space over $k$ and let $k[\mathcal A]$ denote the permutation module of a set $\mathcal A$. Then
$$
       k[A_5/C_3]\simeq k[A_5/C_5]\oplus R_4\oplus R_4 .
 \tag{D6}
$$

In fact the left side has basis the twenty ordered pairs of distinct letters, since the stabilizer of such a pair is $C_3$. Regard its vectors as off-diagonal arrays. Two embeddings of $R_4$ are given by repeating a vector along rows or along columns. Taking row and column sums and projecting to $R_4$ along constants gives a retraction after interchanging the two factors. This follows from the four repetitions per row and the total sum zero. In the twelve-dimensional kernel take the directed edge sums of the twelve cycles in a single $A_5$-class of 5-cycles. Each gives constant row and column sums. These vectors are orthonormal for the coordinate dot product in characteristic two. Indeed a cycle with successive letters $0,1,2,3,4$ shares two directed edges with the one of successive letters $0,1,3,4,2$ in its class. Conjugating the latter by the five rotations of the former gives five distinct cycles, since a commuting cycle would be a power and could not share exactly two edges. Each edge occurs three times in the whole class by transitivity and the total count $12\cdot5$. Thus the five displayed intersections exhaust the $5(3-1)$ shared edges with other cycles, and self-intersection has odd size five. This proves independence. The class is the coset action on $A_5/C_5$ by the centralizer, proving (D6).

Maps from a coset module to $W_1$ correspond to vectors fixed by the subgroup, by taking the image of the base coset. Thus (D6) and the strict inequality imply a nonzero $A_5$-map $R_4\to W_1$. The module $R_4$ is irreducible over $k$. The four fixing the fifth letter is transitive on the other four and fixes just the line on their sum in $R_4$. Every nonzero submodule contains that line by the fixed-point count, and its translates span by pair sums. Consequently $W_1$ contains a nontrivial simple submodule with nonzero $S_2$-fixed vectors and no $H$-fixed vector. This proves (D4) also in this case.

## 6. Returning to $Z$

Assume for a contradiction that $K$ fixes $Z$. Extend scalars on $V_X$ to $k$ as in §4. The whole $T$-fixed space is still fixed by $K_0$, since solving the binary linear equations for fixed vectors commutes with extension and (D1) holds. In the next two arguments all actions are on this extended module.

In case 1 of §2 take a nontrivial $Y$-character occurring in the action. Such a character exists by simultaneous diagonalization and the fact that $Y$ is an actual nonidentity subgroup in the action. On the sum of the character spaces of its $T$-orbit there is a nonzero $T$-fixed vector. Its support is that entire orbit by transitivity. Since $K_0$ fixes the vector it preserves the orbit as a set. The $K_0$-orbits in this set have equal sizes since $T$ normalizes $K_0$. Their sizes must therefore be powers of two. But $H$ acting on nonzero dual vectors of the plane has orbit size $p^2-1$ when $H=\mathrm{SL}_2(p)$, and $120$ in (D2) by the absence of nonidentity fixed points. Both sizes are divisible by an odd prime for $p\ge5$. This is a contradiction.

In case 2 choose a nontrivial character $\lambda$ of $Z(Y)$ occurring in the action, and use (D3) for its space $W\otimes M$, where $M\ne0$. Let $T_\lambda$ be its stabilizer in $T$. This subgroup fixes the center pointwise, since $\lambda$ is faithful on it. Both $T_\lambda$ and $K_0$ thus act on $Y$ through $\mathrm{SL}_2(p)$ by §4. Since $T$ normalizes $K_0$, the image of $T_\lambda$ belongs to $H$ by §3. The image of $K_0$ is $H$ itself. Choose $S_2$ in (D4) containing the image of $T_\lambda$.

Each acting element $g$ of $\langle T_\lambda,K_0\rangle$ on this module has form
$$
                         \rho(h_g)\otimes m_g ,
$$
where $h_g$ acts on $Y$ and $m_g$ acts on $M$. Indeed removing the first operator leaves an element of the commutant in §4. The $m_g$ form a representation by the normalization of $\rho$. Take $0\ne m\in C_M(T_\lambda)$ and $w\in C_W(S_2)$ not fixed by $H$ using (D4). The vector $w\otimes m$ is fixed by $T_\lambda$. Summing its $T$-translates with one term per character in the orbit gives a $T$-fixed vector with this prescribed component. The group $K_0$ fixes each character of the center and by supposition fixes the sum. It must therefore fix $w\otimes m$. Each $\rho(h_g)$ for $g\in K_0$ must then preserve the line of $w$. This makes that line fixed pointwise by $H$ since $H$ is perfect, a contradiction.

This proves Theorem D. Strict descent as in K terminates and retains the simple quotient by the exhibited surjections in that theorem. Apply [C1](Components.md#1-the-actual-module) to the final component, which still moves $Z$.

## 7. Arithmetic scope and checks

In addition to [K §6](Kernel.md#6-transfer-and-checks), the finite operations here use the subgroup masks of the table of order $n$ and its quotient images. In particular we take a preimage before using (K1). In §3 the quadratic field can be constructed by the finite irreducible-polynomial test in K. For the fields in §§4–6, take a least-degree monic nonconstant divisor of $1+X+\cdots+X^{p-1}$ over the binary field. It is irreducible and any root in the corresponding residue field is a primitive $p$th root since $p$ is odd. To split the analogous polynomials at three and five, apply the same construction in successive extensions if needed. Their degrees multiply to at most $8(p-1)$ over the binary field. The largest field therefore needs at most $2^{8n}$ elements. All modules are given by bases, subspaces, images of finite group tables and linear systems. Matrices in the proof have dimensions bounded by $n^2+20$ over these fields, with finite list searches for all basis choices, intertwining maps and changes of basis. The orbit count uses the projective points over the quadratic field of order $p^2$ and subgroup masks. The integer comparisons in (D5) can be made by clearing denominators. The array calculation (D6) is proved by the directed-edge count and requires no computer computation. These loops and sums have the primitive recursive bounds of [I, Theorem 1.4](../../OddOrder/01-arithmetic.tex#L180).

The proof concerns selection and movement of a local c-component. It does not identify the ambient simple group. Neither a bound on an arbitrary modular representation degree nor a classification of finite linear groups or of their representations is an extra input.
