# Hadwiger–Nelson applications and predecessor arguments

This is the scope ledger for the longer notes, 12 December 2026. Follow [HN-C1–C6](transfer.md) for the general theorem and [PL-C1–C3](plane.md) for the plane. The [release register](releases.md) lists the actual papers. The [computation record](computations.md) distinguishes finite verifications from examples.

The baseline is [b5a7e9f](public/revisions.md#entry-b5a7e9faf180b). For the R1 bytes use the [tagged manifest](evidence/v1.0.0.json). A row marked **selected** identifies the precise portion carried into a released proof. **Example** means only the stated calculation was replayed. **Working** means the application still needs review before release. It does not mean an error was found. A comparison source named in a working note is not qualified as a theorem for any released proof by that mention.

## Two layers of radicals

**HN-D28 · R2, 12 December 2026.** The [new transfer](../research/hadwiger-nelson-radicals.md) has its own [proof and findings record](radicals.md) and [manifest](evidence/v1.1.0.json). The earlier rows below describe R1 and the work it examined. R2 retains the labelled inequalities and uses a different line estimate and progression argument. In particular the new rational rotation list needs a separate argument about pairs of tags. Group invariance of the old list would not suffice. The change gives a two-layer graph bound in all dimensions and a single-layer bound in the plane.

**HN-R4.** D17's second example gives RG-C4 using the same integer mesh as HN-C4. PL-C1 gives the geometric hypothesis of RG-C5 with the same $L$ and mass as in R1. The new estimate on $Z$ changes the strict planar count to $T_9$. The [new compiler](../scripts/hn_radicals.py) uses the existing radial checker, the sign procedure for the compass examples and the finite colouring search. [Four checked outputs](../research/hn-radial/README.md) describe the new generator. Two include explicit subgraphs. The R1 bounds, earlier program modes and working proposals retain their separate status.

## Simple graphs and periodic colourings

**HN-D29 · R4, 12 December 2026.** The [sparse graph paper](../releases/v1.2.0/sparse.pdf) proves an unweighted result corresponding to HN-D5 by a separate construction. Its [argument and review](sparse.md) use the common radical list from RG, a rational rounded distribution and a new comparison with simple graphs. The graph carries no edge multiplicities. HN-D17 supplies a concrete six-colour input whose slack permits a larger normalized gap. The earlier construction in HN-D5 and its estimates retain their historical status.

## Spherical and spatial estimates

**HN-D30 · R5, 12 December 2026.** The [spherical](../releases/v1.3.0/chords.pdf) and [spatial](../releases/v1.3.0/space.pdf) papers incorporate the finite arguments of HN-D18–D25 with the changes in [C-A1–A12, V-A1–A10 and CV-F1–F11](space.md). This resolves the Pelleriti comparison and the mathematical checks left open in HN-R3 for these applications. The optional qualitative stopping argument, the old graph parameter choices and disconnected numerical examples in those notes are excluded. We use actual tables, effective bounds and one common state map for the two tests. The rows below describe the earlier status at R1.

## Several distances

**HN-D31 · R6, 12 December 2026.** The [field paper](../releases/v1.4.0/compass.pdf) covers the replacement, search and near-unit questions of HN-D11, HN-D15 and HN-D16. Its programme bound and arithmetic also treat the point encodings in HN-D13. The [real distance paper](../releases/v1.4.0/real.pdf) treats arbitrary real lists, all characters, exact weighted models and qualitative transfer. The [Ramsey and distance paper](../releases/v1.4.0/distances.pdf) proves stronger statements for HN-D26 and HN-D27, with the extension to arbitrary real lengths in Corollary 12. See the [applications and findings](distances.md). The status of the original notes in the tables below refers to the earlier arguments, with HN-D28–D31 giving the subsequent dispositions.

## Finite character tests and opposite directions

**HN-D32 · R7, 12 December 2026.** The [finite Fourier tests article](../releases/v1.5.0/algorithms.pdf) develops the arguments of HN-D12–D14 and gives new bounds for the examples in HN-D17. It includes proofs of the sample comparison, both finite section tests, direct endpoint placement, rational optimization, and the size and edge decisions with separate root codes. The earlier general checker is used for nine [replays](computations.md#finite-tests-and-opposite-directions). For the essential arithmetic of the examples there is a separate integer calculation and a second implementation. See [FT-A1–A13](tests.md#fourier-tests).

The [opposite directions article](../releases/v1.5.0/opposite.pdf) resolves the review of PL-D11. Section 5.3 compares the four-family construction with PL in the same schedule. The main proof in §§2–9 uses two families, new quantitative estimates and the earlier PL and RG results at their cited tags. See [OP-A1–A13](tests.md#opposite-directions). The statuses in the original tables below describe the work at R1, including the portions superseded in R2–R7.

## Rotation lists and a smaller planar bound

**HN-D33 · R8, 12 December 2026.** The [rotation paper](../releases/v1.6.0/branches.pdf) gives the planar and spherical list estimates, the translated graph retaining the site tests and a uniform directional version of the earlier weighted comparison. See [BR-H1–H3](scales.md#historical-coverage-and-quantitative-comparisons) for the precise relation to HN-D4–D9, including the improved size bounds from RG. The optional branch argument is Proposition 11. The weighted comparison and the assertion about all directions have different size estimates.

The [new planar paper](../releases/v1.6.0/shift.pdf) keeps the angular geometry of OP in HN-D32. It estimates inverse local proportions before constructing one map on the entire scale list. The use of PL now involves a local relative exception in every translation disk. The [checks](scales.md#averages-over-scales) cover the new geometric inequalities and the insertion of the resulting gap into RG. The earlier $T_9$ and $E_5(50)$ calculations keep their original scopes.

## The plane

[The complete geometry paper](../research/history/editions/1a0a17da00ed-plane.pdf) and [its TeX](../research/history/editions/c8845a4fffba-plane.tex) give the five-family route, including the application supplement PL. Its companion [transfer paper](../research/history/editions/8628a320dcb3-transfer.pdf) supplies the independent implication from a certificate to (CC24). The first claim is for rectangular step colourings of the square with the specified extension by zero. This is enough since only one finite dyadic table is needed in HN-C5.

| ID and text | Role in the released argument |
| --- | --- |
| PL-D1 · [SM](../research/hadwiger-nelson-plane-simultaneous.md) | Main argument. The exact choices (SM1)–(SM3) precede the colouring. (SM8)–(SM12) supply good indices separately for each target. §§4–6 compare the words and fill all the maps. §7 proves the depth bound. PL-A1–A20 check the dependencies. |
| PL-D2 · [B](../research/hadwiger-nelson-shell.md) | Selected. B §§1 and 3 give the circle and projection estimates. For §4 the paper includes VII §2 of the transfer paper with the new depth. The old two-trial route through (B7), the general shell reduction and the near-unit extension are separate. |
| PL-D3 · [M](../research/hadwiger-nelson-plane.md) | Selected. (M11)–(M14) supply variance and square averages. §§5–6 supply the spindle, exterior paths and the finite graph. (SM12) is the pointwise exclusion at a good index. No dependence on (M1)–(M10) as a schedule. PL-A2–A5, A18 and PL-K1. |
| PL-D4 · [O](../research/hadwiger-nelson-plane-angular.md) | Selected. Angular transport, masks, the margin in §5.2, the four-cycle estimates and §7.1 use the changes in TT and AA. The original occurrence requirement and six-window step in §7.2 are bypassed. PL-A7–A11. |
| PL-D5 · [AA](../research/hadwiger-nelson-antipodes.md) | Selected. §§1–4 replace the last five-cycle argument by comparison of opposite rays. PL-A10 checks the determinant loss and the joint choices. |
| PL-D6 · [X](../research/hadwiger-nelson-packing.md) | Selected. The change of variables and packing count in §§1–4 enable the order of choices in TT. PL-A6 checks the row bound and the circle normalization. |
| PL-D7 · [TT](../research/hadwiger-nelson-plane-fixed.md) | Selected. §1 fixes the five families, §5 bounds the scalar operations. Use (GN1) in (TT3). The two disjoint lists and the larger graph bounds of this note do not enter. PL-A11, A19. |
| PL-D8 · [SC](../research/hadwiger-nelson-plane-protected.md) | Selected. The pole grid and rectangle condition (SC4), then (SC5)–(SC11), with the last mesh and minimum radius from SM. PL-A5 checks the choice of centres and their own-circle trace. The original single interval is unnecessary. |
| PL-D9 · [I](../research/hadwiger-nelson-plane-annulus.md) | Selected. Band tests, the three cycle cases, graph words, crossings and §§7.1–7.2. Use the GN safe disks and growth rule. PL-A12–A18 and PL-E3 check the topology and the finite paths. No appeal to the old event-free annulus. |
| PL-D10 · [GN](../research/hadwiger-nelson-growth.md) | Selected. §§1–5 and the budget calculation of §6 through (GN16) apply with the common words. The old shell depth (GN15) and its count (GN17) are superseded here by (SM1), (SM16). PL-A14–A19. |
| PL-D11 · [Four-family variant](../research/hadwiger-nelson-plane-opposite.md) | Working. Changing the state choice and eliminating a family requires a separate angular application check. HN-OPPOSITE checks constants. No step in SM uses the variant. |

**PL-R1. Assembly and consumers.** The chapter letters in the geometry manuscript retain the local numbering of the source lemmas. Their statements about parameters in older schedules are read with the express substitutions above. The incorporated PL application arguments cover the cell-boundary convention, finite Fourier approximation, arithmetic interpretation, relative positions of exceptional sets, common components at different scales, extensions over earlier holes, and safe paths. The numerical input from GN is (GN16) alone for the depth count in SM §7. The angular and filling parameters also use GN §§1–5 and §6.1. In particular a short-scale error bound need not hold at every target at the same index. The final translation exploits one excluded label outside a set of small area. The finite graph in M §6 only has to rule out four labels there.

**PL-R2. Output.** PL-C1 gives the conflict lower bound, PL-C2 feeds the exact five-label assignment check of HN-C5 and PL-C3 invokes HN-C1. The choices $T_1=2$, $T_{i+1}=2^{T_i}$, $L=T_6/2^{32}$ give fewer than $T_{10}$ vertices and degrees below $T_9$ for the algebraic coordinates. The polynomial heights and dyadic data are below $T_{10}$. Minimal deletion gives an induced graph of chromatic number six. This can be done by enumerating five-colour tables, independently of the proof of the upper bound on the vertex count. The assertion specifies a finite procedure. The graph of that size has not been materialized. The source and findings entries PL-S1–S2 and PL-F1–F9 distinguish this argument from relying on another manuscript's exclusion or depth estimate.

## Transfer variants and programs

| ID and text | Actual status, dependency and remaining distinction |
| --- | --- |
| HN-D1 · [Proposal](../research/hadwiger-nelson-finite-transfer.md) | Historical target. It also discusses several distances and possible benchmarks. The release fixes the single forbidden distance and labelled data of HN-C1. |
| HN-D2 · [Core](../research/hadwiger-nelson-core.md) | Released route through HN-C1–C6. HS, HP, HN-A1–A5, AL and AC identify the inputs. |
| HN-D3 · [Quantitative transfer](../research/hadwiger-nelson-quantitative.md) | Selected. I–II carry forward the local tests, quadrature, simultaneous rotation argument and convolution graph. The special depth in §7.4 of the old argument retains its external hypothesis. |
| HN-D4 · [Earlier planar lemma](../research/hadwiger-nelson-planar.md) | Working alternate proof of (P1). Its arithmetic gates and relative cubes are unnecessary for the proof in IV–V. See HN-R1 below. |
| HN-D5 · [Universal graph](../research/hadwiger-nelson-universal.md) | Selected. Periodic table estimates enter III. The separate unweighted product and equality claim need a check of their own. HN-C3 is exactly the weighted comparison. |
| HN-D6 · [Sparse words](../research/hadwiger-nelson-sparse.md) | Selected. IV uses the empirical argument for (BB3)–(BB4), with HP-A1. The older sparse groups and two-layer counts have no role in HN-C1. |
| HN-D7 · [Horizontal slices](../research/hadwiger-nelson-slices.md) | Selected. III uses the Y estimates, retaining the vertical displacement while correcting horizontal length. HS-A13–A17 cover the new sampler and wrap calculation. The prior program bounds stand separately. |
| HN-D8 · [Power sums](../research/hadwiger-nelson-powers.md) | Selected. IV proves the congruence iteration through (A5) with the constants used in V. The earlier construction with disjoint length scales and its counts are a different route. |
| HN-D9 · [Branching](../research/hadwiger-nelson-branches.md) | Working. The full product idea is used anew in V. The old gate and sharing estimates require their own checks. The small expansions are examples in HN-TEST. |
| HN-D10 · [Chords](../research/hadwiger-nelson-chords.md) | Selected. V–VI use the polynomial line test, two chords, estimate on the full product and program count. HP-A6–A19 supersede any reliance on the old P proof. Its original planar depth is not used. |
| HN-D11 · [Compass](../research/hadwiger-nelson-compass.md) | Working. The general conversion from arbitrary finite obstructions in §7 is stronger than the certificate implication. HN-C1 proves the compass property for its own graph. HN-COMPASS verifies one symbolic output. |
| HN-D12 · [Radial checker](../research/hadwiger-nelson-compiler.md) | Example. The saved tests exercise the rational interval, tail and all assignments. HN-C4 has a separate integer proof of its radial inequality, so correctness of a general compiler is not presumed. |
| HN-D13 · [Querying the graph](../research/hadwiger-nelson-root-grid.md) | Example. Small point tables are tested for membership and exact edges under the older bound (G2). They are not enumerations of (CC24). |
| HN-D14 · [Lattice and Gram input](../research/hadwiger-nelson-witness.md) | Example. A different starting point with finite Laurent or Gram data. HN-TEST exercises the four inputs, including the 15-point labelled example. See HN-R2. |
| HN-D15 · [Finding an input](../research/hadwiger-nelson-search.md) | Working. The reverse search, diagonal set construction and countable distances would require additional limit and effectivity checks. A bound from a supplied gap is independent of when such a search succeeds. |
| HN-D16 · [Near-unit diagrams](../research/hadwiger-nelson-shell.md#5-compiling-finite-near-unit-diagrams) | Example. HN-NEAR checks the bipyramid and recovery height. The separate near-unit criterion and its universal transfer are not needed for HN-C5. |

**HN-R1. Prior planar review.** In the older P and A versions it matters whether a cube starts at order zero, whether one divides a phase, and whether the scale is chosen after conditioning the product. The passages following (P10) and (P4) already require positive order for the real positive-definite average and place the multipliers on vectors. The argument at (A12) already gives the retention recurrence. The paragraph leading to (A14) uses an independent target and scale for the upper bound and a target-dependent witness only for the lower bound. The old §6.2 also bounds the literals used for floors. These clarifications were present at the baseline. They are not being credited as a review of a different argument. HN-D2 now uses HP-A7–A15, with the additional fixes recorded in HP-R1.

**HN-R2. Prior checker review.** In the older checker the formal columns need not be independent over the integers. The map to physical points is a homomorphism, and coinciding points can only impose further label identifications. Strict sign certified by interval refinement is decisive, while intervals containing zero still require an exact test in the chosen root embedding. The Gram argument checks the whole Laurent support. These checks concern HN-D14, as distinct from the proof of Theorem 2 for all characters. The earlier review of the three original inputs cannot stand in for checking every later program mode.

## Further research in three dimensions and other relations

**Status at R1.** See [HN-D30](#spherical-and-spatial-estimates) for the subsequent resolution of D18–D25 and the spatial part of HN-R3. The three-space calculations D17 play no role in the new geometric argument.

| ID and text | Scope |
| --- | --- |
| HN-D17 · [Three-space inputs](../research/hadwiger-nelson-three.md) | The second example is HN-C4. The first, with three shapes, also passes HN-THREE. Its separate geometric derivation is outside HN-C4. |
| HN-D18 · [Four colours on the sphere](../research/hadwiger-nelson-sphere.md) | Working. The hardening, four scales and odd chains need their own check as a uniform spherical input. |
| HN-D19 · [Eight colours in space](../research/hadwiger-nelson-eight.md) | Working. HN-D18, the periodic volume estimates and the finite spatial scales would give a new certificate. HN-SCALES checks constants only. |
| HN-D20 · [Spatial reduction](../research/hadwiger-nelson-spatial.md) | Working. Transfers small periodic conflict at eight labels to a spherical input using the spatial bounds of HN-D19. HN-SPATIAL checks finite cases. |
| HN-D21 · [Tests on the sphere](../research/hadwiger-nelson-rainbow.md) | Working. The tuple and local conflict tests require the spherical comparison estimates. |
| HN-D22 · [Angular estimates](../research/hadwiger-nelson-angular.md) | Working. The mask and transport estimates would support the five-label sphere test. HN-ANGULAR verifies finite alternatives. |
| HN-D23 · [Sector obstruction](../research/hadwiger-nelson-sectors.md) | Working. The tolerance and transversality hypotheses must be matched to HN-D22 and D24. |
| HN-D24 · [Pencils](../research/hadwiger-nelson-pencils.md) | Working. The annulus argument joins D18 and D20–D23. HN-PENCILS does not check the full geometry or topology. |
| HN-D25 · [Nine colours in space](../research/hadwiger-nelson-nine.md) | Working. Needs the complete quantitative chain D20–D24 and a positive surviving gap. HN-NINE checks the template. |
| HN-D26 · [Strip](../research/hadwiger-nelson-strip.md) | Working. Distinct red and blue requirements use a separate strip inequality and an asymmetric transfer. HN-STRIP checks finite constants. |
| HN-D27 · [Widely separated distances](../research/hadwiger-nelson-lacunary.md) | Working. Several forbidden radii and the quantitative recurrence need a separate application check. HN-LACUNARY checks selected numerical instances. |

**HN-R3. Further source checks.** The Pelleriti comparisons in D18–D25 and the Hoff–Hu–Liu input in D26 have no role in HN-C1–C6 or PL-C1–C3. Qualify any needed published theorem at its exact edition and hypotheses, or check the internal replacement, before extending the release. These are pending reviews. No refutation of those additional conclusions is asserted.
