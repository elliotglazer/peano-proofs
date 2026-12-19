# Normalizers, strict steps and finite targets in the two local reductions

Section 1 verifies the second confinement argument of *Excluding a unique maximal normalizer*. Section 2 treats the inductions in the proof of *The two possible actions* and the order-sixteen reduction. Sections 3 and 4 specialize the recognition calls of [T19](../T19.md) to finite tables in $I\Sigma_1$. Source references are at AxiomMath/CFSG `a41915e0ff87cecea74bdae2913db9b498a39c90` under CFSG, with B and R denoting Quasithin/Background and Quasithin/Recognition.

## 1. Reusing the original maximum

Write $b=\max_{g\notin M}|M\cap M^g|_2$. The initial witness has order strictly greater than $b$, so the final maximizing $S$ does too. In particular the following test works with a **different** subgroup $S_1\le T$ of the same order. If $C_T(S_1)\le S_1$ and $S_1\le D\nleq M$ for a full two-local $D$, then $S_1$ is Sylow in $D$. Indeed any two-group $S_1\le Y\le M$ has $N_G(Y)\le M$, since an outside normalizer element would give an intersection of two-part at least $|S_1|$. Also $O_2(M)\le T$. Both confinement conditions hold, so they pass to a Sylow overgroup in $D$ by normalizer growth. The original maximum bounds its order by $|S|$.

In [Double](../../../B6/Double.md#L39) 39–60 take $B_*=\langle z_1\rangle$. In [Blocks](../../../B6/Blocks.md#L84) 84–127 take the first summand's commutator labels or the first pair in the deleted case. With the adjusted $x$ of those calculations,
\[
 S_0=N_S(B_*),\quad [S:S_0]=2,\quad x^2\in S_0,\quad S_1=S_0\langle x\rangle .
\]
Here $U,B_*\le S_1$ and $C_T(S_1)\le N_T(U)\cap N_T(B_*)=S_0$. Use the normalizer conclusion for the $J$-normal $U$ in this equality. The test just proved applies to $D=N_G(B_*)$, which contains the escaping second factor or the indicated $A_4$. This supplies $Q=O_2(D)\le S_1$ and $[Q:Q\cap S_0]\le2$ without assuming $B_*\lhd J$.

## 2. Two strict steps

* In [Empty-planes](../../../HighRank/quasithin/Empty-planes.md#L94) (449), when $C$ is a nontrivial odd $p$-group with central $p$-torsion $D$, the new central torsion in $C/D$ has order at most $|D|$. Indeed $xD\mapsto x^p$ on cosets killed by $p$ is well defined into $D$ and injective by [Lemma 2](../../../B6/B6.md#L72). This is a set injection. Conjugations and automorphisms fixing $D$ pointwise therefore fix every such coset. The induction keeps the rank bound on a strictly smaller table, even at the next quotient. The kernel fixing $D$ and $C/D$ pointwise embeds by displacements in $D^C$. At the full normalizer of the product of the fours this bounds the action on the original Sylow three-group, even when its elementary quotient has rank three.
* In [Solvable local actions](../../Empty/empty.tex#L2532) 2532–2586 and [Moving](../../T18/Moving.md#L51) 51–60, 107–115, write $X$ for the elementary group on which $A$ acts. Since $C_T(X)\le Q$, the cost $a+b$ is exactly $\log_2|A:C_A(X)|$. For $[v,A,A]\ne0=[v,A,A,A]$ the replacement $A_1=C_A([v,A])$ is proper and contains $C_A(X)$. Thus recomputing both costs decreases their sum by **exactly** $\log_2|A:A_1|$. The linear displacement modulo $C_X(A)$ embeds $A/A_1$ in $C_X(A_1)/C_X(A)$, so fixed codimension decreases at least as much. If $A_1$ acts trivially this is an isomorphism by $d_X(A)\le a+b$. But the displacement vectors and $C_X(A)$ are killed by all double differences, contrary to the choice of $v$. This justifies minimizing among subgroups acting nontrivially in both applications.

## 3. A bounded selection in C.1.18

In *Uniform local arguments* one can dispense with simultaneous existential selection for this call. Put $b=|\operatorname{Baum}(P)|$. **Restrict** the seeds of B/C118Class 13–66 to groups $D$ of characteristic two. With $Q=O_2(D)$ we have
\[
 |D|=|C_D(Q)|\,|D/C_D(Q)|\le b\,b!,\qquad
 |k|^2\le|\Omega_1 Z(Q)|\le b.
\]
The first bound uses conjugation on $Q$, the second the seed surjection. List those tables, fields and maps and maximize the score just on this list.

For every later admissible injection into an arbitrary finite $\Omega$, B/C1GNDefs 37–52 requires characteristic two of $H$ itself. B/C118BridgeTwo 43–45, 115–124 and B/C118Main 138–159 produce a seed on **$H$**, so it is among the bounded choices after relabelling. If the list is empty the universal test is vacuous. Otherwise B/C118Class 162–163 takes only the comparison of the two scores. B/C118Main 206–221 can therefore use this restricted maximum. The composite of the new Sylow map with $H\hookrightarrow\Omega$ is the given injection. A normal second image in $H$ gives $H\le N_\Omega(\iota(C_2))$, while the central first image stays in $Z(H)$. Intersect the first subgroup with $Z(P)$ as at lines 240–244. No bound on $\Omega$ or on unrestricted seeds is needed.

## 4. One marked map for the two Janko endgame calls

In [M2](../T19/Models.md#L17) the count-two deduction uses R/J2RecGlobal 119 **before** it knows that the seven elements generate $G$, and again at 237–238. An unmarked isomorphism alone would not transport the word tests at 119. The following finite specialization avoids both the arbitrary-group version and its diagonal product.

Use precisely the seven-letter presentation of Timmesfeld/Moufang/LinePres 40–69 with the final product relation. In Timmesfeld/Moufang/J2 30–80 the ordinary upper bound is $1080\cdot560=604800$. Lines 175–185, 239–290 give the surjection to the simple seed with matching lower bound. In particular this **specific** assignment gives an isomorphism. Its seven matrices agree entrywise with R/J2RecEndgame 31–41 by Timmesfeld/Moufang/J2 104–111. For the natural-number indexing in the word tests, both lists extend by identity from index seven onward (R/J2RecEndgame 40–41, 183–188). By [F1–F3](../../../HighRank/transfer/Fixed.md#L49) take fixed representatives of length at most 604799 in this seed and derivations for their signed transitions in this presentation. This uses the seven letters independently of the final catalogue certificate.

The relations of R/J2RecEndgameProof 21–31 give a satisfying assignment $(d,c,x_0,\ldots,x_4)$ with $d=z$ in the finite input and $dc\ne1$. Evaluate the representatives at this tuple. Each transition path preserves evaluation, so induction on the second representative proves multiplicativity. The image contains the seven elements by the transitions from the identity and lies in their closure by construction. Simplicity and $dc\ne1$ give injectivity. Hence the same map carries all equalities and nonidentity tests of R/J2RecWords 18–38, 44–79 into that closure, giving the words at R/J2RecGlobal 119. Only after lines 184–236 prove the closure is $G$ do we invert the map and use the seed identification with the native table. This uses the cited ordinary fixed-presentation proof, without a variable word-problem test or a new numerical replay.
