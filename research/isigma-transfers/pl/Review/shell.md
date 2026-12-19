# Marked affine sections and boundary identification in dimension five

Independent application check of 19 December 2026. The question is whether the finite model of a six-dimensional filling can be given the **actual rational PL boundary identification** demanded by [the filling test](../H.tex), uniformly in the entire certified five-complex. A homotopy equivalence on that boundary would leave the move construction unjustified.

## Texts and scope

The following SHA-256 values identify the working texts. Section hashes use UTF-8 with a single LF after each included line.

| Text | SHA-256 |
| --- | --- |
| [PL spheres v1.29.0](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex) | 0f1edee9489e4cbb4ab3deb35902567e793f4118b4d8db639c57415195ce1090 |
| [Earlier geometric analysis FS-G01–03](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/five-skeptical/geometric.md#L5-L64) | 91bd0a301047d7f73b2dd97953d26c4c559955b0f072f3299e8a41c7f43a1681 |
| [H](../H.tex) | 1bf326e1ad83300edc0595356bd0b72f514a8323b762da3095700836898d46df |
| [E](../E.tex), through line 2836 | 8ec6b90d0efc0628b0eb76de70de2c239972541126e839c0cacd3b5e99893432 |
| E 1946–2193, shell | d007a4494ed98ce2fa36819ae99b935e873eb04e3fbc6e1f47485c7ff66ed972 |
| E 2273–2426, models and boundary | 5f12007977dc070b9580c59c6dba768c1a693ebff988110e1c273da44f9704ee |
| E 2481–2602, attaching cylinders | 75ba54496bb2c5d6c487aac55c11a60f34f1af2364eb2fd72088d7f829ce7c47 |

The old arguments are [PL spheres 8618–8955](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex#L8618-L8955) and [9346–9610](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex#L9346-L9610). The arguments below work in $\mathsf{WKL}_0$ with jointly supplied compact names and the numerical PL constructions of H. They use the conclusions of E:operations, E:disk, E:gamma and E:model. The [sweep analysis](smoothing.md) concerns the angular inputs. I check the application at the shell, its rational approximation at every residual stratum, and the boundary marks through the later identifications. The existence of the framed regular level, the surgery constructions and arithmetic conservation are separate arguments.

## SH-1. What remains fixed

H:double, lines 1673–1717, uses the given product filling of the double of a puncture with its intervening collar. Its compact core is glued to the outer end of $U=\{1\le\|x\|_\infty\le4\}$, and a model cap is glued to the inner end. H:charts and H:collar supply the common rational subdivisions, including the map $P:U\to V$ in five-space. At any interior point where two full-dimensional halves are joined, the full link fills the ambient link by ridge adjacency, including both points in normal dimension one (H 319–326). Thus the exterior chart really is open across the outer seam. Retaining the two end maps suffices to recover the identification with the given $K$ by collar change and coning over the cap. There is no prescription on a round intermediate cut.

In E:fan the angular input is used only above the interiors of faces of codimensions $1,2,3,4$. In coordinates at an untreated face $F$ the tangential component is a translation by a function of the normal variable. To see surjectivity of the normal map even after earlier rounds, scale an arbitrary target normal into the image tube at one fixed relative interior point. The whole inverse takes it back near the source point by its Lipschitz bound. Read the normal coordinate there and divide by the scale. For injectivity and an inverse bound cancel the two output shears by changing one input tangent coordinate after scaling down. Thus the angular map on a full normal sphere has the inverse read from the normal inverse. Its smoothness off zero at the required round follows from the prior treatment of the larger faces. No angular map on $S^4$ is required.

The exact small-input selection in the homogeneous minimum in E 2028–2072 is important. A coface scale restricted near $F$ depends only on the affine distances vanishing on $F$, once all the others dominate the combined small entries by the factor two. The remaining transverse coordinates are linear in the normal variable. Thus the previous source changes are exactly homogeneous transversely there. The incomparable-face separation estimate excludes the other supports. At zero scale the displacement bound gives a numerical evaluation without deciding equality of reals. At requested error $\eta$, use the identity if a certified bound $C\rho<\eta$ is found, or evaluate the scaled formula once a positive lower bound on $\rho$ is found. The two tests together cover all cases. A round is simultaneous, since each ambient bijection is the identity off its own tube and the open tubes in the round are disjoint.

Consequently $H=Q-P$ is zero on the whole marked boundary and on the remaining vertices. Near the relative interior of each residual face it is purely a degree-one homogeneous function of the normal variable. Elsewhere it is a smooth map minus a fixed rational PL map. These are the only two local formulas used below.

## SH-2. A transverse affine section lemma

Here is a quantitative form of the dimension descent in E 2135–2170. Use maximum norms. Let $A$ be a rational affine subspace of $\mathbb R^5$, and $Z$ a compact rational polyhedron in $A\cap U$. Assume that for each original simplex $F$ whose relative interior meets $Z$,
$$
                      T_A+T_F=\mathbb R^5 ,
$$
where $T$ denotes the translation space of the affine span. For any positive rational tolerance, $H|_Z$ has a rational PL approximation within that tolerance in both value and Lipschitz error, zero on $Z\cap\partial U$. Artificial edges cut out in $A$ have no zero prescription unless they also lie in the original boundary. Start with $A=\mathbb R^5$ and $Z=U$.

At a residual $F$ choose rational $p$ in $A\cap\operatorname{relint}F$. Split $T_A$ as the direct sum of $T_A\cap T_F$ and a rational complement $N$. Then $T_F\oplus N=\mathbb R^5$. In a small tube
$$
                 H(p+t+u)=h_F(u),\qquad
                 t\in T_A\cap T_F,\quad u\in N .
$$
Indeed the normal projection restricts to an isomorphism on $N$, and the tangential terms cancel. The feasible normal cone union $C_F$ and its marked subunion are rational, by retaining the active inequalities for the incident simplices. The formula holds on those sectors, including their common faces. The volume of an angular sector plays no role.

In rational linear coordinates on $N$ use the maximum-norm link. Its open patches $\ell(v)>1/2$ for signed coordinate functions $\ell$ cover it. In such a patch use the compact section
$$
 B=\{u\in C_F:\ell(u)=1,\ \|u\|_\infty\le3\},\qquad
 Z'=p+\rho B ,
$$
with a fixed positive rational $\rho$ small enough that the larger section stays in the tube and only incident faces occur. Its affine ambient space has translation space $N\cap\ker\ell$. For $p+\rho u$ in the relative interior of an original simplex $G$, we have $F\subsetneq G$ and $u\in T_G$. Since $\ell(u)=1$,
$$
       T_G+(N\cap\ker\ell)=T_G+N=\mathbb R^5.
$$
This proves the transverse hypothesis at **every** new face. At a residual $G$ its normal projection on the new translation space is surjective with a rational linear right inverse. Hence the same local normal description and inherited marked sectors hold there. Smooth boxes minus fixed PL terms restrict directly. This argument avoids assuming that a general nonlinear change of coordinates preserves the ability to approximate a crease in the Lipschitz norm.

The new affine dimension is $\dim N-1<\dim A$. In dimension zero the assertion is rational approximation of a value, with rational membership in the mark. A one-dimensional normal fan has one or two rays, each with a point section. Choose the approximation on $Z'$ with value error $\rho\epsilon$ and Lipschitz error $\epsilon$ in the chosen coordinates, allowing the fixed rational coordinate factors. Divide the output by $\rho$ and evaluate at $p+\rho u$. Both errors for $h_F|_B$ are now at most $\epsilon$. The map $v\mapsto v/\ell(v)$ on the unit patch has Lipschitz constant at most $2+4=6$ by the quotient difference. Multiplying the section output at this argument by $\ell(v)$ costs at most $7\epsilon$ in Lipschitz error and $\epsilon$ in value. The result is PL because an affine formula $Du+b$ becomes $Dv+b\ell(v)$ and the piece inequalities homogenize in the same way. The extra room between $2$ and $3$ avoids any edge restriction.

Patch on the compact link by SH-3. Extend homogeneously on its cones. Each link simplex may first be cut by the signed coordinate facets, so the new formulas are linear on a rational subdivision. For link error $e$ the cone error at $u$ is $r e(u/r)$ with $r=\|u\|_\infty$. If $r\ge s=\|v\|_\infty>0$, then
$$
 s\|u/r-v/s\|_\infty\le (s/r)(\|u-v\|_\infty+|r-s|)\le 2\|u-v\|_\infty .
$$
The resulting Lipschitz error is at most $\|e\|_\infty+2\operatorname{Lip}e$, also at zero. The value error costs at most the tube radius. Tangential projection and inclusion in the original coordinates use fixed linear constants. On a marked sector every value stays zero, including the vertex. No estimate presupposes a positive lower bound on all angular diameters independent of input.

## SH-3. Patching without a mesh-dependent gluing constant

Use rational vertex stars with closures subordinate to the chosen local domains and let $\lambda_i$ be their partition functions. Write $L_i=\operatorname{Lip}\lambda_i$ and $L\ge\operatorname{Lip}H$ on the current domain. These constants have rational upper bounds by H 131–140 and the estimates for $Q$. On the closed star take $A_i$ within $\epsilon\le1$ of $H$ in both norms. For a scalar coordinate let $m_\delta$ interpolate multiplication on right grid triangles with mesh at most $\delta$ and grid lines through zero. By the two edge differences the error from multiplication has Lipschitz bound $2\delta$ in maximum norm. It is zero on either coordinate axis.

Use $B_i=m_\delta(\lambda_i,A_i)$ on the star and extend by zero. The error $B_i-\lambda_i H$ has value at most $\lambda_i(\epsilon+2\delta)$, by comparing the multiplication error at $(\lambda_i,A_i)$ and $(0,A_i)$. For two points of the star the Lipschitz error is at most
$$
            (1+L_i)\epsilon+2\delta(L_i+L+1).
$$
For a pair across the edge of the star the same bound follows from the value estimate and $\lambda_i=0$ at the outside point. This gives a global estimate directly, even on a disconnected link. Sum these errors over the actual list. The partition, its slopes and its length are fixed before the local tolerances are chosen. The sum preserves every zero mark. The same argument works for weighted vector coordinates separately. Grid lines also through $1$ give $m_\delta(1,b)=b$.

For a regular patch use an enlarged smooth box and interleaved simplices of a uniform rational grid. Each slope component is a coordinate edge difference quotient. The derivative modulus controls the unrounded error, and rounding vertex values to accuracy $\eta$ costs at most $2\eta/h$ per slope component for mesh $h$. Subtract the given rational PL term exactly. Marks lie in the residual patches. Thus each regular patch requires only finite precision after its box is fixed.

In the weak theory one can enumerate smaller rational patches with certified larger tubes about rational points of each $A\cap\operatorname{relint}F$ and the regular atlas. These cover by relative openness, rational density on the rational face sections and the fan formulas. The statement about a point lying on a given stratum does not require a uniform real sign oracle. For any one finite list of weak comparisons take the maximum number of strict failures witnessed by a finite stage, using $\Sigma^0_1$ induction, and read the remaining weak inequalities. Weak König compactness as in E:compact gives a finite subcover by a successful numerical search. Use H:charts for the subordinate rational complex and slope bounds. All recursive calls in SH-2 can be put in one list at each smaller dimension, since their sections and requested accuracies use previously available data. There are at most five dimension drops. The number of patches within a row is unrestricted. This proves the simultaneous version by numerical induction relative to the original names, without an induction on families of newly chosen sets.

## SH-4. Aligning the two charts

Add $P$ to the relative approximation of $H$, obtaining $R$. Let $b=\operatorname{Lip}(Q^{-1})$ and denote the two errors of $R-Q$ by $\eta_0,\eta_1$. Take $b\eta_1<1/2$. The map $(R-Q)Q^{-1}$ vanishes on $\partial V$ and has Lipschitz bound $b\eta_1$. Extension by zero preserves this bound, by cutting the segment from an inside to an outside point at the boundary. Adding this extension to identity gives a bijection by the contraction inverse and fixes the exterior. Thus $R:U\to V$ has exactly the given end values, and $\operatorname{Lip}(R^{-1})\le2b$.

One must keep track of the order of composition. On $[-1,1]$ let $Q(x)=x$ on the negative half and $Q(x)=2x$ on the positive half, and set $R=Q+h(1-|x|)$ for $0<h<1/2$. The endpoints agree and both errors are at most $h$. On $-h/(1+h)<x<0$ the slope of $Q^{-1}R-\mathrm{id}$ is $(h-1)/2$. Thus this last difference need not be small in the Lipschitz norm. E 2380–2400 uses its small Lipschitz error only on the smooth band. The outer region uses the entire known homeomorphism. The transition and each end region extend to slightly larger open neighborhoods, so their local injectivity covers close pairs. Uniform small displacement separates the other pairs. The end charts also give relative openness near $\partial U$.

There is a shorter replacement for this global step. The two comparison maps here serve only to compare coordinates, so one may interpolate in the target. Choose a smooth $\chi$ equal to one toward the cap, zero toward the core, changing strictly inside the smooth band. Define
$$
       Y=R+\chi(Q-R),\qquad
       YQ^{-1}-\mathrm{id}=((1-\chi)(R-Q))Q^{-1}.
$$
The last Lipschitz bound is at most $b(\eta_1+\eta_0\operatorname{Lip}\chi)$. Take it below $1/2$. The same zero-extension argument gives a homeomorphism $Y:U\to V$. On the cap side $Q^{-1}Y$ is identity, and on the exterior side $YR^{-1}$ is identity. They agree as a change between the two glued spaces, since $Q(Q^{-1}Y)=(YR^{-1})R$. This gives $J$ from the PL union to the smooth $M$, extending identically on the attached ends. In the smaller overlap $Q^{-1}Y$ is close to identity in both norms by the smooth second-derivative estimate in E 2275–2291. Throughout the exterior chart the bound follows directly from $(Y-R)R^{-1}$. Both comparisons have uniformly bounded local inverses. The argument uses no smoothness of an inverse at a remaining vertex.

## SH-5. The rational map to the boundary

Fix the smooth manifold and its embedded marked boundary $e':M\to\partial X$ **before** selecting the final precision. Choose a slightly larger overlap than the closed support of the transition, and compact rational chart boxes with margins inside the larger domains. Thus the round radius used to locate the band imposes no irrational cut on the finite model. The inner coordinate extends over the model cap and the outer coordinate extends over the core. The end maps of $R$ ensure agreement with the original attaching maps.

For E 2402–2417 choose a single rational PL cutoff $\lambda$ in $x$, one on the inner inactive strip and zero on the outer one. A grid approximation of a fixed smooth cutoff with plateaux gives bounded slopes as precision increases. In the exterior use $1-\lambda R^{-1}$, extended by one on the core. The sum of these weights on the overlap is exactly one. The bound on $\operatorname{Lip}(R^{-1})$ controls the transported slope. Approximate each smooth expression for $e'$ on its own enlarged box union by interleaved grids. A common rational grid and one value per vertex on each chart give matching approximations there. Use SH-3 for multiplication, including the unit grid line, and extend zero terms over inactive regions. This produces a rational PL ambient map $G$ on the PL union.

In the coordinates of $J$, each active formula differs from the corresponding smooth formula by a small value and Lipschitz error. On the overlap this uses the bounded coordinate changes and smooth left composition. On the ends the corresponding change is identity. Multiplication by the bounded-slope weights and the partition identity give $GJ^{-1}$ close to $e'$ in both norms. With $P_h$ the boundary projection of E:model and $P_0$ the smooth one, write
$$
   P_hGJ^{-1}-e'=(P_h-P_0)GJ^{-1}
                          +P_0(GJ^{-1})-P_0(e').
$$
The first term uses the small error times the bounded inner slope. The second uses smooth left composition. This avoids estimating a difference of two inputs after nonsmooth left composition by $P_h$.

For coverage cover $M$ by a finite list of smaller tangent boxes with larger inverse boxes. For a tangent projection $\pi$ use $z=\pi e'$ as coordinate there. Both $\pi J_he'$ and $\pi P_hGJ^{-1}$ are identity plus small Lipschitz errors in $z$. On the smaller boxes both land on the same local sheet of the boundary manifold $\partial X_h$, by the separation margin for $e'$ and the uniform closeness of $J_h$. More explicitly a point of $\partial X_h$ close to the image of a small box has its preimage under $J_h$ close to that image as well, so the preimage lies in the larger box. Composing the second projected map with the inverse of the first gives identity plus a small Lipschitz perturbation, using E 2287–2291. Local injectivity follows. Leave another fixed margin and solve for each desired smaller-box value by contraction in the larger box. This gives coverage. Separated pairs remain separated by the original compact embedding margin. All margins can be fixed before choosing the errors.

It follows that $P_hG$ is a rational PL bijection onto $\partial X_h$. H:charts 105–152 cuts the images and sources simultaneously and transports their common subdivisions. Invert each affine piece on its image by rational linear algebra. At marks the maps themselves agree, including all rim restrictions. Composing this identification with the given map between the original $K$ and the shell union gives the boundary item of H 1641–1647. Neither $J$ nor $J_h$ is entered as a rational PL certificate.

## SH-6. The attaching diagrams and the filling test

The cylinder in E:compare and E:cylinder serves the homotopy calculations after the two smooth surgeries. Its triangulation need not be a manifold. In particular it never supplies the marked boundary of H:filling. Here are the checks on the relative comparison.

* The face-image map $F$ is monotone even if vertices collapse. The original simplicial approximation and its face-image realization have a straight comparison in the same target carrier. The collar change by the homotopy $W$ is relative to the exterior $A$ and products $B$. The reverse change inserts an excursion and its reverse, contractible while keeping both ends.
* In a mixed simplex of the order complex $P$ every $A$-entry precedes every $L$-entry's image, allowing equality with that image. Splitting barycentric weights at $1-t$ therefore gives a point of $P$ continuously across ties. In the inverse formula the denominators $1-s$ and $s$ are used only on their respective halves. At $s=1/2$ both agree by attachment. In the composite on the cylinder at $t=1/2$ the interpolation on the first side agrees with the image of that on the second by affinity of $F$ on the carrier simplex. On $P$ the cone of entries below the last $L$-entry contains both maps and all smaller-face extensions. Thus the prism extension preserves both ends. The depth here is at most $\dim A+\dim L+1\le12$ irrespective of the number of products. Compact moduli for a coned map follow by the apex distance estimate and the radial projection on an outer annulus. The finite comparisons on the original collar pieces have agreement at every seam.
* The prism retraction gives $H_*(P,A)=0$. In the triple $(N,P,A)$ the projection $H_k(N,A)\to H_k(N,P)$ is consequently an isomorphism in every degree. The latter relative chain basis is exactly that of $(B,L)$. A representative in $B$ with boundary in $L$ maps to its actual boundary in $P$, sent by the retraction to the face-image chain in $A$. This gives $a_*\partial_{B,L}$ with the same sign convention. The only shared edge and triangle relations occur on the common subdivided $L$, with connector paths retained as in H:strips. For $r=1,2$ every product meets the exterior on its own connected rim $S^r\times S^{5-r}$. Once the exterior is connected the graph of these incidences is a tree, including the case of no products. The old rim-to-product edge group map is an isomorphism, since the second sphere is simply connected and the disk contracts. This is the path substitution used at E 2802–2824.

The surgery supports lie in the interior. E 2775–2787 uses the new smooth ambient embedding and reapplies E:model and E:boundary to the marked boundary. The exterior alone may have extra rim components. Applying E:model to that exterior for the homotopy calculation places no requirement that these other rims be identified with $K$. The same component containing the marked boundary is selected by the finite model in E 2606–2612. In the final fixed PL model the marks can be carried through further subdivisions by H:charts, transporting the same attaching map on both sides. Orientations transport by the signed subdivision rules in H 196–209. If a prescribed boundary sign is required, reversing all signs on the connected filling reverses its induced sign.

The checked output is one item among the filling data. H:filling still requires the connected oriented six-manifold with link charts, reductions and paired integral bases. With those data its puncture argument uses the two actual end cycles, so replacing the marked boundary by a mere homotopy model would have been insufficient.

## Disposition

The affine-section and gluing steps above resolve the potential loss of a boundary mark for a variable number of charts. The alternate target interpolation in SH-4 is optional. The original interpolation also works with the two extended end charts. No unresolved mathematical premise was found within these comparisons. The checks use the indicated internal lemmas and explicit inequalities. They require no numerical experiment. They do not certify the full surgery argument or a release.

For a short clarification in E:fan after the sentence about inherited sectors one may insert

~~~tex
In a rational affine slice $A$ keep $T_A+T_F=\mathbb R^5$
at each original stratum met. Choose a rational complement
$N$ of $T_A\cap T_F$ in $T_A$ at a residual $F$. Realize
the new section at a rational point $p$ of this stratum by
$p+\rho u$, with $\rho>0$ small and rational, $\ell(u)=1$
and $\|u\|_\infty\le3$, using signed coordinate functions
$\ell$ on patches $\ell(v)>1/2$ of the unit link. At a
stratum $G$ met there, $F\subsetneq G$, $u\in T_G$ and
$T_G+(N\cap\ker\ell)=\mathbb R^5$, so the same transverse
description applies. Only the original boundary is marked.
~~~

The same section constants and the derivation of the tolerance choices are given in SH-2 and SH-3.

## SH-7. Recheck of the final use

The continuation of [E](../E.tex) through line 3241 has SHA-256 1309542d9f86a7fec49c1c498b6303cfe7738754cc478f29350b7fa40229e937. Its first 2836 lines have the original digest above. The final use at lines 3160–3241 has section hash 1e5255f29a6d602bcb25423c95904d3865669714eaf0437a35ce3e37cf3f20b4. The support of every change in this last PL stage can be placed off a smaller exterior collar, by the finite list of compact interior products and paths and the collar push in line 3167. For each disjoint closed product $S^3\times D^3$ the exterior rim and replacement boundary are marked copies of $S^3\times S^2$. The product charts sew after common rational refinement, with opposite induced orientations by choice on $D^4\times S^2$. The labels on $\partial X_h$ are transported through these refinements via the map of SH-5. At $g=0$ no new attachment is made. This verifies that E 3201–3205 and 3226–3237 use the same identification as H 1641–1670, assuming the independent existence and homological properties of the interior products.

## SH-8. Simultaneous source changes

In the 3271-line revision of [E](../E.tex), SHA-256 f0ce82fcfc36c91a6e33f79ee793ab111b5133d7904a3c73fcd35f761c66fe6f, lines 1971–2223 have section hash a25ad68660ed178a5dc214528aae67468e12efce9aaf274d8e6a28a7e892a80c. Omitting the five inserted lines 2114–2118 recovers the original shell digest exactly. The insertion gives the disjoint-tube inverse of SH-1. At most one summand is nonzero at any point, including the common rims where every displacement vanishes. Since each tube maps onto itself, composition with the sum of inverse displacements gives identity in both orders. The triangle inequality gives the stated global Lipschitz bounds. Lines 2303–2456, 2511–2632 and 3190–3271 have the unchanged models, cylinders and final-use digests above.

## SH-9. Integrated section, boundary and cylinder arguments

The 3327-line revision of [E](../E.tex) has SHA-256 cd146369fcb823be6d9acf3d0df93e7c4ba3bc2a616c8d9469a6119e9749ae96. I checked the following revised passages against the constructions above.

| Lines | SHA-256 |
| --- | --- |
| 1971–2245 | 77989d2ab6f2af64f3e60e5a2a4ed7efac940c7dfc719c841ef0e7b8ed65b4db |
| 2325–2500 | 7016e2d208ec936bf764181456fa60d54cdb3935b8f1953fd14129f374db6c2d |
| 2502–2556 | eb249c0115b5428782c2eb4b8f45194ab9c159e3b33d8e5a13a33c42a6a84c92 |
| 2558–2680 | 36875ada2989be7d739057311f3aa8b00b5567ea3bb15b482617f04d7728a5b9 |
| 3246–3327 | 1e5255f29a6d602bcb25423c95904d3865669714eaf0437a35ce3e37cf3f20b4 |

The manuscript now includes the transverse invariant of SH-2 and the target interpolation of SH-4. In the slice statement the faces in question meet the compact portion under consideration (2184–2186). Artificial edges add no new marks. For the $\epsilon$ in line 2200 take ordinary Lipschitz error at most $\epsilon$, using the fixed conversion factor of 2140–2149 before the section interpolation. This gives the stated $7\epsilon$ bound. Lines 2429–2500 use the single cutoff, the transported complement and the composition split of SH-5. Taking the errors small enough that $b\eta_1<1/2$ gives the asserted inverse bound simultaneously with the strict bound for $YQ^{-1}-1$. The hypotheses of the finite tangent-box argument are then unchanged.

For the orientation convention in 2390–2397 the transition has first block row $(I,0)$ in the common $f_h$ coordinates. Both full chart maps have positive determinant on each linearity piece by the original affine margin. Hence the remaining diagonal block has positive determinant. On the level faces contained in walls use an adjacent full-dimensional piece, whose restriction agrees there. This gives the compatible signs needed in H:charts.

For E:tubes fix the core projection before the individual product. If $L$ is the inverse Lipschitz bound for the latter, the grid error $1/(8L)$ contributes at most $|\Delta A|/8$ to each secant. The projection error therefore costs at most $9|\Delta A|/64$ and smooth composition costs at most $8|\Delta A|/64$. The resulting lower bound $47|\Delta A|/64$ proves injectivity. The value margins keep the entire larger product in the interior of one half of the closed double. The charts of the double restrict to its original interior charts there. H 319–326 shows that the larger product's interior is open in the double. Thus the smaller normal cube has a genuine exterior collar inside the original half. This use of the double has no recognition hypothesis.

The reverse-composite homotopy in the revised E:cylinder replaces the earlier prism coning. Let $H(y,t)$ now denote the cylinder prism of E 2623–2631. For $m=\lambda\min(s,1-s)$ the new weighted prism has total mass $s+m$, initial $A$-mass $2m$ and remaining $L$-mass $s-m$. The front term $(1-s-m)x$ has nonnegative mass, and its support precedes that prism. At $\lambda=0$ one obtains the original mixed point. At $\lambda=1$ one obtains $(1-2s)x+2sF(y)$ on the lower half and $H(y,2s-1)$ on the upper. For $s\le1/2$ the input prism weights are $(1+\lambda)$ times the unnormalized $L$-weights. For $s\ge1/2$ the front term is $(1-\lambda)$ times the unnormalized $A$-weights. All remaining normalizations have denominator at least $1/2$. Splitting by initial mass uses finite sums, minima and maxima and agrees across zero weights and changes of carrier. Hence the formula works with compact moduli and is relative to both unmixed ends. The chain and path conclusions of SH-6 are unaffected.

The last interval in the table has exactly the digest of SH-7. The revised comparisons therefore reach the same marked input of H:filling. No further change is required in this scope.
