# Four plane sections in the first case

Continue [20-tori](20-tori.md), with \(a=q-\epsilon=4d\). Assume \(d>1\), equivalently \(q>5\) in the range at hand. Write \(L_n(q)\) for the determinant-one linear group if \(\epsilon=1\), the determinant-one unitary group on an orthonormal basis if \(\epsilon=-1\). In particular \(L_2(q)\cong{\rm SL}_2(q)\) in both cases, as explained in [18-models, §1](18-models.md). We prove that the six generating factors can be labeled by the six unordered pairs of four indices, with opposite pairs commuting and the three pairs of every triangle generating exactly \(L_3(q)\) on their three indices. This includes its possible center of order three.

## 1. The six labels

Use \(T,E_0,z,v,k\) from 20-tori. Call the two factors at a letter opposite. An **exchange** belonging to one factor \(F\) is an element in it interchanging the other two letters of \(E_0\). Such elements exist by the anticommutation calculation of 01-crossings. They form one coset of the torus \(R_F=C_F(E_0)\) and square to the central involution of the factor. Indeed given a square root of the central involution representing the action of another letter, they are the matrices interchanging its two eigenlines and hence inverting the determinant-one torus, with square \(-I\).

The action on the six labels of an exchange fixes its own and the opposite label and interchanges the other two pairs of labels. It is an even permutation since its square fixes all labels. A pair of exchanges in opposite factors give the two different such permutations. At \(z\) their product differs from \(t\) by an element of \(R_z\), whose action fixes all six labels, whereas \(t\) flips the two labels at \(v\) and those at \(k\) by the form calculation in 19-fusion. The other cases follow by transport. These permutations therefore give the six distinct even permutations that fix two opposite labels and interchange their two neighboring pairs by two transpositions.

Label the three pairs of opposite factors by the partitions \(12|34,\ 13|24,\ 14|23\). The action of \(S_4\) on the six two-subsets is faithful, takes values in the even permutations preserving the three partitions, and fills that group of order \(4\cdot6\). The six transpositions in \(S_4\) give the six permutations just described. We can assign labels within the three partitions so each exchange in a factor now named \(F_{ij}\) acts by \((ij)\). To justify the possible choices, begin with arbitrary labels compatible with the partitions. The assignment from a label to its exchange permutation is equivariant for the exchange group since transport carries the coset in a factor to the coset in its image. Hence the assignment to the corresponding two-subset is either the identity everywhere or the opposite subset everywhere. Indeed the choices for \(12\) are \(12,34\), and \(S_4\) is transitive. A simultaneous change to opposite labels commutes with this permutation group and corrects the latter case.

Write \(R_{ij}=C_{F_{ij}}(E_0)\) and denote an exchange there by \(s_{ij}\). Two products that differ by a member of \(T\) have the same action on the torus. In particular for any three distinct indices the exchanges in \(F_{ij},F_{il},F_{jl}\) generate modulo \(T\) exactly \(S_3\). Each square is in \(T\), and conjugation of one exchange by another is an exchange in the transported factor. Thus their images are involutions with the product of two different ones having order three, and the actual label action gives the lower bound. This argument uses the quotient of \(\langle T,s_{ij},s_{il},s_{jl}\rangle\) by \(T\), which is normal there by transport.

## 2. An odd subgroup selecting a triangle

Fix a triangle of labels, temporarily writing its three chosen factors as \(F_z,F_v,F_k\), one at each letter. Write \(F_h^*\) for the opposite factor. Put \(C_h^o=O(C_h)\). These are cyclic of order \(d\) and give \(T_{\rm odd}=C_z^o\times C_v^o\times C_k^o\) by 20-tori, (5). The \(S_3\) from §1 permutes the three cyclic groups by conjugation. Each point stabilizer fixes its cyclic group pointwise because its generating exchange is inside \(D_h\). Thus identifying their coordinates by these transport maps is unambiguous. The resulting diagonal subgroup
\[
                             W=\{(c,c,c)\}
\]
has order \(d>1\) and is fixed pointwise by the exchanges in the three chosen factors. It centralizes each \(F_h\). Indeed its action there is in the preserving projective torus, where the corresponding exchange induces inversion. The action has odd order and is therefore trivial.

On \(F_h^*\) the action of \(W\) is faithful. To see this, at \(h=z\) its kernel there would centralize both planes at \(z\), hence be in \(C_z^o\) and trivial. The two other cases are identical. Set
\[
                   M=C_G(W),\qquad L=\langle F_z,F_v,F_k\rangle.
\]
Then \(L\le M\), and \(M\cap H_z\) preserves both factors individually by the different actions of \(W\). On the opposite factor the projective linear action of \(M\cap H_z\) centralizes the nontrivial odd image of \(W\), so belongs to the preserving projective torus. The full action there lies in its semilinear normalizer. The kernel of this action contains \(F_z\) with soluble quotient, since the remaining action modulo \(F_z\) is in an abelian outer group and \(C_z\) is cyclic. Consequently \((M\cap H_z)/F_z\) is soluble. Also
\[
                          |M\cap H_z|_2\le32 .
\]
In fact the two-part on the chosen projective factor is at most eight, on the opposite factor at most four, the signs of determinants match, and the central kernel has two-part two. If the chosen or opposite projection omits the nonsquare sign, the bounds descend to four and two respectively.

The cyclic groups of order four in \(R_{F_v}, R_{F_k}\) commute and meet trivially. An exchange \(s\in F_z\) interchanges them and has square \(z\), the product of their involutions \(v,k\). Thus the group they generate with \(s\) has order \(32\), exactly the wreathed group in Part IV with \(m=4\). Multiplying \(s\) by \(v\) gives a swapping involution. This subgroup of \(L\) has unique central involution \(z\), so normalizer growth makes it Sylow in both \(M\) and \(L\).

## 3. The simple quotient

Put \(O=O(L)\). At \(h=z,v,k\), the subgroup \(C_O(h)\) centralizes \(F_h\) by normality and trivial intersection inside \(C_L(h)\). At the opposite factor it centralizes \(W\), thus preserves the projective torus there and fixes its unique involution. For example the action of \(v\) on \(F_z^*\) is that involution, since \(W\le T\) and its image is nontrivial. Hence \(C_O(z)\) preserves both actions of \(v\) at \(z\). In fact it centralizes \(v\). Both \(v\) and its conjugates under this subgroup lie in \(D_z\), and the kernel of its two projective actions there is \(\langle z\rangle\). The only possible change is interchange of \(v,zv\), impossible by oddness. Thus \(C_O(z)=C_O(E_0)\), and likewise for the other two letters. By coprime generation \(O\) centralizes all three generators of \(L\), so \(O\le Z(L)\).

The quotient \(L/O\) is simple. Indeed a nonidentity normal subgroup has even order, so intersects the center of a Sylow two-subgroup nontrivially by the class equation. Thus it contains the image of \(z\), and by exchanges those of \(v,k\). Taking commutators with each plane group yields noncentral elements in its image since the two other letters act nontrivially on its simple quotient. Each plane group is quasisimple and injects into \(L/O\), so is then wholly contained in the normal subgroup. This gives simplicity, and \(O=Z(L)\).

Apply [Part IV, f22:identify](../../FinalRank/22-catalogue.tex). Only the plane alternative for a wreathed Sylow group is possible. The centralizer of the image of \(z\) is the image of \(C_L(z)\) since the kernel is central odd. Its last derived group is exactly \(F_z\), by §2 and perfectness. Thus the field has order \(q\), by comparison of the orders of the two special linear plane groups, and the sign is \(\epsilon\) by the wreathed congruence. We have
\[
                            L/O\cong L_3(q)/Z(L_3(q)).
\]
As in [07-tori, §2](07-tori.md), simultaneous eigenvectors of the three diagonal signs give the three coordinate axes, orthonormal in the unitary case. Each chosen \(F_h\) maps isomorphically onto its determinant-one plane subgroup on the two corresponding coordinates. The labeling agrees with §1 since the three coordinate interchanges swap the same axes. The \(R_{F_h}\) are the corresponding diagonal tori with parameters in the cyclic group of order \(a\).

## 4. Lifting the plane section

Write \(R=R_{F_z}R_{F_v}\), an abelian group of order \(a^2\). Indeed the two tori are disjoint since the first acts faithfully on the opposite plane at \(v\) by [20-tori, §3](20-tori.md), while the second acts trivially there. Moreover \(C_G(R)=T\). A member centralizing \(R\) preserves the two plane labels at \(z\) since it fixes the first torus, and it fixes the full projected tori at both by the second. The linear and field argument of 20-tori, §3 gives membership in \(T\). In particular \(O\le T\). We claim \(O\le R\), so \(|O|=(3,a)\) by the diagonal projective image of \(R\).

First \(O\) is odd and has primes only in \(a\) since \(T\) has order \(a^3/4\). For an odd prime \(\ell\mid a\), a Sylow \(\ell\)-subgroup of the projective plane group is contained in the normalizer of the image of \(R\). In fact the determinant-one group has order
\[
                     q^3(q^2-1)(q^3-\epsilon).
\]
For the linear sign this follows by counting independent columns. For the unitary sign count orthonormal bases and divide by \(q+1\). In dimension \(n\) the number of norm-one vectors is \(q^{n-1}(q^n-(-1)^n)\). This follows from the norm count on one coordinate, since the number \(b_n\) satisfies \(b_n=(q+1)q^{2(n-1)}-q b_{n-1}\), with \(b_1=q+1\). The projective order divides the displayed order by \((3,a)\). The quotient of the determinant-one order by \(a^2\) has odd \(\ell\)-part one except at \(\ell=3\), where it has part three. Indeed \(q^2+\epsilon q+1\) is prime to \(\ell\ne3\) dividing \(a\), and has valuation one at three if \(3\mid a\) by writing \(q=\epsilon+3s\). Thus the torus suffices except at three, where we adjoin a coordinate three-cycle.

Choose the exchanges for the triangle to map to the standard rank-one signed permutation matrices in the indicated coordinates. The third torus too lies in \(R\). To check this before knowing the center, note that a conjugate under an exchange of either defining torus is the third one. For example for \(s\in F_z\) exchanging \(v,k\) and \(r\in R_{F_v}\), the element \(r^{-1}r^s\) lies in \(F_z\) because \(r\) preserves that factor. It also lies in \(T\), hence in \(R_{F_z}\). This proves the assertion and normalization of \(R\) by the chosen exchanges. The product \(n\) of two distinct chosen exchanges lifts a signed three-cycle. Its image in the determinant-one group modulo the center has order three. Therefore \(n^3\in O\). In fact \(n^3=1\). Conjugating a product of the two exchanges by one of them gives its inverse times a member of \(R_2\), the group of two-elements in \(R\), since their squares are the two central signs and they normalize these signs. Cubing shows \(n^6\in R_2\) using \(n^3\in Z(L)\), which gives \(n^3=1\) by oddness.

A Sylow \(\ell\)-subgroup of \(L\) may now be taken inside \(O R\) or \(O R\langle n\rangle\) as appropriate. Its commutator group lies in \(R\), by the normalization just checked and centrality of \(O\). The central \(\ell\)-part of \(O\) belongs to this commutator group by transfer on the perfect group \(L\), as proved in [Quaternion, §1](../../B5/Quaternion.md). This proves \(O\le R\).

Finally identify \(R\) with the full determinant-one diagonal torus using the two injective plane groups. This map is an isomorphism by the two independent coordinates and matches the projective images. Conjugation by the chosen \(n\) on \(R\) agrees with the signed permutation action. For each of the defining cyclic factors, a conjugate lies in one actual plane torus by transport, and the projective map is injective there. The identification on the third torus agrees as well. Indeed the commutator \(r^{-1}r^s\) just calculated lies in the *first* defining torus, where its value is uniquely determined by the projective image, and \(r^s\) runs over the third torus. Thus the central kernels are identified, and the Sylow-three preimages over the projective group agree via the torus and the order-three lift. When the kernel has order three, the extension comparison by transfer of Quaternion, §1 gives the isomorphism over the projective group and the center. When the kernel is trivial no transfer is needed. Consequently
\[
                                L\cong L_3(q).
\]
Its isomorphism on each of the three given factors agrees with the specified projection, since lifts of a homomorphism from a perfect group through a central kernel are unique.

Each step applies separately to the four triangles. No odd field bound beyond 20-tori and no simplicity result for the ambient rank-three candidate has been used. The remaining task is to make these four local coordinatizations agree and show that their relations determine the ambient simple table.
