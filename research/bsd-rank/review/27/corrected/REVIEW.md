# Volume XVI, correction to Proposition 241.2

The corrected [volume](../../../versions/corrected/vol16.tex) replaces the argument for recovery of the saturated kernel at lines 24996–25007. Its statement, numbering, labels, source length in lines and all other text are unchanged. The [mathematical notes](NOTES.md) verify the hypotheses on the actual row and the order of the estimates. The separate correction lemma in the earlier review is now implemented by a call to the existing Lemma 235.6.

**Finding.** The integral row gives a lower bound for the kernel degree. An upper bound for the relaxed degree requires recovery. Apply X (136.19) at fixed strike with the two outside tails and then increase the strike. The original row estimate in 241.1 and the affinity error control the two losses separately. The argument still works when the row loss is positive at each individual index.

## Consumers and order of proof

| Location in XVI | Check |
| --- | --- |
| 241.19, lines 26631–26655 | The only direct use of 241.2 is the alternative at line 26635. The preceding route via 234.3 and 235.4 uses a strict physical row. The alternative uses the small preceding prefix price. The proof below checks that the latter supplies the required image estimate **before** induction. |
| 241.14, lines 26131–26174 | The forward reference to 241.19 at 26169 follows the proof of 241.14. It concerns the lower sign of the split evaluation. The independent estimate in 235.2 at 15794–15839 proves it. Thus the reference back to 241.14 at 26694 introduces no circular hypothesis. |
| 241.20, lines 26783–26907 | The two references to 241.19 at 26794 and 26803 apply its split rank and local tests to the determinant inequality. This application uses the limiting strict diagrams and the aggregate lower bound. It does not require zero row loss at each earlier index. |
| 241.21, lines 26910–27002 | The references at 26974 and 26997 use the rational adjustment and the common placement of 241.19. The references at 26917 and 26999 use 241.20. The numerical adjustment precedes the cap and depth choices. The growth, modularity and scalar inputs are separate. |
| Lines 24783 and 27036 | The first is a guide to 241.21. The second discusses the strength of 241.20 in Remark 241.22. Neither imposes an additional row condition. |

### Before and after induction

At each original index the first saturated image on the tape equals \(K\) generically, hence with the saturated structure in \(V\). Thus \(d(K)-d(R_0)=l=o(1)\) after normalization, which is precisely the upper bound (235.4) at line 15657. This uses the loss estimate before taking the relaxed degree. The matched graph has the degree of the source because its projection and inverse are induced by integral maps on both endpoints. This checks the graph hypothesis of 235.2. See 235.4, lines 16129–16150, and 237.4, lines 20463–20522.

For induction write \(R_i=A_i/D_i\). The full preimage of \(K\) between \(D_1^{\oplus2}\) and \(A_1^{\oplus2}\) is specified by the row having value in \(D_2\). It is therefore a matched cut. Preservation of this condition and saturation identify its induced interval with the kernel on the receiving grade. At one common displacement X (136.14) gives
\[
 d(I(U))=\operatorname{rk}(U)d(D')+M(D)d(U)
\]
on the three vertices, \(K\), and the quotient by subtraction. Here \(D'\) is the shifted receiving grade and \(M(D)\) is its unchanged frequency moment. The rank terms cancel in each of the two losses, giving \(l_I=M(D)l\) and \(r_I=M(D)r\), exactly (231.10). This part of 231.6, lines 10804–10847, is independent of the alternative proof of its physical row bound. There is no multiplication of a small rank error by the large displacement. The fixed receiving moments and occurrence counts are included in the preceding precision request. The two tail tests for the receiving grades are those of 235.7, lines 16411–16565. The pure pencils are therefore strict after induction. No statement about an unmeasured mixed kernel is needed.

### Split comparisons and final use

Fix \(8u_L<b\) as in 241.19. For any requested error take \(K\) small enough that \(6u_L+u_K<b\) and \(2^r u_K\) is smaller than that error. Here \(K\) denotes the small comparison parameter of 241.14. Keep the layout and the comparison at \(L\) fixed. Make all pure tests on the enlarged list first. Choose the common positive offset \(A_0\) beyond the negative coordinates. Normalization and the first shift put the split centers at the required displacements. Apply the second shift only after listing the reverse calls of each lower endpoint \(B\) at \(v_s\) and \(v_s-m'\) for every imposed mass \(m'\), as in 235.9 and 237.4. In particular the test at \(m'=b\) uses the entire layout.

At the negative split the interval kernel is bounded by \(H(J,v_s-b)+N(B,v_s-b)\), tending to zero at center \(-u_K\). At the positive split the upper deficit is bounded by \(N(J,v_s-b)+N(B,v_s-b)\), tending to zero at \(u_K\). The section ranks are \(b-u_K,b+u_K\) and the slot rank is \(b\). Thus the complementary defects of 241.14 are both \(u_K\). This proves the two estimates independently of the conclusion of 241.19. No uniform rate as \(K\) decreases is used.

The positive margin also gives the preceding pure translates of 241.8. The strict split actions of 235.2 and 235.7 give the rows for 241.9 and the reduced columns for 241.6. The scalar inverses in 241.19 are inverses on the arithmetic bundle by VII 88.25. Use XI 149.10 for a fixed list of denominators at the ordinary comparisons. Literal inversion of such a denominator modulo a prime dividing it would be invalid. The frequency and span data give the duration bound written at lines 26751–26757, with one common duration per prime. On an added full box use the enlarged mass at the negative split and the projection forgetting that summand in the local lower bound.

The remaining mixed degree readings of 241.18 use the common strict extensions and ordered external probes retained by 237.4 and 237.6. They are independent of the method of proving the separated row estimate. The two routes give the same limiting matrices, centers and error limits. In 241.20 the resulting cost is \(\sum_{ij}(V_0)_{ij}G_{ij}\). For a positive semidefinite \(V_0\) with the same diagonal as \(G\), the strict entry tolerance \(1/(64r^2)\) gives the deficit bound
\[
 r/(64r^2)^2+2r(r-1)/(64r^2)<1/8
\]
of XV 221.14, including \(r=1\). The two additional losses \(1/128+1/128\) leave the contradiction at \(r-m_0\ge1\) unchanged. The strict entry test in 241.21 is made before selecting the numerical library. This checks the effect of the correction through the arithmetic application. The signed proof of the upper implication in the rank equality article independently uses the two-loss calculation.

## Source and numbering checks

Paths in [SHA256SUMS](SHA256SUMS) are relative to the collection root. Hashes use UTF-8 with LF line endings, retaining the terminating newline. The two files have 30,666 lines each.

* The frozen source is at [draft/general/vol16.tex](../../../versions/original/vol16.tex). Its digest is `99a3f016aad87015cc8e9ff3bd49952444e78339f82e635092a0e8ab06eccd61`.
* The corrected source has digest `3719237bf5a80e1937e9e5fa98cf05c0f8dcee0c0779e303e526532f1b63d5ce`. [The line map](line-map.tsv) records both digests of each inclusive interval. Lines 1–24995 and 25008–30666 agree byte for byte. The replacement occupies 24996–25007 on each side, corresponding to lines 251–262 of the archived section 241 source.
* In [the source table](vol16-sources.tsv) the original 20 source hashes and all insertion boundaries are unchanged. Only the inserted hash of the block at 24746–27050 changes. All 20 original and 20 inserted hashes were checked. The original source hashes refer to the archived source tree under `draft/general/original`.
* All 507 labels occur once at their original lines. The sequence of environments, counter operations, headings, labels and external number commands is unchanged. There are 1,546 internal reference occurrences to 418 targets. The only addition is the reference to 235.6 at 24996. All 1,318 external citation records still match their 317 targets, using the frozen auxiliary numbering. The correction introduces no external citation.
* No other numbered volume or linked article cites a result of §241 by its label in the recorded cross-references. Existing inbound records for XVI carry the frozen source hash in 234 rows for the upper comparison, 142 for the point rows, 36 for the rank comparison and one for the signed calculation. Their 113 distinct targets retain their labels. For a new edition refresh the source hash on all 413 records and recheck the printed pages after typesetting. Of these, 93 currently point to page 239 or later. This verification concerns the source and the numbering structure. It makes no claim of unchanged pagination.
