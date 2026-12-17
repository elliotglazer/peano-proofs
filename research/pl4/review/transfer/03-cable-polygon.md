# Tests from the rotating pants to the polygon coefficient

## TR-10. Relative bars and the sign of cyclic contraction

**Checked.** B 26–148, `g8/relative.tex` 10–132, `06-cloud-calc.tex` 157–243, 1265–1366 and `01-cloud-planar.tex` 34–72, 450–473, 664–701. Here B denotes the cable module. I use the planar comparison and collar retraction as inputs. I checked that relative bars in this application have their required variance, normalized layers, shifts and module actions.

Let $D$ be the thickened-pants category, $L$ the three annular categories of winding zero in tensor product, and $f:U\to D$ the sum of the collar placement functors with right adjoint $r$ on modules. Both use left $L$-actions. To commute $r$ past an action on a represented argument, take the left adjoint of that collar action on the test object, commute through $f$, and take the mate back. The comparison extends by the bar, with no endpoint shift here. The augmented simplicial resolution has words $f(rf)^n r$. It is an equivalence after $r$ by the extra unit and hence before it by generation. Its normalized layer is $f d^n r[n]$, with $d=\operatorname{cofib}(1_U\to rf)$. This is an actual cofiber of kernels. Taking the iterated cofiber of the $n$ unit insertions does not assume that a map of individual Hom complexes is a split inclusion.

For the cable, twist by the transport $T$ of the pants, with $\Phi$ on $L$. The self-cut Hom at $e$ is $\operatorname{Tr}_D(T)$, since its coefficient at an index $z$ is $\operatorname{Hom}(z,Tz)$. A fixed cuff and a pair exchanged under transport give two annular traces. For the exchanged pair the coend
$$
 \int^v\operatorname{Hom}(u,\phi_0v)
                 \otimes \operatorname{Hom}(v,\phi_1u)
 \simeq \operatorname{Hom}(u,\phi_0\phi_1u)
$$
contracts the represented index $v$. The remaining transport on the annular coordinates can be trivialized by the translations in the suspension. This identifies $\operatorname{Tr}_L(\Phi)$ with $E_1\otimes E_2$ before the joint fractions. It also shows directly $h\le0$ on the cable vacuum before first-jet inversion by the planar estimate and the negative length shift. There is no reliance there on the cable's later $\delta$ estimate.

For the main layer we need
$$
 \operatorname{Tr}_D(T f d^n r)
          \simeq \operatorname{Tr}_{U}(d^n r T f)
$$
as a comparison respecting the two scalar actions. I checked the Koszul sign explicitly at the two contractions in B 82–110. For a linear $H:V\to D$, twisted $G:D\to V$, let $f':x\to Hy$ and $g':y\to Gx$ have degrees $p,q$ in $h$. Let $u:b\to c,\ v:c\to\Phi b$ have degrees $i,j$. Start with the order $u,v,f',g'$. Acting on the two factors by the pairs $(u,f'),(v,g')$ contributes $jp$ to the sign exponent. For contraction to the $D$ trace the order of the two pairs is reversed for composition, and the internal interchange contributes $qi$. The total is
$$
 jp+(i+p)(j+q)+qi\equiv ij+pq\pmod2 .
$$
This equals the sum for first contracting to $vu,\ H(g')f'$ and then acting. For the $V$ trace the total is $jp+pj=0$, agreeing with contraction to $\Phi(u)v,\ G(f')g'$. For twist on $H$ instead, as in $H=T f$ in the application, take $u:b\to\Phi c,\ v:c\to b$. The scalar contractions are $\Phi(v)u,\ uv$ respectively, with the same exponents. In positive lengths retain the independent Yoneda bars and the signs for interleaving their suspension directions. Contracting disjoint bars commutes by those signs. This calculation requires the bimodule linearity at both ends of each arrow, as given by the mate comparison above. The two choices of cut carry the unit to the unit, and give the same ordinary cuff readings by taking one of the displayed arrows to be the identity. An induced automorphism on the jet algebra preserving those readings would also transport test modules bijectively and carry its regular module to the regular module.

## TR-11. Annular comparison and absence of a circular bound

**Checked.** B 124–234 and `g8/relative.tex` 67–132, 236–249, with `cl:handle` parts (1),(2).

For a block entry $B'$ of $d$, retracting the blocks through the regular $L$ yields right tensor by $W=v B' u(1)$. Testing $W$ against a pure annular tuple is testing $B'$ on $u(1),v^L a$, both pure. This is the collar placement cofiber, so its lower bound is one. For $rTf$ it is the target Hom under placement with the transported argument, of bound zero. The supplementary normalized bar for $W$ has $m$ reduced Hom factors each of lower bound one and shift $[m]$. The unit removal is valid on the unshifted simple list because only scalar identities occur in $\delta=0$ there. Thus the original bounds survive. Tensoring these right factors uses the pure-label placement on disjoint or parallel annuli and introduces no extra $\delta$-loss. The $n$ copies of $d$ give at least $n$ before the main suspension $[n]$, for a net lower bound zero. All attachments here are linear for the exterior $L$-actions by using right tensor and the preceding trace calculation.

For the remaining coefficient $\operatorname{Tr}_L(z\mapsto\Phi(z)\otimes W)$, compare depth multiplication with inserting $W$ across the suspension. Moving the outer collar past the suspension keeps a thin, disjoint exterior interval. The twisted linear functor so obtained has value $W$ at the unit and hence is $\Phi(z)\otimes W$ by applying linearity to $z\otimes1$. On the exchanged orbit, contraction gives the placement $\phi_0(W_1)\otimes W_0$ beside $\phi_0\phi_1(u)$. The pure labels have winding zero, no degree shift and product framing. Consequently each tested band Hom is from the vacuum to a summand of signed-zero **parallel** powers. In TR-06 the charge-zero part of these powers is an unshifted vacuum retract after leg fractions. The other charges have zero Hom from the vacuum. Postcomposition with the retract maps is linear for precomposition, so this is a retract of finite free regular $E_i$-modules on that side. Relative bound zero over $J_i$ follows from `cl:handle`, and the two separate factors followed by the joint ordinary fractions give the two-band estimate. The possible intersection shift for *independent* directions in TR-06 cannot arise in this test.

I challenged the use of $H^{<0}_\delta B=0$ in B 191–234. The precomposition bound above is obtained before any comparison with exterior action. For a single band or two bands the needed vanishing is already known from the handle calculation. On the functor $\operatorname{Hom}(e,-)$ place a vacuum arrow $a$ in a disjoint outer collar. Its effect on $m:e\to z$ on cohomology is $(-1)^{h(a)h(m)}ma$. The sign is positive on jet inputs. This gives the same action by evaluation at the representing unit as the precomposition action. For the comparison of associative maps $J\to B^{\rm op}$ the source powers are discrete in $\delta$, even in both original gradings, and the target has no negative cohomology. The first homotopy exists from equality on lowest cohomology. At greater input length the obstruction is in negative degree, and the string resolution of `cl:discrete` supplies the higher comparisons. This argument is carried out on the representing object before applying the action. There is no assumption that natural transformations of arbitrary test modules have negative-degree vanishing.

The band comparisons thus give the exterior-action bound on each tested layer and hence on $R_{\rm c}$ itself. The regular test on $J_{\rm c}$ now gives $H^{<0}_\delta R_{\rm c}=0$. Only at this point may one repeat the action comparison for $B=R_{\rm c}$, also using the opposite variance for postcomposition. This order avoids a circular use of the conclusion.

## TR-12. Locating the cable unit

**Checked.** B 235–287. At main length zero, the trace of $rTf$ decomposes by diagonal blocks because $U$ itself has zero Hom between distinct blocks. For the all-even block $U_0=L$, the map $\Phi\to r_0f_0\Phi\simeq r_0Tf_0$ has cofiber the indicated block of $d$ applied after $\Phi$. Before any main shift this has trace cofiber of bound one by TR-11. The unit map
$$
 J_{\rm c}\longrightarrow E_{\rm c}
 \simeq\operatorname{Tr}_L(\Phi)
 \longrightarrow\operatorname{Tr}_L(r_0Tf_0)
 \longrightarrow\operatorname{Tr}_U(rTf)
$$
has first cofiber of bound one by the separate handle changes, second as just checked, and last cofiber of bound zero from the other blocks. This proves relative bound **zero** for the composite cofiber. Discarding the other blocks or calling this composite strict is unnecessary.

For its value on $1$, use $e=f_0(1_L)$, $1_L\to r_0 e$ the adjunction unit, and the identity $e\to T f_0(1_L)$ in the double coend. Contracting on the collar side gives the corresponding $e\to T f_0 r_0e$, which the counit takes to $e\to Te$ by the triangle identity. All maps have degree zero. This identifies the specific geometric vacuum insertion. A map from the regular $J_{\rm c}$-module is determined by its unit class. Placing that source at length zero makes all higher layers of the tested cofiber the original nonnegative layers. Thus the actual cable unit has cofiber of relative bound zero. The associated injection on $H^0_\delta$ under every nonnegative test follows from $H^{-1}_\delta$ of this cofiber being zero.


## TR-13. Matching before and after joint inversion

**Checked.** P 10–153, 171–246, B 3–15, C 807–818, `g5/pins.tex` 51–146, `g12/handles.tex` 12–83, 344–455, `03-cloud-graphs.tex` 894–1010 and 1063–1124. The added simultaneous-frame detail in `g15/handles.tex` 275–289 is compatible with this use. It concerns the frame comparison on the classical coefficient, with no change in the statement of the handle bounds.

**Objection tested.** Since $J_{\rm m}\to E_{\rm m}$ is later used as a strict map, it matters that the rings on both sides use **only individual** $t_0$ fractions. At the two cable legs $E_{\rm c}$ in B has extra joint fractions for the cable calculation, whereas the factors of $E_{\rm m}$ in C are still the individual $E_l$'s. Substituting the already jointly localized product could break strictness over the original $J_{\rm m}$. For example the ordinary localization map $k[t]\to k[t,t^{-1}]$, tested on the nonnegative $k[t]/(t)$, has cofiber given by its test shifted by $[1]$ and hence in degree $-1$. The author confirmed this individual-ring reading and made it explicit at `g20/polygon.tex` 89–95, SHA-256 `70626ee7f708f7a3c47d2763ddbb11181b34aa4a9ebf82272790b3c79631c66a`. I checked the change against the normalized bar in TR-14. Additional ordinary fractions are taken on the **coefficients** and on graph slots as in TR-01.

For reference the four scalar rings here have different numbers of independent series.

| Symbol | Independent series before matching | Extra denominators |
|---|---:|---|
| $J_{\rm m}$ | 11 | None beyond the individual zeroth fields |
| $J_H$ | 9 | Joint zeroth tests at the three punctured-torus triples |
| $J_{\rm c}$ | 2 | Joint zeroth tests at the two cable readings |
| $J_P$ | 4 | Joint zeroth tests at the four polygon readings |

The subscript ${\rm f}$ on the polygon ring adds first-jet units. At every match the map $J_{\rm m}\to J_P$ takes the series to that of its polygon, including repetitions. It is defined because each individual zeroth polygon variable is transcendental. Both families of joint coefficient denominators map to units in $J_P$, by their precise pin tests. No joint fraction of a polynomial killed by the repetition map is needed.

On the coefficient $Q$, the self-circle actions come from the two ends of the same Hom in each product bar. The exterior boundary commutes with both. The two copies of any ordinary reading agree on the associated double graded. Thus their difference is locally nilpotent on the original Hom, by descending the second filtration at fixed first degree and then the first. For a joint polynomial the elementary difference identity in TR-02 applies because the chosen ordinary actions commute on cohomology. It gives the same fractions under these two choices. This comparison uses the mixed module action in the punctured-torus part of `cl:handle`. The two actions may be used coherently by restricting the two classical multiplications at the two ends of the Hom and taking the boundary action at a disjoint cuff.

On a polygon place the break in a spare identity interval, putting all ordered entries on one side of the vacuum Hom using mates. The multiplication of their restricted jets in lowest cohomology is ordinary multiplication into a single $J_i$. The torus-jet calculation identifies the paired coefficient using trace over $k[u]/(u^r)$ of the conjugation action on the endomorphisms of a free rank-two module. That trace is $(\operatorname{tr}g(u))(\operatorname{tr}g(u)^{-1})$, with no factor $r$, so it equals the specified series through the chosen order. Paired opposite orientations and axis changes have this same restriction by `cl:torusjet`. The input jet powers are discrete and even, and the target vacuum algebra is nonnegative, so the coherent restricted multiplications are identified there by the obstruction test of TR-11. At higher, non-jet match arguments the slot action only needs to be taken in the disjoint intervals with the existing ordering. This gives the action on the actual match module, so taking slot fractions commutes with the match bar. In particular the first coefficients are inverted on the four polygon factors before realization. No central multiplication of all non-jet match arrows has been inferred from a relation on cohomology.

For each punctured-torus triple the two monics are
$$
 d^2=D,\qquad z^2-uvz+uv(u+v-2-d)=0 .
$$
Their derivative factors are $2d$ and $2z-uv$. The square of the latter is $uv((u-4)(v-4)-8+4d)$. The norm over the choice of $d$, after removing the $uv$ factors, is $((u-4)(v-4)-8)^2-16D$. The constant term remains $64$ under all three prescribed substitutions, including $D=u$ at the first matched row. Thus the derivative factors are units by the joint tests. Higher dependent coefficients are uniquely eliminated one order at a time by these same zeroth derivatives. Before matching each triple is free on $1,d,z,dz$ over its own three independent series with the indicated zeroth denominators. Tensor the three and localize at the remaining joint tests. This makes $S_H\otimes J_{\rm c}$ flat over $J_{\rm m}$. Here $S_H$ denotes the classical terms of the three product pages. In the next section the subscript $H$ changes to three pants seams.

Consequently $\mathcal A_{\rm f}=(J_P)_{\rm f}\otimes_{J_{\rm m}}(S_H\otimes J_{\rm c})$ is the ordinary matched tensor, concentrated in $\delta=0$. The nonflat map to the four polygon variables needs no exactness property. A graded flat module with zero differential on the opposite side preserves acyclicity, checked by tensoring the kernel and image equations. Evaluate the four zeroth squares at $x^2,y^2,X^2,Y^2$, first jets at $1$, higher independent entries at zero and fill dependent entries by the derivative recursions. This tests any finite relation in the underlying ring. A relation among powers of the zeroth square of polygon 0 would give a polynomial relation over $k$ on $x^2$. Thus in particular $1,t_{0,0}$ there are independent. The evaluation need not respect $h,q$, since it is used only to disprove an equality.

## TR-14. Why the scalar vector space injects into the actual match tensor

**Checked.** P 155–285. I abbreviate $(J_P)_{\rm f}$ by $J^*$ in this check and write $V=Q\otimes R_{\rm c}$. For a map with cofiber $D$, $H^{-1}_\delta D=0$ suffices for injectivity in degree zero. Surjectivity would also require the relevant map to $H^0_\delta D$ to vanish.

The three $S_H\to Q$ comparisons on their factors have cofibers of relative bound one over their jet rings, by the actual mixed-self-action assertion. Both sides have relative bound zero. For each tensor change restrict a nonnegative test to one factor at a time, carrying the other actions along. Each zero-bound factor preserves nonnegativity, and the cofiber of the factor being changed raises the bound by one. The remaining ordinary joint fractions may be applied by a flat extension of the test. The cable unit only has relative cofiber bound zero by TR-12, which is sufficient. Thus the successive maps
$$
 S_H\otimes J_{\rm c}\longrightarrow Q\otimes J_{\rm c}
                         \longrightarrow V
$$
have relative cofiber bounds one and zero over $J_{\rm m}$, and $V$ has relative bound zero there. On the polygon side $J^*\to P_{\rm f}$ has relative cofiber bound one over $J^*$ by the single-collar changes and common fractions. Hence $P_{\rm f}$ is nonnegative and the cofiber has intrinsic bound one, even when *viewed* as a complex on the eleven match variables.

The comparison at length zero is
$$
 \mathcal A_{\rm f}\longrightarrow
 J^*\otimes_{J_{\rm m}} V
 \longrightarrow P_{\rm f}\otimes_{J_{\rm m}} V .
$$
The first map has nonnegative cofiber because $J^*$ is a nonnegative test, even with repeated variables. For the second map, test the intrinsic polygon cofiber of bound one over $J_{\rm m}$ against $V$, whose relative bound zero preserves that bound. Thus both arrows inject on $H^0_\delta$. This is a point at which using flatness of the repeated-coordinate map would have been wrong.

To pass to the full match tensor take $D=\operatorname{cofib}(J_{\rm m}\to E_{\rm m})$. It has relative bound one on both sides by the eleven separate handle comparisons with the individual fractions. The normalized relative bar has layers
$$
  \left(P_{\rm f}\otimes_{J_{\rm m}}
         D^{\otimes_{J_{\rm m}}s}\otimes_{J_{\rm m}}V\right)[s].
$$
Starting with the nonnegative polygon coefficient, the $s$ copies give at least $s$, the final test against $V$ preserves it, and the suspension lowers it by $s$. Hence all layers are nonnegative. This proves $N_{\rm f}\ge0$ and injection from the length-zero $H^0_\delta$ by the exact sequences of the filtration. A proposed boundary on a direct-sum bar has finite support and therefore would already be a boundary at a finite stage. The augmented comparison sends a pure tensor of units to the actual length-zero word. The scalar action of the zeroth square is the paired torus insertion, by TR-13. This proves the claimed injection of the matched classes in the stated direction, without an identification of all the other length-zero or higher-length classes.

