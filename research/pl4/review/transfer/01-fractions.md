# From geometric classes to zero width

Review of A3, using the file keys and line convention in [the index](README.md). All tensor signs below refer to cohomological $h$. The coarser degree $\delta=h+q$ is used only for estimates. A ring of even jet parameters in degree zero for $\delta$ may have nonzero $h$ and $q$.

## TR-01. Order of the ordinary fractions

**Objection.** The line “Use individual free-leg fractions throughout” in C 817–818 does not by itself suffice for C 900. The earlier definition at C 16–29 does prescribe joint seam tests. In particular, the regular-fiber comparison at C 433–455 uses the inverse of
$$
 (t_1+t_2+t_3-4)^2-t_1t_2t_3 .
$$
That inverse need not be a fraction in individual variables. At points where the polynomial vanishes, all three individual coordinates can be transcendental. For instance take $A,B$ both diagonal in determinant-one coordinates with algebraically independent first eigenvalues and $C=(AB)^{-1}$. Each trace square is transcendental but the commutator trace is $2$. Taking arbitrary joint field fractions would also be wrong, since a polynomial $t_i-t_j$ can vanish at the assigned pin if two legs are on the same polygon. C 504–518 needs the same care with norms.

**Resolution.** The precise order I used is as follows.

1. Change the three-page cap by external fractions as in TR-03. Remove positive widths by the equivalence in TR-04.
2. On zero-width arguments, extend the leg categories by all individual ordinary fractions and the relevant seams by the ordinary joint fractions of C 16–29. Take the joint slot fractions on $Y$ and both modules before projecting. In a band Hom the placement can be taken at either end, and the two actions are equal in cohomology. For mixed strings on $Y$ the corresponding difference vanishes on each internal cohomology layer, enough for the fractions by TR-02. The polygon coefficient can use its repeated variables. Indeed $f(t_{l,0}:l\text{ a slot})$ passes the test precisely when its pullback along the repetition map $t_{l,0}\mapsto t_{j(l),0}$ is nonzero at $(x^2,y^2,X^2,Y^2)$. There is still just a test for invertibility on the original slot variables before matching. As a concrete repetition, all three slots at seam $0$ lie on polygon $0$. The displayed discriminant specializes to $(3x^2-4)^2-x^6$, whose constant coefficient is 16. The two cable variables on polygons $0,2$ specialize independently. These checks also apply on $Y'$ using the three exposed slots.
3. Project the outer category to its vacuum factor and then project the match factors in the preserved module, as in TR-09. At empty arguments the external fractions on the triple of product bars are the ordinary joint tests there. Retain the joint ordinary tests on the cable. The first self-reading and the exterior reading in bar $03$ agree after matching, through the common polygon variable in the scalar tensor of TR-13.
4. Invert the first jet at each slot at the final stage. The sign projection on $R$ follows. Critical independence tests are made after these operations on the detector side. No faithfulness of the earlier extensions is needed.

I raised the ambiguity on C 817–818. The author confirmed this order and incorporated it in `g17/charge.tex`, SHA-256 `b8148d2fb4ce38c0165b9bec181b67d8585416ff0328c93b6e470bb59ae28b74`, at the statement of `cl:torus` and in `ch:sewing` at lines 819–822 and 890–902. I checked the three changed passages against the above order. This resolves the ambiguity. No new spectral assumptions are required.

## TR-02. Direction, handedness and scope of localization

**Checked.** W 13–149, C 667–703, P 28–85, S 67–90 and 439–447. I tested in particular whether a commutator merely locally nilpotent could incorrectly have been used as a strict centrality assertion.

For a right representable $A(-,b)$ and a denominator $f_b$, the telescope along postcomposition on the generator $b$ represents ordinary target fractions on Hom cohomology. The shifts are taken before the transition maps. In the cone of $1-\mathrm{shift}\,f$ on the direct sum, its kernel on cohomology is zero by the lowest coordinate. Thus a nontrivial kernel of multiplication by $f$ in the original Hom causes no problem. In these target fractions $L^{-1}(L-R)$ is locally nilpotent, where $L,R$ are the commuting target and source operators for the same polynomial. The geometric sum on each vector is finite and inverts $L^{-1}R$. Hence the telescope is local on the other endpoint as required by the cone quotient. For several symbols each finite family may use one product. A polynomial difference lies in the ideal of the commuting differences of its entries, and a sufficiently long monomial in the differences repeats one past its individual vanishing exponent. A finite word and any primitive in the cone quotient involve finitely many denominators. Directed passage therefore computes the whole localization with no common nilpotence exponent.

In a sewn Hom one needs only the associated calculation on a **fixed** side at that same leg. At length $s$, move the action on $x'$ across $U(xa_s,x')$ by fixed-boundary naturality, then across the band index $a_s$ by equality of its end placements. For a self-gluing the analogous factor is $\operatorname{Hom}(ma_s,a_0n)$, using the right bank at both objects. No other tensor factor is moved. The difference vanishes at top length after taking internal cohomology. On a cycle one subtracts the total boundary of an internal primitive there, so the difference lowers the maximal length of an available representative. This proves local nilpotence, even if the total degree admits arbitrarily high bar lengths. The same argument works for the sewn algebra with a length-zero parameter from one chosen piece and ordinary multiplication on that piece. In particular I did not assume that every higher jet acts centrally on the entire unlocalized sewn algebra.

For right and left modules $M,L$ the direction is
$$
 M\otimes_A L\longrightarrow M\otimes_A A_{\rm loc}\otimes_A L
 \simeq M_{\rm loc}\otimes_{A_{\rm loc}}L_{\rm loc}.
$$
This uses the diagonal map and localization of representables. For a map $A\to B$ whose **same family** is being inverted, the multiplication map $A_{\rm loc}\otimes_A B\to B_{\rm loc}$ is an equivalence as left $A_{\rm loc}$, right $B$ modules by ordinary fractions on cohomology, and the opposite-sided version follows likewise. This is the comparison actually needed for restriction of tested modules in S. A denominator not occurring in the source would invalidate this use. All slots of $Y$ already occur on $Y'$, including the exposed three, and the independent match rings are treated separately. The idempotents in S are used on this principle only on $F_1,R$, where both exist. They are not imposed as denominators of $F_0$ or $R'$.

**Countertest.** In ordinary $k[t]$-modules, $k[t]/t$ dies on inversion of $t$, even though all commutators vanish. Also the support of $k[t,t^{-1}]$ as a $k[t]$-module contains $(t)$. In the manuscript the first phenomenon is harmless because only images are being distinguished. The second is material to width reduction, addressed by adjoining the inverse among the tested symbols.


## TR-03. Support after changing the product caps

**Scope.** W 151–289, 291–536, 627–640. I took the single-sweep and leading-coefficient statements of `04-cloud-sweep.tex` 18–86 as inputs and checked their application. The two-end comparison, angular displacement and product formulas used here are at 715–732, 734–889. The algebraic support test uses `g5/pins.tex` 23–41, 51–59, 148–221, 248–358. The following are independent checks of the logical direction of the support argument and the particular matching.

In the closed sewing use $O$ on the left and $Z$ on the right in module variance, so the tensor is $G_Z\otimes_{\mathcal Y}K_O$. Replace the three product Hom coefficients simultaneously by the localized ones, preserving all edge shifts. A band appended at the free rim allows representatives of all sweep words in the old interior. Thus it kills the localization cones in the changed argument. For an opposite argument use the reflected mate. The two self annuli are **not** simultaneously cuts of a common punctured torus page. They occur on opposite copies in its Hom, by `geo:bars` 293–325. This gives a forward map $G_Z\to G'_Z$. At the empty tuple each sweep is regular, so a weight-zero monomial with a factor of nonzero index also has a negative index and vanishes. The surviving denominators at that tuple are exactly the pin-tested ordinary joint polynomials on the nine match variables.

For a fixed exterior argument, assign the independent coefficient symbols of each exterior slot and the symbols of each match at each occurrence of an index. I used the conclusion of `cl:support` only as a necessary condition for support. Here is the unbounded-length test. If the exterior prime is in support, some cycle survives localization. In the graded bar after internal cohomology use the relative diagonal bars over the symbol rings, one for each index occurrence. This gives a common value to the two copies at each incidence. Resolving these diagonals over independent endpoint rings shows that a surviving term forces support in every contracted incident ring. Indeed localizing any one factor at the contracted prime preserves the corresponding total localization, since the two actions there agree and tensor commutes with the directed limit. Extra commuting symbols may be used on a factor at this step. A prime above the annihilator of a surviving class in the enlarged ring gives a common countable fraction field. Its exterior kernel is contained in the prescribed prime. If no such term survived, then at the first bar differential over internal cohomology there would be no homology after localization. For a surviving cycle of largest occurring length $n$ the top internal class is a bar cycle. A multiplier outside the prime makes it a bar boundary. Lift a primitive at length $n+1$ to an internal cycle and subtract its total boundary from the multiplied cycle. Remove the remaining internal boundary at length $n$ and repeat at smaller length. The product of these outside multipliers would kill the survivor. Thus this application requires neither completeness nor convergence of an infinite series of corrections.

On a polygon the ordered stack at a fixed identity return interval gives one lifted Hom by the product cap. The incident paired coefficients agree on cohomology by moving within the target side over the intervening bands. For a different break use a mate, with the same paired coefficient. The product cap contributes the two self-circle readings on opposite arguments and the commutator reading at its outer rim. The two arguments of any one test word have locally nilpotent difference after inverting the coefficients, since the actions commute. In the common field they coincide. Include an **inverse symbol** for each tested denominator on that product factor. Its relation with the actual denominator is $f f^{-1}=1$ in the larger ring action and hence in that field. This is exactly what rules out the second countertest of TR-02. An element locally nilpotent on an incident factor belongs to each prime supporting it, as inverting the element would kill the factor. In particular identifications made this way are valid even when the original factors are not finitely generated.

I obtain the pin locations directly from `geo:matches` and `geo:circuits`. Self circles are ordered by increasing seam label in their bars.

| Bar | First self | Second self | External |
|---|---:|---:|---:|
| 03 | 0 | 1 | 0 |
| 12 | 2 | 3 | 1 |
| 45 | 2 | 0 | 3 |
| 67 | none | none | 0 and 2 |

The four self circles of the first two rows provide one representative per polygon. To test the polar exclusion, scale a coefficient of index $j$ by $r^j$ with $r$ transcendental. A forbidden relation expressing a nonzero polynomial in those four representatives in the ideal of nonzero-index coefficients would have its own weight-zero part, excluded by the tested family $f(L)+Q$. A prime containing the ideal and avoiding the polynomials hence leaves independent zeroth entries. For a negative coefficient with minimal positive valuation divided by $-j$, say $b_{g,-n}$, choose $\lambda^n=b_{g,-n}$. The substitution $s\mapsto\lambda s$ makes the coefficient $1$, leaves all coefficients integral and kills positive indices on reduction. The finite negative part therefore gives a nonconstant polynomial system in $s^{-1}$ with independent constants. Only the basic words and one additional word at a time are needed.

I checked the obstruction to that polynomial system with signs unassigned. Take $x=d_{03}$, $y=d_{12}$, $Y=d_{45}$ from the three polynomial commutator traces and a series square root $X$ for polygon 2. The first row has $U^2+V^2+W^2-UVW=U+2$ with $U=x,V=y,W=z/(xy)$. The second uses constant $y+2$ once the first row is constant, and $X,Y$ are independent at order zero over $\mathbb Q(y)$. In each row the two independent constants and the monic quadratic imply independence of any pair by finite exchange. The Vieta move in the largest coordinate $W'=UV+\gamma-W$ is invertible at the constants. It preserves polynomial squares and triple product. If $\gamma\ne0$ the quotient $(UVW)/W$ is rational with polynomial square, hence polynomial. Positive degrees $r\le s\le h$ force $h=r+s>s$ and $\deg W'\le2s-h<h$. At one constant transcendental $U$, the translated conic has nonzero constant right side and two distinct linear factors on the left. If both other linear coefficients vanish, the common square-free part of $V^2,W^2$ divides the nonzero constant, so both are polynomial squares up to units. Otherwise the rational-square argument suffices. The factors must be units, hence both coordinates constant. Reversing the moves proves constancy, leaving the third row a monic problem over constants. This contradicts the surviving nonconstant coefficient. Thus all negative slot symbols vanish on every supporting prime and act locally nilpotently on $H(G'_Z(l))$. Every polygon has a product match, including those with a cable match.

## TR-04. Removing positive widths

**Checked.** W 538–640. A decreasing-width argument in the original sewing would have no such justification without the preceding support step.

Fix an initial list of widths $C'$ and add one tuple of positive total width, giving $C$. The number of tuples of each fixed total is finite. The quotient $D=C/C'$ represents the cofiber of the diagonal comparison, so the obstruction is
$$
 G'_Z|_C\otimes_C D|_C\otimes_C K_O|_C .
$$
For a fixed new $a$, a slot of positive width $m$ has the *same* width for every new $z$. The coefficient $b$ of $u^{-m}$ of the **paired** sweep is the one to use. The inverse at $z$ is available on $D(a,z)$ by the lower-width factorization, since those factorizations reduce that width and do not increase any other chosen width. Old $z$ contribute zero. The comparison on the original Hom factors forces a common reading of $b$ down any contributing string. On the new quotient endpoint it is a unit, with the inverse symbol included, and on the $G'_Z$ endpoint it vanishes. This disproves support even with exterior ring $k$, hence gives zero for $G'_Z|_C\otimes_C D(a,-)$. One need not transport a symbol through a formal cone contraction in the quotient. Arguing on successive numerical width lists and then taking the directed union is valid because all cycles and boundary witnesses have finite support.

This proves that the arrow used backwards in
$$
 G_Z\otimes_{\mathcal Y}K_O
 \longrightarrow G'_Z\otimes_{\mathcal Y}K_O
 \xleftarrow{\ \simeq\ }
 G'_Z|_{\mathcal Y_0}\otimes_{\mathcal Y_0}K_O|_{\mathcal Y_0}
$$
is an equivalence. The inverse on cohomology takes both specified vacuum words to the same words on the smaller list, because they already have those preimages. The first arrow only has to be a map. This distinguishes the one inverse here from a nonexistent inverse to localization.

