# T14 · Odd classical recognition over an odd field

## Result currently proved

Take the B5 domain in [PROJECT](PROJECT.md). Maximize the simple quotient orders of the components of $C_G(i)/O_{2'}(C_G(i))$ over **all** involutions $i$. If there is an occurrence at this maximum with one of the following natural descriptions, the proof supplies an accepting v2 index and isomorphism list for $G$.

| Description at the maximum | Natural dimension $n$ |
|---|---:|
| Linear or unitary | $\ge11$ |
| Symplectic | even $\ge12$ |
| Quadratic, either sign | $\ge17$ |

The result holds for all odd field parameters including three, and allows ties of different simple types. The output has the same parameter and family, with natural space $V\oplus D$, where $1\le\dim D\le2$, necessarily two in symplectic type. The new involution obtained in selection acts by the projective sign on $D$. This is a sufficient criterion for a catalogue witness. It says nothing about which description an arbitrary proper-section witness had originally chosen for another copy of the same simple table.

## How to check the result

1. [Maximum §§1–4](Maximum.md) gives the reduction at the maximum. It uses the lifting implications of T06 or T07 at **all** occurrences of the chosen simple quotient unless there is already one with centralizer of rank one. The selected occurrence is normal with projected centralizer of rank one. No separate global uniqueness assumption on a cover is made.
2. [Smaller §§1–4](Smaller.md) is a local theorem of independent use. One can start with a normal quasisimple group in the odd-core quotient with the stated projected centralizer condition and just the one-sided bound at its support-four signs in [Local §1](Local.md). It uses the actual odd cores, without requiring their canonical lifts to be quasisimple. [Blocks](Blocks.md) compares the indexed classical descriptions of natural sections, and [Signs](Signs.md) constructs a common support-four involution through two projections. [Local §§2,5](Local.md) and Smaller put the local groups into one quotient of the normalizer of a common odd subgroup.
3. [Transport §§1–5](Transport.md) proves the needed consistency and assembly in these dimensions, using the arguments indicated there from [Pairs](Pairs.md) and [Assembly](Assembly.md). It works with ordinary matrix actions on the possible local coordinate identifications. [ShortReturn](ShortReturn.md) and [Return](Return.md) recover the whole centralizers in the **original** group and then the whole group by the involution graph. [Indices](Indices.md) supplies the actual indexed witness, including the exterior coordinate models.
4. [Smaller](Smaller.md) reaches $17,18,25$ directly. [Thin](Thin.md) and [ThinReturn](ThinReturn.md) lower the first two ranges to $15,16$, still with just the support-four bound. [Planes](Planes.md) and [PlaneReturn](PlaneReturn.md) reach $13,14$ in A and C. At the endpoints in the table use [Twelve](Twelve.md) and [NarrowReturn](NarrowReturn.md) for A and C. The two plane-based arguments need the local order bound at both plane and support-four signs. At symplectic degree twelve over three also exclude literal position 25 at all the tested involution quotients. These bounds are automatic at the maximum. In quadratic type [Quadratic](Quadratic.md) gives degree 21 and [OrthoSmall](OrthoSmall.md) with [OrthoReturn](OrthoReturn.md) reaches degree 17. Its §2 verifies the restricted sign comparison at three directly on the old complementary groups.
5. [Checks](Checks.md) records the numerical evidence and source dependencies, with [check.py](check.py) for independent arithmetic checks. The empirical checks provide finite arithmetic and encoding tests. The uniform arguments in the notes give the transfer to $I\Sigma_1$. External fixed-presentation inputs and the scope of the team's order computations are identified there.

The longer route in [Local](Local.md), Pairs, Assembly, Return gives a first range $28,28,37$ under the weaker residual disjunction P. [Binary](Binary.md) gives a separate method for the binary alternative at the largest of the small matrix degrees. The final route above uses the stronger literal comparisons in Checks, hence does not need the extra binary alternative.

## Scope left open

The smaller dimensions outside the table are not resolved by this result. The proof addresses the case where the indicated type occurs at the order maximum, or the specified local hypotheses already hold. It does not force that alternative for an arbitrary group on the B5 domain. Other maxima, including exceptional, alternating, even-characteristic and literal presentation maxima, require their respective arguments in [PLAN-30](../../PLAN-30.md). This is a proof in ordinary mathematical prose with explicit arithmetic bounds. It has not been run through a formal proof assistant.
