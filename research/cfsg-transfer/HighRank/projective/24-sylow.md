# The Sylow structure in the even outer case

## 1. Ascent at the inner four

Retain the two local possibilities in [23 §§1–2](23-even.md), including (1)–(3). Thus \(S\) has order sixteen, \(E=\langle t\rangle K\) is the eight on the inner four \(K\), and \(E-\{1\}\) consists of \(K^\#\subset\mathcal Z\) and \(tK\subset\mathcal T\), with the two classes disjoint.

**Result.** The nonsplit case is impossible. In the split case a Sylow two-subgroup of \(G\) has the form
\[
       B\rtimes\langle t,d\rangle,\qquad
       B=C_4\times C_4,\quad
       t\text{ inverts }B,\quad d\text{ interchanges the factors}.
                                                               \tag{1}
\]
All involutions in the Sylow subgroup belong to the two classes \(\mathcal T,\mathcal Z\). The central involution and the remaining involutions of \(B\) belong to \(\mathcal Z\), as do certain other involutions described in §5. Both types of outer involution in \(C_G(t)\) belong to \(\mathcal T\). The centralizer of \(t\) has two-part sixteen, that of \(z\) has two-part 64.

Set \(N=N_G(K)\), and \(N_0\) the subgroup acting evenly on \(K^\#\). Run the ascent of [22 §3](22-dihedral.md) in \(N_0\) from \(E\). Write \(A\) for the resulting Sylow subgroup of \(N_0\), thus also Sylow in \(C_G(K)\). In both cases under consideration
\[
                              |A|\ge32 .                         \tag{2}
\]
In the nonsplit case we are at the end of 23 §4, where \(K\) is normal in a Sylow subgroup of \(G\) of order at least 64. In the split case (5) of 23 applies and \(N_G(E)\le N\) by (3) there.

We recall the conclusions needed from 22 §§3–4 and verify their use here. Put \(\Phi=\Phi(A)\). Then
\[
 A/\Phi\simeq C_2^3,\qquad t^A=t\Phi,\qquad
 \Phi\simeq C_{2^r}\times C_{2^r},\qquad K=\Phi[2]\le Z(A)
                                                               \tag{3}
\]
with \(r\ge1\), and \(t\) inverts \(\Phi\). In fact \(E\) is Sylow in \(C_{N_0}(t)\) by 23 (2), and there is the required three-cycle fixing \(t\) in the normalizer of \(E\) there. In the split case \(t\) has no square root in \(G\) by its central coordinate in \(S\). In the nonsplit case it does have a square root in \(G\), but **none in \(N_0\)**. Indeed an element squaring to \(t\) in \(N_0\) belongs to \(C_{N_0}(t)\), whose Sylow two-subgroups are elementary abelian. This is precisely the root exclusion needed in the ascent.

To apply the remaining reasoning from 22, note that at \(a\in\mathcal T\cap A\) we need \(|C_A(a)|=8\). The four \(K\) centralizes \(a\) and misses \(\mathcal T\). The simultaneous centralizer of \(a,K\) in a Sylow two-subgroup of \(C_G(a)\) containing \(C_A(a)\) has order eight. Indeed \(K\) projects injectively to the dihedral quotient of order eight by \(\langle a\rangle\), and the centralizer of a four in this quotient is the four itself. As \(C_A(a)\) contains \(\langle a,K\rangle\), this proves the equality.

As in 22, the ascent supplies an induced three-cycle \(y\) on \(A/\Phi\) fixing the image of \(t\). Let \(B/\Phi\) be its invariant complementary plane. Then \(B\) contains no member of \(\mathcal T\). Indeed, if \(a\) were such, it would be outside \(\Phi\) by 23 (3), and \(a^A=a\Phi\) by the fixed order just proved. Transport by \(y\) would make every member of \(B-\Phi\) an involution inverting \(\Phi\), so inversion would be trivial and \(B\) elementary of order sixteen. This would contradict \(|C_A(a)|=8\).

Consequently the image of \(N_{N_0}(A)\) on \(A/\Phi\) has order three, since order 21 would give transitivity on the nonzero vectors. It identifies with its image on \(K\) by the Frattini kernel lemma and Sylow adjustment inside \(C_G(K)\). This proves that the order-three action on \(K\) is irreducible, giving the equal exponents in (3). The action extends to the full symmetric group in \(N_N(A)\), with the transposition preserving \(B/\Phi\) and the image of \(t\). Adjustment by \(A\) fixes \(t\) itself. Thus a Sylow subgroup of \(N_N(A)\cap C_G(t)\) through \(E\) has order sixteen by (2) of 23. In the split case choose the outside reflection \(d\) of order two there. In the nonsplit case choose the lift there of an outside reflection with \(d^2=t\). This yields
\[
        P=A\langle d\rangle\in{\rm Syl}_2(N),\qquad
        B\triangleleft P,\quad A=B\langle t\rangle,\quad [d,t]=1 .
                                                               \tag{4}
\]
In particular \(d\) is a transposition on both \(K\) and \(B/\Phi\). For later use take the above lift \(y\) in \(N_{N_0}(A)\cap C_G(t)\) inducing the order-three action. It normalizes \(B\) and its action on \(K\) has order three.

## 2. Transfer and the height of the two cyclic factors

In the nonsplit case \(P\) is Sylow in \(G\) by the normal-four conclusion of 23 §4. Its quotient by \(B\) is cyclic of order four, with image of \(t\) the unique involution. No conjugate of \(t\) lies in \(B\). Thus every conjugate of \(t\) lying in \(P\) has that same quotient image. Transfer at \(t\) contradicts perfectness. This completes the nonsplit case of 23.

From now on the case is split, so \(P/B\) is a four. Whenever \(P\) is Sylow in \(G\), transfer at \(t\) into each of the two index-two subgroups \(B\langle d\rangle,B\langle td\rangle\) proves
\[
                            d,td\in\mathcal T .                   \tag{5}
\]
Indeed \(B\) misses this class and all involutions of \(dB\) are conjugate under \(B\), as are those of \(tdB\). This is the successive fixed-line calculation in 22 §4. Both actions on \(B/\Phi\) are transpositions, and on each elementary layer of the square series of \(\Phi\) the action identifies with that on \(K\) by powering. The calculation also shows
\[
                         |C_B(d)|=2^{r+1}.
\]
At each step a fixed coset lifts to a fixed element because if \(b^d=bw\) in the layer then \(w\) is fixed by \(d\) and thus belongs to the image of \(d-1\). The \(r+1\) layers each give two fixed elements. It follows that
\[
             P\in{\rm Syl}_2(G)\quad\Longrightarrow\quad
             2^{r+3}=|C_P(d)|\le16,\quad r=1.                   \tag{6}
\]

Suppose \(r\ge2\). Then \(K\) is characteristic in \(P\), as we show next. Write \(Z_2(P)\) for the preimage of the center of \(P/Z(P)\). Since \(t\) inverts \(\Phi\), the central subgroup of \(P\) inside \(\Phi\) is \(C_K(d)\). In fact
\[
                           Z_2(P)[2]=K .                         \tag{7}
\]
For detail, \(A\) centralizes \(\Phi/\Phi^2\). Its action on that plane is a two-subgroup normalized by the three-cycle \(y\), hence trivial. Also \([A,t]\) covers \(\Phi\) as a set of commutators by (3). Thus
\[
                 B/\Phi\longrightarrow\Phi/\Phi^2,\qquad
              b\Phi\longmapsto [b,t]\Phi^2
\]
is a linear isomorphism. It is well defined since \(t\) inverts \(\Phi\), and surjectivity follows since any element of \(A\) lies in \(B\) or \(Bt\). In particular every member of \(A\) outside \(\Phi\langle t\rangle\) has commutator with \(t\) of order \(2^r\). No element outside \(A\) is central since it acts nontrivially on \(K\). Inside \(\Phi\langle t\rangle\) the coset \(t\Phi\) is noncentral by its action on \(\Phi\). Consequently \(Z(P)=C_K(d)\). Elements outside \(A\) are not central even modulo this center by their action on \(B/\Phi\). Every member of \(t\Phi\) is conjugate in \(A\) to \(t\), and so has a commutator of order \(2^r>2\) with \(B\). These observations give \(Z_2(P)\le\Phi\). Conversely \(K\le Z_2(P)\) since the transposition has image of \(d-1\) equal to its fixed line. This proves (7).

Now \(N_G(P)\le N_G(K)\), making \(P\) Sylow in \(G\) by normalizer growth, contrary to (6). Thus \(r=1\).

## 3. The two possibilities at height one

Now \(\Phi=K\), and \(B\) has order sixteen with central \(K\). The commutator on \(B/K\) is an alternating binary bilinear map into \(K\). The order-three element \(y\) fixes its value on a basis, since its determinant on \(B/K\) is one. Since \(y\) has no nonzero fixed point on \(K\), \(B\) is abelian. Its square map \(B/K\to K\) commutes with \(y\) and is either zero or bijective. Thus \(B\) is elementary abelian or \(C_4\times C_4\).

In the latter case \(t\) inverts \(B\). Indeed \(bK\mapsto [b,t]\) and \(bK\mapsto b^2\) are isomorphisms \(B/K\to K\), both commuting with \(y,d\). Their ratio on \(K\) centralizes the full symmetric group in \({\rm GL}_2(2)\), hence is trivial. Also \(d\) interchanges a basis, by taking \(b,b^d\) with independent images modulo \(K\). The centralizers in \(B\) of \(t,d,td\) have order four and their simultaneous fixed group has order two. An abelian subgroup of \(P\) projecting nontrivially to \(P/B\) thus has order at most eight, by intersecting with \(B\) and counting the image. Hence \(B\) is characteristic in \(P\), so \(K=B[2]\) is characteristic as well. This makes \(P\) Sylow in \(G\), proving (1) and (5) in this case.

Suppose instead that \(B\) is elementary abelian. As a module for \(P/B=\langle tB,dB\rangle\) it is the regular binary module. To see this, let \(X=t-1,\ Y=d-1\) denote the linear differences on \(B\), temporarily writing \(B\) additively. They commute and have square zero. The image of \(X\) is \(K\) and \(Y\) is nonzero there. Thus for a vector \(b\) with \(XYb\ne0\), the four vectors
\[
                           b,\ Xb,\ Yb,\ XYb
\]
are independent by successively applying \(XY,X,Y\). Identify \(B\) with the additive group of the ring
\[
                \mathscr R=\mathbb F_2[X,Y]/(X^2,Y^2)
\]
using this basis. The actions of \(t,d\) are multiplication by \(1+X,1+Y\). For each nonidentity \(a\) of \(P/B\), \(C_B(a)=[B,a]\) is a plane. In particular all involutions of each of the three nonidentity cosets of \(B\) are conjugate under \(B\). The simultaneous fixed group is the line spanned by \(XY\). As in the preceding paragraph \(B\) is the unique abelian subgroup of order sixteen in \(P\).

## 4. Excluding the elementary abelian possibility

Retain \(B\) elementary abelian and \(P\) of order 64 as in §3. We first show \(P\) is Sylow in \(G\). Otherwise take a two-group \(P_1\) in \(N_G(P)\) containing \(P\) with index two. Since \(B\) is characteristic in \(P\), \(P_1\) permutes the three nonzero cosets modulo \(B\). It cannot fix \(tB\). Otherwise, since all its involutions are conjugate by \(B\), an element outside \(P\) could be adjusted to centralize \(t\), whereas \(C_P(t)\) already has order sixteen. Thus \(P_1\) interchanges \(tB\) with one other coset and fixes the last. The fixed coset cannot contain a member of \(\mathcal T\), by the same argument using the centralizer of order sixteen of its representative in \(P\). Replacing \(d\) by \(td\) and using the corresponding regular basis if necessary, we may suppose \(P_1\) interchanges \(tB,dB\), fixing \(uB=tdB\).

No involution \(w\in P_1-P\) belongs to \(\mathcal T\). To prove it, its action on \(\mathscr R\) has the form of interchanging \(X,Y\) followed by multiplication by a unit \(c\). Indeed, after removing the interchange, a linear map commuting with both multiplications is multiplication by its value at one. Every unit has square one, so the condition \(w^2=1\) requires a symmetric unit \(c\). Then \(w\) fixes both \(X+Y\) and \(XY\) by direct multiplication. If its fixed dimension is at least three, \(w\) belongs to an elementary abelian subgroup of order at least sixteen and cannot be in \(\mathcal T\). Otherwise
\[
        C_B(w)=[B,w]=\langle X+Y,XY\rangle=C_B(u).
\]
All involutions in \(wB\) are conjugate by \(B\), so the centralizer of \(w\) maps onto the centralizer of \(wB\) in \(P_1/B\). The latter has order four and is generated by \(wB,uB\), since \(wB\) interchanges \(tB,dB\). Thus \(|C_{P_1}(w)|=16\), with \(C_B(w)\) central there since both generators fix this plane pointwise. Its center contains the eight \(C_B(w)\langle w\rangle\), making it abelian since the quotient by this eight is cyclic. It cannot be Sylow in a conjugate of \(C_G(t)\), whose Sylow two-subgroups are nonabelian. This proves the assertion.

We have accounted for every possible member of \(\mathcal T\) in \(P_1\). They are all conjugate to \(t\) under \(P_1\), by the interchange and conjugacy within each of the two cosets. It follows that \(P_1\) is Sylow in \(G\). Otherwise normalizer growth followed by adjustment in \(P_1\) would enlarge \(C_{P_1}(t)\). But the subgroup generated by \(B,u\) and any one member of \(P_1-P\) has index two in \(P_1\) and misses this class. Indeed the square modulo \(B\) of such a member lies in the fixed subgroup \(\langle uB\rangle\), so the subgroup meets \(P\) just in \(B\langle u\rangle\). This contradicts transfer at \(t\). We conclude that \(P\) itself is Sylow in \(G\).

By (5), \(t,d,td\) are conjugate. We claim their images are conjugate also in
\[
                            J=N_G(B)/C_G(B)\le{\rm GL}_4(2).
\]
For \(a=t,d,td\) put \(K_a=C_B(a)\), \(E_a=\langle a\rangle K_a\). Since \(B\) misses \(\mathcal T\), \(K_a\) is the inner four at \(a\). In fact at \(t\) the only involutions in \(S\) outside \(\mathcal T\) are those of \(K\), by (3) of 23 and (5) here, and the Sylow subgroups at the other two letters are conjugate to this one. Hence the three pairs \((a,K_a)\) are conjugate by Sylow conjugacy inside the respective centralizers. Also \(P\) normalizes each \(E_a\), since \([B,a]=K_a\) and \(t,d\) commute. A transporter between two pairs can be adjusted by a member of the normalizer of the target eight to normalize \(P\), by Sylow conjugacy there. This transporter preserves \(B\), and the image of the initial letter belongs to the target coset modulo \(B\), because the eight has exactly the four members of the corresponding coset of its inner four in \(\mathcal T\). This proves the claim.

The group \(J\) has Sylow group \(F\) given by the image of \(\langle t,d\rangle\), a four-group by the regular action. Its three involutions are conjugate. Its centralizer \(C_J(F)\) is a two-group, since the centralizer of the regular module action consists of units of \(\mathscr R\), of order eight as a group. On the other hand each \(C_J(a)\), \(a\in F^\#\), has order divisible by three. For the image of \(t\), use \(y\) from (4), which centralizes \(t\) and acts nontrivially with order three on \(K\), and then conjugate.

Let \(O_*=O_{2'}(J)\). In \(J/O_*\) either the four is normal, giving \(A_4\), or there is a normal nonabelian simple subgroup containing the four, as in [10 §3](10-hall.md). In the first case the centralizer of the normal four has no odd part, since the four is central in this centralizer and its normal odd complement is characteristic. The quotient inducing the transitive action has order three. In the second case the simple group has order dividing \(20160=2^6\cdot3^2\cdot5\cdot7\). By [III.8](../../RankTwo/08-four-recognition.tex) its parameter is an odd prime power at least five congruent to \(3,5\bmod8\). Among the possible characteristic powers dividing 20160 only five works. Hence the simple subgroup is \(A_5\). Its centralizer is normal of odd order and trivial, and its outer automorphism group has order two. There is no further extension since the four is already Sylow.

In both cases the involution centralizer in \(J/O_*\) has order four. Therefore \(3\mid |C_{O_*}(a)|\) for each \(a\in F^\#\), whereas \(C_{O_*}(F)=1\). Applying the four-group order formula gives \(27\mid |O_*|\), contradicting \(27\nmid20160\). Explicitly, on successive characteristic elementary abelian factors of the solvable odd group the trivial sign is absent by fixed-point lifting. Each remaining sign is counted by exactly one of the three involutions. Thus \(|O_*|=\prod_{a\in F^\#}|C_{O_*}(a)|\). This excludes the elementary abelian case.

## 5. Exact remaining fusion

We now have (1), with \(K=B[2]\), and (5). In the original centralizer of \(t\), the three inner involutions of \(K\) are in \(\mathcal Z\), every involution of \(tK\) in \(\mathcal T\), and the two conjugate pairs of outer reflections \(d,dz\) and \(td,tdz\) also in \(\mathcal T\), with \(z\) the fixed involution of \(d\) on \(K\). In the ambient Sylow group \(P\), the involutions of \(dB\) form one \(B\)-orbit, as do those of \(tdB\). The coset \(tB\) consists entirely of involutions. Its four conjugacy orbits under \(B\) are the four cosets of \(K\) there. We spell out their fusion.

The three cosets other than \(tK\) are interchanged transitively by \(y\) in (4). The action of \(y\) on \(B/K\) is a three-cycle and it fixes \(t\). In fact these three cosets belong to \(\mathcal Z\). For a basis \(b,b^d\) of \(B\), the element
\[
                              a=t\,b b^d
\]
centralizes \(d\), while \(ad\) belongs to \(tdB\), hence is conjugate to \(td\). This fact alone does not distinguish the inner and outer letters at \(d\). Instead compute the Sylow subgroup of \(C_G(d)\):
\[
             C_P(d)=\langle d\rangle\times\langle b b^d,t\rangle .
\]
The second factor is dihedral of order eight, and its central involution \(z=(b b^d)^2\) generates the derived subgroup. The two inner reflections there, characterized by being outside \(\mathcal T\), must be among \(a,az,ad,adz\), since \(t,tz,td,tdz\in\mathcal T\). But \(ad,adz\in tdB\) and are involutions. Hence \(a,az\in\mathcal Z\), as claimed. This accounts for all involutions and shows there are exactly two classes. In particular \(z\in Z(P)\), so its centralizer has the asserted two-part.

The proof has used only the stated quotient centralizer and Part I–III inputs. Frobenius powers in the projective component do not enter these Sylow calculations. The orders of the intermediate homocyclic factors in §2 are bounded by the group order; all later matrix actions are of dimension at most four over the binary field. The argument leaves the size of the odd kernel, the parameter \(q\), and identification of the group to a further step.


