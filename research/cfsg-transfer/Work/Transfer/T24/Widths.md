# T24 · Extra rank tests for the wider S14 conclusion

**Claim.** Under [T24 §4](../T24.md) with $w\ge5$, $w\ne6$,
the S14 conclusion for the actual quotient $\bar M$ can retain
only a linear or unitary model, or the split layer at width ten.
With $\mathrm{GL}_w(2)\le\bar M$ only the model alternatives remain.
These tests are independent of the narrower type $A_2$ reduction
in T24 §4.1. They address alternatives at
`GF2Type/DispatchCharTwo:66–103` at the pinned revision there.

* Given $\mathrm{GL}_w(2)\le\bar M$, use the S14
  conclusion [BridgeConclusion, 19–50, 131–139](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/BridgeConclusion.lean#L19-L50)
  at widths five and seven alone. Indeed no section obtained
  from a subgroup of $M$ by killing a 2-group can contain
  $C_3^4$. A Sylow 3-subgroup of its full preimage would map
  isomorphically onto that elementary group, contradicting the
  local rank bound. But if $w\ge8$, four disjoint two-dimensional
  blocks in $\mathrm{GL}_w(2)$ supply four independent elements
  of order three. At $w=5,7$ every alternative in lines 21–50
  except line 22 fails by width or parity. The remaining
  $\mathrm{PSL}_{w+2}(2)$ and $\mathrm{PSU}_{w+2}(2)$ maps give
  their projective models by `GF2Type/ModelPSL:13–24` and
  `ModelPSU:12–54` with [T30](../T30/Classical.md).
  This covers the possible interchange
  of summands. It uses neither Smith1980TypeE nor the general
  large-width orthogonal recognition.

The following independent rank checks apply even if one instead
retains the full S14 list without the extra structure at zero
cubic. They are not inputs to the smaller dispatch. They leave
the split width-ten $\mathrm{PSL}_6(2)$ layer open on that
alternative route alone. The same lifting test works through
successive quotients by 2-groups.

* In the third alternative of BridgeConclusion, even $w\ge8$ gives
  at least three mutually perpendicular anisotropic binary planes
  in the nonsingular $w$-space, whichever its sign. Indeed in a
  decomposition into binary planes two split planes may be replaced
  by two anisotropic planes by the norm counts in
  [LocalRanks §3](../../../B7/LocalRanks.md). At most one split plane
  need remain. Independent rotations of order three have rank-two
  differences and lie in either specified isometry group by
  `Open/TimmesfeldLargeExtraspecialMilestoneDefs:62–79`.
  The factor $S_3$ supplies the fourth direction.
* The width-ten unitary possibility is impossible. On six coordinates
  the determinant-one diagonal norm-one group has order $3^5$, and
  passing to projective classes removes just the order-three scalars.
  The source's `timmesfeldPSU` at lines 55–60 uses precisely this
  identity form over $\mathbf F_4$.
* The widths eleven and twelve give $\bar M\simeq\mathrm{Co}_2$
  and $\bar M\simeq\mathrm{Co}_1$ respectively, in the **native**
  models of [NativeSporadic, 15–27 and 65–71](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Blueprint/NativeSporadic.lean#L65-L71).
  Their binary seeds are invertible, hence their finite generated
  monoids consist of units. For the first use the four explicit
  commuting threes with 81 products in [Exceptional E3](../../T24/Exceptional.md)
  and [its check](../../T24/Checks.md). For the second use
  [Binary §20](../../Binary/Binary.tex#L2240-L2291), with inverse transpose
  for the [seed convention](../../../B8/Co1Model.md). Its centralizer
  has 2-kernel of order 512 on the plus eight-space and image of
  index two in the full isometry group. Four independent order-three
  rotations on four anisotropic planes lie in that image by index
  two. Lift successively in the centralizer and in $M$. Both tests
  use the actual seeds and require no inference from an order alone.
* At widths sixteen and twenty-eight the specified centralizer inside
  $\bar M$ has an extraspecial 2-kernel and quotient involving the
  derived isometry group of a split eight- or twelve-space, respectively.
  Both split spaces have at least four anisotropic plane summands.
  Each rotation belongs even to the derived group, being inverted by
  a plane reflection and hence a commutator. This checks the distinct
  definition of `timmesfeldOmegaPlus` at lines 84–90. Again two lifts
  give the forbidden subgroup in $M$.
