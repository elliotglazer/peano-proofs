# Passing between the arguments

[Text](../../../../releases/v1.39.0/density.tex) · [Source intervals](../ranges.tsv) · [Review of the interfaces](../reviews/joins.md) · [Concordance](../../../../verification/r43/crosswalk.tsv)

## Recovering the correct law of a string

One can combine the four-filling and polynomial arguments only after specifying the object retained at each marked site. Restricting first to a single word can lose an entire joint law. For instance let a chart have two words. Take its two observations to be equal fair bits under one law and opposite fair bits under another. Their one-word marginals agree, even though a test of their product distinguishes the laws. A rule depending on that test could not be transported by identifying the one-word laws.

In §§4–12 keep one response whose entries include all the words of the old chart. If a tuple passes through any fixed segment, freeze that tuple, even when it also passes through several active blocks. All remaining active tuples have just the ancestor and offsets supplied by the new string. This is the place where the convention about exteriors is necessary. At failure on the first bad list, each proper sublist and singleton has already been treated. With error $h$ in the input assertion, the successive replacements cost at most $(n-i+1)h$ up to the product law at marker $i$ and at most $ih$ per factor after that. Thus the replacements fit under the chosen error even for the longest proper list.

The test on the retained sites has norm at most one. On disjoint groups of $s$ new letters its centered coordinate projections are orthogonal. A prescription has mass $m^{-s}$. Summing squared errors at prescribed values therefore costs at most $m^s$ across disjoint groups. Sum over finitely many required prescriptions before choosing the retained sites. One then has the means on which to apply ordinary finite Ramsey. The extraction gives invariance under increasing placements with the indicated exteriors. It does not imply that permuting marked positions preserves their law.

## One maximizing pair

A different error is to treat a conditional mean as a deterministic observation. The variation in Lemma 4.3 takes place on the joint distribution of the original and substituted laws. The first marginal is fixed. The barycenter restrictions are tested against monomials in the first law, and proper restrictions agree. In the comparison the new observed variable at a default position has the old conditional law. Conditional sampling of its whole array and the barycenter identity suffice when projecting back. There is no assertion that the output equals its mean.

For the competitor argument write an integral of modulus greater than $\rho$ as a pairing of a common factor and a moving product, each bounded by $C$. Average the latter over $s$ placements of a new marker. The squared norm of this average exceeds $\rho^2/C^2$. The diagonal terms contribute at most $C^2/s$. With $s>C^4/\rho^2$ some off-diagonal pairing survives. Repeat with the product and conjugate just found. The history now has twice as many positions, with different assignments at each copy. The centered factors in an old proper grid have conditional integral zero on this product. After $i$ steps there are $2^i$ positions. All the maximizers can be taken from one compact table of laws, indexed by ordinary integers. Only one sort is varied in an individual comparison. This accounts for the arithmetic induction in §4 without iteration of a new conditional law through the sorts.

In §13 a Fourier coefficient is tested after multiplication by $\chi_i$. The exponent then changes from $m$ to $m-e_i$. Constant relations have to be realized on $[-2,2]^b$, even though the zero-mean assertion uses $[-1,1]^b$. Choose one translation by summing the squared errors for the finite test list and only then make its characters nearly constant on a further restriction. The two tilts are on the same liftable chart. Rounding there before passing to marginal limits preserves the midpoint relation.

## Extending the comparison to all heights

At arbitrary height the covariance in §§17 and 32 has entries $C_{ab}=\sum_j(M_j)_{ab}E_j$, with $E_j\ge0$ and $\sum E_j=I$. For $0<t<1$ the kernel of $(1-t)M_j+tJ$ is the intersection of the two kernels, by testing the quadratic form. Since $M_j\ge c_jJ$ with $c_j>0$, this intersection is exactly $\ker M_j$. Factor the $E_j$ separately. A change in finitely many independent Gaussian blocks is now absolutely continuous on their common supports. Keep the conditional law of the other data given all lists. The local identities therefore persist. Exhaust the blocks and then take $t$ to one. The lists become equal in mean square. Conditioning on their common value gives a decomposition of the extreme law. Taking $t=1$ before the absolute continuity argument could have changed the kernel.

Write the convolution in §33 as

$$
 Z_i(u)=\sum_{j,v} k_{ij}(v)Z_j(u-v).
$$

With transform $\widehat Z(\chi)=\sum_u Z(u)\chi(u)$, substitution of $u=w+v$ gives $m_{ij}(\chi)=\sum_v k_{ij}(v)\chi(v)$. Reversing the sign in one of these formulas would conjugate a multiplier in the comparison of frames. On the binary support quotient the new directions must have dimension $l$. A uniform linear map to $K^r$ misses a nonzero dual test with probability at most $(q^r-1)q^{-l}$. This follows by fixing each dual vector first. An upper bound on the dimension of the unquotiented space would permit the zero quotient, giving probability one for failure at positive $r$. This is why the selection in §33 explicitly uses the additional labels, even when several have to be taken at one slot.

For §§34–35 first fix the list on which the field data are observed. Count laws use nullities, types and the joint incidence data of this list. The rectangular parameter is target dimension minus source dimension. In linked type the exponent for a sum of ranks has the mixed term $\sum_{a<b} k_a k_b$. At zero frequency the compatibility equations give exactly $q^{-\sum_{a<b} k_a k_b}$. A nonzero frequency contributes a polar block of diverging rank over the prime field. This yields independence of the count blocks in the limit. It would be invalid to infer independence of these blocks from the responses. The subsequent argument conditions on the complete incidence law.

## The two uses of the binary paper

There is a short local counting lemma needed in §42 and H.15. Its proof is given once at Lemma 42.1. The second use is the full symmetric proof in Appendix H, needed to bound the dimension in §§86–90. The ordinary consequence of Theorem 1.1 would give existence alone. In particular the finite homogeneous set of §87 is used twice, first to obtain the logical number of sites and then to fit the disjoint physical lists. See the [calculation of the cutoffs](cutoffs.md).
