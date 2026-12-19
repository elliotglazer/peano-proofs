# When the whole point group consists of shears

Assume the hypotheses of [Irreducible](Irreducible.md) with \(w\ge5\). Use [Tensor](Tensor.md) and [Maximal](Maximal.md), writing \(n=w-1\).

**Theorem.** Suppose \(\tau_v=0\) for some class vector \(v\). Then in its action on \(V\), \(\Gamma\) is the full stabilizer of an unordered pair of complementary totally singular \(w\)-spaces. Moreover \(G\) has a 2-local of elementary 3-rank at least
\[
                             1+\lfloor w/2\rfloor ,
\]
whereas \(M_x\) has elementary 3-rank \(\lfloor w/2\rfloor\). In particular the actual \(\mathrm{GF}(2)\) witness of B8 cannot have \(\tau_v=0\) at even one point.

## 1. Opposite pairs

Let \(\mathcal O=\Gamma v\). For \(p\in\mathcal O\), \(D_p=H_p\) consists of all the shears at \(p\) with parameters in the totally singular \(n\)-space \(Y_p\). Thus
\[
                    F_p=\operatorname{Fix}_V D_p=\widetilde Y_p,\qquad
                    F_p\cap X_p=\langle p\rangle .
\]
Indeed \(\widetilde Y_p\), the full inverse image of \(Y_p\) in \(p^\perp\), is maximal singular of dimension \(w\). The first equality follows from the shear formula, the second from the transvections on \(X_p\). For opposite points \(v,u\), meaning \((v,u)=1\), use the representatives of their parameters in \(J=\langle v,u\rangle^\perp\).

There must be an opposite pair for which \(Y_v\ne Y_u\). Suppose equality holds throughout. Fix an opposite pair and write \(Y=Y_v=Y_u\), \(P=\langle v,u\rangle+Y\). Every opposite \(z\) of \(v\) satisfies
\[
               F_z=\langle z\rangle+\{a+(z,a)v:a\in Y\}.                 \tag{1}
\]
If \(z\notin P\), then \((z,-)|_Y\ne0\) since \(Y=Y^\perp\) in \(J\). We may replace \(z\) by \(s(v,b)z=z+b+(z,b)v\), \(b\in Y\), to arrange \((z,u)=1\), keeping the same functional on \(Y\) and still outside \(P\). Formula (1) then also holds with \(u\) in place of \(v\). Intersecting the two descriptions with \(P\) forces \((z,-)|_Y=0\), a contradiction. Thus every opposite of \(v\) belongs to \(P\), and these opposites together with \(v\) span \(P\) since \(u^{D_v}=u+Y\).

For any opposite pair the span so obtained is the same at both ends of the pair by symmetry. Hence on every component of the graph of opposite points this span equals the span of the whole component. The component spans are pairwise perpendicular and together span \(V\) by irreducibility. Each is therefore nonsingular, contrary to the radical \(Y\) of \(P\).

Fix a pair with \(Y_v\ne Y_u\). They are maximal singular in \(J\), so there exist \(a\in Y_v,b\in Y_u\) with \((a,b)=1\). Put
\[
                     h=s(v,a)s(u,b)s(v,a).
\]
This involution interchanges \(v,b\) and \(u,a\), fixing the perpendicular of their four-space. In particular \(a\in\mathcal O\) and \(D_v\) fixes \(a\). Hence \(D_v\) preserves \(X_a\), which is complementary to \(X_v\) by [Orbits §1](Orbits.md). On \(X_a\) it acts dually to its action by all additions with center \(v\) on \(X_v\). Therefore
\[
                        \dim(F_v\cap X_a)=w-1 .
\]
As \(F_a\cap X_a=\langle a\rangle\), it follows that \(\dim(F_v\cap F_a)\le2\). But \(F_a=hF_u\), so \(F_v\cap F_a\) contains \(v,a\) and \(Y_v\cap Y_u\). The last space is fixed by \(h\) and disjoint from \(\langle v,a\rangle\), as \(a\notin Y_u\). Consequently \(Y_v\cap Y_u=0\).

## 2. The unordered pair

Put
\[
                       W=\langle v\rangle+Y_u,\qquad
                       Z=\langle u\rangle+Y_v .
\]
These are complementary totally singular \(w\)-spaces paired dually. Both \(D_v,D_u\) preserve them. On \(W\) the two groups give respectively all additions with center \(v\) fixing \(v\), and all maps fixing \(Y_u\) pointwise and sending \(v\) to \(v+b\), \(b\in Y_u\). These generate \(\mathrm{GL}(W)\) by elementary row additions, since additions between two other basis directions are commutators of additions through \(v\). Their action on \(Z\) is forced to be dual.

We have \(X_v=W\). Indeed in \(v^\perp/\langle v\rangle\) its image is complementary to \(Y_v\), hence the graph of a map \(Y_u\to Y_v\) invariant under the full \(\mathrm{GL}(Y_u)\) just obtained. The only such map to the dual is zero in dimension at least three. A nonzero invariant map would be an isomorphism by transitivity, while the stabilizer of a nonzero functional fixes no nonzero vector, by all additions from the quotient into its kernel and the full linear action on that kernel. This proves the assertion. The same argument gives \(X_u=Z\).

By transitivity on each summand, \(W^\#\cup Z^\#\subseteq\mathcal O\), with \(X_p\) the summand of \(p\) and \(F_p\) the line of \(p\) plus its perpendicular in the other summand. There is no mixed class vector \(t=a+b\) with \(a\in W^\#, b\in Z^\#\). Singularity forces \((a,b)=0\), so \(t\in F_a\cap F_b\). Thus \(D_a,D_b\) both preserve \(X_t\), and [Orbits §1](Orbits.md) makes \(X_t\) disjoint from both \(X_a=W,X_b=Z\). Its graph would give an isomorphism \(W\to Z\) for \(D_a\). Their fixed spaces have dimensions one and \(w-1\), respectively, impossible.

The two summands are now intrinsic. They are the maximal subspaces consisting of zero and class vectors. Thus \(\Gamma\) permutes them, and interchanges them by irreducibility. It contains their full individual stabilizer \(\mathrm{GL}(W)\) on the dual pair, so is their full unordered stabilizer. In particular a 3-subgroup acts inside \(\mathrm{GL}(W)\). By [Width §1](../../B8/Width.md) the 3-rank of this group is at most \(\lfloor w/2\rfloor\), with equality by rotations on disjoint binary planes. This is also the rank of \(M_x\), since the normal kernel on \(V\) has 2-power order.

## 3. Two elementary subgroups through every class member

At \(x\), take the full inverse images of \(W,Z\) in \(Q_x\). These are elementary groups of rank \(w+1\), and every nonidentity member belongs to the class. Transport the unordered pair to every class member, and call the resulting family \(\mathcal A\). Through each \(x\) there are exactly its original two groups. Indeed if \(P\) is one of the groups at \(x\) and \(y\in P-\langle x\rangle\), then \(Q_x\cap Q_y=P\) by the description of \(X_v\) at \(x\). Reversing \(x,y\) shows that this same \(P\) is one of the groups at \(y\). In particular two distinct members of \(\mathcal A\) intersect in at most one nonidentity element.

For \(P\in\mathcal A\),
\[
                         C_G(P)=P,\qquad N_G(P)/P=\mathrm{GL}(P)           \tag{2}
\]
in the conjugation action. Indeed the centralizer fixes some \(x\in P^\#\) and fixes one summand at \(x\) pointwise, so lies in \(Q_x\), where its equality to \(P\) follows by nonsingularity. For each \(a\in P^\#\), \(Q_a\) normalizes \(P\) and gives all transvections with center \(a\) by the extraspecial commutator pairing. These generate the full linear group. Moreover \(Q_a\) is the entire preimage of this group of additions with center \(a\), by order.

## 4. A normalizer of larger 3-rank

Fix a plane \(L\le P\) and name its three points \(x,y,z=xy\). For \(t\in L^\#\), let \(R_t\) be the member of \(\mathcal A\) through \(t\) other than \(P\), and let
\[
                              B_t=C_{R_t}(L).
\]
Each \(B_t\) has rank \(w\) by the dual pairing at \(t\). They meet pairwise trivially, since \(R_x\cap R_y\le Q_x\cap Q_y=P\) and \(R_t\cap P=\langle t\rangle\).

The three groups commute pairwise. At \(x\) the action of \(B_y\le C_{Q_y}(x)\) on \(V_x\) is by \(D_{y\langle x\rangle}\), whose parameters are in the summand represented by \(R_x\) and perpendicular to \(y\langle x\rangle\). The shear formula therefore gives \([B_x,B_y]\le\langle x\rangle\). At \(y\) it gives \([B_x,B_y]\le\langle y\rangle\). The other two pairs are identical calculations.

Let \(E=B_x B_y\), elementary of rank \(2w\). We claim that \(E\) depends only on \(R_x,B_x\), that it contains \(B_z\), and that
\[
                     \mathcal X\cap E=B_x^\#\ \cup B_y^\#\ \cup B_z^\#.    \tag{3}
\]
In fact \(B_y\) normalizes \(R_x\), since it centralizes \(x\) and fixes the whole \(B_x\) pointwise, preventing a swap of the two groups through \(x\). Its action on \(R_x\) is faithful by (2) and \(B_y\cap R_x=1\), and realizes all additions from \(R_x/B_x\) into \(B_x\) by order. For a nonidentity such addition the center is some \(b\in B_x^\#\). All its lifts in \(N_G(R_x)\) are in \(Q_b\) by §3. The class members among these lifts number exactly two, differing by \(b\). Indeed in \(Q_b/\langle b\rangle\) the lifts over this addition differ by arbitrary vectors of the summand \(R_x/\langle b\rangle\). Their component on the other summand is a fixed nonzero vector, so only that vector itself is in the class, with its two lifts. Both lifts lie in \(E\), since one belongs to \(B_y\) and \(b\in B_x\).

This describes \(E\) intrinsically as generated by \(B_x\) and the class lifts of those nonidentity additions. Applying the same proof with \(z\) gives \(B_x B_z=E\), with \(B_z\) supplying the second lift in every case by disjointness. This proves (3).

Now \(N_G(E)\) permutes the three summands in (3) as an unordered triple. Indeed these are the only \(w\)-spaces whose nonzero vectors all belong to that union. Any other such space would be covered by its three proper subspaces of intersection, pairwise meeting only in zero. If the largest intersection has dimension \(j\ge2\), the others have dimension at most \(w-j\), and
\[
                   2^j+2\cdot 2^{w-j}-2<2^w\quad(2\le j<w,\ w\ge5).
\]
For \(j=1\) the bound is immediate too. Identify \(E\) with \(B_x\oplus B_x\) so that the three spaces are the two summands and the diagonal. The stabilizer in \(\mathrm{GL}(E)\) of this triple is the direct product of the common \(\mathrm{GL}(B_x)\) action and the binary \(\mathrm{GL}_2(2)\simeq S_3\) on the two coordinates. Indeed the latter realizes all permutations, and fixing all three forces equal diagonal actions.

The image of \(N_G(E)\) is this full product. The stabilizer of \(L\) in \(N_G(P)\) acts as all of \(S_3\) on \(L^\#\) by (2), and permutes the three corresponding \(B_t\), hence normalizes \(E\). The stabilizer of \(B_x\) in \(N_G(R_x)\) normalizes \(E\) by its intrinsic description and induces the full \(\mathrm{GL}(B_x)\) on \(B_x\). Its permutation on the other two members has order at most two. Its derived subgroup therefore has trivial permutation and still induces the full linear group, which is perfect by the elementary commutator calculation through a third basis vector. These two images give the full product.

Finally \(C_G(E)\) is a 2-group. It fixes \(x\), and on \(V_x\) fixes the hyperplane \(B_x/\langle x\rangle\) in one summand pointwise. This prevents a swap, and the pointwise hyperplane stabilizer in the binary linear group on that summand is a group of additions, a 2-group. The kernel \(Q_x\) is also a 2-group. Thus an elementary abelian 3-subgroup of rank \(1+\lfloor w/2\rfloor\) in the product lifts isomorphically by taking a Sylow 3-subgroup of its inverse image. The normalizer is a 2-local, proving the theorem.

## 5. Scope and checks

The additional rank premise for applying the contradiction is exactly that the maximal 2-local \(M_x\) realizes \(e_3\), as in the [witness definition](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/GL83LocalCore.lean#L48-L55) and [Width](../../B8/Width.md). No full-rank equality \(e_3=w\) was assumed. The extra 3-rank works for both parities of \(w\). Using only \(N_G(P)\) in (2) would give \(\lfloor(w+1)/2\rfloor\) and lose the strict inequality at even width.

This case starts with an irreducible action on the unordered pair, so the [invariant-summand argument](../../B8/Linear.md) cannot simply be invoked. In particular each class member lies in two members of \(\mathcal A\), and the subgroups \(Q_a\) normalize the member through \(a\) used in (2), while \(M_a\) can interchange the two. The comparison with the [source semilinear residual](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S12InspUse.lean#L24-L44) concerns the final obstruction, without using that identification as an input. The proof of (3) checks actual class lifts and the proof of the last inequality checks the kernel before lifting 3-subgroups. No splitting assumption on a normalizer extension is needed.

Input versions include [Maximal](Maximal.md) at SHA-256 **F100045572A50E5CE49E42F3748160AAC12EDEEA6274722F70EBAB2C2B9EE657**, [Orbits](Orbits.md) at **A489DA039591180FEAD611100E86AF235CD8FD1A3EC0E620CB0A1BECA3263D74**, [Width](../../B8/Width.md) at **46D9F793113B899E4C72869A5F1097610DE848936B49D8706E80FBA810ED419A** and [Linear](../../B8/Linear.md) at **966A0AC7A47DD97EDC37335B9D8701E317F4CFD1497FAA86A8B11ADFE06CF56F**. A nonzero trilinear form with a proper nontrivial radical is a different case.
