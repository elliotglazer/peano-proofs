# Four departures in standard subgroup arguments

The references are to [AxiomMath/CFSG at a41915e0ff87cecea74bdae2913db9b498a39c90](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90). Files under `CFSG/` are cited without the extension. Case numbers follow [Selected Departures](https://cfsg.axiommath.ai/CFSG_errata.pdf).

## Case 10

In Gilman–Griess 5.11 two $\mathrm{SL}_6(2)$ subgroups sharing the given $\mathrm{SL}_4(2)$ can generate $E_6(2)$. The two reflection actions can generate $W(B_4)$ inside an ambient $W(F_4)$. In `LocalAnalysis/StandardType/`, `GGSecFiveSpProofHalf` 16–25, 58–85, 118–124, 197–199 tests containment of **every** induced action on $B^*$ in the join of the two automizers before using the classical argument, for both data and compatibility. The other branch uses `GGHalfCore` 33–55, 73–96. If the coordinate identification is noninner, its parameter $m$ is forced to be $3$, giving the six-dimensional blocks.

`GGHalfE6CertDefs` 38–98, 119–133 specifies three frames, their overlaps, the covering of simple-root pairs and a derivation for each labelled root. `GGHalfE6GlueCheck` 1156–1163 and `GGHalfX0Check` 1451–1461 supply the frame and both signs of the additional centralizer test. The derivation rules are closure on at most $3\cdot30$ block-root pairs. The two sign tests use fixed matrices over $\mathbf F_2$. `GGHalfGraphAmalgam` 427–438, 472–511 extends the compatible rank-two maps to an injection. For the extension use [T28 R5](../T28/Root.md#L64) with finite target $G$ and auxiliary target $G\times E_6(2)$. `GGHalfGraphE6` 113–142 and `GGHalfGraphNbr` 158–210 place the marked blocks and every neighbour in the image. `GGHalfGraphData` 100–143 identifies the range with $G_0$. These are the inputs at `Yardstones/M3f9567aba59d/Reduction` 2197–2204, 2850.

## Case 28

For Aschbacher (4.9) write `T/` for `LocalAnalysis/EvenBN/Tits/`. By `T/Sec5Statement` 15–44 the failure amounts to $tv\notin t^G$. In that case `T/Thm49ECtx` 11–21 and `T/Thm49EMain` 13–18 retain the centralizer isomorphism and fusion test. `T/Thm49ESwap` 60–86, 177–189 gives a swap of $t,tz$ fixing $tz'$ on a commuting triple. Composing with the swap of $tz,tz'$ fixing $t$ gives a 3-cycle induced by $w$. Thus $w^3$ lies in the common centralizer and the cube of the corresponding action there is inner. This contradicts the exact obstruction `TOHat` in `T/Thm49EModel` 19–51, applied at `T/Thm49ETheta` 140–166, 261–295. The local hypotheses are supplied by `T/Thm49EHolds` 12–24 on permutations of 1755 points. Neither a three-involution generating set of $U_3(3)$ nor an exclusion of dimension seven over $\mathbf F_5$ is needed.

For this and Case 59 the two ordinary exclusions are paired at `Yardstones/M41b0c98b3153/MilestoneProof` 587–589 and `Reduction` 82–83. [T15 §§2, 8](../T15.md#L216) applies the fixed simple quotient bound to the original cyclic standard configuration. Thus only the resulting implication on bounded ambient tables transfers. This argument does not bound an arbitrary overgroup of the local geometry.

## Case 59

For Aschbacher (5.16) and (5.18), `T/S56V1` 37–39 gives only $z_0^2=z^s$, $s\in\mathbf F_2$. An important dependency is the independent proof that $s=0$ at `T/N/KappaThmC` 45–93. It already enters `T/N/KappaLemmaA` 24, 36 and `T/N/KappaAhatMain` 94.

Here is a short check of the crucial tensor entry. In `T/N/KappaLemmaAForm` 329–331, 404–406, 467–500 the corrected commutator is bilinear on the two four-dimensional coordinate spaces and satisfies
$$
 B(Aa,b)=A B(a,A^{\mathsf T}b),\qquad b\cdot B(a,b)=s(b\cdot a).
$$
For the third generator, `Certificates/Data/KappaLemmaA.lean` 20–26 gives rows $1111,0110,0011,0001$ after deleting the first row and column. Put $T_{ikl}=B(e_k,e_l)_i$ with indices starting at zero. Taking $(a,b,i)=(e_0,e_3,1),(e_3,e_3,2)$ gives $T_{203}=0$ and $T_{203}+T_{223}=T_{333}$. The dot product identity with $a=b=e_3$ gives $T_{333}=s$. In `T/N/KappaThmC` 54–91 the lift of $e_2$ belongs to $V\cap N\le P_0$ and the partner $v_7$ has coordinate $e_3$. Their dot product vanishes, so no lift correction remains. The bound $[P_0,F]\le U_{10}$ from `T/S56N4` 57–59 forces $T_{223}=0$ by `T/N/KappaThmC` 22–43. Hence $s=0$.

The assembled proof also derives the square via `T/N/StarKappa` 195–200. `T/N/KappaSplit` 14–31, `T/N/KappaD` 17–59 and `T/N/KappaAhatMain` 90–99 supply $x\in V\cap N$ with $\varepsilon(x)\notin U_{10}$ and $[x,v_7]\in U_{11}$ for either centralizer image. `T/S56StepKappa` 36–111 uses the two cosets of $U_{10}$ in $E\cap F$ to obtain $[V\cap N,F]\le U_{11}$. The separate conclusion $[P_{10},F]\le U_{11}$ at `T/N/P09K` 135–180 **uses** this restricted result. It supplies no premise for the earlier square calculation. See `T/N/Current` 34–41 and `T/N/Final` 32–41.

## Case 84

In `LocalAnalysis/OddStandard/SmallF3/Omega/` put $K=K_1\vee K_2$ and $P=K_3\vee K_4$, the conjugate pair from `Sec5Defs` 35–51, 70–80. Write $s=x^{-1}tx$ for the neighbour. For Aschbacher 5.13, `Sec5C3qMAMain` 35–56 first gives $[A\cap P,K]=1$ by the elementary abelian model. `Sec5CNAux` 60–138 uses $a\in A\cap P$ outside $\langle t,z\rangle$ and $az$ for the first comparisons. `Sec5CNCore` 49–69, 86–130 requires commutation with $K$ explicitly. The $\Omega^-_6(3)$ automorphism calculation `FXAut6Main` 77–135 either gives a centralizing action by $s$ or $sz$, excluded there, or gives a quasisimple layer containing $K$ before applying the component theorem.

`Sec5CNMain` 20–83 extends commutation to the elements of $P$ with fourth power one. For $s=t$ or $s=tz$ it uses the swap and the common centralizer directly. `Sec5L513` 25–80 then uses generation and transitivity in the central product to obtain normalization of $K$ and both equalities of 5.13. Only afterwards does `Sec5Final10` 55–56 deduce 5.14. The inputs at `LocalAnalysis/OddStandard/SmallF3/Wire/Top` 459–471 feed the small-field standard argument. [T14 §2.1](../T14.md#L22) uses the fixed quotient $\mathrm{PSU}_4(3)$ under the original cyclic hypotheses, preserving the cover in the ordinary argument.
