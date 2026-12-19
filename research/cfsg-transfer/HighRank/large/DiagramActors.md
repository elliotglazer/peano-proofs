# Four elementary 3-subgroups from the diagram presentations

Use the [signed catalogue words](../../Shared/catalogue_data/words.json), SHA-256 49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198, in the convention of [their source note](../../Shared/catalogue_data/README.md). Positive letters \(a,b,c,\ldots\) have codes \(0,2,4,\ldots\) and odd codes are the inverses. We use only equalities in the supplied input group, together with generation. The assertion requires no bound on its order or identification with a named simple group.

**Proposition.** Let \(S\) be nonabelian simple with a tag-3 certificate at index \(19,20,24\) or \(25\). Then \(S\) contains an elementary abelian group of order \(3^4\) whose full preimage in every finite central extension is abelian. In particular it cannot occur as \(N_i\) of [Actors](Actors.md) when \(r_3(X)\le3\).

## 1. A relation test

We will find four elements of order three commuting pairwise, with conjugations on them by signs. It suffices that the four lists of signs be distinct. Indeed the linear map \(\mathbf F_3^4\to S\) given by the products of their powers, with image viewed as an elementary group, has kernel invariant under these sign operations. Averaging over the binary diagonal group they induce projects to each of the four coordinates. Thus any nonzero kernel would kill some element of order three. Also for any pair a conjugation inverts precisely one of them, so [OddActors §1](OddActors.md) applies to the central preimage.

In the three rows below every letter is an involution or the identity. An edge \(xy\) gives the relation \((xy)^3=1\) and distinct nonneighbors commute. These are sublists of the indicated signed words, also compared in [SporadicRank §1](../../B6/SporadicRank.md).

| Index | Edges | Selected rotations |
|---|---|---|
| 25 | \(ab,bc,cd,de,af,fg,gh,hi,aj,jk,kl\) | \(ab,de,gh,kl\) |
| 24 | \(ab,bc,cd,de,ef,fg,gh,ei,ij,jk\) | \(de,ab,gh,jk\) |
| 19 | \(ab,bc,cd,de,ef,fg,gj,dh,hi\) | \(bc,hi,e s_\theta,gj\) |

All edge rotations have order three. If the endpoints coincide, an adjacent vertex on either side commutes with the common value by the absence of triangles. Its product with that value then has order dividing both two and three, and the equality propagates along the connected diagram. This would give cyclic generation. For indices 24 and 25 no edge connects endpoints of two of the selected rotations. Conjugating by one endpoint inverts its own rotation and fixes the other three, as required.

## 2. A six-node operation

Take a diagram with central vertex \(D\), arms \(C,B\) and \(H,I\) listed outwards, and short arm \(E\). Use the same letters for the vectors of its integral reflection representation, with squared lengths two, inner product \(-1\) on edges and zero otherwise. Write \(s_\alpha\) for reflection in a root. Put
\[
                         \theta=3D+2C+B+2H+I+2E .
\]
Its pairings are zero on the two longer arms and \(D\), and one on \(E\). Its norm squared is two. It is a root, since a nonnegative vector of norm two has a positive pairing with a simple root. Unless simple it has pairing one there by positive definiteness, so reflection reduces its height and leaves it nonnegative. Positivity follows also by eliminating the arms of lengths \(2,2,1\) as in [RootMatrices §1](../outer/RootMatrices.md).

For precision the reflection computation is valid as words in any involutions with these indicated product relations. Here is a verification of the presentation implication. In the matrix reflection group positive and negative roots are separated by their coefficient signs. Indeed nonzero lattice vectors have positive even norm squared, and splitting off opposite signs shows that a norm-two vector cannot have both. Simple reflection changes the positive list only at its own root. The inversion-count and deletion proof of RootMatrices §1 therefore gives the length and descent criterion for this finite group. Two reduced words for a matrix transformation are related by the commuting and three-letter braid relations. Induct on length, first stripping a common last letter. If there are two distinct last letters \(i,j\), both are descents. The transformation sends every positive root on the two letters to a negative one, as those roots are nonnegative combinations. Thus a longest alternating word on them, of length two or three as appropriate, can be stripped from the right with length decreasing throughout. Append its two braid-related expressions to one reduced word for the shorter transformation. Each of the two original expressions can now be compared to one with the same last letter by induction. Finally, when appending a letter that decreases length, replace the preceding reduced word by one ending with that letter and cancel. This proves the implication for arbitrary products.

Consequently the word \(s_\theta\), obtained by reversing the height reduction above, commutes with the letters on both longer arms and with the central letter. It has product of order dividing three with the short-arm letter, by the two-root matrix calculation. The two cannot coincide if the short-arm edge has distinct endpoints. Otherwise the short arm would commute with the centre, contradicting that edge rotation's order three. Thus the rotations on the two long-arm edges and the product \(E s_\theta\) have order three and commute pairwise. Each is inverted by an endpoint letter of its pair while the other two are fixed.

At index 19 put \((D,C,B,H,I,E)=(d,c,b,h,i,e)\). The edge \(gj\) is disjoint from and commutes with every one of the six letters. This gives the last line of the table in §1.

## 3. The signed row at index 20

Here \(a^3=j^3=1\), all letters \(b,c,d,e,f,g,h,i,k\) square to one, and the diagram on \(b,\ldots,i\) has edges
\[
                        bc,\ cd,\ de,\ ef,\ fi,\ cg,\ gh .
\]
On this diagram the signed pair relations simplify since the individual letters are involutions. In addition the word list gives
\[
       (ab^{-1})^3=(ac^{-1})^2=(ak^{-1})^2=(jk^{-1})^3=1,
       \qquad (j x^{-1})^2=1 \quad(b\le x\le i),
\]
where the last range is alphabetical. The inverse order of a commuting relation here gives the same assertion, since \((xj^{-1})^2=1\) is its inverse. The four displayed equalities mean each word is one.

Neither \(a\) nor \(j\) is trivial. If \(a=1\) then \(b=1\) and every diagram letter is trivial by connectivity, forcing \(j=1\) and then \(k=1\). If \(j=1\) then \(k=1\) and \(a=1\). Also every edge rotation in the diagram has order three, since collapse of one edge makes \(b=c\) as in §1, forcing \(ab^{-1}=1\) and then \(a=1\).

Apply §2 to \((D,C,B,H,I,E)=(c,d,e,g,h,b)\). The four rotations are
\[
                               de,\ gh,\ b s_\theta,\ j .
\]
The letter \(j\) is inverted by every one of the six diagram letters used, hence commutes with the three even products. Here \(s_\theta\) is a conjugate of a letter, so its word is odd. The conjugations by \(d,g,b\) each invert just their own one of the first three rotations, and also invert \(j\). Thus the four lists of signs are again distinct. This proves the proposition.

The central-lift conclusion is stronger than an elementary subgroup in the quotient alone. The elementary rank in a central preimage follows by taking the kernel and cokernel of cubing in the abelian preimage. All word comparisons used only the displayed finite relations and a rank-six reflection system, with induction on finite lengths. No assertion about the order of a named sporadic group, its outer automorphisms or its multiplier enters.
