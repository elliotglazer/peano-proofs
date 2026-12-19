# One realizing elementary group with constrained lines

Use the [project hypotheses](PROJECT.md) at either choice of $p$, with $K=O_{p'}(H)$ and $D=H/K$. Let $B\le H$ be elementary at $p$, of rank $r_p(H)$. Suppose the lines of $B$ are constrained in the sense of [T25 C1](../T25/Constrained.md). Thus for each such line $L$, the centralizer $C_G(L)$ modulo its normal $p'$-core has self-centralizing $p$-core. A line means a subgroup of order $p$.

**Theorem CL.** Either $C_D(O_p(D))\le O_p(D)$ or $D$ is almost simple with a socle of order divisible by $p$. For $p\ge5$ only the second case is possible by [K](KernelRank.md). For $p=3$ the first case requires $r_p(O_p(D))\ge3$ by the rank argument in K §2. In the second case, writing $I$ for the socle, the image $\bar B$ acts faithfully on $I$ and every one of its lines has constrained centralizer in $D$.

## 1. Lifts and a centralizer test

The group $\bar B$ has maximum elementary rank in $D$ by Sylow lifting over a $p'$-kernel. If $L\le B$ is a line then $C_G(L)=C_H(L)$ by strong embedding. Moreover
$$
                  C_H(L)\longrightarrow C_D(\bar L)
$$
is onto. Each fixed coset has a fixed lift by counting the $L$-orbits on its $|K|$ elements. The kernel has order prime to $p$, so the quotients by the two normal $p'$-cores coincide. In particular each line of $\bar B$ has constrained centralizer in $D$.

We use the following test. A group $Y$ with self-centralizing $p$-core modulo $O_{p'}(Y)$ cannot have a normal subgroup $J$ which is a perfect central extension, by a $p$-group, of a nonempty direct product of nonabelian simple groups of order divisible by $p$. Indeed $J\cap O_{p'}(Y)$ maps trivially into each simple factor by normality and order, and is therefore trivial. In $Y/O_{p'}(Y)$ the normal $p$-core commutes with the image of $J$ modulo its center, as their commutator lies in their intersection and projects trivially to every simple factor. It then centralizes that image pointwise since the central discrepancies on a perfect group are homomorphisms into an abelian group. This is impossible by the constraint.

## 2. The normal odd core and the minimal factors

Suppose $N=O_p(D)$ has $C_D(N)\not\le N$. As in K §3 take $Z=Z(N)$ and a minimal normal subgroup $J/Z$ of $D/Z$ inside $C_D(N)/Z$. It is a nonempty product of isomorphic nonabelian simple factors. Their orders are divisible by $p$. Otherwise $J$ has central Sylow $p$-subgroup $Z$ and a unique normal $p'$-complement, contrary to $O_{p'}(D)=1$. For the latter assertion use transfer to $Z$. Multiplying the central discrepancies of the permutation of $Z$-cosets gives a homomorphism to $Z$ restricting to the power $|J:Z|$ on $Z$, hence onto. Its kernel is a direct complement and all $p'$-elements lie there.

If $N\ne1$, the action of $\bar B$ on $\Omega_1 Z$ fixes a line pointwise by orbit counting. This line belongs to $\bar B$ by maximality of the elementary rank. Its centralizer contains $J^{(\infty)}$ as a normal subgroup, contrary to §1 since this terminal derived group surjects onto $J/Z$ with central $p$-kernel. Hence $N=1$.

We now have $J=\prod I_a$ a minimal normal subgroup of $D$. Every line $\ell\le\bar B$ normalizes **each** factor. Indeed if $\ell$ has an orbit of size $p$ on the factors, its fixed group on the product along that orbit is an isomorphic diagonal copy of a factor. Projection onto the first coordinate gives the isomorphism since a generator of $\ell$ has order $p$. The product of these fixed groups over all size-$p$ orbits is nontrivial and normal in $C_D(\ell)$, because that centralizer permutes the orbits and preserves their lengths. This contradicts §1.

Thus $\bar B$ normalizes each $I_a$. Its fixed group on each has order divisible by $p$ by counting the orbits on $I_a$. A fixed element of order $p$ belongs to $\bar B$ by maximality. If there were two factors, the line it generates would centralize every other factor. The product of all factors it centralizes is normal in its centralizer, again contradicting §1. Hence $J=I$ is simple.

Finally $C_D(I)$ is normal in $D$. If its order is divisible by $p$, the same orbit argument gives a line of $\bar B$ centralizing $I$, impossible. Otherwise $C_D(I)=1$ by $O_{p'}(D)=1$. Conjugation gives $I\le D\le\operatorname{Aut}(I)$, and no second minimal normal subgroup is possible since it would commute with $I$. This proves CL.

## Scope

The proof uses one realizing group of constrained lines, weaker than requiring this for an entire Sylow subgroup. Strong embedding alone gives the centralizer containment but does not supply the constraint. All products, terminal derived subgroups, orbits and transfer maps use the bounded finite searches in [Verification](Verification.md). No indexed outer-automorphism bound is used.
