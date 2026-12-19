# Three repairs in the prime-three argument

The case numbers refer to Axiom Math, [Selected Departures from Published Arguments](https://cfsg.axiommath.ai/CFSG_errata.pdf), 28 October 2026, pp. 16–17, 43. They concern Aschbacher, *Finite groups of rank 3. II* (1983). Paths are relative to [CFSG/RankThree/PartTwo at a41915e0ff87cecea74bdae2913db9b498a39c90](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartTwo). Use the standing hypotheses and the negative catalogue branch of [the second outcome](../T23.md), on the original simple table $G$. The calculations cited below are finite group arguments of that revision.

## Case 14

In 11.6 (p. 94) put $W=N_G(A)$, $A\cap L=\langle d\rangle$ and $B=\langle c,d\rangle$. Control on a subgroup of $W$ does not forbid inversion on $A/B$. The assertion actually needed before transfer is $x^{-1}w^{-1}xw\in B$ for **every** $w\in W$, $x\in A$ (Sec11/Item116, 28–37, 289–308).

The context matters. Sec9/Notation 13–26 and Hyp91Small 14–25 retain $A\notin\mathcal T$ or $A\in\mathcal S$. In Sec9/Hyp91SmallBridge 46–73 the application to 11.34 on the order-27 group supplies the first disjunct explicitly. See Sec11/Item11CloseNarrow 161–180, 338–360 and Sec12/Item128Assembly 13–22 for the route to 12.8.

Sec11/Item116R2NoHoles 19–69 separates the diagonal-line case by Item116R2No, false_of_R2. Otherwise failure supplies a swap of the two lines in $B$ inverting $a$. Write $\theta$ for the soluble $3'$-core in $C_G(a)$. For $A\in\mathcal S$ an $A$-invariant Sylow 2-subgroup $S$ of $\theta$ has $[S,A]$ both a 2-group and odd, contrary to the local action (Item116R1S 20–66). For $A\notin\mathcal T$, Item116R1PCore 21–170 proves $O_2(\theta)\ne1$. If it were trivial, the two perfect lifts normalizing $S$ have commuting simple images modulo $\theta$ of orders divisible by five. The critical subgroup and fixed-space estimates (Item116R1StarSec 92–294, Item116R1StarMod 146–355) use the bound two on the $r$-ranks in centralizers of nontrivial 2-elements for $r>3$. Item116R1StarTwo 639–698 then gives two lifts in one 5-group whose actions on $S$ agree up to a power, impossible by Item116R1StarGrp, five_nc_lemma. All power choices reduce modulo the acting element order.

Finally Item116R1Assembly 26–57 and Item116Holes 67–80 use 2-balance at $c,cd,a$ in the surviving rows. Transport gives $d,cd^{-1}$ and the nontrivial commutator is supplied by Item116TwoStarKF, betaNontrivial_of_kf. This forces $A\in\mathcal T$. The two alternatives are bounded tests on the marked group, and the result restores the full action assertion precisely where transfer is used.

## Case 15

For the $2.A_7$ end of 13.5 (p. 107), centralizing an actor does not establish centralization of a component. In Sec13/K135SFGL12Final 24–42 and F135LastGlue 30–129 one uses $M=C_G(Y)$ and $R=O_{p'}(M)$, odd, with $p\ge7$. The pinned proof **excludes a three-cycle first**. In $M/R$ each component has order divisible by $p$. A central subgroup of order $p$ and elements of order $p$ in two components generate an elementary group of order $p^3$, since the component centres have order prime to $p$. A third component would supply a nontrivial Sylow 2-subgroup normalized by this group, violating the local bound (F135LastR3D1 54–79). Thus $cR$ normalizes the chosen component $J$ by K135SFGL12R3 115–123, 204–221.

Now the $p$-actor $E$ centralized by $c$ induces a group of order at least $p^3$ on $J$. The possibilities for $J/Z(J)$ are $\mathrm{He},\mathrm{ON}$ at seven and $J_4$ at eleven. The automorphism test in F135LastKDefs 21–33 and perfectness give $[J,cR]=1$. As $3$ may divide $|R|$, take an $E$-invariant Sylow 3-subgroup $S$ of $R\langle c\rangle$ containing $c$. F135LastSylow, exists_sigma and frattini_cover, followed by minimization among subgroup masks, give an $E$-normalized minimal perfect lift $K$ over $J$ in $N_M(S)$ (F135LastCore 65–119).

If $K$ acts nontrivially on $S\cap R$, take $Q=\Omega_1(C)$ for a critical subgroup of $S\cap R$. On $Q/\Phi(Q)$ no nonidentity 2-element lies in the kernel. The local 3-rank bound three limits each involution fixed space to dimension four, lifting through odd fibres. The lifted $2^6$ for $\mathrm{He},J_4$ forces dimension at least five for some involution and the $4^3:7$ for $\mathrm{ON}$ at least six (F135LastCritical 118–133, F135LastFixed 118–175, F135LastLemma5 60–96). These are finite binary character and ternary module calculations. Thus $[K,c]\le S\cap R$ is centralized by $K$ and perfectness gives $[K,c]=1$. Hence $K$ normalizes $P_0\unlhd C_M(c)$ containing $E$. The image of $K\cap P_0$ is a normal $p$-subgroup of $J$ containing the commutators with $E$, contradicting its action (F135LastCore 119–161, F135LastLemmaF 142–162). This supplies the alternating step of Sec13/Item135 45–53 via Item134Unconditional 50–63.

## Case 72

For 15.13 (pp. 119–120) the putative common normalized 2-subgroup in the $M_{12}$ case is unnecessary. Sec15/Sylow1513M12 125–163, 312–315 uses the 15.13 context and $w\in K\cap N_G(A)$, $w^3=1$, $|C_A(w)|=9$. It discards the extra normalizer condition in Item1513Res2ProofEven 25–31. The putative product with $M_{12}$ gives $a\notin K$ and $K/\theta(K)\simeq M_{12}$ for the soluble $3'$-core $\theta(K)$.

The calculation in Sylow1513M12 86–109 uses [RealThreeM12, lines 18–143](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/AGLEmbeddingD2/Wilson/MaximalityAmbient/RealThreeM12.lean). I checked the 27 entries independently as permutations. The two generator codes at 81–84 are read as twelve base-16 digits, low digit first, with products acting right to left. For the words $x,y$ of 18–23 put $z=xyx^{-1}y^{-1}$. The entries $x^iy^jz^k$ are distinct, and right multiplication by $x,y$ sends their triples modulo three to $(i+1,j,k-j),(i,j+1,k)$ respectively. This gives a Sylow subgroup since $|M_{12}|=95040$. Each word at index $9i+3j+k$ in 30–45 conjugates its entry to its inverse. Substituting the identity at index one leaves exactly 26 successes. Sylow conjugacy and conjugacy of complements in the preimage of the cyclic group of order three lift reality to elements of order three in $K$.

Set $B=A\cap L$. At 163–258 a nontrivial commutator gives $D=B\cap K\ne1$. Choose $1\ne z_0\in C_D(w)$. Then $C_A(w)=\langle z_0,c\rangle$ contains $a=yd$ with $y\in D$, $1\ne d\in\langle c\rangle$. Take $t\in K$ inverting $y$ and $j\in L\cap N_G(A)$ inverting $B$ by irreducibility. Since $t$ fixes $a$ and $j$ fixes $d$,

$$
 (tj)a(tj)^{-1}=t(y^{-2}a)t^{-1}=y^2a=d .
$$

Hence $tj$ carries $K$ to an actual component at $\langle c\rangle$ with order divisible by three. Uniqueness identifies it with $L$, so $L/\theta(L)$ would have type $M_{12}$, contrary to the 13.1 list (259–308). Both 13.5 and this exclusion feed Sec15/MathAsch1513Of316 122–140 and Gagen155R1L3Leaf 32–58 on the route to 17.30.

### Reproducing the permutation calculation

Run [inverter.py](inverter.py) from this directory with Python 3.8 or later and Git supporting `--no-lazy-fetch`. Replace `REPO` with the path to a local AxiomMath/CFSG working tree or bare repository containing the pinned commit and blobs.

```text
python -B inverter.py REPO
```

The observed output was

```text
Group order 95040, distinct Sylow entries 27, right actions 27 + 27
Inversions 27/27
Negative control 26/27, only index 1 fails
```

The program reads [the model generators, lines 16–23](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Sporadic/Mathieu/M12.lean#L16-L23) and the RealThreeM12 data at the immutable commit above. It checks the generator codes, counts the generated permutations by closure with a cap of 95,040, and verifies both right actions and every listed inversion. The control changes only an in-memory copy of the inverters. Git transport and lazy fetching are disabled. The calculation is limited to this permutation model and these fixed words. The lifting, component uniqueness and classification deductions use the arguments above.
