# A closer test of the one-mark comparison

This supplements P4E-28–30 on the mathematical issue of preserving the classical module action. I used [A1](../../drafts/a1/pl4.tex) SHA-256 `8ba20e14daf2a828bcb565442f25e46ea285bb6012850e0931fe4992d662ae56` and [the corresponding graph module](../../drafts/cloud/03-cloud-graphs.tex) SHA-256 `9fc21df037c9513d3ddb6c291b95213b4d31534f5ecbb2ebabab5a368bc3df57`. Line numbers refer to A1. I take the coherent disk operations, exact realization, perfect-envelope and bar rules of that text as inputs to this check. The application in [g12 handles](../../drafts/g12/handles.tex) retains those inputs.

## P4E-33. Why pointwise comparison would be inadequate

The statement at 14541–14556 is needed after derived testing, in particular in 15565–15575. I tested the weaker version where one would compare only the underlying cohomology operators. The following example rules it out even for discrete commutative rings.

Use $A=k[e]/(e^2)$, $k=A/e$, and let $P$ be the free resolution of $k$ with one $A$ in each degree $j\le0$, consecutive maps multiplication by $e$, and degree-zero augmentation. The kernel and image of multiplication by $e$ are equal. Map $P[-1]\to k$ by the augmentation on the copy in degree zero and zero elsewhere. This is a chain map since the incoming differential is $-e$. Its map on ordinary cohomology is zero since the source cohomology is in degree one. It is nonzero as a derived map. For example lift it to $P[-1]\to P$ by alternating $1,-1,1,\ldots$ on the copies in degrees $0,-1,-2,\ldots$, zero in degree one. In degree zero the outgoing map on $P$ is zero, and in lower degrees the signs give the chain equation. Tensoring with $k$ now removes all differentials, and the induced map is nonzero in degree zero. Thus adding this map in the off-diagonal of the identity on $k\oplus k[-1]$ gives an automorphism which is the identity on ordinary cohomology but does not induce the identity after derived testing. In this example even the *underlying* complex in vector spaces cannot see the difference in the two derived $A$-maps.

The example shows the point of leaving all ordinary inputs in the comparisons at 14033–14099 and 14511–14552. A calculation on an isolated marked arrow or on the vector spaces $H^\bullet$ at individual positions would leave the wrong ambiguity.

## P4E-34. Moving a coefficient without requiring a dual for it

Use $\mathcal P$ for the small derived classical category, $L$ for its tensor realization and $D=L^{\mathrm R}(\mathbf1)$. Write $D_+=\operatorname{cofib}(\mathbf1\to D)$. These coefficients may be infinite. In contrast, the classical objects used at the boundary of a marked arrow are perfect and admit the indicated duals.

An arrow $LX\to LY$ is tested by the map $X\to D\otimes Y$ using the projection formula at 12153–12166. To see the formula itself, on a test $T$ move $Y$ across the arrow by its dual, apply the adjunction with the unit and move the dual back. The inverse on an arrow $a:X\to D\otimes Y$ uses
\[
 LX\xrightarrow{L(a)} L(D)\otimes LY
       \xrightarrow{\varepsilon\otimes 1} LY .
\]
Here $\varepsilon$ is the counit. The mate operations commute with the balanced bars by their triangles. The old classical arrow corresponds to inserting $\mathbf1\to D$ in this formula. Taking its cofiber gives the stated bimodule of marked arrows.

At a placement $f$ with one such arrow and identities at the unmarked arguments, the position maps as the marked source $X$ varies give a map out of the bar
\[
 \int^{X\in\mathcal P} f(Y_1,\ldots,X,\ldots,Y_s)
                  \otimes_k \operatorname{Hom}_{\mathcal P}
                                  (X,D_+\otimes Y_l) .
\]
This computes $f(Y_1,\ldots,D_+\otimes Y_l,\ldots,Y_s)$ by extension of placement on ind-objects, with no representability claim on the coefficient. A further bar contraction in each unmarked variable inserts the unspecified classical arrows back into the formula, using composition on the output. Thus the operation on the full strings is the transformation in 14007–14010. The same calculation with the two ends of an arrow reversed uses
\[
  \operatorname{Hom}(Y^\vee,D_+\otimes X^\vee)
   \simeq \operatorname{Hom}(\mathbf1,Y\otimes D_+\otimes X^\vee)
   \simeq \operatorname{Hom}(X,D_+\otimes Y).
\]
Only $X,Y$ are dualized. In particular applying a reflection does not introduce an inverse-limit dual of the ind-coefficient.

With an unmarked identity placed on the right of $a$, the map back to the full category is the displayed counit formula tensored on the right. With the identity of a factor $LZ$ on the left, the question is whether transporting $D$ past $Z$ gives the same answer. For the braiding $c$, naturality gives
\[
  (\varepsilon\otimes1)c_{LZ,L(D)}
          = c_{LZ,\mathbf1}(1\otimes\varepsilon).
\]
The braiding on the realized classical arguments is the image of the ordinary symmetry by 13833–13904. To apply the equation with $L(D)$, expand $D$ by its representable bar. The two-variable placement and its natural comparison extend by the same bars and the counit is their evaluation on the unit. Alternatively, apply the naturality comparison to the free module terms and all intervening words before the coend. This uses the given *coherent* naturality with the counit. Equality only after separate restriction to the individual finite subobjects would leave the ambiguity of maps from their colimit. The same equation holds on the unit summand, hence also on passage to the cofiber. Repeating the step handles a factor on either side and the bends of the displayed formula. All weight-preserving actions at issue here are on the even subsystem of 12201–12209, so interchange on the classical arguments has the same sign using $h$ or $\delta$.

## P4E-35. Relative to all classical variables

The first filtration is counted before taking the truncation of the single coefficient. On a single disk the graded output can only have mark number zero or one. A term with two marked inputs on that disk has acyclic output in its required grade, because the transition above the first full level is the identity. Neither a homotopy of its comparison nor a higher multiplication can bring such a term back to mark number one while respecting this associated grading.

For the second filtration, fix the truncation step $n$ at the mark. On inputs from the ordinary finite representation heart the source of the comparison through step $n$ is concentrated through $n$ in rational complexes. The target strictly above $n$ admits an injective resolution beginning at $n+1$. Thus the complex of maps between these two models has zero terms in degrees $\le0$. With larger target step $n'\ge n$ the lower endpoint there is $n'+1$. These are bounds on models, obtained by good truncation and by the bounded-below realization in 11972–12106. With a semi-free model on the module side the same conclusion is cohomological by the contraction of the comparison kernels in 11921–11958 and 12040–12055.

Impose naturality on every variable of the ordinary heart. At total word length $s$ a transformation of degree $a$ has internal value of degree $a-s$ since the whole word is suspended by $[s]$. Given a cycle of total degree $a\le0$ solve its primitive in increasing length. At length zero solve the internal equation. At length $s$ subtract the differential contributions determined by shorter words, leaving an internal cycle of degree $a-s$ on that list of inputs. This has a primitive by the preceding vanishing and the fixed contractions. This simultaneously gives the vanishing for homotopies with additional classical arrows and variables. If arbitrary compatible position or substitution comparisons have already been lifted on lower-dimensional faces, the obstruction to lifting the next one across the truncation is a cycle in this same end with a further nonpositive degree correction. The cone formula for lifting along the map from the lower part to the whole gives the lift with its homotopy. At the cohomology quotient replace the two endpoints by the same translate of the heart. Negative degrees vanish by the same calculation. The degree-zero map there has to be verified separately, and is the symmetric passage proved in P4E-34.

There is a subtle restriction point. The ordinary heart Hom spaces are generally smaller than the enhanced Hom complexes between the same objects. They may omit all positive extensions. To pass from operations on the ordinary heart to their exact derived extensions here, first pass to **bounded complexes with actual chain Homs**, then localize at the acyclic complexes as in 12108–12151. On the first category a bounded complex has a finite filtration by shifted heart inputs. Its diagonal therefore has the bar resolution through those inputs, by 3228–3244. For the quotient the two functors under comparison both kill the acyclics. By 3246–3272 the unit and counit on the corresponding modules are equivalences there. Precomposing with the quotient is consequently fully faithful for these comparisons. Explicitly the contraction of the represented output and the acyclic term in the quotient cone give the original maps back after extension. For several variables retain one diagonal bar per position, with the bars of the opposite categories on the contravariant positions. This explains why the vanishing on the ordinary heart suffices on **all** the classical variables of this argument, despite the possible presence of higher extensions in $\mathcal P$. This use of the quotient depends on the exactness of the functors being compared. On the extended source it is the coefficient which has been truncated. There is no assertion that truncating the output as a functor of an arbitrary complex is exact.

Finally the discrepancies in fiber translation at cuts in 14487–14552 are natural rotation comparisons. Their action on the classical objects is identified with the identity. On the marked arrow the naturality homotopy is relative to those identifications. It preserves the coefficient truncations by the first vanishing calculation, and its discrepancy on a quotient is of negative degree between the indicated equal translates. The second calculation removes it with the retained classical arguments. This yields a comparison of the marked **module** with identity, so passes through the prescribed fractions and arbitrary derived tests. In particular the two degree-one contributions in 15565–15575 have trivial shear on their subquotients after testing. A single application of the difference then takes a class into the earlier contribution, and a second kills it. This is precisely the step for which ordinary cohomology of individual operations, as in P4E-33, would have been inadequate.

I did not find a residual objection in this interface under the stated inputs. The relative conclusion uses full string comparisons and vanishing after restriction to the exact hearts. Dropping either condition would change the argument.
