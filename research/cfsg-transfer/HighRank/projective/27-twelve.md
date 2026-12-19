# A fixed recognition problem of centralizer order 192

## 1. The exact extension

With the hypotheses of [26](26-balance.md), we prove that the group has order 95040 and supplies the sporadic certificate at zero-based index 1. First we match a specific centralizer, including its extension class. The ordinary theorem used at fixed size is [Held and Hrabě de Angelis, *A character-theory-free characterization of the Mathieu group* \(M_{12}\), J. Austral. Math. Soc. A 49 (1990), pp. 212–230](https://doi.org/10.1017/S1446788700030494). Their theorem on p. 212 assumes a finite nonabelian simple group with an involution whose centralizer is isomorphic to the centralizer of a 2-central involution in \(M_{12}\). It concludes that the simple group is \(M_{12}\). The description on [p. 213, §1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/4AA33314CC3D17AD187C8EF60963957D/S1446788700030494a.pdf/a-character-theory-free-characterization-of-the-mathieu-group-m12.pdf#page=2) is the centralizer used below.

Write \(X=C_G(z)\). By [25](25-central.md) and 26,
\[
          |X|=192,\quad Q\triangleleft X,\quad X/Q\simeq S_3,
          \qquad Z(Q)=Q'=\langle z\rangle .
\]
Keep \(b,c=b^d,\ i=b^2,\ v=bc\), and put \(h=tv\). The normal subgroup \(Q\) has involutory generators \(z,i,h,t,d\). The generator \(z\) is central, and the only nonidentity pair commutators are
\[
                        [h,t]=[i,d]=z .                           \tag{1}
\]
These are complete relations, since moving \(z\) to the front and sorting the four other letters gives at most 32 words. Put \(V=Q/\langle z\rangle\). We suppress bars for generators acting as vectors in \(V\).

Choose a subgroup of order three in \(N_X(Q)\cap N_X(E_*)\) inducing the nontrivial plane action of 25 §1. Such a subgroup exists since the image has order divisible by three and \(3^2\nmid192\). Its action preserves the two planes \(\langle i,h\rangle,\langle t,d\rangle\) in \(V\). Choose its generator \(r\) sending \(t\) to \(d\) in \(V\). It sends \(d\) to \(td\), and by (1) it sends \(i\) to \(h\) and \(h\) to \(ih\). The transposition represented by \(b\) in \(X/Q\) acts on \(V\) by
\[
                   i\mapsto i,\quad h\mapsto ih,\quad
                   t\mapsto it,\quad d\mapsto ihtd .              \tag{2}
\]
For example \(d^b=b^{-1}cd\) and \(b^{-1}c=iv\). The difference of (2) from the identity has rank two. Its kernel equals its image.

The extension of \(Q\) by \(S_3\) splits. Choose \(s\) in the coset \(Qb\) normalizing \(\langle r\rangle\), by Sylow conjugacy in \(Q\langle r\rangle\). Then \(r^s=r^{-1}\) by projecting. In particular \(s^2\in C_Q(r)=\langle z\rangle\), by the fixed-point-free action on \(V^\#\). There is an involution \(tb\) in the same coset. Write \(tb=u s\), with \(u\in Q\). Since \((us)^2=1\), the image of \(u\) in \(V\) is fixed by (2). It is thus in the image of the difference of (2) from the identity. Conjugating \(s\) by an appropriate element of \(Q\) gives \(tb\) or \(ztb\), both of square one. Thus \(s^2=1\), and \(\langle r,s\rangle\) maps isomorphically to \(S_3\).

## 2. Comparison, including the central factors in the actions

In the notation of the published §1, take the correspondence
\[
       (z,i,h,t,d)\longleftrightarrow(z_1,z_2,z_3,a,b).
\]
Here the letters on the right are the authors' generators. Their normal eight on the first three letters and their four on the last two satisfy exactly (1), by the given matrices. The two independent translations induced by the last two letters give order 32 for their product with that eight. The remaining order-three and order-two generators \(c,d\) of the paper generate \(S_3\) acting faithfully on the first eight modulo its first letter. They normalize the group of order 32 by the displayed conjugation rules on p. 213, and intersect it trivially, since the group of order 32 acts trivially on that plane. On the four-space they give respectively the action of \(r\) and (2). This comparison uses the action of \(d\) on \(b\) modulo \(z_1\), so the last central sign in the published formula is immaterial here.

For clarity, equality of these four-space actions suffices **after** the splitting checks. The kernel of \({\rm Aut}(Q)\to {\rm GL}(V)\) consists exactly of inner automorphisms and identifies with \(V\). Indeed it fixes \(z\) and changes each representative by a power of \(z\) depending linearly on its vector. Every such linear form occurs by the nonsingularity of the commutator form (1). In comparing the two actions of \(r\), their discrepancy thus belongs to this kernel. Since \(r-1\) on the kernel is invertible, conjugation by a member of the kernel makes the two actions equal. Once they agree, the two actions of \(s\) differ by a member of the kernel centralizing the common action of \(r\), because both invert it. This member is trivial. The two semidirect products are consequently isomorphic. In particular \(X\) satisfies the centralizer isomorphism in the published theorem.

## 3. Applying the ordinary theorem twice at bounded size

We separate the isomorphism type of the abstract simple group from the given presentation. Let \(J\) be the actual subgroup on the two degree-twelve permutations for row 1 of [SmallImages §§1–2 and 5](../balance/SmallImages.md). We use the following facts about the same two permutations and the same convention on signed words.

* They generate a group of order 95040 satisfying all three literal relators of row 1. The subgroup is simple. In the [finite checks](../balance/small_images.py) the nonidentity class lengths give the possible normal subgroup indices \(1,2,3,95040\) by the class-union test. In a quotient of order two or three the first generator is killed by its order five, and the second and third relators give both the fourth and the third power of the other generator equal to one.
* In that group the centralizer of \(t_0=(ab)^3\) has order 240 and contains a copy of \(S_5\) missing \(t_0\), by the 120 transitions with the two specified images in SmallImages §5. In particular \(t_0\) is an involution even without a separate order test. Its square belongs to this subgroup of index two and centralizes it, hence is trivial. Thus the centralizer is \(\langle t_0\rangle\times S_5\).

The latter gives the actual hypotheses of [23 §1](23-even.md) at \(q=5\), by taking the normal \(A_5\simeq{\rm PSL}_2(5)\). Its centralizer in \(S_5\) is trivial, and \(S_5\) acts with outer image of order two. Thus 23–26 and §§1–2 here apply also to \(J\). Both \(G\) and \(J\) are finite nonabelian simple and have the required centralizer. Applying the ordinary theorem to each gives \(G\simeq J\). No identification by the label on the input row is used.

For the transfer, (1) of 26 and [Fixed F4](../transfer/Fixed.md) give \(|G|\le(192^2)!\) in \(I\Sigma_1\). Take the tested property of a nonabelian simple table with an involution centralizer isomorphic to the fixed group of §§1–2, whose description uses only 192 elements. On the standard list of tables through that order, the preceding ordinary comparison proves existence of a table isomorphism to \(J\). By [Fixed F1 and F5](../transfer/Fixed.md) this gives the single arithmetic implication on arbitrary codes. Thus there is no transfer of an unbounded recognition theorem.

Finally [SmallOrders, Theorem S](../transfer/SmallOrders.md) gives the upper bound 95040 for the exact presentation of row 1. The lower bound and generation have just been matched. The surjection from the presentation onto \(J\) is therefore an isomorphism. Use [Fixed F3](../transfer/Fixed.md) to obtain the representatives and the positive generator transition derivations for this *fixed* table. Transporting along the isomorphism gives the output of [v2](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L446-L582) with tag 3 at index 1. Choose the identity first, relabelling the input first if required. The word calculation counts over the trivial subgroup with 159119 labels allocated and 95040 final live labels. It does not replace the first relator by separate orders for the two generators.
