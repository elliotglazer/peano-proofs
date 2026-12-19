# The outer-action test from two-point stabilizers

This note uses the convention $gVg^{-1}={}^{g}V$ and left cosets $gB$. The argument concerns **sections** of the outer group. Bounding the orders of all its elements separately would not be enough.

## 1. The size required by the pump-up argument

Let $M$ be quasisimple, $S=M/Z(M)$ and $J$ quasisimple with $|J/Z(J)|\ge |S|$. It suffices that

> Every nonabelian simple section of $\operatorname{Out}(S)$ has order strictly below $|S|$.  (O)

Indeed, in a perfect group with simple central quotient, a proper normal subgroup is central. Otherwise its product with the centre is the whole group, and the quotient by it is both perfect and abelian. Thus a nontrivial homomorphism $J\to\operatorname{Out}(S)$ supplies the forbidden section $J/Z(J)$. An automorphism of $M$ inducing identity on $S$ is identity, since the central displacement is a homomorphism from a perfect group to its centre. It follows that an action on $M$ is inner. If the action is nontrivial then the inner image has order at least $|J/Z(J)|$, so the size condition implies equality and the image is all of $\operatorname{Inn}(M)$.

For a component of $C_G(t)$ this uses $K_C(G)$ only at a proper subgroup. The component is contained in $C_G(t)<G$, and its simple quotient has a certificate directly. For a component in a quotient of this centralizer one may instead take its full inverse image in the centralizer. This still requires no certificate for $G$. The comparison of orders with the chosen maximum is a separate step, supplied in the application by lifting. There is no assertion here that such a lift always exists.

In [Components §3](../../B5/Components.md) and [Blocks](../../B5/Blocks.md) this substitutes at the normalized component, after ruling out a permutation of components. In [Paired §1](../../B5/Paired.md) and [EvenPairs](../../B5/EvenPairs.md) the two orders are equal, which is allowed. In particular no assumption about centralizing the fixed points of an automorphism of $M$ has entered (O).

Two elementary rules will be useful. A simple section of a group with a normal subgroup is a section of that normal subgroup or of its quotient. To see this, intersect the upper term of the given section with the normal subgroup and take the image in the simple section. The image is normal and is trivial or everything. In particular a simple section of a subgroup of a product is a section of one factor. A solvable group has no nonabelian simple section.

## 2. A flag lemma

Let $S$ be nonabelian simple, $U\in\operatorname{Syl}_p(S)$ nontrivial and $B=N_S(U)$. The action on $\Omega=S/B$ is faithful. Every automorphism is an inner automorphism times one stabilizing $U$, by Sylow conjugacy. Write $A=\operatorname{Aut}(S)_U$. Then $A$ surjects onto $\operatorname{Out}(S)$ and acts on $\Omega$ by $gB\mapsto \alpha(g)B$. This representation of $A$ is faithful, since conjugation of the faithful permutation representation of $S$ by this map realizes $\alpha$.

Here is a test on a subgroup $A_0\le A$. Write $V=U/\Phi(U)$ and $\Delta$ for the image of $B$ on $V$. The subgroup $A_0$ normalizes $\Delta$. Suppose

* $A_0$ fixes each of a list of $U$-orbits on $\Omega$ setwise. For each such orbit take a representative $\omega_i$, with $U_i=U_{\omega_i}$. The images $V_i=U_i\Phi(U)/\Phi(U)$ form a descending chain from $V$ to $0$, allowing repeated terms. A final step to $0$ can always be adjoined.
* The $U_i$ can be chosen so that their images are $\Delta$-invariant.
* The selected orbits include a collection of $B$-orbits whose union has the following property. The elements $g$ with $gB$ in this union, together with $B$, generate $S$. Each such $B$-orbit is a single $U$-orbit.

Then every nonabelian simple section of $A_0$ occurs in the induced automorphism group of $\Delta$, in a centralizer
$$
    C_{\operatorname{GL}(V_{i-1}/V_i)}(\Delta),
$$
or in the automorphism group of $B/U$. The latter term can be omitted when $B=U$. It can also be omitted when all $U$-orbits on $\Omega$ are preserved individually by $A_0$.

**Proof.** For $\alpha\in A_0$ the subgroup $\alpha(U_i)$ is conjugate to $U_i$ by an element of $U$. Such conjugations disappear on $V$, so the chain is $A_0$-invariant. After taking the kernel on $\Delta$, the induced transformations of each factor commute with $\Delta$. The kernel on all factors is a subgroup of a triangular group with ones on the diagonal, a $p$-group. The kernel of $\operatorname{Aut}(U)\to\operatorname{GL}(V)$ is a $p$-group as well. Indeed the lifts of an ordered basis form a set of $|\Phi(U)|^{\dim V}$ generating tuples, on which this kernel acts freely. A proper subgroup cannot contain such a lift as it is contained in a maximal subgroup.

It remains to control automorphisms centralizing $U$ pointwise. On a preserved transitive $U$-set the commuting permutations form a $p$-group, since a commuting permutation fixing a point fixes every point, so their order divides the orbit size. If all orbits are preserved the proof is complete. Otherwise first take the kernel on $B/U$. Its action on $B$ is solvable. Indeed each coset of $U$ in $B$ is preserved and carries the transitive left $U$-action. Next take the kernel on $B$. On $S$ the automorphisms in this kernel centralize the left and right actions of $B$ and preserve each selected double coset $BgB$. The centralizer of the transitive $B\times B$-action there is a quotient of a subgroup of $B\times B$ by the usual point-stabilizer calculation. In the applications below $B$ is solvable. For the general statement one needs either solvability of $B$ or to include nonabelian simple sections of $B/U$, which already occur as sections of $\operatorname{Aut}(B/U)$ on passing to its inner group. The intersection of the kernels on the selected double cosets and $B$ is trivial by generation. This proves the test.

## 3. Consequences for Bruhat cells

Assume a group $H$ with split triangular subgroup $B=U T$, $T$ abelian of order prime to $p$. In this paragraph $S=H/Z(H)$ is nonabelian simple, $Z(H)\le T$, and $H$ is perfect. Suppose the following finite data have been proved.

1. The $B$-double cosets are indexed by a finite reflection group $W$ with simple reflections $s_i$. The double coset at $w$ is $B n_w B$. Each orbit in $H/B$ is a single $U$-orbit, of size $\prod Q_{i_j}$ along any reduced word $w=s_{i_1}\cdots s_{i_k}$, with $Q_i$ positive powers of $p$. The empty word gives the unique fixed point. The product of the double cosets of a reduced word is precisely its double coset.
2. Along one reduced word for the longest element the stabilizers $U_w=U\cap{}^{n_w}B$ for successive prefixes descend to $1$. They are $T$-invariant. Each next subgroup is normal in the preceding one and the quotient is the corresponding positive root group, possibly nonabelian, with the ordinary torus action changed by a Weyl conjugation.

Then $U$ is Sylow by counting points modulo $p$ and $B=N_H(U)$ by the unique fixed point. The same facts and orbits hold in $S$, where $U$ embeds. For any fixed length-one size $Q$, let $a_Q$ count **all** cells of that size, including any longer words. The action of $A$ permutes the $U$-orbits by size, so the kernel $A_0$ on these lists costs only simple sections of the groups $\operatorname{Sym}(a_Q)$. It preserves every orbit. Indeed preservation of the orbit at the base point means preservation of the full two-point relation obtained by translating it by $S$. Composition along a reduced word is precisely the relation of that word by the double coset product. Thus §2 applies with no term for $B/U$.

Here one can omit the induced automorphism group of $\Delta$ as well. Each successive factor is a quotient of a $T$-invariant elementary section of one root group. The group $\Delta$ acts faithfully on the sum of these factors, since a $p'$-group of unipotent transformations is trivial. Suppose each factor is a sum of at most $b$ irreducible $\mathbb F_p T$-modules, counted with multiplicities. The action normalizing $\Delta$ permutes the distinct isomorphism types occurring **within each fixed factor**. The kernel of these permutations induces an abelian group on $\Delta$. In fact on an irreducible module the algebra generated by the abelian group $\Delta$ is a finite field. A nonzero element of this algebra has invariant kernel, hence is invertible and its inverse is a power. The module is one-dimensional over this field by irreducibility. Preserving the isomorphism type induces a field automorphism on the scalar image. These field automorphisms commute, and the full set of scalar images separates elements of $\Delta$. This costs at most simple sections of $\operatorname{Sym}(b)$.

For each isomorphism type of multiplicity $m$ and field size $p^e$, its linear centralizer is $\operatorname{GL}_m(p^e)$. Distinct types do not mix in that centralizer, since a nonzero intertwiner of irreducibles is invertible. The semisimple decompositions here exist by averaging projections under $T$. Thus (O) follows as soon as
$$
   a_Q!<|S|,\qquad b!<|S|,\qquad
   |\operatorname{GL}_m(p^e)|<|S|\quad\text{for }m\ge2.
$$
A scalar factor $m=1$ contributes no nonabelian simple section. In particular no order bound for the whole triangular automorphism kernel is needed.

## 4. Arithmetic

The flag construction uses intersections in subgroups of one table. The full automorphism group is a list of at most $|S|!$ permutations and need not be supplied as a certificate. Stabilizers, orbits, kernels and conjugacy are finite tests on these lists. A composition series is unnecessary by the simple-section rule of §1. All choices of bases, module summands, irreducible constituents and finite-field scalars take place inside matrix spaces of dimension bounded by the group tables. For instance a list of all endomorphisms of $V$ has at most $p^{(\dim V)^2}$ entries. The elementary group and field calculations are those of I, Chapters 2 and 3. Chains of subgroups, orbit products and stabilizers use bounded list induction as in I, Chapter 1. No uniform existence assertion about arbitrarily large groups is used as an induction formula.
