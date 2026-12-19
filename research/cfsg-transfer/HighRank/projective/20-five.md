# The five case and the literal row of words

**Conclusion.** With [01](01-eight.md) at \(q=5\), the input has the tag-3 witness at zero-based index 5 of [the pinned specification, lines 496–582](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L496-L582). The only external uniqueness assertion is for a bounded instance. We relate it to the presentation by checking the centralizer on the same image as the lower order bound.

## 1. Bounds in both directions

Let \(\mathcal P\) be the group defined by the signed words in [the numeric data](../../Shared/catalogue_data/words.json) at this index. Read \(0,1,2,3\) as \(a,a^{-1},b,b^{-1}\), respectively. In particular
\[
                          a^2=b^3=(ab)^7=1.
\]
Hence \(\mathcal P\) is perfect. Indeed \(ab\) has order dividing six in the abelianization, so dies there, then both generators die. Also \(a\) normally generates. Killing \(a\) forces \(b\) to have order dividing both three and seven.

Use the following two finite calculations.

* [Presentations §§1–3](../transfer/Presentations.md) count at most 25080 right cosets of \(\langle ab\rangle\) by deductions from the words. Thus \(|\mathcal P|\le175560\). Each edge equality in that calculation holds in the presented group itself.
* [SmallImages §§1–3,6](../balance/SmallImages.md) verify the same words on [the two matrices of degree seven over the field of eleven elements](../../B5/eights.json). Write \(K\) for the group they generate, with the image of \(a\) still denoted \(a\). The [recorded row](../balance/small_images.txt#L24-L27) gives
\[
 |K|=175560,\qquad |a^K|=1463,\qquad |C_K(a)|=120.
\]
There is a single involution class with seed \(a\), and the nonidentity conjugacy classes of odd-order elements **within** \(C_K(a)\) have sizes \(12,12,20\). We use only the orbit, centralizer, coverage and relator tests on the matrices. Those tests precede any transport from a certified simple table. They apply to \(K\) without assuming its simplicity or the existence of a certificate for \(K\).

Evaluation is a surjection \(\mathcal P\to K\), hence an isomorphism by the two bounds. It remains to match the input to \(K\).

## 2. Centralizer on the image

Put \(C=C_K(a)\). The three class lengths give \(O(C)=1\), since one plus any nonempty subsum fails to divide 15. A commuting involution distinct from \(a\) exists. Otherwise [Part III, the isolated-involution theorem](../../RankTwo/01-isolation.tex#L795) puts \(aO(K)\) in the center of \(K/O(K)\), forcing that quotient to have order two by normal generation. This contradicts perfectness. In particular \(K\) contains a four-group.

In fact \(K\) is simple. Every proper normal subgroup has odd order, since any involution normally generates. Each nonidentity element of a four-group has trivial centralizer on \(O(K)\) by the result for \(C\) and conjugacy. Two distinct such involutions would then both invert \(O(K)\), so their product would centralize it. This forces \(O(K)=1\).

If \(C\) were soluble, its Fitting subgroup would be a two-group of order at most eight and would contain its centralizer. This would force five to divide the order of its automorphism group, impossible. The action on the Frattini quotient has two-group kernel and its image is contained in \({\rm GL}_j(2)\) for \(j\le3\), of order prime to five. Thus \(C/\langle a\rangle\) is nonsoluble of order 60. A nonabelian simple section has order dividing 60, has even order by Part I, and cannot have a cyclic Sylow two-subgroup by the normal complement theorem. Its Sylow two-subgroup is therefore a four-group. By [Part III, the four-group theorem](../../RankTwo/08-four-recognition.tex#L646) the section has order \(k(k^2-1)/2\) for an odd prime power \(k\ge5\) and is \({\rm PSL}_2(k)\). The order forces \(k=5\) and equality with the entire quotient.

Some involution of \(C\) projects to an involution of this quotient. Since the latter involutions are conjugate and \(a\) is central, all lifts of each have order two. A Sylow two-subgroup \(P\) of \(C\) is therefore elementary abelian of order eight. It is Sylow in \(K\) as well. Transfer to \(P\), followed by a linear map to \(C_2\) detecting \(a\), detects \(a\) because its index is 15 and \(a\) is central. Its kernel in \(C\) maps isomorphically to \(C/\langle a\rangle\). We have proved
\[
                        C=\langle a\rangle\times{\rm PSL}_2(5).
\]

## 3. Matching the groups and the witness

Use [Enguehard, *Caractérisation des groupes de Ree*, pp. 50–51, the assertion for \(q=5\)](https://www.numdam.org/item/AST_1986__142-143__49_0.pdf#page=2), citing Janko (1966). It states uniqueness up to isomorphism at this parameter under the three conditions of no subgroup of index two, abelian Sylow two-subgroups and the indicated involution centralizer. Section 2 and perfectness give these for \(K\). Simplicity of the input and [01 §§1–4](01-eight.md) give the same three conditions for it, since \(g\mid f=1\). Thus the input is isomorphic to \(K\).

For the arithmetic statement use [Fixed F1, F3–F5](../transfer/Fixed.md). The complete input centralizer has order 120, giving the single standard bound \((120^2)!\) by F4, or one can use [09 §1](09-descent.md) to get the exact order. The ordinary uniqueness and presentation comparison therefore apply on a fixed finite domain of tables. In particular choose word representatives in \(K\) with empty representative for the identity. For each representative followed by each signed letter, equality in \(\mathcal P\) gives a finite path of the permitted insertions and deletions to the successor representative. This supplies the third list by F3, in addition to the actual generator images and representative list. Transport all three along a table isomorphism, labelling the input identity zero as in the specification. F1 applies once to these fixed finite assertions. This proves the required existence in arithmetic without any uniform statement about presentations of variable size.

