# The Monster graph in the sporadic comparison

## Case 9

Axiom Math, [*Selected Departures*, p. 14](https://cfsg.axiommath.ai/CFSG_errata.pdf#page=14), identifies defects in Aschbacher–Segev (8.13)(2), (8.15) Case 2. The affected step here is triangulability of the $2A$ graph in Ivanov §3.9, p. 431, used for the exact presentation at position 25.

At [the pinned proof, lines 19–32](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Monster/GMS/MonsterUniquenessFinal.lean#L19-L32) the graph is taken on the fixed Griess group. [Sources §3](Sources.md#3-triangulability-of-the-monster-graph) gives the corrected proof and the precise local inputs. In particular, for a $3C$ pair the Thompson stabilizer fixes the homotopy class of a length-three path by generation from two involution centralizers. It has just one involution class, so all such paths agree up to homotopy. For product of class $4B$ the square of the product supplies the actual fixed common neighbor. These are the arguments of [ASegThreeC, 44–139][three], [ASegFactsFusion, 61–109][four] and [ASegShorten, 71–182][short].

[Sources §2](Sources.md#2-the-graph-in-the-final-step-of-39) then fills a short triangle by seven long ones in the same graph. This completes the required covering implication. For arithmetic, this ordinary argument is used only on the single fixed diagram. Its finite marked model supplies the signed transition certificates used in [the comparison](section.tex), with transport to arbitrary input tables. No graph theorem with variable presentations is required.

[three]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Monster/Tri/ASegThreeC.lean#L44-L139
[four]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Monster/Tri/ASegFactsFusion.lean#L61-L109
[short]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Monster/Tri/ASegShorten.lean#L71-L182
