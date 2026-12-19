# A quadratic action test for the two normalizer calculations

This note supplies the version of the Thompson normalizer formula needed in [the wreathed argument](wo-cross.md). The quadratic calculation allows odd characteristic $r$ distinct from the defining characteristic $p$ of the plane group, including $r=3$. We use the odd-order theorem and elementary finite representation results of Volume I. The second case below will also use its replacement lemma and the normalizer argument of [Volume II, Chapter 3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-transfer/Embedding/03-transitivity.tex).

## 1. Two kinds of quotients

Let $X$ be a finite group with odd normal subgroup $R$. Let $r$ be an odd prime. We will consider either of the following hypotheses.

* **Plane quotient.** $X/R=Y\rtimes\Gamma_0$ as in [the plane model](w-local.md) for $q=p^f>9$, with $r\ne p$. Here $Y=J/C_k$ has scalar center $Z$ of 2-power order, $L\cong\operatorname{SL}_2(q)$ is the determinant-one subgroup, $Y/L$ is cyclic of 2-power order, and the quotient by $Z$ is $\operatorname{PGL}_2(q)$ extended by the odd cyclic group $\Gamma_0$ of field automorphisms. The action on $L$ is the rational projective semilinear action. The subgroup $\Gamma_0$ may be trivial.
* **Solvable quotient.** $X/R$ has an abelian normal 2-subgroup with quotient $S_3$.

In the first case, every normal subgroup of $X/R$ either contains $L$ or lies in $Z$. Indeed its intersection with $L$ either contains $L$ by projective simplicity and perfection, or is central. In the second alternative every element of the normal subgroup acts trivially on $L/Z(L)$, hence on $L$ by perfection. The centralizer of the simple projective group in the projective semilinear group is trivial. As permutations, an element of the centralizer fixes each point because that point is the unique fixed point of its stabilizer in the simple group. The projective semilinear action is faithful, as is seen by fixing $0,1,\infty$ and then testing the field automorphism on all field elements. The asserted normal-subgroup alternative follows.

Call a linear operator quadratic here if $(x-1)^2=0$. Our first assertion is that in any linear image $\Lambda$ of $X$ over $\mathbf F_r$ each quadratic element belongs to $O_r(\Lambda)$. We first prove the needed simple-group calculation.

## 2. The operator between two translation weights

Take a nontrivial representation of $\operatorname{SL}_2(q)$ in characteristic $r$, allowing the central involution to act trivially. We claim that an element of order $r$ cannot act quadratically. It suffices to work over a finite extension containing the $p$th roots of unity. Separate the two central eigenspaces for $-I$ and take one on which the group acts nontrivially, writing $\epsilon=\pm1$ for the central sign. The representation on this space has central kernel by projective simplicity and perfection.

If $x$ of order $r$ were quadratic, then
$$
                         x+x^{-1}=2I
\tag{1}
$$
as operators, also for every conjugate. In the defining plane its matrix trace $t$ is nonzero, since trace zero would imply $x^2=-I$ as plane matrices. The eigenvalues are distinct by $r\ne p$ and oddness. Every determinant-one matrix of trace $t$ is conjugate to $x$ in $\operatorname{SL}_2(q)$. Indeed its rational conjugacy class is determined by the characteristic polynomial, and the centralizer in the full linear group has surjective determinant by the two diagonal entries or the quadratic field norm.

Write
$$
 u(a)=\begin{pmatrix}1&a\\0&1\end{pmatrix},\qquad
 w_c=\begin{pmatrix}0&-c^{-1}\\c&0\end{pmatrix}
                       \quad(c\in\mathbf F_q^\times).
$$
For $s=t/c$, the matrix $w_c u(s)$ has trace $t$. Its inverse is $-u(-s)w_c$. Write $e_\psi$ for the projection to the weight space of the translation subgroup $u(\mathbf F_q)$ with additive character $\psi$. Applying (1) between the weight spaces $\psi,\eta$ gives
$$
 \big(\psi(s)+\epsilon\eta(-s)\big)e_\eta w_c e_\psi
                                  =2[\eta=\psi]e_\psi .
\tag{2}
$$
The operator $w_c$ in this formula means its action in the representation. At least one nonprincipal weight $\psi$ occurs since the translations act nontrivially.

For $\epsilon=1$ the coefficient in parentheses never vanishes. A quotient of two $p$th roots cannot equal $-1$ in odd characteristic. Thus every $w_c$ preserves every weight space. But $w_c^{-1}w_d$ ranges over the determinant-one diagonal group, which acts on additive characters by square multipliers. The orbit of a nonprincipal weight has size $(q-1)/2$, since a nonidentity multiplier fixing a character would force triviality by field division. This is impossible.

For $\epsilon=-1$ and $f>1$, choose $s\ne0$ in the kernel of $\psi$, possible since the additive group has order $p^f$ and the character image has order $p$. Setting $c=t/s$ and $\eta=\psi$ contradicts (2). For $f=1$ every nonzero $s$ generates the additive group. If $\eta\ne\psi$ the coefficient in (2) can vanish only when $\eta=\psi^{-1}$. Thus every $w_c$ preserves the sum of the spaces at $\psi,\psi^{-1}$. The same diagonal action has orbit size $(q-1)/2>2$, again impossible. This proves the claim in all cases.

## 3. Quadratic elements in arbitrary linear images

Pass from a linear image to its action on the direct sum of irreducible factors of an invariant series. The kernel is its $r$-core, since a normal $r$-subgroup fixes each simple factor and the kernel is unitriangular in an adapted basis. The new image has trivial $r$-core. We may thus suppose $O_r(\Lambda)=1$, and seek to exclude a nonidentity quadratic element $x\in\Lambda$, necessarily of order $r$.

Let $A$ be the image of $R$ in $\Lambda$. We have
$$
                            [A,x]=1 .
\tag{3}
$$
In fact $A\langle x\rangle$ has odd order, hence is solvable. By the odd solvable quadratic action lemma of Volume I, Chapter 4, $x\in O_r(A\langle x\rangle)$. Its commutator with $A$ lies in $O_r(A)$, which is characteristic in $A$ and hence trivial. In particular $x\notin A$.

In the solvable quotient case the image of $X/R$ in $\Lambda/A$ has an abelian normal 2-subgroup with quotient an image of $S_3$. Since $xA$ has odd prime order, that quotient must be $S_3$. Consequently $O_2(\Lambda/A)$ is abelian. The group $O_2(\Lambda)$ embeds in it, so is abelian as well. The action lemma for an abelian 2-group from Volume II, Chapter 3 gives $[x,O_2(\Lambda)]=1$. To recall the argument, a least invariant 2-subgroup on which $x$ acts nontrivially must be elementary abelian, since its square subgroup is fixed and $[U,x]=U$ on that least subgroup. A moved weight space then has an orbit of length $r\ge3$, contradicting the quadratic equation on a vector and its first two translates. Apply the argument of (3) directly to the odd part of the Fitting subgroup of the solvable group $\Lambda$. It too is centralized by $x$. Thus $x$ centralizes the full Fitting subgroup, which is self-centralizing in a solvable group. This is incompatible with $O_r(\Lambda)=1$.

Consider the plane quotient. If the image of $L$ in $\Lambda/A$ is trivial, $\Lambda/A$ is abelian, since the field automorphisms of odd order centralize the cyclic determinant 2-group. Then $C_\Lambda(A)$ is nilpotent of class at most two. Indeed it has a central subgroup $Z(A)$ with abelian quotient. A member $x$ as in (3) would belong to its characteristic normal Sylow $r$-subgroup, again impossible. Otherwise
$$
                           \Lambda/A=(Y\rtimes\Gamma_0)/Z_0
$$
for some $Z_0\le Z$, by §1.

The image of $x$ does not centralize the image of $L$, since that centralizer is a 2-group. Hence the normal closure $N$ of $x$ in $\Lambda$ projects onto a subgroup containing the image of $L$. Its last derived subgroup $D$ projects exactly onto this image, since the quotient above it is solvable and $L$ is perfect. By (3), $N$ centralizes $A$. Thus $D$ is a perfect central extension, with odd kernel $D\cap A$, of either $\operatorname{SL}_2(q)$ or $\operatorname{PSL}_2(q)$. This kernel is trivial. For the special linear quotient this is the transfer and alternating-pairing argument of [the lift calculation](ws-layer.md#1-lift-of-the-determinant-one-subgroup). For the projective quotient the same calculation applies word for word on odd Sylow subgroups, since the removed center has order two and the square multipliers on translations are unchanged. See also [the projective version](DihedralModules.md#4-central-extensions-and-the-outer-involution). The bound $q>9$ suffices.

If $xA$ has trivial field image, its odd order puts it in the image of $L$. Lift it to $x_0\in D$, of order $r$. Then $x x_0^{-1}\in A\cap N\le Z(A)$ is central in $N$. As $x$ and $x_0$ both have order $r$, their difference is an $r$-element of $Z(A)$, necessarily trivial. Section 2 applied to the lifted representation on $\operatorname{SL}_2(q)$ now gives the contradiction.

If the field image has order $r$, the projective semilinear element $xA$ has a rational fixed line and normalizes the corresponding translation group in the projective group. Here are details. Use an invertible semilinear representative $T$ with field part $\sigma$ of order $r$. Then $T^r=aI$ with $\sigma(a)=a$. Multiplying $T$ by a suitable scalar makes $T^r=I$, since the norm to the fixed field is onto by cyclicity of the multiplicative group. A nonzero fixed vector is obtained among
$$
                         \sum_{j=0}^{r-1}T^j(bv)
                    \qquad(b\in\mathbf F_q)
$$
for any nonzero $v$. Otherwise the distinct field powers $b^{\sigma^j}$, represented by monomials of degrees below $q$, would satisfy a nontrivial polynomial identity in a coordinate where $v$ is nonzero. In coordinates at the fixed point the action on translations is $b\mapsto c\,b^\sigma$ with $c\ne0$, and is nontrivial. The corresponding translation group in $D$ is therefore normalized and acted on nontrivially by $x$, since the odd-order lifts through a central 2-kernel are unique. On the faithful linear realization of $D$ some translation weight must move. That orbit has length $r$, again contradicting quadraticity. This proves the asserted quadratic action test.

## 4. The normalizer formula

For an $r$-group $P$ write $d(P)=Z(J(P))$ for the intersection of all largest abelian subgroups, where $J(P)$ is generated by them. Put $U=O_{r'}(X)$ and suppose
$$
 C_{X/U}\big(O_r(X/U)\big)\le O_r(X/U).
\tag{4}
$$
This holds automatically in the solvable case by the self-centralization of the Fitting subgroup. For $P\in\operatorname{Syl}_r(X)$ we claim that
$$
                   U d(P)\triangleleft X,\qquad X=U N_X(d(P)).
\tag{5}
$$
The proof uses the quadratic action test for all linear images of $X$, hence also for all linear images of $X/U$. We give the details to separate the role of (4) from solvability.

Work first in $H=X/U$, identifying $P$ with its isomorphic image. Let $Q=O_r(H)$ and for a normal $r$-subgroup $B$ define $K_B/C_H(B)=O_r(H/C_H(B))$. Any abelian subgroup normalized by $B$ lies in $K_B$. Indeed each of its elements $a$ satisfies $[B,a,a]=1$ and acts quadratically on $B/\Phi(B)$. Apply §3 and the $r$-group kernel of the map on Frattini quotients. By (4), $K_Q=Q$.

Write $D=d(P)$ and $D_0=\bigcap_{g\in H}D^g$. Suppose $D_0<D$. The nontrivial normal subgroup $D/D_0$ of $P/D_0$ meets its center nontrivially. Take a subgroup $A/D_0$ of order $r$ in this intersection. Then $A\le D$ is abelian, $[A,P]\le D_0$, and $A\le K_Q=Q$. Let $B$ be its normal closure in $H$. We have $B\le Q$, $[B,Q]\le D_0$ and $[D_0,B]=1$ by conjugation. Also $B\nleq D$ by definition of $D_0$. Thus $B'\le Z(B)\cap D$, and replacement in the odd $r$-group $P$ (Volume I, Chapter 4) gives a largest abelian subgroup $F\le P$ normalized by $B$ with $B\nleq F$.

But $F\le K_B$ by quadratic action. Put $T=P\cap K_B$. It is Sylow in $K_B$, and the maximum abelian orders in $P,T$ agree since $F\le T$. Thus $A\le D\le d(T)\le F$. By Sylow conjugacy $H=K_B N_H(T)=C_H(B)N_H(T)$, the last equality using the $r$-group quotient of $K_B$ by $C_H(B)$. Since $A\le B$, the first factor centralizes $A$ and the second preserves $d(T)$. Thus $B\le d(T)\le F$, the contradiction. This proves $d(P)\triangleleft H$. Lifting to $X$ and conjugating the Sylow subgroups inside $Ud(P)$ proves (5).

All reductions here use the elementary operations and replacement lemma of Volume I. Equation (2) requires at most adjoining $p$th roots of unity in odd characteristic $r\ne p$. The semilinear norm and the fixed vector are obtained in the given field. No classification of modular representations or of primitive linear groups is required.
