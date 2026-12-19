# Sporadic factors in an escape over the Sylow subgroup

Assume [StrongSolvable §1](StrongSolvable.md) and \(r_3(X)\le3\). Each test concerns a nonabelian simple factor \(A\) bearing the corresponding actual v2 presentation certificate. Use the zero-based indices of [SporadicActors](SporadicActors.md). All transfers from the signed presentations to nontrivial images are by [F2](../transfer/Fixed.md), evaluating each move of the given derivations. We use no assertion that a point stabilizer is solvable.

## 1. Two stable overgroups or large inner displacement

At indices \(1,2,3,4,6,8,9,11,12\), use exactly the two proper invariant overgroups of [SporadicActors §1](SporadicActors.md) and its table of direct references. These groups generate \(A\), and this is impossible by [StrongEven §1](StrongEven.md). This test needs no hypothesis on the outer group.

At indices \(0,5\), [SmallActors §2](../../B6/SmallActors.md) gives inner automorphism groups, elementary 2-ranks at most two and three, respectively, and single involution classes. At zero a product of three involutions has order eleven, and at five a product of two has order nineteen. Thus in **any** module as in [StrongCosts §1](StrongCosts.md) an involution has displacement at least four or nine, respectively. Indeed the indicated product lifts to a matrix whose order is divisible by the indicated prime since the action kernel lies in the centre. A power has prime order, thus displacement at least ten or eighteen by the binary Frobenius orbit. Use subadditivity, conjugacy and the fact powers cannot increase displacement. StrongCosts excludes both rows even with multiple factors.

## 2. Four threes in the original group

For \(19,20,24,25\) use [DiagramActors](DiagramActors.md). The binary rank is at least four. At \(19,24,25\) four commuting involutions invert the four rotations independently, as in that proof. At \(20\) take the commuting letters \(b,d,f,h\). In a putative relation conjugation by \(i\) detects the exponent of \(f\), since it commutes with the other three and the edge product has order three. Conjugation by \(g\) similarly detects \(h\). After removing \(f,h\), conjugation by \(e\) detects \(d\), and \(b\) is nonidentity. Thus [VisibleKernel §5](VisibleKernel.md) applies, and DiagramActors gives the forbidden 3-rank in the central lift.

At \(13,15,16,17,18,21,23\) use the direct images, notation and register definitions of [SporadicLifts §2](SporadicLifts.md). The following are additional small comparisons, performed in the same arrays after checking the literal relators.

| Index | Matrix \(g\) | Period of the first coordinate vector |
|---:|---|---:|
| 13 | \(R_{18}\) | 11 |
| 15 | \(abcde\) | 11 |
| 16 | \(ab\) | 28 |
| 17 | \(R_2\) | 14 |
| 18 | \(ab\) | 11 |
| 21 | \(b\) | 7 |
| 23 | \(abcde\) | 7 |

For each entry start with the first unit column and apply \(g\) on the left the indicated number of times. Compare the whole column with the initial one at each step. Equality first occurs at the displayed step. Thus seven or eleven divides the order of \(A\), sufficient for [VisibleKernel §6](VisibleKernel.md) at three. Run **node outputs/HighRank/large/strong-primes.mjs** from the workspace root for this table. The [replay](strong-primes.mjs) imports [actor-data.mjs](actor-data.mjs), which checks the input hashes of SporadicLifts. The period argument only asserts divisibility of the matrix order.

In each case \(A\) now has a central preimage over the original ternary kernel, in the quotient by the other odd Sylows, as in VisibleKernel §5. Apply [SporadicLifts §§1,3](SporadicLifts.md) there. In particular the calculation at 16 uses the vanishing cube and commutator obstructions on a hyperplane, not a claim of an abelian full preimage. Its elementary rank four lifts into \(X\) by the two prime-to-three kernels, impossible.

## 3. The double covers at ten and twenty-two

The direct images in [SporadicActors §2](SporadicActors.md) at these indices give
\[
                     C_A(t)=2.A_m,\qquad m=8,11
\]
respectively, for an involution \(t\). The cited verifications are [Double, Chapters 10](../../Double/10-mcl.tex), [11](../../Double/11-mcl-words.tex) and [21](../../Double/21-ly-words.tex). The preimage of the regular translations on eight of the letters is elementary of order sixteen, since every nonidentity translation consists of four transpositions, and both its lifts square to one by [Double, Chapter 2](../../Double/02-covers.tex). Thus VisibleKernel §5 applies.

We claim that **every** central extension of a simple group with the degree-eight centralizer contains an elementary 3-group of rank four. By [Double, Chapter 4](../../Double/04-eight.tex), Theorem v04:three and §§3–4, use \(Q\) elementary of order \(81\) with normalizer orbits of sizes \(20,60\) on its nonzero vectors. In that notation
\[
              C_Q(t)=E=\langle a,b\rangle,\qquad
              a=(1\,2\,3),\quad b=(4\,5\,6)
\]
where the odd lifts are meant. The involution \(u\) lifting \((1\,4)(2\,5)(3\,6)(7\,8)\) preserves \(Q\) and interchanges \(a,b\). This is the \(Q=O(C_A(ab))\) of that calculation.

The central commutator pairing on \(Q\) vanishes on \(E\) by this interchange. It also vanishes between \(E\) and the negative eigenspace of \(t\), by the action of \(t\). Its radical therefore contains \(E\). This radical is invariant under the normalizer of \(Q\), which is irreducible by the orbit sizes since a proper nonzero invariant subspace would have at most 26 nonzero vectors and exactly \(2,8\) or \(26\). Hence the pairing vanishes identically. The full preimage of \(Q\) is abelian, of 3-rank at least four by kernel and cokernel of cubing. This proves the claim.

At degree eleven use [Double, Chapter 12](../../Double/12-eleven.tex), Theorem v12:three. The centralizer of a single triple is a perfect central extension of a simple group with the degree-eight centralizer. Its preimage in any central extension of \(A\) is still central over that simple group. Indeed the commutator of a lift of a central element with the preimage gives a homomorphism from the perfect triple centralizer to the added central kernel, hence vanishes. Thus the degree-eight claim applies here too. In both degrees the forbidden ternary rank lifts into \(X\).

### An additional automorphism bound for the two double covers

For use independently of the 3-rank test, every involution \(t\) in either simple group has \(O(C_A(t))=1\), and
\[
                              |\operatorname{Out}(A)|\le2.
\]
Indeed all involutions form one class. Every involution is conjugate into the given centralizer by its odd index, and all its noncentral involutions are conjugate there. They project onto the quadruple transpositions, conjugate in \(A_m\), and the two lifts are interchanged by a lift of a different double on four letters supporting two of the pairs, by Double v02:lifts. The central involution has a distinct commuting conjugate by [III, r01:movement](../../RankTwo/01-isolation.tex). This proves the fusion assertion. The odd core is trivial by projection to \(A_m\).

The commuting graph of involutions is connected by [II, e12:graph and e12:strong](../../Embedding/12-recognition.tex). Otherwise the simple group has one of the indicated rank-one actions with strongly embedded stabilizer. There each involution fixes exactly one point, so its centralizer lies in a solvable point stabilizer by [II, Chapters 1](../../Embedding/01-reduction.tex) and [2](../../Embedding/02-models.tex). This is impossible here.

Put \(H_v=C_A(v)\). If \(t,u\) are adjacent, the image of \(H_t\cap H_u\) in \(H_u/\langle u\rangle=A_m\) has centralizer exactly \(\langle\bar t\rangle\) in \(S_m\). To check it, label \(\bar t=(12)(34)(56)(78)\). The image contains all even flips of the four pairs. They lift to commute with \(t\) by writing \(\bar t\) as a product of two disjoint doubles, one the flip under consideration. It contains the alternating group on the four blocks and on the spare letters, since these are generated by elements of odd order commuting with \(\bar t\) and lifts cannot then change \(t\) by the central involution. Commuting with these flips and block permutations leaves only the full flip or identity on the eight letters. At eleven a spare transposition also occurs as a restriction. Indeed \((12)(9\,10)\) and \((13)(24)\) each have a lift changing \(t\) by \(u\). For the former, split \(\bar t\) into disjoint doubles and use the common pair with the first double, whose product with \((12)(9\,10)\) is a double. The latter uses two different doubles on the first four letters. Thus their product lies in the image of \(H_t\cap H_u\), and the spare centralizer is trivial.

An automorphism fixing \(H_t\) pointwise therefore restricts to identity or conjugation by \(t\) on \(H_u\), since \(\operatorname{Aut}(H_u)\) embeds in \(S_m\) by perfectness and Double v02:aut. The choice is common to all neighbors \(u\) by transitivity of \(H_t\). After composing if necessary with conjugation by \(t\), it fixes every neighboring centralizer pointwise. Propagate along the graph. At the next step a previously fixed neighboring centralizer rules out the nonidentity choice there, since the corresponding involution is noncentral in that neighboring centralizer. Hence the adjusted automorphism fixes all involutions, which generate by simplicity. Thus the kernel on \(H_t\) of the automorphism stabilizer of \(t\) has order at most two. Its image has order at most \(m!\), while \(|H_t|=m!\). The single involution class gives the required outer bound.

## 4. The nineteen-element at index seven

Use [JankoThree](../transfer/JankoThree.md) with the right action on \(2643840\) letters and ordered base \((0,1)\). In particular the given group has order \(19\cdot2643840\), Sylow subgroup \(S\) of order \(128\), \(x=ab\) of order nineteen and a computed class \(a^A\) of \(26163\) involutions. Equality of word elements is equality on the two base points. The following tests use just those lists.

1. Count the nonidentity elements of \(S\) squaring to one. There are 35 and all belong to \(a^A\). To find the largest elementary order, start with identity and adjoin any commuting involution outside the group already formed, together with its coset. Require indices of successive choices to increase in the enumeration order of \(S\), which permits every basis after sorting. The maximum order obtained is sixteen. Thus involutions form one class and \(r_2(A)=4\).
2. With \(B=b^{-1}\), the element represented by **aBaBaBaBaBabababababa** belongs to the computed involution class and satisfies \(bwb=w\), writing \(w\) for that element. Hence \(b\) is a product of two involutions, so \(x\) is a product of three. Since two has order eighteen modulo nineteen, the argument of §1 gives displacement at least six for every involution on every tested binary module.
3. For each \(w\in a^A\) let \(c=wx\). Retain it if \(c^3=1\) and every one of the eight literal relators is satisfied on the assignment \((a,b)=(w,c)\). Exactly nineteen choices remain. In particular the centralizer of \(x\) in \(\operatorname{Aut} A\) has order at most nineteen, since fixing \(x\) leaves only the image of \(a\) to determine. This bound is attained by conjugation by the powers of \(x\).

The group \(\langle x\rangle\) is Sylow at nineteen. Its normalizer in \(A\) has order \(19e\) with \(e\mid18\) by the centralizer bound. The Sylow congruence gives \(e\equiv2643840\equiv9\bmod19\), so \(e=9\). Its normalizer in \(\operatorname{Aut} A\) has order at most \(19\cdot18\). By Sylow conjugacy
\[
                     |\operatorname{Out} A|\le2.
\]
Thus \(h\le5,\ o\le1\) for StrongCosts, and displacement six suffices. Also \(O(C_A(t))=1\) for every involution, by the unique class and the self-centralizing normal extraspecial group in JankoThree §3.

For replay run **node outputs/HighRank/large/strong-j3.mjs** in an empty writable working directory using the script's full path, or supply an existing writable scratch directory as its single argument when running from the workspace root. The [replay](strong-j3.mjs) makes a fresh subdirectory there for copies of the two scripts of JankoThree. It checks their hashes, then makes their computed data available by one export on the copy of the action script. The signed table is passed explicitly and the original scan, relator, base and subgroup checks run unchanged. No additional point set, generator or equality oracle is used.

## 5. The order-thirty-one test at fourteen

Use the \(n=122760\) projective lines of [ONan §§1–2](ONan.md), its ordered base \((0,1,686)\) and its seven permutations. The line action is faithful by simplicity and nontriviality. **In this section words give successive permutations from left to right**, so a word \(ab\) applies permutation \(a\) first. This is a right-action copy of the group, or equivalently the opposite of the matrix-product convention of the earlier note. Capital \(G\) denotes inverse permutation \(g^{-1}\). Letters \(a\) through \(f\) are involutions. The relator check is unchanged and takes place in the earlier note before this choice of permutation convention.

### Exact order

Recall that the orbit of 1 under the stabilizer of 0 has length 58653 and that \(A_{0,1}\) has order at most 128. The four words
\[
             a,\qquad f,\qquad dcdc,\qquad
             \text{bcdcbadcdedcdbcdedcdabcdcb}
\]
fix 0 and 1 and give an orbit of size 64 on 686. All four use only the first six letters. The six-letter subgroup \(B\) therefore has index at most two in \(A_0\), since its orbit on 1 already has length 58653. Thus it is normal in \(A_0\). Its five orbit sizes in ONan §1 are distinct, so \(A_0\) preserves each orbit. Split color 3 there by changing the orbit of 14 to color 4 and keep all other colors. The resulting coloring at 0 is \(A_0\)-invariant. Transport it to 1 by applying the color at 0 to \(i^{g^{-1}}\) for line \(i\), since \(0^g=1\).

In the 128-element cell of the first partition in ONan §2, the ordered colors of 686 are \((3,4)\). Exactly 64 members of the cell have those two colors. The orbit of 686 under \(A_{0,1}\) therefore has size exactly 64. The triple is a base by that section, so
\[
                       |A|=122760\cdot58653\cdot64
                              =460815505920.                     \tag{2}
\]

### A generating pair

Use the words
\[
          x=\text{cdcbgfbe},\qquad
          w=\text{cfabagddecdbbaegabacdbe},\qquad y=w^{-1}aw .
\]
The first has order 31, the last has order two, and the three products \(x^i y\) for \(i=1,4,5\) have fourth power one. To verify the orders with a prime exponent it suffices to test nonidentity and that exponent on the three base points.

To check generation, at a point \(u\) and ordered generator list \(F\), append the images of each discovered point under \(F\) in list order, skipping repeats. Take the first transport \(r_j\) from \(u\) to the point of discovery index \(j\), starting at index zero for \(u\). For each pair \((j,k)\) below take
\[
                        r_j F_k r_l^{-1},
\]
where the point of index \(j\) goes by \(F_k\) to that of index \(l\), and generator indices also start at zero. The resulting list fixes \(u\).

| Initial point | List | Orbit size | Pairs for the next list |
|---:|---|---:|---|
| 0 | \(x,y\) | 122760 | (29,1), (140,1), (145,1), (203,0) |
| 1 | preceding four words | 58653 | (294,2), (352,0), (431,2), (435,1), (559,3), (679,2), (768,1) |
| 686 | preceding seven words | 64 | |

Only containment in each stabilizer is needed. The orbit lengths multiply to (2), so \(\langle x,y\rangle=A\).

### The involutions

Starting with \(a\), close the list of its conjugates under the seven letters, in alphabetic order. Keep the first occurrence, testing equality on \((0,1,686)\). In this same list retain entries \(u\) successively by the following tests.

| Condition | Number remaining |
|---|---:|
| All entries | 2857239 |
| \((xu)^4=1\) | 11191 |
| Also \((x^4u)^4=1\) | 124 |
| Also \((x^5u)^4=1\) | 31 |

For the Sylow test use
\[
             a,c,d,f,g,\quad
               \text{bcabGdcGdbcabedcdcedcgdegdebacbdgcdgbacb}.
\]
Starting at identity and adjoining products on the right by this list gives exactly 512 elements. This is Sylow by (2). Its 87 nonidentity elements squaring to one all occur in the class just computed. Thus all involutions of \(A\) are conjugate. The first two of the three required bounds now follow.

* The centralizer of \(x\) in \(\operatorname{Aut} A\) has order exactly 31. Indeed any image of \(y\) under such an automorphism is among the 31 entries of the last row, and conjugation by powers of \(x\) attains the bound. The normalizer of \(\langle x\rangle\) in \(A\) has order \(31e\), where \(e\mid30\) and \(e\equiv |A|/31\equiv15\bmod31\) by the Sylow congruence. Thus \(e=15\), and \(|\operatorname{Out} A|\le2\) by the same normalizer argument as in §4.
* In the Sylow group, \(c,d\) generate a dihedral group of order sixteen, by their involution orders and the order eight of \(cd\). Every elementary subgroup intersects this dihedral group in rank at most two, and the index of the intersection in the elementary subgroup is at most \(512/16=32\). Hence \(r_2(A)\le7\), so \(h\le8\) and \(o\le1\) in StrongCosts.
* For \(v=\text{bacbdcbgedcb}\), the product \(a v^{-1}av\) has order nineteen. Thus every involution in the modules of StrongCosts has displacement at least nine, by the two-factor product argument of §1. This completes the exclusion.

For the additional odd-core check the subgroup generated by \(a,c,d,e,g\) centralizes \(a\) and has order \(161280\) by the same enumeration by right products. This is the full centralizer by the class size and (2). Close the conjugacy classes within it by these five generators. The only classes of size less than 630 have respective pairs of class size and element order
\[
                              (1,1),\quad(1,2),\quad(2,4).
\]
Since the centralizer has odd part \(315\), a normal odd subgroup cannot contain any nonidentity class. Thus \(O(C_A(t))=1\) for every involution \(t\).

### Replay and bounds

Run **node outputs/HighRank/large/strong-onan.mjs** from the workspace root. The [replay](strong-onan.mjs) first imports the entire [earlier check](onan.mjs), using its permutations, common-count cell, orbit colors and ordered base. Each permutation word is evaluated letter by letter or by composing the computed permutations. For the large class the program stores a conjugating word by predecessor and letter, with length at most 24, checked as the list is processed. To append \(u^s\) it applies \(u\) to the three base entries transported by \(s^{-1}\), then applies \(s\). The hash index is used only to find a starting slot. Equality uses the full triple encoded by \((in+j)n+k<n^3<2^{53}\). The class and subgroup loops have the indicated cardinal bounds. All further tests are ordinary finite lists or array operations. The input data and hashes are those of ONan §1. No external permutation group or order bound is used.

Together §§1–5 exclude all 26 sporadic indices. The additional centralizer and outer bounds of §§3–5 use only simplicity with the corresponding presentations, independently of the large-normalizer hypotheses.
