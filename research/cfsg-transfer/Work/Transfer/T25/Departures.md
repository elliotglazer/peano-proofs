# Four changes to the printed arguments

These are the applications of the corrections indexed in [Selected Departures](https://cfsg.axiommath.ai/CFSG_errata.pdf), cases 8, 13, 26 and 39. Paths below are relative to [CFSG at a41915e0ff87cecea74bdae2913db9b498a39c90](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG), with `.lean` omitted. We use the finite interpretation of [General](../../../Transfer/General.md) and [Induction](../../../Transfer/Induction.md).

## Case 8

**The odd factors in Aschbacher 10.4**

In `Quasithin/Background` use `Asc81cTenFour` 13–35. For the binary space $W$ and $G\le\operatorname{Aut}(W)$ retain **all** the conditions on the invariant family $\Omega$. In particular each $X\in\Omega$ is nontrivial, cyclic and odd, and acts regularly on the nonzero vectors of $[W,X]$. The stabilizer of $C_W(X)$ normalizes $X$, and $\dim [W,X]$ is less than the minimum codimension of an involution fixed space in $W$, using $\dim W$ when $G$ is odd. Put
$$
 L_X=X\vee\langle Y\in\Omega:[X,Y]\ne1\rangle
$$
where $X$ is always included. `Asc81cPfPair` 106–158 and `Asc81cPfTri2` 271 ff. show that a noncommuting pair generates a group of order 21, independent of the second member for fixed first member. Thus noncommutation gives $L_X=L_Y$. The pair induction fixes $W$, allows every subgroup of its permutation automorphism group and decreases the order of the pair join. Restriction cannot lower the involution bound (`Asc81cPfPair` 21–56).

List the distinct $L_X$ without repetitions. `Asc81cPfBasic` 223 ff. and `Asc81cPfMain` 62–186 give $[W,L_i]\le C_W(L_j)$ for $i\ne j$. Coprime splitting for $L_i$ gives zero intersection of its moved space with the sum of the others. An element common to $L_i$ and the join of the others fixes both summands of $W=C_W(L_i)\oplus[W,L_i]$, hence is trivial. This proves both independences in `Asc81cPfMain` 191 ff. directly. No restoration of an involution rank from a quotient occurs. `E6TwentyFourA` 208–235 uses the conjugacy orbit of the image of $X$ under the action of $M$, feeding `Yardstones/M64f425cd8476/Assembly` 434–440 in [T20](../T20.md). The other use is `LocalAnalysis/WeakClosure81/ElevenOne` 195–207 through `ElevenTenDecomp` 36–63, 275 ff. in [T26 §16](../T26.md).

### Reproducing the fixed computations

From the directory containing [columns.py](columns.py), run with Python 3.8 or later.

```sh
python -B columns.py
```

The script uses only the standard library and generates all inputs offline. It checks precisely the two pair and two triple enumeration statements of `Asc81cPfCheck` 11–94 and `Asc81cPfCheckT` 11–48, used at `Asc81cPfOrd3` 846, 859 and `Asc81cPfTri` 418, 422. The passage to the quotient of dimension three or four, choice of frame and interpretation of the witnesses remain mathematical arguments at those calls.

For $n=3,4$ encode vectors of $V=\mathbf F_2^n$ in bits and fix $x$ with columns $(2,3,4)$ or $(2,3,4,8)$. Enumerate all $2^{n^2}$ column arrays $t$. Filter by $t^3=1$ and $|C_V(t)|=2^{n-2}$. Use words in the two generators including the empty word. Each shortest word has shortest prefixes, so extending only newly attained values reproduces the full bounded searches.

* For pairs require $C_V(x)\cap C_V(t)=0$. Count the first success among commutation, an involution witness of length at most ten, a witness after changing generators with lengths at most four at each step, and in dimension three a closed list of 21 products reached in at most 25 rounds. The changed generators $a,b$ must cube to one and fix a common nonzero vector. For either generating pair $a,b$ the involution $u$ must give at least $n-2$ distinct nonzero vectors in $(C_V(a)\cap C_V(b))+(1+u)V$.
* Independently select noncommuting partners $t$ for which every word of length at most four has 21st power one. For every ordered pair $(a,b)$ of partners, count the first success among a nonzero common fixed vector of $x,a,b$, a violation of the power law by a word in two noncommuting conjugates of $x$, and $b$ represented by a word of length at most six in $(x,a)$. The conjugating words in $(x,a)$ and $(x,b)$ and the violating word all have length at most two.

In dimension three the two controls independently shorten the closure and membership searches. The script requires both changes to produce the indicated failures. The observed output was

```text
n=3, arrays 512, pair counts (0, 24, 0, 24)
Partners 24, ordered pairs 576, triple counts (0, 288, 288)
Control with four closure rounds, pair failures 24
Control with membership length four, triple failures 60
n=4, arrays 65536, pair counts (2, 366, 144, 0)
Partners 144, ordered pairs 20736, triple counts (6912, 13824, 0)
Arrays tested 66048, unmodified test failures 0
```

## Case 13

**Strong closure in the Baby Monster recognition argument**

Work in `Monster/B`. In `Recog/GenericStrongClosure` 115–226, let the elementary abelian group $V$ contain the nonempty distinguished set $D_0$. The block condition puts the transporters of any two commuting conjugates of members of $D_0$ in the same left coset of $N(V)$. Suppose $w=cvc^{-1}\in N(V)\setminus V$, $v\in V$. The fixed-point condition supplies $a\in D_0$ commuting with $w$. Any $b=cb_0c^{-1}$, $b_0\in D_0$, commutes with $w$ too. Write $r=ab$. If $4\mid |r|$, the two reflections $a,r^{|r|/4}a$ are conjugate to $a$ or $b$ according to the parity of the exponent of $r$ and generate a nonabelian dihedral 2-group, contrary to the requirement that any two conjugates of members of $D_0$ generating a 2-group commute. Otherwise choose $j$ with $2j-1$ divisible by the odd part of $|r|$. Then $r^j b r^{-j}=r^{2j-1}a$ commutes with $a$. The block condition gives $r^jc\in N(V)$. Since $r$ centralizes $w$, this forces $w=(r^jc)v(r^jc)^{-1}\in V$. This argument tests every $v$, and powers are taken modulo $|r|$.

For $2B$, `GSide/TwoBCentralizer` 366–485, 693–695 takes $V=Q/\langle z\rangle$ in the quotient of the centralizer. The fixed-point test includes lifts squaring to $z$, with commutation modulo $z$. For $2D$, `Recog/GenericBlocks` 103–171 uses a nonzero invariant binary subspace whose nonzero vectors are distinguished. An involution fixes some such vector by parity. `GSide/TwoDCentralizer` 62–88, 235–245 first obtains strong closure upstairs, then projects because the central kernel lies in the selected Sylow subgroup. Both uses of [Goldschmidt](../T05.md) therefore have an abelian strongly closed subgroup in the actual Sylow image. The resulting centralizer containments enter `GSide/RecognitionBT2` 166–177 and `GSide/RecognitionFinal` 181–207, with rank tests 2048 and 2168. This supplies the step used by [T28](../T28/Monster.md) at `Milestones/CL_LIT_Stroth_Leon_Sims_Baby_Monster_recognition` 36–45, where the starting involution has rank 1860.

## Case 26

**The relative Thompson center**

In `Adapters/QiuzhenLegacy/FeitThompson/Gorenstein/RelativeZJ` 80–126, 480–500, work in $H=K/O_{p'}(K)$, with $P$ the image of the specified $p$-group $U$ and $Z=Z(J(P))$. Besides constraint, the Sylow condition on $O_{p'p}(K)$ and relative stability, require a normal $A\le N_H(Z)$ and, for each normal $L\ge A$, either
$$
 P\cap L\in\operatorname{Syl}_p(L),\qquad O_p(H/L)\le PL/L,
$$
or $L N_H(Z)=H$. The induction in `Normality` 30–50, 231–262 is over the order of a nontrivial normal $p$-subgroup $B$ of $H$. For $L$ the normal core of $N_H(B\cap Z)$, the second alternative already implies normality of $B\cap Z$, so the Frattini steps in the remaining case have the full first alternative. All these tests use subgroups of one fixed quotient.

At `LocalAnalysis/ABGTheoremB/TheoremBStarQD` 116–135, `PropR2` 78–108, 117–236 uses $A$ the image of $O(K)$, the odd core. Here $O_{p'}(K)$ is odd by the defining family condition, so $H/A\simeq K/O(K)$. The covering calculation places $A$ in $N_H(Z)$ since the quotient embeds $U$ and carries its Thompson center onto $Z$. At equality $P\cap A$ is Sylow by the supplied intersection condition and $O_p(H/A)=1$ since $p$ is odd. For strict containment use `ClaimR23` 33–145, 163–254, 274–288 in $K/O(K)$. The nontrivial normal image is everything in the $A_7$ case. In the linear case a trivial image of $U$ has full normalizer. Otherwise the image hypothesis gives $|F|>3$, so the projective core is simple. Its centralizer is trivial, forcing the nontrivial normal image to contain that core. Translation matrices inject the field into that core, bounding its table size by $|K|$. Here the image of $U$ is the join of $O_p((\mathrm{PSL}_2(F)\vee\bar D)\cap C(\bar x))$ and a subgroup of the cyclic complement. The marked Sylow 2-group and complement normalize both, since they centralize $\bar x$ and each other and $\mathrm{PSL}_2(F)\vee\bar D$ is normal. Together with the projective core these generate the quotient. Pulling back gives the product with $N_K(O(K)U)$, and the normalizer covering inclusion at `PropR2` 104, 220–233 gives the required product with $N_H(Z)$. Thus this height-one proof uses no unrestricted relative theorem.

[T04 §2](../T04/RankTwo.md) uses [IV.22.1](../../../FinalRank/22-catalogue.tex#L13-L47) directly for the shape-specific conclusions. A separate call in `LocalAnalysis/GH72/RelativeZJ` 169–175, 266–308 also takes the image of the odd core. There strict containment gives the product with $P$ by the explicit minimality hypothesis, and $P\le N_H(Z)$.

## Case 39

**Hermitian links**

`ClassicalGroups/Unitary/Form` 13–17 requires a scalar $c$ with $\sigma c\ne c$. If the Hermitian form vanishes on the diagonal of a subspace, expansion on $u+v$ and $cu+v$ gives opposite mixed terms whose difference after scaling yields $(c-\sigma c)h(u,v)=0$, up to interchanging arguments. Hence every nonzero nondegenerate subspace contains a nonsingular line. Apply this also to orthogonal complements inside nondegenerate residues. In the quadratic field model the automorphism is $x\mapsto x^q$ on $q^2$ elements and the fixed-point polynomial has degree $q$. This is the hypothesis of `ClassicalInvolution/Phan/Geometry/Basic` 65–81 and the $q\ge5$ application at `ClassicalInvolution/Phan/Main` 13–29. The finite path argument in [T24 §4](../T24/Completion.md) retains that involution.

At field order four the separate D-type proof uses `ClassicalInvolution/Phan/PhanDn/QTwo/OmegaModels` 26–57. In `PhanDn/FlagResidueHres` 25–100 retain the omitted-shape condition. Its Hermitian calls use `Geometry/NondegConnected` 58 ff. for dimension at least four and `Geometry/NondegQTwoTriangulable` 14–24 for dimension at least five. The latter reduces to loops of lengths three to five by diameter two in the point graph. The smaller flag cases are supplied separately at `QTwo/OmegaModels` 30–38. For each fixed space enumerate subspaces and flags, and use positive collection for a finite list of reductions of the required loops. One may take the loops of a spanning tree with one extra edge, since all others split into these with backtracks. Multiplying their edge labels in the finite target gives the required path independence in `QTwo/ModelCompletion` 29–41, as in [T16](../T16/Words.md). This proves only the needed unitary application. No assertion about symmetric forms in characteristic two is required.
