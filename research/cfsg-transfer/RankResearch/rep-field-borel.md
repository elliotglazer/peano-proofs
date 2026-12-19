# The split point stabilizer in the field-factor argument

This is the representation step for [the joint field-factor calculation](ws-field.md). We use the semidihedral and wreathed hypotheses of that calculation and isolate the precise input for this step. The conclusion is a dimension lower bound for certain isotypic spaces on restriction to the odd core. The proof uses both linear characters of odd groups and an auxiliary module over a finite field. In particular the linear characters in the proof need only be linear on a specified derived term of the odd core.

## 1. Input and bound

Let $E^\#=\{i,j,l\}$ with $l=ij$ be the three involutions of a four-group, permuted as $S_3$ by its normalizer. Use $H_i=C_G(i)$, $O_i=O_{2'}(H_i)$, $H_i^0/O_i=Y$ with $Y/Z=\mathrm{PGL}_2(q)$ as in [the centralizer calculation](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/centralizer.md). Here $q$ is odd, $Y$ has normal subgroup $L=\mathrm{SL}_2(q)$, $Y/L$ is cyclic of 2-power order, and $Z$ is its scalar center. Write $K=O_{2'}(C_G(E))$, $A_i=C_{O_i}(E)$ and $\gamma_i$ for the map onto the cyclic odd field group $\Gamma$ of order $g>1$. We use additive notation for the three field maps on $K$, identifying the field groups by transport. The maps are permuted by $N_G(E)$, as elements of $H_i$ act trivially on the abelian quotient at $i$. We also write $\gamma_i$ for the corresponding map on $H_i$. Thus
\[
        q=b_0^g\ge27,\qquad K/A_i=T_i\rtimes\Gamma,\quad |T_i|=k .
\]
In the following case the projective torus is **split**. The image of $j$ in $\mathrm{PGL}_2(q)$ acts as $x\mapsto-x$ on the projective line with its fixed points labelled $0,\infty$. The odd torus $T_i$ acts by multipliers. The full preimage in $H_i^0$ of the projective diagonal group is $O_i(C_G(E)\cap H_i^0)$. Indeed diagonal elements in the quotient plane model commute with the images of $E$, and lifting is possible by conjugating Sylow complements over the odd kernel. Equivalently one may use the two-coordinate diagonal description of the centralizer directly. The element $w_i$ in the normalizer of $E$ exchanging $j,l$ swaps the end points and inverts $T_i$. The group $C_G(E)/K$ is a 2-group. On its Sylow 2-subgroup all three field maps vanish.

We use the previously established obstruction to nonprincipal compatible odd linear characters of $H_i$, namely [the semidihedral version](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-twist.md) or [the wreathed version](wc-twist.md). This is used only in §3.

Let $n$ be the first derived-series position with $\gamma_j(C_{O_i^{(n)}}(E))=0$. Put
\[
 U_i=O_i^{(n)},\qquad A_i^*=C_{U_i}(E),\qquad
 R=A_i^*\cap A_j^*\cap A_l^* .
\]
The choices transport under $N_G(E)$, since the two other field maps are exchanged by $w_i$. Thus all $A_i^*$ are normal in $K$ and $R$ is normal in $N_G(E)$. Write $\pi_j$ for projection modulo $O_j$. By the preliminary calculation in the companion note we have the following data.

* There is a prime $\ell\ge7$ with $\operatorname{ord}_\ell(b_0)=g$. Each $\pi_j(A_i^*)$ for $i\ne j$ is a subgroup of $T_j$ of order $b$ divisible by $\ell$. In the combined projection of $A_i^*$ onto the two other tori the two full $\ell$-parts occur independently.
* Take a required character $\alpha$ of $A_i^*$, inflated from $\pi_j(A_i^*)$ and of order divisible by $\ell$. It corresponds to a $j$-invariant irreducible $\lambda$ of $U_i$ by the odd coset calculation, and in this step $\lambda$ is linear. Thus $\lambda|_{A_i^*}=\alpha$.
* Write $\Lambda=\lambda^{O_i}$, $N=|\Lambda|$ and $t=|\gamma_j(A_i)|$. We treat $N=t$. The $j$-fixed positions of $\Lambda$ are precisely the $A_i$-orbit of $\lambda$ and are $t$ in number, so $j$ fixes $\Lambda$ pointwise. The action of $A_i$ on those characters is given by its field map at $j$ on the labels. In fact the map to $T_j$ of the $j$-fixed group of $U_i$ is equivariant with that field action. It is faithful on a character with nontrivial $\ell$-part by the order of $b_0$ modulo $\ell$. We allow $t=N=1$.
* The stabilizer of $\Lambda$ in $H_i^0$, projected to $\mathrm{PGL}_2(q)$, lies in the stabilizer of $\infty$ and contains its translations and a nontrivial multiplier. The scalar 2-group acts trivially on the $O_i$-orbit labels. We treat a whole $H_i^0$-orbit of linear characters of $U_i$, with its equivariant projection onto the projective line, sending $\lambda$ to $\infty$. Write $n_0$ for the number of labels above any one point. The required labels in this orbit occur only above $\infty$, and each has multiplicity at least $\kappa$ in the supplied ordinary representation. This is the counting input from the companion note. Only the upper bound $n_0$ on their number in the orbit is needed here.

**Bound.** Count once the spaces over the two end points. The spaces over all other $q-1$ points can be counted **three times**, by adding two conjugate copies. Neither additional copy overlaps the sum of the linear $U_i$-isotypic spaces of the representation. The minimum contribution per required label of this type is consequently
\[
               (3q-1)\kappa
                  =\left(3-\frac4{q+1}\right)(q+1)\kappa .
\tag{1}
\]
This can be applied to a sum of all the indicated orbits at the same time, using the same two conjugations.

## 2. The lines of order $\ell$

For $\lambda$ over $\infty$, let $\mu_\infty$ be its power of order $\ell$, obtained by raising to $|\lambda|/\ell$. Restriction from $j$-invariant linear characters of $U_i$ to $A_i^*$ is injective. Indeed on the odd abelianization of $U_i$ the involution $j$ splits it into the positive and negative summands by division by two. An invariant linear character kills the latter, and fixed cosets have fixed representatives by odd size. This proves the injectivity, so the order of $\lambda$ equals that of $\alpha$ and $\mu_\infty|_{A_i^*}$ has order $\ell$.

Characters of order dividing $\ell$ form a vector space over $\mathbb F_\ell$. We use additive notation there. The line of $\mu_\infty$ is invariant under the entire preimage of the projective point stabilizer. Here are the details.

First $O_i$ acts on $\Lambda$ exactly through its subgroup $A_i$ in the permutation image. Indeed $j$ fixes every position and normalizes the action, so it fixes each coset of the permutation kernel in $O_i$. Each coset has a fixed representative in $A_i$. Thus every label of $\Lambda$ is a power of $\lambda$ by its restriction to $A_i^*$ and injectivity there. In particular $O_i$ acts by scalars on the line. The same argument with restriction works for all of $C_G(E)\cap H_i^0$. Its members project at $j$ to elements of the centralizer of the image of $E$, acting on $T_j$ by field powers. In particular their 2-elements induce no field action and centralize the odd torus. This proves invariance by the full diagonal preimage, including scalars. Finally the preimage of the translations is in the stabilizer of $\Lambda$ by hypothesis and so preserves the line. The diagonal and the translations generate the point stabilizer.

Consequently the $H_i^0$-translates give well-defined lines at each projective point, represented by $\mu_x$. Above a given point, the order-$\ell$ powers of all labels in the chosen orbit are nonzero scalar multiples of that representative. A different orbit uses its own system of lines. Within any one system we shall need the following assertion.

**Independence assertion.** Nonzero vectors from the lines at at most eight distinct points are linearly independent over $\mathbb F_\ell$.

The arguments for $t>1$ and $t=1$ differ. In the first case the characters of $O_i$ on the lines will distinguish the points. In the second we use a small permutation module.

## 3. Independent lines for $t>1$

Identify $\Gamma$ additively with $\mathbb Z/g\mathbb Z$, with the action on the $\ell$-part of the odd torus given by powers of $b_0$ or its inverse, using the same conjugation convention throughout. Because this action is faithful modulo $\ell$, the scalar action on $\mu_\infty$ determines a linear character
\[
              \phi_\infty:O_i\longrightarrow\Gamma,\qquad
              \phi_\infty|_{A_i}=\gamma_j|_{A_i}.
\]
Here the action is read in field exponents, so the second formula fixes the sign convention. Its image has order $t>1$. At every point use the conjugate character $\phi_x$. These maps are independent of any scaling of the vectors in §2. Since the line at $\infty$ is fixed by the full inverse image of its point stabilizer, so is $\phi_\infty$. Thus either the $\phi_x$ are all distinct or they are all equal, by double transitivity.

Suppose all are equal to $\phi$. It is invariant by $H_i^0$. It is also invariant by $C_G(E)$, since its restriction to $A_i$ comes from the homomorphism $\gamma_j$, and the restriction of $j$-invariant linear characters of $O_i$ to $A_i$ is injective. The two groups generate $H_i$ because the odd field quotient is covered by $K$. Thus $\phi$ is invariant by $H_i$. In particular
\[
                \gamma_j|_{A_i}=\gamma_l|_{A_i}
\tag{2}
\]
by conjugation with $w_i$.

We spell out the extension step needed here. Regard $\phi$ as a character of odd order using a primitive root of order $g$. The quotient $H_i^0/\ker\phi$ is a central extension of $Y$ by a cyclic odd group $D$ of order $t$. The final derived subgroup of the inverse image of $L$ maps onto the perfect group $L$, with trivial kernel. Indeed transfer to the abelian Sylow subgroups above cyclic odd Sylow subgroups away from $p$ kills the corresponding central kernel. At $p$, transfer forces the central kernel into the derived group of the translation preimage, so that it is generated by an alternating bilinear commutator pairing on the additive group of the field. As in [the transfer calculation](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-layer.md), a nonzero term would require $(q-1)/2\mid1+p^a$ for some $0<a<f$, where $q=p^f$. This is impossible since $1+q/p<(q-1)/2$ for $q\ge27$. The perfect subgroup is normal. Factoring it out leaves a central extension of a cyclic 2-group $Y/L$ by $D$, hence abelian, with odd part exactly $D$. Projection onto $D$ gives an extension of $\phi$ to $H_i^0$ of odd order. It is unique among odd-order linear extensions, because all linear characters of $Y$ have 2-power order. It is therefore $H_i$-invariant. To extend over $H_i/H_i^0$ choose a lift of a generator and assign it a $g$-th root of the prescribed value at its $g$-th power. This has odd order and defines the desired linear character $\psi$ by the normal expressions for a cyclic quotient.

Write the linear characters additively for the next step. On $K$ the difference $\gamma_i+\gamma_j+\gamma_l-2\psi$ kills $A_i$ by (2), and is $w_i$-invariant. It must kill $T_i$, since $w_i$ inverts this odd cyclic group. Thus it comes from the field quotient at $i$, and extends by inflation to $H_i$. Adding this inflation to $2\psi$ gives an odd-order linear character of $H_i$ restricting to $\gamma_i+\gamma_j+\gamma_l$ on $K$. The same equality holds on $C_G(E)$ since its quotient by $K$ is a 2-group. This restriction is invariant by $N_G(E)$ and nontrivial on $A_i$ by (2) and $t>1$. This contradicts the no-compatible-twist result.

The $\phi_x$ are consequently distinct. Their scalar characters over $\mathbb F_\ell$ are distinct since $b_0$ has order $g$ modulo $\ell$. Eigenvectors belonging to pairwise distinct one-dimensional characters are linearly independent even if $\ell$ divides $|O_i|$. For example, in a shortest dependence act by an element distinguishing two characters and subtract the multiple by one of their eigenvalues. This gives a shorter dependence. This proves the independence assertion for $t>1$.

## 4. Independent lines for $t=1$

Now $O_i$ fixes $\mu_\infty$. In the case of the companion note $n=0$ and $U_i=O_i$, but only the trivial action on these lines is needed. The full inverse image of the projective point stabilizer acts on $\mu_\infty$ through a linear character $\sigma$ with values in $\mathbb F_\ell^\times$. The scalar 2-part acts trivially since its lifts in the diagonal subgroup induce no field action. The character descends to the projective point stabilizer. It kills all translations, since those are commutators with a nonidentity multiplier. On the multipliers its order is odd, since the diagonal action on the order-$\ell$ line comes from $\Gamma$. The two lines at $0,\infty$ are distinct, since their restrictions to $A_i^*$ are nontrivial on independent $\ell$-parts in the $l,j$ tori respectively.

Let $B$ be the projective point stabilizer. Choose in $\mathrm{PGL}_2(q)$ an element $g_x$ carrying $\infty$ to each $x$, taking $g_\infty=1$. On a space with basis $e_x$ use the action
\[
       a e_x=\sigma(g_{a x}^{-1}a g_x)e_{a x}.
\]
The expression in parentheses is in $B$ and multiplication verifies the group law. There is an equivariant surjection onto the span of our lines by sending $e_x$ to $g_x\mu_\infty$, using the left action on characters. If starting with right conjugation use the inverse in both actions. The translation group acts regularly on the finite labels and trivially at $\infty$. In the finite part its action is isomorphic to the regular action, by translating one basis vector. After a finite field extension to split the translations, its nonprincipal weights each have multiplicity one. The full multiplier group permutes these weights transitively. Here $\ell\mid q-1$, so $\ell$ differs from $p$. No semisimplicity for the full projective group is required.

If $\sigma$ is nontrivial it is nontrivial on the square multipliers since it has odd order. A submodule containing no nonprincipal translation weight is fixed by the translations and hence by their normal closure $\mathrm{PSL}_2(q)$. A fixed vector has zero coefficient at $\infty$ by a square multiplier with character value different from one, and therefore zero coefficients everywhere by transitivity. On the other hand a submodule containing one nonprincipal weight contains all, and the quotient would then be fixed by $\mathrm{PSL}_2(q)$. There is no nonzero such quotient since the image of $e_\infty$ vanishes by the same multiplier and its translates span. Thus the module is simple, proving independence of the images of the basis vectors.

If $\sigma$ is trivial, the permutation module splits into the constants and the augmentation subspace since $\ell\nmid q+1$. A submodule containing a nonprincipal translation weight contains all differences of finite points, hence all differences by conjugation. The kernel of the map to the vectors cannot contain all differences, since the two end lines are distinct. Therefore this kernel has only the trivial translation weight, so lies in the constants by the same normal generation. Any nonzero constant vector has support $q+1>8$. Thus every set of at most eight images is independent. This argument descends to the original field by the ordinary rank test.

## 5. Separating three families on the common subgroup

Take a label $\lambda_x$ over a nonzero finite point $x$ in our chosen orbit and write $\mu_x$ for its power of order $\ell$. Its restriction to $R$ is fixed under $A_i^*$ since $\lambda_x$ is linear on $U_i$. We claim that neither $A_j^*$ nor $A_l^*$ fixes that restriction.

Choose $a\in A_j^*$ and $c\in A_l^*$ having the same image of order $\ell$ in $T_i$, possible by the projections in §1. These elements lie in $K$, have trivial field image at $i$ and act projectively as the same nontrivial multiplier $u$ of order $\ell$. Because the three $A^*$ groups are normal in $K$,
\[
                  [[A_i^*,a],c]\le R .
\tag{3}
\]
Suppose $\mu_x|_R$ were fixed by $a$. On the vector space of characters of $U_i$ of order dividing $\ell$ put $D_g\nu(v)=\nu(g^{-1}vg)-\nu(v)$ in additive notation. Then $D_g\nu(v)=\nu(v^{-1}v^g)$. By (3),
\[
                      D_a D_c D_a\mu_x\big|_{A_i^*}=0.
\]
The three operators commute with the action of $j$ since $K$ centralizes $E$. Add the $j$-conjugate and use injectivity of restriction of $j$-invariant linear characters to obtain
\[
                   D_a D_c D_a(\mu_x+\mu_x^j)=0
                                  \quad\text{on } U_i .
\tag{4}
\]
The operators here need not commute with one another. In the expansion the term applying all three conjugations to $\mu_x$ is a nonzero vector on the line at $u^3 x$, with the inverse exponent if using the inverse convention. All other terms from $\mu_x$ lie on the lines at $u^e x$ for $0\le e\le2$. The terms from $\mu_x^j$ use the negatives of these four points. These eight points are distinct because $u$ has odd prime order at least seven. The independent-lines assertion contradicts (4). Reversing the roles of $a,c$ gives the same conclusion for $A_l^*$. This proves the claim. In particular the corresponding restrictions of the original $\lambda_x$ are not fixed either.

Every interior space is a sum of scalar $R$-spaces whose linear $R$-characters are fixed by $A_i^*$ and by neither of the other two groups. Transport this sum by two elements of $N_G(E)$ sending $i$ to $j,l$. The transported $R$-characters now have the corresponding two different fixation properties. The three sums are direct by ordinary decomposition over $R$. Every linear $U_i$-type has its restriction to $R$ invariant under $A_i^*$, so the added copies are disjoint from all linear $U_i$-types already counted. This applies to a union of the specified orbits. For one orbit there are two end fibers and $q-1$ interior fibers, each of size $n_0$ and each character of multiplicity at least $\kappa$ by conjugation. Counting the latter three times gives total dimension at least $(3q-1)n_0\kappa$ against at most $n_0$ required labels. This proves (1).

## 6. Finite bounds and checks

All spaces of linear characters of exponent $\ell$ used above can be written as tables of exponents with respect to one primitive root. The rank and independence tests are over finite fields. The only splitting in the auxiliary monomial module concerns the translations of exponent $p$, which uses an extension of degree at most $p$ over $\mathbb F_\ell$ by Volume I, Lemma 3.2. The support check uses at most eight labels. The powers and permutation actions in the proof are on given subgroups, their quotients, or the list of at most $|U_i|$ irreducibles. In §3 an extension over the cyclic field group may be formed with roots of order at most $g^2$, and the central extension is a quotient of $H_i^0$. Thus the proof uses the finite interpretation of Volume I, Theorem 1.4.

The space estimate counts translated subspaces of an ordinary representation of the full group. It specifically requires conjugating elements in $N_G(E)$, and a bound on already counted spaces which lets one exclude overlap using their linearity on $U_i$. It is applied after the nonlinear alternative has been eliminated in the companion argument.
