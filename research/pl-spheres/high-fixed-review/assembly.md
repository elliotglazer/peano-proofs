# HF-V2 · Five-dimensional proof, manuscript recheck

17 December 2026 UTC. Mathematical follow-up under Protocol A. [Initial scope and record](RESEARCH.md) applies throughout. I preserved the six initial review files unchanged, including the original HF-03 objection. [Their first manifest](SHA256-review-03) has SHA-256 `1f5e14835c950db2ce36198065244d1084323dcc86b863cec636a4adbaaefd44`. [The cumulative manifest](SHA256SUMS) includes the first manifest and this supplement. These records are an independent project reader's mathematical assessment with finite diagnostics.

I compared the three new module texts against [snapshot 03](../high/five-work/history/03/SHA256SUMS). The following hashes identify the working inputs read, in case the sibling manuscript is revised again. The last four entries identify the surrounding interface and driver. The companion files of HF-V1 have unchanged hashes.

| Source | SHA-256 |
| --- | --- |
| [F](../high/five-work/fixed.tex) | `96e8c0f72668e747815903f440ced9a1774b74d7d0e8fb3955ef6b4d36486879` |
| [L](../high/five-work/level.tex) | `206df99401860e82c5d5d5215a3681661241d1d576e789a2fea0894e3b6a0621` |
| [S](../high/five-work/surgery.tex) | `5aaf7b337cfe16658d9ce255e3b46f47095d7d75f10ab1fa7d19f2613fbe7eda` |
| [Collar](../high/five-work/collar.tex) | `354dcbc4743255b2665fa70addacda7b3db7740c5ff89076af3b0ab67b471ce5` |
| [Smooth conventions](../high/five-work/cerf.tex) | `bb6d21b229d24d9fcebed0a40c429b5e07e3b3a8be44fead472a22bc54a0d306` |
| [Combined driver](../high/five-work/higher.tex) | `5a2ca4c12148eab678cd4425d01bce83c01d21a9fcf5997d6e105f5ce1139ab5` |
| [References](../high/five-work/references.tex) | `e92322f4ea0b12b7f6b9fdce837d5a1c84bce0c5feba170ae4dbfb0ae293965c` |

## HF-V2.1 · Fixed comparisons

F 219–249 now explicitly distinguishes extending a boundary primitive from finding an absolute primitive. Extend the given $(t-1)$-cochain by zero across the remaining cells, obtaining $u_0$. Then $\sigma^*c-\delta u_0$ is a relative $t$-cocycle. Its class vanishes if the disk dimension differs from $t$. In dimension $t$ the evaluation on the relative fundamental class is the discrepancy, and an inserted sphere adds its evaluation with the sign of the chosen disk orientation. Using the negative discrepancy hence permits the extension without changing the boundary primitive. The pinch is performed at a constant flag simplex. This supports both injectivity at the higher homotopy groups and the exceptional connectivity check. The new text leaves the filtration calculation of [HF-01](fixed.md) intact.

F 304–335 specifies the **standard** selection of finite contractions. The list is a function of the fixed model, matrices and degrees. Searching for the first successful homotopies there can be justified in ordinary mathematics since there are finitely many standard requests, each with a witness checkable on natural numbers. Arithmetic generation subsequently uses those witnesses for arbitrary coded maps. There is no step asserting that PA proves the entire ordinary correctness theorem behind the search. At F 349–385 the corrected expression $i<n-2$ gives $i=1,4$ already at $n=7$ and throughout stabilization. The cover, tree disks and generator nullhomotopies remain fixed. [HF-02](fixed.md) records the ordinary inputs and source locations.

## HF-V2.2 · Model, products and support

L 267–328 retains the HF-03 choice order. The new common inverse bound for disjoint products is valid. After putting their parameter boxes in disjoint translates with total diameter $D$, different component images are separated by some $\delta>0$ for the given finite family of compact disjoint products. Use $L\ge D/\delta$ as well as all the component inverse bounds. The cross-component Lipschitz error is made as small as desired using the positive parameter separation and uniform errors. The projection mesh has already been fixed by the core and the ambient $1/8$ condition. Thus the $17/64$ estimate in [HF-03](geometry.md) applies with this common $L$. This argument does not presuppose disjoint middle representatives before the PL moves.

S 19–55 retains the lower-dimensional parameter images used in [HF-08b](tables.md). When one point is fixed, moving the other point gives the six independent value changes needed for disjointness. The protected collars already handle the prescribed contacts. S 156–174 now uses regular ball cells as suggested in HF-05. For $\sigma^j\times D^r$ the relative boundary is $(\partial\sigma)\times D^r$ because the term $(-1)^j\sigma\times\partial D^r$ lies on the rim. This computes the shifted incidence complex with the stated ordering. In the old $S^2\times D^4$ the two relative groups occur in degrees 4 and 6. In the new $D^3\times S^3$ they occur in degrees 3 and 6. The degree-three normal disks have boundaries generating the old $H_2$, allowing independent orientation choices, including when the target generator is torsion. The double-cylinder comparison transports these calculations with their attaching maps. S 283–367 keeps the first-jet corrections, quaternion lift and integral duality proof. The exact-sequence and pairing arguments checked in [HF-06–07](geometry.md) still apply.

## HF-V2.3 · Interpretation

The smooth conventions add an explicit cutoff rule whose derivatives can be estimated at each requested order by a polynomial times the decaying exponential. On the positive side the estimate $u^a e^{-u}\le(a+1)!/u$ follows from the $(a+1)$st term of the exponential series. For any tolerance one therefore has a numerical neighborhood of zero for each specified derivative, and the complementary compact boxes use ordinary polynomial approximation. This is a single table of jets from finite recurrence data. The map and collar outputs used here and the order of requests in S 430–end still support [HF-08](tables.md). The combined driver applies the filling criterion with the six-dimensional product statement exactly as before.

I found no further mathematical objection to these three modules given their upstream hypotheses. I did not check the entire revised smooth ball and collar proof or the entire higher-dimensional handle proof. This receipt records no ruling on those independent inputs beyond the particular interface checks above.
