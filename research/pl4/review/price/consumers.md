# Matching, torus axes and the vacuum sign

Further author review of PL4, 17 December 2026 UTC, PR-C01–PR-C04. This supplements [PR-S04–PR-S08 and PR-L01](support.md) and [PR-T07–PR-T10](sweep.md) for the changed consumers of the torus identities. Its scope is the stated implications of those identities. The geometric realization, cap and graph theorems enter below as indicated. This is a mathematical review. No computational test is needed for the implications.

## Texts checked

The base for the comparison is A0, SHA-256 `49bfd42ee53510274ead57591ead030bf8a0301465469262214fa74139ea58a5`. The following are individual replacement texts. Each link selects the exact module at which the indicated line numbers are counted.

| Text | SHA-256 | Portion of the argument |
|---|---|---|
| [polygon](../../drafts/g8/polygon.tex) | `1d60c391345f7ec6394a73268a82b825d1f0e2f8d016178a9ff5a0ac6ba80031` | `pgon:fractions` through the module fraction comparison |
| [relative](../../drafts/g8/relative.tex) | `817461c29878fd4876c502186744971baf9c5d1a22d81e7316a66aa99ea31e9c` | `pg:pair`, action on `pg:relative` |
| [charge](../../drafts/g9/charge.tex) | `5da1dd81c9e3ccd89367027c440bb3c0a7b367cd110c357dfa5dc735bd62efcb` | `cl:torus` and `ch:target` |
| [geometry](../../drafts/g9/geometry.tex) | `b4e36a34630b466108fa63d67d3b2d358119f826206025f0369c105d847ef07c` | `geo:halves`, `geo:matches`, `geo:bars` and `geo:circuits` |
| [page](../../drafts/g9/page.tex) | `ceca3cf26258490efe36d1d2cdb13435920b9338a29df62ca715984239f07ee1` | use of `pg:pair` |
| [sew](../../drafts/g11/sew.tex) | `4840f9d8446812cc4fd283540cbd9af86eca8cb15d645b11459e77acaf72f83a` | `sw:strict`, `sw:plus` and `sw:signs` |
| [handles](../../drafts/g12/handles.tex) | `b25089186f8a4e5232093c317ab24ecc656aa388975405cd0222fd48d85abb54` | `cl:handle`, jet actions and `hd:shear` |
| [cap](../../drafts/cloud/03-cloud-cap.tex) | `1af495bdaa532b8e5c39515e50f296e8712955534ab15fd7b544a199f5a0afce` | `cl:cut`, `cl:double`, `cl:kernel` |
| [sweep](../../drafts/cloud/04-cloud-sweep.tex) | `8e3cd490f599017be4274030fc8ae98db2d7d2360d43452b01d31715e8267871` | `cl:endactions`, `cl:sweep` and `cl:torusjet` |

## PR-C01. Which side acts

The exact point in the argument of PR-L01 is whether a difference must vanish already *before* taking the differential that contracts bar faces. In `charge` 667–704 both placements can use the same end piece. On $U(xa_s,x')$ naturality at the exposed end compares action on $x'$ with action on $xa_s$. In this latter object one can move the insertion through $a_s$ by equality of the placements **in the band**. The resulting action is the one induced on $x$. This is an equality in the internal cohomology of one factor. For a self-cut the right end of $a_0n$ and the right end of $ma_s$ are similarly compared inside a single Hom at a fixed right bank, followed by the passage through $a_s$. Hence successive leading-term cancellations on a given finite chain prove the asserted local nilpotence. If a different cut is present, the comparison uses its unchanged placements, with the disjoint-cut version or the two-bank version applied first.

In `polygon` 28–80 a single length-zero representative of a slot parameter on one chosen end piece works for **both** multiplications. The interleaving of length zero with length $s$ inserts identities at the other entries. Thus it is centrality on this fixed factor, including for each jet, that annihilates the commutator in internal cohomology. Higher comparisons lower length. On the once-punctured-torus vacuum Hom the two generator readings instead act on opposite sides. Ordinary trace classes on one side commute in the degree-zero algebra and the two sides commute by composition. The local nilpotence for each ordinary reading passes to polynomials by a telescoping polynomial identity and the binomial expansion. A finite geometric series on each vector identifies the two choices of denominator even if neither operator is diagonalizable. This proof does not call for vanishing of the commutator of every jet in every tangle category. Module extension in `pgon:extend` uses the telescope of the *same* actions, as in PR-S04.

The orientations check as follows. For a product bar orient by $M$ then $I$. At the geometric initial end the outward normal followed by the positive basis on $M$ gives this orientation, because the normal is the negative interval direction and $\dim M=3$. That end is $+M$, the target of `cl:double`. The other end is $-M$, the reflected source. Thus `geometry` 293–338 gives exactly the postcomposition by the first generator and the precomposition by the second in `charge` 830–853. In `page` 35–85 the radial direction from a hole comes **first**, then time, then the page. Hence the inner end is the reflected input there. Reversing the transverse interval for the second embedding and taking $Q=\mathcal C(-W_C)$ supplies the required opposite category.

For clarity put $T=iMj^R$ in `relative` 141–207. A pair arrow has factors $x\to a x_0$ and $a y_0\to y$. Its action on $x_0\to T y_0$ gives the composite through $a x_0,\ a T y_0,\ T(a y_0)$. Moving the first action off the target uses the **left** adjoint, and moving the second off the source uses the **right** adjoint. The composite on these mates is
\[
            {}^La\,x\to x_0\to T y_0\to T(a^R y)
                    \simeq a^R T y .
\]
Insert $x\to a\,{}^La\,x$ at the first bend, then use $a a^R T y\to T y$ at the second. Triangle identities recover the given composite. This also checks the product order $ab$ with two indices. The end shifts from the annuli are zero on the empty configurations.

## PR-C02. Changing coordinates and using the two gauge directions

The coordinate independence of the paired sweep in PR-T07–PR-T10 implies equality on all $t_j\in H^0_\delta E_i$. One needs a comparison on modules over $J_i$ for the shear argument. In `handles` 421–455 the target algebra has no negative $\delta$ cohomology. Products and paths of placements agree on degree zero. For an ordinary even input, the discrepancy at the next comparison is therefore a degree-zero boundary, and every later positive-dimensional filling problem uses a negative degree. The same construction for simplices of changes of axis identifies the composites of these module maps. This is why an arbitrary tested $L$ may be kept fixed. No flatness of $L$ is required. At 748–759 one can take a single table for a matrix and one for a pair. The induction on a matrix word then uses the same module and these tables, even when the number of shears is variable.

On $V_L=H^1_\delta(L\otimes_{J_i}E_i)$ the two potentially nontrivial layers are the classical one and the coefficient at $(p,n)=(1,2)$. Indeed the rest have relative lower bound $n-p\ge2$, with $n\ge2p$. Given the graph action on those two terms in `cl:graphs`, a shear fixing their chosen fiber direction acts as the identity on both. Its difference from the identity has square zero. The gauge classes inject by the vanishing of $H^0$ of the tested cofiber. Simultaneous axis reversal fixes $t_j$ but negates the gauge classes by the stabilizer calculation in PR-T10.

For an independent check restrict to the $-1$ eigenspace of $-I$. Write the two elementary shears as $1+U,1+V$, with squares of $U,V$ zero. The braid equality gives $W=U+UVU=V+VUV$. The equations $UW=VW=0$ place the image in the fixed space of both shears. Their alternating product has square $-I$, so that space is zero. Consequently $-UV$ and $-VU$ are orthogonal idempotents. The complement is killed by $U,V$ since $UVU=-U$ and $VUV=-V$, hence is zero for the same reason. In coordinates $e,-Ve$ from the first image the two actions are the two standard shears. By Euclidean reduction a primitive axis is the first column of a shear word, so its fixed space here is the standard line in that direction tensored with the multiplicity space. A pair of independent integral axes gives disjoint lines over $k$, even when its determinant is $\pm2$. The separate reversal eigenspaces distinguish the legs after adjoining the other factors.

In the passage through `hd:transverse` 852–908 each later layer has $b$ factors of $D/T$ and one of $F/D$, all of relative lower bound one over $T$. The lowering by $b$ thus leaves bound one. In particular its $H^0$ vanishes, exactly the condition needed to preserve a degree-one injection from length zero. This verifies the point at which slope independence enters `sw:strict`. The half-section axes at $1|3$ and $2|3$ do not need an integral determinant of one as a pair of *fiber* axes. All three $a$ slots $03,13,23$ are exposed on the $H$ side after omitting seam 3, and $H$ still has two $b$ slots on each pant. Thus the proper-subset argument and the full-cuff argument are used at the respective places where their hypotheses hold.

## PR-C03. The loop on the glued three-face

There is a subtlety in applying the last paragraph of PR-T10 to a cut with boundary. Uniform integer winding moves the lifts on the common edge during the loop. Treating that motion as a morphism of a single fixed-edge index would require justification. The expanded `sew` 270–352 supplies this justification. I checked the following version against `cloud-cap` 45–86 and 467–540.

In the edge surface $S$ let $p$ be the trivial empty lift. For integer winding $m$ the empty band $a_m$ has both ends at $p$ because its angle $m\rho(r)$ has integer values at both ends. Here $\rho(r)=\max(0,\min(1,3r-1))$. At a right family $X$ use angle $mt$ on the old piece and $m\max(\rho(r),t)$ on the appended collar. At $r=0$ the two agree, and at $r=1$ the latter is always zero modulo integers. At $t=0$ we have $x a_m$ and at $t=1$ we have $x$. The functions are jointly PL and constant in collar depth near both ends. This gives the required $c_X:x a_m\to x$ at fixed $p$. For a closed component the identical prescription on the old piece gives the degree-$m$ loop. The reversed band has angle congruent to $-m\rho(r)$ because $\rho(1-r)=1-\rho(r)$. The mate of the path for $-m$ has endpoints $x,\ x a_m$, and equals $c_X^{-1}$ up to relative homotopy. On a component with boundary the difference of two paths with these endpoints is a relative loop, whose class lies in the zero relative $H^0$. On a closed component the variations are both $-m$. All shifts in the mate here vanish.

In `cl:cut` use the index $a=a_m$. To reach $a\bar w$ from $\bar w$ on the reflected side, run the path for $-m$ in reverse time. Move the inserted band by the cut balance, and use $c_U$ on the first side. The two interior variations are $+m$, so this represents the spatially constant loop on every component of the pasted boundary. For the closed $Y$ connectedness also follows from the seven slots $03,13,23,06,05,14,17$ forming a tree on the eight seams.

Under `cl:shifted` write $v:w\to P(u)$ and $v':d\to Q(w)$. The two actions are
\[
                  P(c_U)(v a)c_W^{-1},
                \qquad Q(c_W)(v'a)c_D^{-1}.
\]
Indeed the reflected comparison is now the mate just computed. Inside the composite, apply $Q$ to the first expression. The pair $Q(c_W^{-1}), Q(c_W)$ cancels and the middle factor becomes $Q(v a)(v'a)=(Q(v)v')a$ by linearity. The identity extends to module-valued kernels by the representable bar in `cl:kernel`. This is exactly the action on the pasted vacuum. On a product the action is conjugation of the identity and fixes it. One can change the cut at the next step since the loop was characterized by the interior variations alone. In case of a joining cylinder one applies the same formula with the identity kernel. Thus the two comparisons used on the common strips give the same answer on the empty class. This check gives no injectivity requirement for forgetting lifts on a closed three-face.

## PR-C04. Comparing the two products

The return matrices in `geometry` 370–415 can be tested independently of any skein calculation. With $T(k)$ as there, direct multiplication gives both $(T(1)T(2))^2=(T(2)T(1))^2=-I$, as well as $T(1)^3=T(0)^2=-I$. Each row has one negative sign. At a midpoint $2x_8=x_1+x_3$ or $2x_9=x_2+x_3$, the new basis expresses the old fiber as twice the midpoint minus the new fiber, producing $T(2)$. The midpoint is a change of basis only. In particular there are two matches in the second row. The four rows return by the identity after adjusting translations on the strip collars.

| Polygon | Slots | Matches, with a self-match denoted by the seam number with subscript $s$ |
|---|---|---|
| 0 | $03,06,57,05$ | $0_s,\ 6{:}0\sim7{:}5,\ 5_s,\ 0{:}5\sim3{:}0$ |
| 1 | $13,23$ | $3_s,\ 1{:}8\sim2{:}9$ |
| 2 | $14,17,46$ | $1_s,\ 6{:}4\sim7{:}1,\ 4_s$ |
| 3 | $24,25$ | $2_s,\ 4{:}2\sim5{:}2$ |

This gives eleven slots and eleven matches with the same counts $4,2,3,2$ **row by row**. The exceptional tube contributes no exposed match. In the first bar, for example, the pair of pants on the first generator side uses $A$ and $BA^{-1}B^{-1}$ as the two cut-circle words. Their trace product is $\operatorname{tr}(A)^2$ in coherent determinant-one lifts. The missing boundary trace is that of their product or its inverse, namely the commutator trace $d$. On the opposite side the analogous word interchanges the generators and gives the same $d$. Thus their joint product on the identity is $u_0v_0d^2$ as in `sew` 354–377. A change of generator signs cancels in these products. The cable contributes $b^2$ by the simultaneous reversal in `cl:volume`. The displayed incidences and the scalar balance in `pgon:bound` now yield the product of the eleven squared slot traces on the vacuum and on its zeroth polygon powers. On the other cap the same equality on $k_O$ follows from PR-C03.

Finally $u^2=1$ in `sw:sectors` because each slot appears at two incident seams and all ordinary slot traces being divided out are units. The commutator of $u$ is locally nilpotent by the same-factor argument of PR-C01, expansion for a product of commuting factors and inversion of the ordinary denominators. Left and right involutions admit the four joint sign projections. The difference is a unit on each mixed sign summand since $2$ is invertible, so both vanish. This yields the central cohomological projection $p=(1+u)/2$. The free basis $1,b_A$ survives even with repeated pin readings because the relation is monic and the subsequent common fractions act through the coefficient ring. Changing to $1,u$ only scales the second generator by a unit. On classes from $F_0$, twice the first coefficient of $p x$ in that basis recovers $x$. Conversely multiplication by $p$ identifies $1,u$, so it is onto the plus summand. This checks the particular sign and unit argument with which the two independent scalar vectors are retained.

No further failed implication was found for these uses of the revised texts. The fixed-edge calculation in PR-C03 is needed to justify the passage from the separate products to the closed-face class. The support and sweep reviews retain their original version boundaries.
