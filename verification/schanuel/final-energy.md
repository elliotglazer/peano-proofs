# Final assembled author check of §8

16 December 2026. This supplements `record-energy.md`, PS-E01–20 and PS-EF01–07, for Protocol_A tracked author verification. I reread *Interpolation and transport on a coded surface* in the assembled manuscript, lines 6136–8442. Its 2,307 lines agree byte for byte with the amended module. All line references below use that assembly.

| Text | SHA-256 |
|---|---|
| schanuel-pa.tex | `a13255a1c08f6edb53e0cef779db380ad133ffc184d2005e08f124cf287f2fb1` |
| energy.tex | `a15b747f0fa305e01085df1cd7d36939ae97eda0798b5f8e5a7c4945cee1eb04` |
| record-energy.md | `fa00870ff8385b74360f097493fd67a6f3f2ed8c02e00c5ca5b08b18e998a6aa` |
| review-energy-pa.md | `0cc9812efdb24ba99448f8dfca7b330cf744af1eea272b0dd926421ce1247e2d` |
| registers.tex | `1080a23eb2bdaed0e663bc173e1a5d30210678d2cd20c0b6a95d9ac233ed9e3f` |

## PS-EF08. Hypothesis for passage of submean

A comparison with the earlier section `a822c5abab9ebd424f4d538bf2eaca2b31a28f310a9b64601eb92337a1cea444` shows exactly one changed passage. E-PA02 in `review-energy-pa.md` raised the objection that geodesic convexity only bounds the mean cost of a boundary polygon. The comparison of its center to that mean requires a separate hypothesis. This qualifies the submean sentence of PS-E16. The assembled text at 7918–7920 now explicitly assumes submean in the approximating bundles for this passage.

At a fixed mesh lift the vertices strongly. Convexity bounds the polygon mean by the vertex mean, and averaging its rotation gives a choice within any tolerance of the boundary integral. The amended hypothesis bounds the center by the polygon mean. Use lower semicontinuity on the lifted centers, then contraction and lower semicontinuity as the mesh shrinks. The measurable choice argument of PS-EF07 applies. Heat evolution itself uses total convexity and the compactly supported exchange inequality.

I rechecked the supply of the additional hypothesis in §9. On a finite trivializing cover apply simultaneous sampling and divide by degree. In the cusps cut the boundary family to an invariant orbit barycenter across a unit strip. The squared polynomial speed bound times exponentially decreasing area gives vanishing additional cost. The center agrees on the retained core and is constant beyond the strip. Drop its nonnegative strip cost before exhaustion. In *Global energy*, 9428–9482, pass first to a fixed smaller restriction at the output by grading and lower semicontinuity. Bound the boundary by its full energy, then take the supremum over smaller restrictions. This avoids assuming that arbitrary cuts commute with centers. At 11198–11220 the simultaneous vertical action commutes with the common horizontal transporters, so this inequality bounds the sum of the two column energies. The walk limit at 10765–10788 uses the common initial Lipschitz bound at fixed $k$, taking the band limit first.

## PS-E21. Other checks and disposition

PS-E02–15 and PS-E17–18 retain their source and calculation evidence. After the changed passage add two to the old section-relative line numbers. I rechecked the graph and annulus normalization, ordered collar bounds, initial value derivative, signed integral on connecting strips using both orientations, domain of exchange, single resolvent table and independent columns giving the factor $1/e$.

For PS-E19 I also checked the compactified comparison at 10605–10712, orbit formula at 13619–13684, interior disk and final collar at 15170–15219 and 15444–15529, and the mode estimates at 15842–15987 and 21048–21091. The latter use the intermediate norm bound and the output-to-input mode ratio. The determinant comparison is on the complete relative operation. At 16600–16629 and 17947–17980 the common strip approximation and the separate fillings on the resolving band precede the narrower subquotient. These uses retain the stated hypotheses.

I found no unresolved mathematical premise, external source check or essential computation in this scope. This is an author assessment of §8 and the indicated applications. It gives no separate verdict on the rest of the manuscript.
