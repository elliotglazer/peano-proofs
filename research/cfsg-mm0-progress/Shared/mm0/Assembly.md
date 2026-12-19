# Conditional classification in a sorted list of sections

[The specification](assembly.mm0) appends three theorems to the exact 90-theorem [abelian file](abelian.mm0). Its [proof](assembly.mmb) uses the same [67 primitive rules](Foundation.md). There is no axiom for a group, a branch result, or a list of witnesses. The main rule `classifiedSlots` has **15 premises**. Five are syntactic and ten are mathematical. The eight nonabelian obligations are among those ten. The arithmetic translations of the proper-section and slot interfaces still have to be supplied.

## Using a common bound

Follow the sorted variant of [§6](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex). For a fixed root $X$, order pairs $(U,V)$ with $V\triangleleft U\le X$ by increasing quotient order, breaking ties deterministically. A position is a natural number. Make slots vacuously successful for invalid roots, nonsimple quotients and positions beyond the list. Let $Q(t,w)$ be the bounded check that a witness record $w$ settles slot $t$. For a real slot its record can include the arithmetic evaluation trace and any needed data from the construction of the section. No recursive call to classification belongs inside that check.

Use
$$
 F(i)=\exists d\,\forall t<i\,\exists w<d\ Q(t,w).
$$
The important point is the **single bound** $d$. The induction matrix after the leading existential is bounded, even when no prior bound on the size of a successful classification certificate is known.

[The prefix proof](prefix.py) takes `bd` evidence for the matrix $Q$, four `sf` judgements checking the required variable renamings, and a proof of $F(j)\to\exists w\,Q(j,w)$ at a fresh $j$. From these `boundedPrefixes` proves $\forall i\, F(i)$. At 0 take $d=0$. If the next witness is $y$ and the previous bound $r$, take $r+S(y)$. It is at least $r$ and strictly exceeds $y$. A position below $S(j)$ is either strictly below $j$ or equal to $j$. Equality transfer uses the two checked instances of the bounded witness formula. This discharges the induction step. `allSlots` specializes to $j$ and applies the given implication to derive $\forall j\,\exists w\,Q(j,w)$.

The bound need not be an actual code for the whole list. If a consumer requests that list, one may select the least accepted record below the bound and encode the resulting finite vector. This is a separate construction. Pointwise availability is enough for this scheduling theorem.

## The grouped implication

[The assembly builder](assembly.py) uses the literal formulas $A=\mathrm{In}(n,b,c)$ and $B=\mathrm{Commutative}(T_{n,b,c})$. Put
$$
 G=\mathrm{selected}(j,n,b,c)\land A,\qquad
 C=\left(\exists z\,\mathrm{Out}_0(n,b,c,z)\right)\lor \mathrm{otherAnswer}.
$$
The parameter `otherAnswer` is intended to mean that a witness of tag 1, 2 or 3 exists. This expression remains schematic. The left side is fully expanded and is the consequent of `abelianTagZero`.

Here are the ten theorem obligations after the formation and renaming premises. All statements are for arbitrary parameters satisfying the MM0 dependency conditions. Write $K$ for the proper-section condition, $E$ for even order, $P$ for preconnectedness of the commuting graph on involutions, $L$ for $r_2\le2$, $M$ for component type and $T$ for characteristic two type. Use $D=G\land\neg B\land K$, $H=D\land E\land P\land\neg L$, and $R=H\land\neg M\land T$.

| Premise | Sufficient antecedent | Required consequence |
|---|---|---|
| Proper sections | $F(j)\land G$ | $K$ |
| B1 | $D$ | $E$ |
| B2 | $D\land E\land\neg P$ | $C$ |
| B3 | $D\land E\land P\land L$ | $C$ |
| B4 | $H\land\neg M$ | $T$ |
| B5 | $H\land M$ | $C$ |
| B6 | $R\land(e\le2)$ | $C$ |
| B7 | $R\land\neg(e\le2)\land(e=3)$ | $C$ |
| B8 | $R\land\neg(e\le2)\land\neg(e=3)$ | $C$ |
| Current slot | $\forall n,b,c\, (G\to C)$ | $\exists w\, Q(j,w)$ |

The rank arguments in the last three rows are the two formula parameters `atMostTwo` and `exactlyThree`. Here $e$ is the maximum **odd** prime rank in a 2-local. The interpretations still have to be fixed when applying the rule. Every nonabelian row is used only on the indicated narrower domain. For example, evenness is available before using preconnectedness, so on paper Cauchy's theorem supplies a vertex and preconnectedness implies connectedness.

From $F(j)$ take a marked passing table. If $B$, apply the proved tag-0 theorem and introduce the left disjunct. Otherwise first add $K$, then $E$, then split on $P,L,M$ as needed. Only the component-free case uses B4. Split on the two even-rank tests there. Generalize over $n,b,c$ and apply the slot obligation to get a witness at $j$. The prefix theorem now supplies $F(j)$ for arbitrary $j$. Reuse the grouped implication, this time with the bound established, to conclude
$$
 \forall j\,\forall n\,\forall b\,\forall c\, (G\to C).
$$

The resulting inference contains both the literal input and the actual abelian proof. It is conditional. The specialization at the root still requires proving that the correct input is selected there, or transporting the witness from its chosen reindexing.

## Why the proper-section premise is plausible

Take $Y=U/V$ in slot $j$ and $D_0\triangleleft B_0<Y$. Pull both subgroups back under $U\to Y$, obtaining $Z\triangleleft W<U$. Then $W/Z\to B_0/D_0$ given by $wZ\mapsto(wV)D_0$ is well defined, surjective and has trivial kernel. Its domain has order at most $|Y|/2$, so the pair occurs strictly earlier. If $B_0/D_0$ is nonabelian simple, take its earlier record below the common bound and transport the witness along this isomorphism. For a presentation certificate transport the generator images, permute the words by their element labels and permute the transition paths by the corresponding pair labels. The signed moves are unchanged. All the tests are finite. This is the mathematical argument to be translated, with quotient and catalogue arithmetic included.

## Replay

Run these from the directory of this file. The second command also checks the [pinned TypeScript sources](verify.mjs) and exercises the C checker on the eight negative cases. See the [checker instructions](README.md) and [recorded output](replay_assembly.txt).

~~~sh
python -B replay_assembly.py
python -B replay_assembly.py --ccheck /path/to/mm0-c --js /path/to/mm0/mm0-js/src --mutations
~~~
