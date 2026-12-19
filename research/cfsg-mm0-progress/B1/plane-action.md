# B1. Actions of maximal elementary abelian planes

Let \(G\) be nonabelian simple of odd order with all proper
subgroups solvable. A plane at \(p\) is elementary abelian of
order \(p^2\). Call it *maximal* if it is contained in no larger
elementary abelian subgroup of \(G\). For a given maximal plane
\(A\) at \(p\) and prime \(q\ne p\), let \(\mathcal R(A,q)\)
consist of the maximal, by inclusion, \(q\)-subgroups of \(G\)
normalized by \(A\). Put \(K(B)=O_{p'}(C_G(B))\) for a
\(p\)-subgroup \(B\ge A\).

We prove the following statements.

* Any two members of \(\mathcal R(A,q)\) meeting a common
  proper subgroup containing \(A\) nontrivially are conjugate
  under \(K(A)\).
* If \(q\mid|C_G(A)|\), all members are conjugate under \(K(A)\),
  and for each such member \(Q\) some Sylow \(p\)-subgroup
  \(P\ge A\) of \(G\) satisfies \(P\le N_G(Q)'\).
* In this last assertion, \(P\) centralizes \(Q\) if \(Q\)
  has rank at most two or contains a plane maximal within
  \(Q\).

The inputs are the [length-one theorem](length-one.md) and
the elementary \(p\)-group results of
[rank-three uniqueness](rank-three.md).

## 1. A local calculation

Let \(H<G\) contain \(A\). If \(Y\le H\) is a \(p'\)-group
normalized by \(A\), then
\[
                                Y\le O_{p'}(H).                       \tag{1}
\]
Pass to the quotient by \(O_{p'}(H)\). Its Sylow \(p\)-subgroup
\(S\) is normal and self-centralizing by length one and
solvability. Identify \(A\) with its image, which is still
maximal elementary abelian in \(S\) because a Sylow of \(H\)
containing \(A\) maps isomorphically to \(S\).
The image of \(Y\) centralizes \(A\), since commutators lie
in both \(S\) and that image. It centralizes \(C_S(A)\),
because all elements of order \(p\) there lie in \(A\),
by the automorphism test of [rank-three uniqueness, §1](rank-three.md)
and Cauchy's theorem. For any subgroup \(D\ge A\) centralized
by the image of \(Y\), all differences on \(N_S(D)\) lie in
\(C_S(D)\le C_S(A)\). Such differences are fixed, hence
trivial by coprimality. Ascending by normalizer growth shows
that the image centralizes \(S\), proving (1).

In particular all \(p'\)-subgroups of \(C_G(B)\), for any
\(B\ge A\) a \(p\)-group, lie in \(K(B)\). In applying (1)
to this claim take \(H=B C_G(B)\), a proper subgroup since
it normalizes \(B\). Its \(p'\)-core lies in \(C_G(B)\)
since \(B\) is normal, and is normal there.

Within any \(H<G\) containing \(A\), the maximal
\(A\)-invariant \(q\)-subgroups of \(H\) are precisely the
\(A\)-invariant Sylow \(q\)-subgroups of \(O_{p'}(H)\).
Indeed (1) gives containment. If an invariant \(q\)-subgroup
is not Sylow there, take its normalizer in \(O_{p'}(H)\).
By normalizer growth this has a strictly larger Sylow at
\(q\), containing the given subgroup. Some such Sylow is
\(A\)-invariant by orbit counting since their number divides
\(|O_{p'}(H)|\). Two invariant Sylows have a conjugating
element fixed by \(A\), since the set of conjugating elements
in \(O_{p'}(H)\) is a coset of a subgroup of order prime to
\(p\). This fixed conjugator belongs to \(K(A)\) by the
preceding paragraph.

## 2. Relative transitivity

Suppose two members \(Q_1,Q_2\) of \(\mathcal R(A,q)\) have
nontrivial intersection \(D\). If they need not be
\(K(A)\)-conjugate choose a counterexample with \(|D|\)
largest. The proper subgroup \(H=N_G(D)\) contains \(A\)
and \(N_{Q_i}(D)>D\) for each \(i\). In \(H\), extend each
of these latter groups to a maximal invariant \(q\)-subgroup.
By Section 1 these extensions are conjugate by a member
\(c\in K(A)\cap H\). Conjugate the second to the first, and
extend the first globally to \(R\in\mathcal R(A,q)\).
Then \(Q_1\cap R\) and \(Q_2^c\cap R\) both have order
larger than \(|D|\). Thus \(Q_1,Q_2^c\) are both conjugate
to \(R\) under \(K(A)\), a contradiction.

Now suppose \(Q_1,Q_2\) only meet a common proper subgroup
\(H\ge A\) nontrivially. Apply the same extension in \(H\)
to \(Q_i\cap H\) and conjugate to arrange equality of
extensions. Extend the common group globally. It intersects
\(Q_1\) and the adjusted \(Q_2\) nontrivially, proving
relative transitivity.

Assume \(q\mid|C_G(A)|\), choose \(z\in C_G(A)\) of order
\(q\), and fix a member of \(\mathcal R(A,q)\) containing
\(z\). For any other member \(Q\) there is a line
\(L\le A\) with \(C_Q(L)\ne1\). Indeed \(Q\ne1\) and on
the nonzero elementary abelian group \(\Omega_1 Z(Q)\)
the action has a weight over a splitting field whose kernel
contains a line. A nonzero fixed dimension descends to
\(\mathbb F_q\) by row reduction. Now \(C_G(L)\) is a
common proper subgroup containing \(A\) and meeting \(Q\)
and the chosen member nontrivially. This proves full
transitivity.

## 3. Lifting the acting subgroup

Continue to assume \(q\mid |C_G(A)|\). Fix a global Sylow
\(P\) at \(p\) containing \(A\). Ascend from \(A\) to \(P\)
through subgroups each normal in the next, possible by
normalizer growth. For any term \(B\), let
\(\mathcal R(B,q)\) denote the maximal \(B\)-invariant
\(q\)-subgroups of \(G\). We show inductively that this is
one \(K(B)\)-orbit and is contained in \(\mathcal R(A,q)\).

The starting assertion is Section 2. For a step
\(B\triangleleft B_1\), \(B_1\) acts on the one
\(K(B)\)-orbit \(\mathcal R(B,q)\), since it normalizes
\(B\) and \(K(B)\). The orbit size is prime to \(p\), so
some member is fixed. Such members are nontrivial. They are
conjugate under \(C_{K(B)}(B_1)\) by taking a fixed point
in the coset of conjugating elements, of order prime to \(p\).
This centralizer lies in \(K(B_1)\) by Section 1.

These fixed members are exactly \(\mathcal R(B_1,q)\).
Indeed the forward inclusion holds by maximality under \(B\).
Conversely any \(R\in\mathcal R(B_1,q)\) is nontrivial
because of the fixed members just found. If it lies properly
in a member \(Q\) of \(\mathcal R(B,q)\), then
\(N_Q(R)>R\) and this subgroup is \(B\)-invariant, hence
\(A\)-invariant. By (1) it lies in \(O_{p'}(N_G(R))\).
The latter therefore has a Sylow \(q\)-subgroup larger than
\(R\), containing \(R\) by normality, and one such is
\(B_1\)-invariant by orbit counting. This contradicts
maximality and proves the induction.

For \(Q\in\mathcal R(P,q)\), its conjugates under \(N_G(P)\)
are thus obtained using \(K(P)\), giving
\[
           N_G(P)=K(P)(N_G(P)\cap N_G(Q)).
\]
As \(P\le N_G(P)'\) by [length one, §4](length-one.md) and
\(K(P)\) is a normal \(p'\)-group in \(N_G(P)\), this implies
\[
                             P\le N_G(Q)'.
\]
Indeed the image of \(P\) in the abelianization of the
intersection is represented by elements in \(K(P)\) in that
intersection, so is trivial. Finally every member of
\(\mathcal R(A,q)\) is conjugate to this \(Q\) under \(K(A)\).
Transporting \(P\) preserves the inclusion \(A\le P\),
proving the second assertion.

## 4. Automorphisms of groups with a maximal plane

For a finite \(q\)-group \(Q\) with \(q\) odd, suppose \(Q\)
has rank at most two or has a maximal plane. Then the derived
subgroup of every odd solvable subgroup of
\(\operatorname{Aut}(Q)\) is a \(q\)-group. In rank at most
two this was proved in [the Hall argument, §2](sigma-core.md),
using the two characteristic sections. For rank at least
three we prove the stronger facts that the full automorphism
group has derived subgroup a \(q\)-group and its elements
of order prime to \(q\) have orders dividing \(q-1\).

Let \(B\) be a maximal plane in \(Q\) of rank at least three,
and \(Z_0=\Omega_1 Z(Q)\). We have \(Z_0\le B\) by maximality,
and \(|Z_0|=q\), since a central plane could be extended
by any element of order \(q\) outside it. Also \(B\) cannot
be normal in \(Q\). Otherwise take any elementary abelian
\(E\le Q\) of order \(q^3\). Since \(|\operatorname{GL}_2(q)|\)
has \(q\)-part \(q\), \(C_E(B)\) has rank at least two.
By maximality it lies in \(B\), hence equals \(B\), forcing
\(B\le E\), impossible.

Choose a characteristic subgroup \(D\) of \(Q\) of largest
order with \([D,Q]\le Z(D)\). Then \(C_Q(D)\le D\).
Otherwise \(C_Q(D)/Z(D)\) is nontrivial and has a nontrivial
fixed subgroup for the action of \(Q\) by orbit counting.
Its preimage \(U\) in \(C_Q(D)\) is characteristic in \(Q\)
and \([U,Q]\le Z(D)\), giving the larger characteristic
subgroup \(DU\) with \([DU,Q]\le Z(D)\le Z(DU)\).

Let \(T\) consist of the elements killed by \(q\) in \(D\).
By the class-two formula it is a characteristic subgroup,
and \([T,Q]\le Z(T)\). An automorphism of prime order
different from \(q\) fixing \(T\) pointwise fixes \(D\)
by [the automorphism test, §1](rank-three.md). Its differences
on \(Q\) lie in \(C_Q(D)\le D\), so are trivial. Thus the
pointwise stabilizer of \(T\) is a \(q\)-group.

Choose \(b\in B\setminus Z_0\). We have \(C_T(b)=Z_0\),
since \(Z_0\le C_Q(D)\le D\), and elements of \(C_T(b)\)
lie in \(B\) by maximality. If \(C_T(b)=B\), then
\(Z(T)\le B\). Now \(Z(T)=B\) would make \(B\) normal,
whereas \(Z(T)=Z_0\) would give \([B,Q]\le Z_0\),
again making \(B\) normal. This proves the equality.

Form \(T_0=T,\ T_{i+1}=[T_i,Q]\). At each nontrivial term
\(T_i\) normality gives \(Z_0\le T_i\), so \(C_{T_i}(b)\)
has order \(q\). The differences \(y^{-1}y^b,\ y\in T_i\)
therefore attain exactly \(|T_i|/q\) values, all in
\(T_{i+1}\). This latter subgroup is strictly smaller
than \(T_i\) by nilpotence. Hence every nontrivial layer
of this characteristic series has order \(q\). Any
prime-to-\(q\) automorphism trivial on the layers fixes
\(T\) pointwise by induction upwards, since differences
in a fixed layer subgroup vanish by coprimality. The
kernel of all layer actions is therefore a \(q\)-group,
and the quotient embeds in a product of copies of
\(\mathbb F_q^\times\). This proves both strengthened
assertions.

Applying the automorphism assertion to the image of \(N_G(Q)\)
on \(Q\) proves that \(P\le N_G(Q)'\) in Section 3 centralizes
\(Q\) under either rank hypothesis. \(\square\)

## 5. Bounds and comparison

The maximality arguments range over subgroup masks of a
single finite group table, with conjugation and the displayed
centralizers computed in that table. Section 2 uses one
maximum among pairs of such masks. Section 3 ascends a chain
of length at most \(|G|\), recording the orbits and fixed
conjugators. Section 4 tests characteristic subgroups by
permutations of the \(q\)-group and descends a chain of
length at most \(|Q|\). Splitting the one elementary action
in Section 2 requires only a finite splitting field for
\(X^p-1\). These operations are bounded searches or
inductions with existential computation traces in \(I\Sigma_1\).

Compare [SupportedPlaneSylowNormalizer](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/SupportedPlaneSylowNormalizer.lean),
[NarrowSupportedPlaneCentralizesQSubgroup](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/NarrowSupportedPlaneCentralizesQSubgroup.lean)
and [HighRankMaximalPlaneCommutatorPrimePower](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/HighRankMaximalPlaneCommutatorPrimePower.lean).
The proof uses (1) for the three orbit arguments and
constructs the needed characteristic chain directly.
