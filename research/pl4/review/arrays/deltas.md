# ARL4. Follow-up to the A0 review

Dated 2026-12-17 UTC. This records an additional seam test and checks the incorporation of earlier changes in A2. Hashes are SHA-256 of the reviewed files. The original paper version A0 had hash `49bfd42ee53510274ead57591ead030bf8a0301465469262214fa74139ea58a5`. The following assessments on it and its individual successor modules are retained without retroactive editing.

| Review | SHA-256 |
|---|---|
| [Local calculations and exceptional bar](a0-local.md) | `644ef0dcbc9588259630a1a4351f6ddd368837235c85937357c4cec4437911e7` |
| [Corner and page](a0-page.md) | `92f636219458456b5c753e77daeccc57c5ea8a10934dbd8e640852e8ad2c0b1d` |
| [Seam and puncture](a0-seam.md) | `b14afc697f9a8080b84c31e6874526ae8caa2513d159abead0d2a61938a9ccb5` |
| [Assembly and move test](a0-assembly.md) | `84538e5797fcc73dd3b0f8fcec6098e3aea885537e8a97d25e5f93c7ee3b3199` |

## ARL4-S7. Identification of the square root

I raised a sign issue at `sw:sectors` of g11 `sew.tex`, hash `4840f9d8446812cc4fd283540cbd9af86eca8cb15d645b11459e77acaf72f83a`. The comparison on a simple loop by `cl:torusjet` fixes the *squared* trace. This alone does not select a root in the classical pants chart mapping to the product of three *single* insertions. X-close 133–145 (hash `acf8acb356bbf2c232ca539094ae59d2fcd381d58226592d0b13e6b0d3ea6133`) refers for this purpose to X-positive 426–446 (hash `3a64e86b3440d1adedba44438bd527c21d40a1f8451a6e3f337d59fb82fba1b5`). The latter uses polarization with an additional word $g_1g_2^{-1}$, for which a simple-cuff comparison would not by itself suffice. The relevant distinction here is between identifying a specific lift of a generator and knowing its square. This objection concerns the justification of a sign, without exhibiting an opposite sign in the ordinary calculation.

I checked the repair in g13 `sew.tex`, hash `19bf7f801b6710a8d1c08fe134d28531512d25f3c484b736ee5f433c5d83e23d` at 130–162 and 370–418. It avoids this extra identification entirely.

1. Before connecting any cuffs or imposing repeated pin readings, take the regular module of the classical pants algebra. This module lies in $\delta=0$ by `cl:handle`(2). Testing the strict map to the full seam and using `cl:bound` gives an isomorphism on $H_\delta^0$ because both degrees $-1$ and $0$ vanish on the tested cofiber. The map preserves bidegrees. Hence the full geometric product of `cl:volume` has a unique classical preimage in that degree.
2. Let $x,y,w$ be the three zeroth squared traces. The cuff calculation suffices to identify the square of this preimage as $xyw$. In the free basis of `hd:pants` write it $f+gz$ with $z^2=xyw$. Here the coefficient ring is a localization of a polynomial ring in independent variables over the coefficient field. Even with any of the incident fractions, its fraction field contains no square root of $xyw$. An equality of squares would give an even and an odd order at $x$ on the two sides after clearing denominators. One may use only the finitely many jet variables in a putative equality. In particular $g\ne0$. Now $2fg=0$ gives $f=0$ and $g^2=1$. Thus the required class is either $z$ or $-z$ and furnishes a free basis together with $1$. This argument must precede the matching of legs. Freeness of the chosen basis then persists under subsequent extensions. No nonsquare assertion after a pin specialization is needed.
3. For `sw:plus` either choice as a basis gives the same calculation, provided the actual preimage was used to define $u$ on the classical side. Its image is then exactly the geometric numerator in the full bar. To identify the sign on the chosen vectors, compute the two full placements on each punctured-torus bar identity *together* in the ordinary unlifted calculation. At this point the bar's three-manifold still has boundary, hence `cl:deck` detects equality for the fixed lifts. By `cl:ordinary` the two cuts read the two generator squares times the respective commutator trace, as checked in ARL4-S2. Interchanging the generators inverts the commutator and leaves its determinant-one trace unchanged. The joint product is precisely the product of the three squared match traces, including its sign. The equality holds before the further fractions, so also after them. On the cable the two placements are directly $b^2$. On the $O$ side only the full placement and the loop check of ARL4-S1a are used.

This closes ARL4-S7 in g13 and the A2 copy below. In particular the proof retains the two actual vectors in the same summand and uses the selected basis generator only through the strict inclusion.


## ARL4-V1. Assembled-copy check

I compared the marked module bodies of A2 `pl4.tex` SHA-256 `f093d9bb7158cb0d8f8fa4ca56862126c8a1db1b1778a6d94f4f727ea70ec0fa` with the following individual files, ignoring trailing white space after the module text. Line numbers below are in A2.

| Lines | Module | SHA-256 of module |
|---|---|---|
| 1910–2539 | geometry.tex | `b4e36a34630b466108fa63d67d3b2d358119f826206025f0369c105d847ef07c` |
| 15469–16389 | handles.tex | `b25089186f8a4e5232093c317ab24ecc656aa388975405cd0222fd48d85abb54` |
| 16392–16640 | relative.tex | `817461c29878fd4876c502186744971baf9c5d1a22d81e7316a66aa99ea31e9c` |
| 16643–17585 | charge.tex | `5da1dd81c9e3ccd89367027c440bb3c0a7b367cd110c357dfa5dc735bd62efcb` |
| 17588–17874 | cable.tex | `2f70ec8e079bdd958f630ede45967eaab1a908a860f259adc32c5b7318c35231` |
| 17877–18963 | page.tex | `ceca3cf26258490efe36d1d2cdb13435920b9338a29df62ca715984239f07ee1` |
| 18966–19250 | polygon.tex | `1d60c391345f7ec6394a73268a82b825d1f0e2f8d016178a9ff5a0ac6ba80031` |
| 19253–19830 | sew.tex | `19bf7f801b6710a8d1c08fe134d28531512d25f3c484b736ee5f433c5d83e23d` |
| 19833–20209 | assembly.tex | `dc6ab7445c597599dcb9ffec24feaaaa4133382c88d2030be0ed025f1075139e` |
| 20212–20263 | end.tex | `5b783dc0155ba8a01410bcea63bc2832f59fc8ee3629ec45386fc3d9405e76f6` |

The repaired width argument is present (ARL4-C3a,b), as are the mate conventions (ARL4-R1a), opposite-end placements (ARL4-S2), collar lift (ARL4-S1a), arithmetic matrix action (ARL4-H3a), self-paste order (ARL4-A4) and seam generator (ARL4-S7). These statements pertain to A2. The intermediate copy 03 did not contain ARL4-S1a.

I rechecked the following supplied interfaces for A2.

* At 4181 the relative cofiber bound is still tested on both sides, with strict induction preserving the bottom degree. The change from 05 to 06 `cloud-calc.tex` clarifies the degree $2-m$ for a list of $m$ changes. It does not alter any bound used here.
* The comparison at 11249 in the ordinary setting and the sheet identity at 11315 give the product on each unlifted bar before the further fractions. The comparison at 15248 on a single collar gives the squared traces needed for ARL4-S7. The classical chart at 15624 uses $w$ equal to the third squared trace. Its ordinary algebra lies in $\delta=0$, so the test on the regular algebra uses the allowed grading.
* At 17588–17874 I checked again the two exchanged rotations against X-peripheral 206–497 and the mate and layer conventions of ARL4-R1a. In the orbit with two labels, substitution of $\phi_1(u)\otimes W_1$ for the contracted object $v$ places $\phi_0(W_1)$ to the left of $W_0$ even when both are nontrivial. Both identifications use the same collar rotations in depth. No transposition of the two labels on one single collar is used. In the two scalar contractions the factors $vu$ and $\Phi(u)v$ agree on paired insertions by using $u=1_b$. In all terms used to identify the identity in the resolution the arrows have degree zero. In a general term the contraction uses the same graded interchange on the two ends of the comparison. The annular tests can therefore use a transported regular source, and the counit leaves the same empty class.
* The changes in 04 `cloud-grid.tex` and 04 `cloud-weight.tex` concern the construction of the coherent operations on disjoint disks and on entire retained rows. In ARL4-A1 the free disk variable is retained until its bend and co-Yoneda contraction. The rim transfer requires the resulting turn comparison on arbitrary such inputs, not a new vanishing assertion on a braid after closing several rows. The new version tests on the separate row targets before stacking and then specializes the comparisons. Thus this application uses the same turn assertion as before. The same point applies to substitutions in the annular tests and the sweep with an old exterior. The arguments here continue to assume that construction and its higher comparisons.

Hashes of the relevant input copies in A2 are given below. This inventory fixes the scope of the interface recheck.

| Module | SHA-256 |
|---|---|
| cloud-calc.tex | `17239b00431d3fa292dbcf7585c45849ef96f3242c6150f3e80b821d2a9527e9` |
| cloud-grid.tex | `16a0ab00398d39eeb1f11b71edde68e2658569b25fe9c1d7bcff731d3ed9aa43` |
| cloud-lifts.tex | `50f9afd9906aa9fd8a4f387245f7590955f1d4badf8f73809930e8c2aebdb4e7` |
| cloud-cap.tex | `1af495bdaa532b8e5c39515e50f296e8712955534ab15fd7b544a199f5a0afce` |
| cloud-weight.tex | `9814cb0dbe869a82a70ffc37302f3fe9d0ac12125c680c48618e736fa74d1d48` |
| cloud-sweep.tex | `8e3cd490f599017be4274030fc8ae98db2d7d2360d43452b01d31715e8267871` |
| cloud-width.tex | `a23bd01b37e8ca409ad7d9bd97f5a793855f43f369ad84d84c2d81fc74db7fa4` |
| cloud-regular.tex | `aa7627277dd1792278e3920f316e4802920d909bb8229c0e76f5ef2efa0b081a` |
| cloud-graphs.tex | `9fc21df037c9513d3ddb6c291b95213b4d31534f5ecbb2ebabab5a368bc3df57` |


## ARL4-Q7. Fractional end markings on a PL tube

I also tested the PL framing realization in A2 `page.tex` at 687–713. For the clipped formula the displacement at the outer square of radius $R$ follows the prescribed lifted turns, and at integral turns the map is the identity at every radius. At fractional terminal turns the same formula does not in general give a rigid angular translation at every smaller radius. The text allows a choice of representatives for the marks. If an adjoining product chart already specifies the angular translation at every radius, one can impose that extra condition too.

Let $\theta$ be the path of turns on the outer square parametrized by $t\in[0,1]$. Define a real displacement on the boundary of a rectangle by
\[
 D(0,t)=0,\qquad D(R,t)=8R\theta(t),\qquad
 D(r,i)=8r\theta(i)\quad(i=0,1).
\]
The corner values agree. Extend by triangulation and coning, using rational values for the additional vertices. For each radius $r>0$ translate arclength by $D(r,t)$ modulo $8r$. The bound $|D|\le Cr$ follows by taking the maximum of the ratios at vertices with $r>0$ and using affine interpolation on each simplex. Only finitely many wraps and square-side changes are needed. The map and its inverse by $-D$ are PL, fixing the center. A prescribed path of representatives in an end chart works by using its displacement on the corresponding boundary instead. For a homotopy of paths one uses the same construction on a prism with the given facets, again with displacement zero on the central face. Thus no choice of fractional representative affects the two whole-turn computations in ARL4-Q4.

I found no unresolved mathematical objection in the reviewed applications under the indicated input constructions. This conclusion is confined to those applications. In particular it is conditional on the independent establishment of the coherent disk and grid operations, their comparison on whole diagrams and the uniform arithmetic presentations of the derived operations.


## ARL4-V2. Further foundation changes after A2

The next four module revisions below were compared at the changed passages. The distinction concerns *where* end braids are permitted. A recorded residual row now permits only end transports separate on its two end disks, while arbitrary free input tangles can still enter as arguments. A collection of elementary row pieces each with such transports can be juxtaposed by transporting whole disks and undoing the top and bottom braids within each individual disk. For the Hom test, closing the individual terms first separates the components factor by factor, before any cancellation requiring end braids. In particular an extra braid moving around an active footprint need not be assumed elementary. In the use at ARL4-A1 a rim disk with free input is still represented by its own variable through the bend. A general operation with such an input uses the comparison of these row tests before specialization. For the weight correction the new test computes one finite matrix in the represented target on each fixed source word. The finite $h$-range used for this word places no bound on simultaneous lengths at the subsequent cut. Thus the changes impose no further elementary-row or uniform-length hypothesis on the applications in this review.

| Revision | SHA-256 |
|---|---|
| 03-cloud-disk.tex | `3d910be7b93db897aa60923120c2467aeb1a0a28e79f3e519e661da6a9fc4359` |
| 03-cloud-top.tex | `0f29d6940860dafabf9abc35aaaef0e37219694b8cd979eb8a90a54346b8b244` |
| 05-cloud-grid.tex | `42317910ccaa83354799b2f8500284d90918f83a896653a49c67a8c11be124f8` |
| 05-cloud-weight.tex | `e324db15d6f65430364d574118f953a33fde2805f4fd79ac3a6d0553bcde3d5e` |


## ARL4-Q7a. Revised framing text

I verified the replacement in g14 `page.tex`, SHA-256 `b7bc196660545cfbbd6e95b74cf42cab18f20802999cbd394eeb5bdf65dd8b46` at 695–732. On a strip between consecutive fixed parameter marks the two triangles of the rectangle use only the four corner values. The ratio $D/(8r)$ at $r>0$ is a convex combination of the prescribed endpoint lifts with the barycentric weights multiplied by the respective vertex radii and normalized. The rotated representative thus stays in the prescribed interval of lifts. At a half turn it is the antipodal map on every square, including throughout any constant end collar. The relative prism calculation agrees with ARL4-Q7. The argument uses the same whole turns and the same framing costs as ARL4-Q4. This closes the fractional end-mark check on g14, which supersedes the A2 text on this point.

