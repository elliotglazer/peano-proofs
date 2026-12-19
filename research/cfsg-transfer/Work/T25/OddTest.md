# Detecting a binary witness with odd subgroups of proper centralizers

Write \(O(X)=O_{2'}(X)\) in this note. Take \(G,M,E,p,m,Q\) as in [Constrained](Constrained.md). In particular every full 2-local has characteristic two, \(m=e_p\ge4\), \(E\le M\) is elementary of rank \(m\) and \(Q=O_2(M)\). No locality of a weak core is assumed.

## O1. The intersection on a hyperplane

Suppose for some hyperplane \(H<E\)
\[
     N=\bigcap_{L\le H,\ |L|=p} O(C_G(L))\ne1.
\]
Then \(p=3,\ m=4\) and **every** \(E\)-invariant abelian subgroup of \(Q\) is cyclic. For maximal \(M\) this is the [unrestricted binary input](../T27/PROJECT.md).

For an elementary group \(D\le H\) of rank at least two let \(N_D\) denote the same intersection with \(D\) in place of \(H\). Then \(N_D\ge N\) and \(N_D\) is a normal odd subgroup of \(C_G(D)\), since all factors are normalized by that centralizer and each lies in its corresponding line centralizer. If \(t\in C_G(D)\) is an involution put \(S=O_2(C_G(t))\). Each \(u\in C_{N_D}(t)\) normalizes \(S\). For \(L\le D\) a line, the commutator of \(u\) with \(C_S(L)\) lies both in \(S\) and in \(O(C_G(L))\), hence is trivial. The \(C_S(L)\) generate \(S\), by coprime generation for \(D\) on \(S\) from [Graph §2](../../B7/Graph.md). Since \(t\in S\), characteristic two at \(C_G(t)\) gives \(C_G(S)\le S\). Therefore \(u=1\).

It follows that every such \(t\) inverts \(N_D\) by the fixed-point-free involution argument in [Radicals R1](Radicals.md). In particular \(C_G(D)\) has no elementary four, since a product of two inverters centralizes \(N_D\). For every subgroup \(U\le E\) of rank at least three take \(D=U\cap H\). Thus \(C_Q(U)\) has at most one involution. An \(E\)-invariant abelian subgroup of \(Q\) is cyclic by the irreducible-summand argument in Radicals R2. Now Radicals R3–R4 give \(p=3\), then \(m=4\), by the two distinct hyperplanes on whose fixed subgroups \(E\) acts nontrivially.

A more flexible test uses any \(H\le E\) of rank at least three. Suppose that for some integer \(1\le s\le r_p(H)-2\), the intersection over **all rank-\(s\) subgroups of \(H\)** of \(O(C_G(L))\) is nontrivial. For each hyperplane \(U<E\) use \(D=H\cap U\) and replace lines by \(s\)-spaces in the argument. These fixed subgroups still generate \(S\), since \(D\) has rank at least \(s+1\) and each hyperplane contains an \(s\)-space. Thus \(p=3\) and all \(E\)-invariant abelian subgroups of \(Q\) are cyclic. For \(r_p(H)\ge s+3\) the same test applies to the intersections of two hyperplanes of \(E\) as well, giving a contradiction by R4.

## O2. Balancing only the odd part

For all lines \(L\le E\), let \(D_L\le O(C_G(L))\) be invariant under \(E\). If the assignments satisfy
\[
                       C_{D_L}(J)\le D_J
                \quad\text{for distinct lines }L,J\le E,
\]
and some \(D_L\ne1\), O1 applies. Indeed \(D_L\) need not have order prime to \(p\). If it has order divisible by \(p\), take an \(E\)-invariant Sylow \(p\)-subgroup, available by counting them modulo \(p\). That group has a nonidentity element fixed by \(E\), enough for every hyperplane. Otherwise choose an \(E\)-invariant nontrivial Sylow subgroup at any prime divisor by the orbit count on the Sylow set of size prime to \(p\). It has a nonidentity element centralized by some hyperplane by coprime generation. In either case the fixed element lies in every \(D_J\) on the hyperplane.

For example write \(K_L=O_{p'}(C_G(L))\). Suppose
\[
                  C_{K_L}(J)\le K_J
                  \quad\text{for every ordered pair in }E             \tag{1}
\]
and each \(K_J\) has a normal subgroup of odd order and 2-power index. Then \(D_L=O(K_L)\) has the required properties. Indeed a subgroup of odd order in \(K_J\) lies in its normal odd subgroup of 2-power index, and \(O(K_L)\) is characteristic in \(K_L\). If any \(K_L\) is not a 2-group, O1 gives the binary exit. Condition (1) holds, in particular, when every line of \(E\) is constrained by [Constrained C1](Constrained.md).

## O3. A case of the weak-core alternative

Let \(p\) have \(e_p=m\ge4\) and \(\Sigma,A\) be the triple component and its stabilizer as in [Signals](Signals.md). Use (1) on **all marked pairs in \(\Sigma\)** and assume every \(K_L\) at a marked line has a normal odd subgroup of 2-power index. Then one obtains at least one of

* the binary exit at \(p=3,\ m=4\),
* \(W(p)\),
* every marked \(K_L=1\), in particular \(\Delta_0(p)\).

For a marked \(K_L\) not a 2-group, start at a triple through \(L\) and follow a path to a triple inside a realizing \(E\) in the chosen Sylow \(p\)-group. Nontriviality of \(D_L=O(K_L)\) on at least one line passes to the next triple. For the common plane \(U\) take a nontrivial Sylow subgroup of \(D_L\) invariant under \(U\), possible by the orbit count since \(D_L\) has order prime to \(p\). Coprime generation gives a line \(J\le U\) with \(C_{D_L}(J)\ne1\). By O2 this lies in \(D_J\), so induction along the path proves the assertion. Apply O2 at \(E\), with a maximal 2-local through it. Otherwise all values are 2-groups and [Signals S2](Signals.md) puts their join in \(O_2(A)\). In the zero case conjugate any rank-\(m\) group in a 2-local into the chosen Sylow \(p\)-group, making all of its lines marked. This proves the last assertion.

If every marked line is also constrained the last option forces a binary exit, at \(p=3\) with no further bound on \(m\) asserted. Take any realizing \(E\) in the chosen Sylow. If it has an extension, [Constrained C4–C5](Constrained.md) applies by descent. Otherwise any nontrivial \(C_Q(H)\) at a hyperplane \(H<E\) lies in \(K_L\) for any line \(L\le H\), by Constrained C3, impossible. Such a nontrivial subgroup exists by coprime generation and \(Q>1\).

There is a dual test. If (1) holds on all marked pairs and **every \(K_L\) has normal Sylow 2-subgroup**, the groups \(O_2(K_L)\) give a balanced assignment in Signals S2. Thus any even \(K_L\) implies \(W(p)\). If every marked \(K_L\) has odd order then \(\Delta_0(p)\) holds. With every marked line constrained, the same extension argument in the preceding paragraph gives the binary exit instead, since no nontrivial \(C_Q(H)\) can lie in an odd group.

All these deductions use the bounded searches of [Signals S5](Signals.md), finite counting and the order inductions of [Radicals](Radicals.md). There are at most \(2^n\) candidates for a rank-\(s\) subgroup on an \(n\)-element table. There is no soluble signalizer theorem or inference of a global completion from a single hyperplane.
