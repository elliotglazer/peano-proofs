# A finite certificate for the fixed-instance steps

This gives a direct check on the metamathematics of [Closed computations and bounded recognition](../transfer.tex) and the final induction. Write $I=I\Sigma_1$. The ordinary recognition results below enter as mathematical assertions about their specified finite instances. No assertion about which sentences another proof system derives is used.

## A single closed calculation per bounded implication

Fix standard numerals $B,s$ and fixed primitive recursive tests $P(i),R(i,j,w),Q(i,v)$. Include in $i$ all marks relevant to the conclusion. Assume the ordinary assertion

$$
\forall i<B\quad [P(i)\land \neg\exists j<s\,\exists w\,R(i,j,w)
                    \ \Longrightarrow\ \exists v\,Q(i,v)].
$$

Define the primitive recursive Boolean $T(i,h)$ by decoding $h$ as either a tagged $(j,w)$ with $j<s$ passing $R$ or a tagged $v$ passing $Q$. Reject malformed codes. Define

$$
  V(a)=\prod_{i<B} [\,\neg P(i)\ \lor\ \exists h\le a\ T(i,h)\,].
$$

Here brackets denote a Boolean value. A scalar certificate for this application is any standard $a$ with $V(a)=1$. Its existence follows from the ordinary assertion. At each passing $i$ there is a successful tag, so the maximum of the least successful codes, together with zero, suffices. Equivalently enumerate $a=0,1,\ldots$ until the single test succeeds. This search needs no decision of the unbounded negative premises. Even a proof by contradiction of the ordinary assertion suffices. There is no uniform search over varying theorems.

In $I$, for arbitrary $a$, the implication from $V(a)=1$ to the displayed formula follows by taking the first success at each passing index and eliminating the $R$ tag under the negative hypothesis. For the chosen standard numeral the antecedent has a closed proof by evaluating its Boolean trace. More explicitly, from a successful trace construct the proof by writing its numeral equalities for the fixed initial, composition and recursion clauses and then applying the implication. This shows exactly where ordinary existence is used and why no reflection rule is required. In particular the inference does **not** accept as input just a code of a derivation of the ordinary assertion in a stronger theory. It would also fail for an arbitrary positive unbounded existential hypothesis on the left, as in [Bounded §1](../T10/Bounded.md).

If the original code is unbounded, prove in $I$ that its hypotheses give a passing $i<B$ and transport either tag back by the recorded maps. In a negative selector with several possible labels, each excluded label and all its identifying data form one possible first tag. A passing test on a different label cannot substitute for that exclusion.

## Removing every word path from the finite input tests

Let $N_i$ be the twenty-six fixed tables of [The twenty-six sporadic presentations](../T29/section.tex). With those tables fixed, let $F(d)$ be the primitive recursive test that $d$ lists one valid signed certificate on each $N_i$ in position $i$. The ordinary isomorphisms give $F(d)=1$ for some standard numeral. One can enumerate **whole** lists $d$ until success, since equality modulo a signed presentation means a finite path of the specified moves and there are finitely many required pairs. This works also for the parity construction at position 25. Its first factor gives the table for the derived subgroup, and the generators attached to the signed certificate are those of position 25. No word problem on input presentations is needed.

Let $D_0(X)$ test the first three tags by their bounded searches or the existence of a multiplication-preserving bijection from $X$ to any $N_i$. The latter search has only the possible permutations of $|X|$ letters per matching table. Thus $D_0$ has **no parameter for presentation derivations**. For every $d$ with $F(d)=1$, the two path evaluations of [One parameter for all groups](../transfer.tex) prove in $I$ that, for every group table $X$,

$$
 D_0(X)=1\ \longleftrightarrow\ C(X),\qquad
 D_0(X)=1\ \Longrightarrow\ \operatorname{Hit}(X,W_d(X)).
$$

Here $W_d$ uses that full list for the signed transitions. These implications are uniform in $d$. Consequently all bounded recognition hypotheses may use $D_0$ with the bare tables inside $P$, while one fixed closed calculation of $F$ suffices for conversion to actual paths. A proper-section hypothesis uses this test on each nonabelian simple section, with graphs retained when needed. The ordinary theorem must hold for every such passing record. Specified model hypotheses use their own label tests.

For example, in [Fixed standard quotients](../T16/section.tex) the positive centre disjunction in [HigherRank/Leaves, 27–43](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/OddStandard/HigherRank/Leaves.lean#L27-L43) contains no explicit admissibility conjunct on its linear and unitary alternatives. This is harmless since [LieModel.admissible](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Blueprint/Catalog.lean#L137-L157) supplies it even there. At $m=|L/Z(L)|$ the bounds of [Parameters and sections](section.tex) give $2n\le1+\max(4,2m)$ and $p^r\le\max(9,m)$ on those alternatives. Test the centre and multiplier condition in $P$. The exclusions of a line and a Ree quotient at [Definitions, 28–30](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/M0362f3a873a3/Definitions.lean#L28-L30) also inherit admissibility. Alternatively they are possible $R$ tags, with the original model retained. A new choice of final index on $G$ is unnecessary for these tests.

## A parameter-free induction predicate

For $k>0$ write $X_{k,u}$ for the array on $[k]$ decoded from $u<k^{k^2}$, taking the single array at $k=1$. Test simplicity including the group laws, nontriviality and identity at zero. Use the primitive recursive Boolean

$$
 A(t)=\prod_{1\le k\le t}\prod_{u<k^{k^2}}
 [\,\neg\mathrm{Simple}(X_{k,u})\ \lor\ D_0(X_{k,u})=1\,].
$$

The induction formula is “there exists a trace of $A(t)$ with result one”. Its only constants are fixed in the program. Start with the empty product. From $A(t)=1$ all earlier simple tables have their answers simultaneously by $W_d$, using the same $F(d)=1$ outside the induction formula. For a simple table of order $t+1$ apply the appropriate implication to get $C(X)$, hence $D_0(X)=1$. This proves the next product is one by the primitive recursive product test. Even if the argument on this table used $\neg C(X)$ for a contradiction, only the Boolean result enters $A$. This is the predicate instance of [Assembly/Reduction, 81–98](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/Reduction.lean#L81-L98) used by [Statement, 3709–3722](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Statement.lean#L3709-L3722). No induction over catalogue predicates or hypotheses of recognition is required.

For [Part II, The target in two languages](../../../../../releases/cfsg-v2.0.0/cfsg.tex#L575-L598), at input $(n,b,c)$ compute zero on failure of the bounded input test. Otherwise apply $W_d$ to the first $n^2$ cells. Pack its answer **and the computation of the specified Hit verifier on those cells** as $z$. Totality of this extra trace uses the fixed program lemma of Part II. The induction trace for $A$ is not itself an output certificate. This gives the actual bounded output relation on the original code.
