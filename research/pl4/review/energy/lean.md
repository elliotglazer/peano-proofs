# Comparison to the OpenAI construction and a second proof of abelianity

The project source pin is [OpenAI math at d8a83e95](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676). Except for the explicitly identified preprint file, the locations below are relative to its [geometry directory](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/Geometry/ExoticSphere). The review compares the indicated definitions and proof steps to the finite arguments of [P4E-06–10](geometry.md) and [P4E-11–15](assembly.md). I read source text. No Lean run or conclusion about a formal build is part of this evidence. In particular, none of the smooth topology or singular homology machinery below is an external theorem used in the PA argument.

## P4E-16. Port labels and geometric comparison

The three product bars in `BarPairing.lean` 233–253, 294–321 and the cable at 120–176, 204–206 have the expected three pairings with a self-match at each end, and a fourth pairing with two exterior ports. The product choices corresponding to the external fiber signs are $+,-,-$. The marked matrices in order of the left self, the right self and the through match are the positive matrices with parameters $2,1,1$ on $03$, positive $1,0$ and negative $1$ on $12$, positive $1,2$ and negative $0$ on $45$. The cable interchanges the two free indices with negative matrix of parameter one on each. This agrees with the axial sign convention at `HandlePage.lean` 949–951 and the explicit check `BarHolonomy.lean` 40–45 that the negative matrix of parameter one sends the section to second axis minus first. Individual section heights can differ by zero-sum triples without changing this calculation. The heights in `Lattice/AttachingRegions.lean` 73, 328–338 and `Lattice/CableAction.lean` 31–37 give the same eight sums as P4E-07.

In `Lattice/AttachingRegions.lean` 363–378 the two special slots are precisely 1 and 2. In that source order, the slot names in [A0](../../drafts/a0/pl4.tex) are
\[
 (03,13,23,06,14,24,05,17,25,46,57).
\]
Consequently the four lists at `BoundaryFraming.lean` 226–260 read $(03,06,57,05)$, $(13,23)$, $(14,17,46)$ and $(24,25)$, respectively. This verifies the cyclic incidence independently of the signs computed from the marked PL end charts. A0 constructs the PL maps, including the actual chart extensions, by its own arguments. There is no requirement that the resulting finite object be proved isomorphic to the smooth representative in Lean.

## P4E-17. Basings and a second abelian reduction

For the first relations compare `MonodromyB.lean` 538–552, 660–681 and `MonodromyC.lean` 718–746, 748–755, 782–798 with `SimpleConnectivity.lean` 39–73, 95–112. The signs agree on both conjugations, the node word $x_5(qy)$ and the inverse square imposed by the filling. In `WesternGenerators.lean` the structure `WesternGenerators` uses a single cable generator datum per seam. The separate additive calculation at `leg8_ab` through `leg11_ab` agrees with the section readings in P4E-07. The conditions on cable transport in `SeamRelations.lean` 215–240 allow conjugation by a member of $J$ on the image of $b$, but use a common transport for $p,b$. The physical based-loop verification of this in P4E-09 is therefore necessary. The compatible cable map also appears at `BarHolonomy.lean` 75–102 and 185–196.

There is a genuine difference of route after $p^2=q^2$. The [preprint X-geometry](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026/build/X-geometry.tex) 515–559 uses the seam-$5$ self-transport before proving abelianity, as in A0. Its later exterior calculation 561–618 covers a broader range of bars. The implementation in `WesternGroupImage.lean` 55–71, 94–175 only asks for the seam-$5$ self-match *after* abelianity. It first uses the opposite seam at bar $12$, for which A0 has the required product model. Compare `HandleHolonomy.lean` 397–424 and 559–596, `BarHolonomy.lean` 303–318 and 348–392, and `SeamRelations.lean` 242–261, 357–378, 417–427. Here is a second finite proof for A0, adapted to those weaker basing requirements. It can be inserted just after A0 line 2406 if desired.

1. Keep $L=\langle\omega,b,y,p^2\rangle$ abelian and normal, $P=L\cup Lp$, $\omega=qp^{-1}$, and $p^2$ central as proved in P4E-09. Write $\theta$ for conjugation by $p$ on $L$. Then $\theta^2=1$. Every $a p\in Lp$ has square $a\theta(a)p^2$ central in $P$, since this lies in the abelian $L$ and is fixed by $\theta$. Every element of $Lp$ acts on $L$ by $\theta$. These assertions remain true if $Lp=L$.
2. The readings $y,x_8=2x+y-b,b,x_7=-2x$ on seam $1$ are even in $x$, so its image lies in $L$ and is abelian. In the product bar $12$, use the same square construction as for $45$ in P4E-09. A based parallel of the cutting curve at seam $1$ crosses the other annulus just once. It can be transported back into the seam-$1$ image along the external strip with any fiber adjustment still in that image. The external torus is in that same image. Thus the self-transport at seam $2$ fixes its external leg, a $P$-conjugate of $x_9$, and by the zero self twist sends a $P$-conjugate of $b$ to an inverse $P$-conjugate of $x_5$. Here the conjugators for all three readings may be different. Reversing the crossing if necessary chooses the direction from the $4$ leg to the $5$ leg.
3. Since $x_9=x-b$ and $x_5=-3x-y$ in the additive table of $O$, these latter leg representatives lie in $Lp$ and every $P$-conjugate still lies there. The square of the transported $b$-conjugate centralizes all of $P$ by step 1. Transporting the commutation with the fixed external leg back, then undoing the conjugation on $b$, shows that $b^2$ commutes with an element of $Lp$. Since $b^2\in L$, it follows that $b^2$ commutes with $p$.
4. We have $bpb^{-1}=\omega p$ and $[b,\omega]=1$. Hence $b^2 p b^{-2}=\omega^2p=ypy^{-1}$. Thus $[y,p]=1$ and, by conjugating with $b$, $[y,q]=1$. Now $J=\langle q,y\rangle$ is abelian. The previously established common cable transport puts $p,b$ both inside $J$ after the same conjugation. Therefore $[p,b]=1$, so $p=q$. The generators $p,q,y,b$ commute, proving $P$ abelian.
5. At this point there is no simultaneous-basing issue for the $45$ self-match, because all $P$-conjugacies between readings have disappeared. The match fixes the external leg and product fiber by the same parallel-curve construction, so fixes $z-x_5=x_0$. P4E-10 applies verbatim.

This argument uses only branch-free word manipulations after the explicit geometric choices. Even and odd mean membership of a representative in $L$ and $Lp$, respectively, and require no proof that the two sets are disjoint. In particular it supplies an alternate justification at the exact point where treating individually conjugate words as a common based pair would otherwise be dangerous.

## P4E-18. Filling words, homology and the different obstruction

In `ExteriorBasis.lean` 25–48 the crossing lists with the four bars ordered $03,12,45,67$ give the words of P4E-10. This agrees with the multiplication order explicitly expanded in `ExteriorFundamentalGroup.lean` 454–482. That file proves a free basis statement at 565–585 and kills the meridians in the caps at 587–611. A0 needs only generation and the four relations killing these generators. `EulerCharacteristic.lean` 152–205, 214–224 constructs the starting count using $(-1)2-(-4)=2$ and subsequent zero contributions. The product-bands count in P4E-10 gives the same number. `SphereHomology.lean` 21–29, 47–53 invokes the singular-homology and orientation machinery of that setting. The independent argument in P4E-04 uses coherent facet orientations from the outset and proves the integer statement by testing every prime and lifting integral bases.

The source conclusion `../ExoticSphere.lean` 47–124 separates a marked class from **four times** the vacuum and invokes a diffeomorphism obstruction. In `BallEvaluation.lean` 755–798 the diffeomorphism would produce a ball containing the torus pair and hence the specified scalar equality. A0 instead tests the dimension at a punctured boundary. For instance over a characteristic-zero field a nonzero $e$ and $3e$ satisfy $3e\ne4e$ in a one-dimensional space. That separation alone could never establish the two-dimensional test. The proof at 18537–18573 therefore requires the actual independence from the scalar injection and survival arguments. The later PL comparison in P4E-14–15 uses only the resulting dimension and transports no general marked sheet through a bistellar move. Neither the smooth endpoint nor the homeomorphism assertion of the source is being transferred to first-order PA.

## File hashes

All are SHA-256. Source paths use the directory and revision above. `X-geometry.tex` is at the linked preprint location.

| File | SHA-256 |
| --- | --- |
| `../ExoticSphere.lean` | `238a5fff85c93ba812ca20494f8027d6e1f8a2991b9fa0c6d23febe0d9722adc` |
| `BallEvaluation.lean` | `83537619639a90940b4731365a8788f9cf334d913b95579b2bdc3924f03feb35` |
| `BarHolonomy.lean` | `cb6f3bdf6f0df43dc2c215a93658f7bbaffac9b66b947cff8749ffd30e649255` |
| `BarPairing.lean` | `d3519feac376969c6c98acc245ccab859c20fcda11e7a3a0e8968de17f6eb610` |
| `BoundaryFraming.lean` | `9ba8dcbda6619827c66b86998eb815a5235d1be402245b0f7745953f95723b1f` |
| `EulerCharacteristic.lean` | `57ec7f321eb451de36fcb69e23d06f654281a8c7a1089fe01926c6708b689156` |
| `ExteriorBasis.lean` | `9843b2fded65a245aa1ccb5220c69729a925950100cc0136f552ed2543be0efa` |
| `ExteriorFundamentalGroup.lean` | `6f69dcb3d57977dd7f59b4f363a3b86a6d315148f027a802f03a542d81622133` |
| `HandleHolonomy.lean` | `e7eeed5d91d699d265e789bea27f1ba7938d02c2ef8ac8364298dae00dbe50ac` |
| `HandlePage.lean` | `4459dfd3ad4aea8f1de67659ff545938adfdfd2a268e1374c690a340892f6530` |
| `Lattice/AttachingRegions.lean` | `91646e6ffb83d5bc1dbcb7ea441498de3dc4725f71eab2a96194971003edc4e9` |
| `Lattice/CableAction.lean` | `e69776b608f77ce35114a2e7bf59d0f601d4a36a3410c2f7d32df37ca38d9148` |
| `MonodromyB.lean` | `fa184b1c1f37b068c0f4f7c916312f31ece412ec61acdcacb1d932b883a75e41` |
| `MonodromyC.lean` | `e552d62d15ff89678ff7fc72f591f0233590ab77ab9f939cfb9046a280953575` |
| `SeamRelations.lean` | `41ac61ece3988b2d7e41f960fe8673ea0bccbfc07e8105e70d9e8aac085c783f` |
| `SimpleConnectivity.lean` | `63cdb5eb1cf525f9b4772df68a3bb6a89c9cd963d15333d844d2caa7d339c61f` |
| `SphereHomology.lean` | `b36e09e260b2c89ee33834d50cdb72b8b6700f295a7f0d60badd3ad3e34e194a` |
| `WesternGenerators.lean` | `6e1040685a88ae0d0b1f37b618f8748cd679f1e44cb886c7ac9b1ce8429dddbe` |
| `WesternGroupImage.lean` | `4f0af74be417cf89c29ace52fac7cac46d6ee04cea12208971a7006febef98ba` |
| `X-geometry.tex` | `cd6cc656725c5e17ba689bc55093dd61292df6202374ea8b3b5ee9eca107cc7d` |
