# Why the arithmetic conclusions descend to PA

This note supplies a common justification for the last inference in the proof drafts. It uses only finitary proof rules in the metatheory. **AC-1** concerns derivability. **AC-2** explains the simpler translation available when a manuscript constructs a fixed list of arithmetic tables. Neither result verifies that a particular manuscript stays within that boundary.

## AC-1. Arithmetic conservativity

Use classical two-sorted $\mathsf{ACA}_0$. The number language is the language of Peano arithmetic, with primitive recursive notation expanded by definitions as necessary. Set variables denote sets of numbers. The only new atomic formula required is membership. Set equality abbreviates agreement on all numbers. Comprehension permits number quantifiers and free number and set parameters, with the new set absent from the defining formula. Use induction for sets, or equivalently induction for arithmetic formulas with free set parameters. Induction with bound set quantifiers is outside this convention.

**Claim.** If $\mathsf{ACA}_0$ derives a sentence $\sigma$ in the original number language, PA derives $\sigma$. A universal closure over numbers is allowed. No numerical parameter is fixed when passing from one theory to the other.

### Proof by syntactic forcing

Expand the language of PA by a countable supply of fresh number constants without axioms about them. Write $\vdash_c$ for ordinary derivability from PA in this language. In any finite derivation its finitely many new constants may be replaced by distinct fresh variables after renaming bound variables. Thus a derivation of an original sentence in this language gives a PA derivation. In particular, a constant absent from the other assumptions can serve as a generalization parameter.

A condition $p$ is a closed number formula in this expanded language. Put $q\le p$ if $\vdash_c q\to p$. There is no consistency restriction. Number names are closed terms, including the fresh constants. Set names are number formulas $B(v)$ with at most the displayed variable free, allowing any of these constants. A membership atom with these names translates to $B(t)$. Use capture-free substitution throughout.

Take $\bot,\land,\to,\forall$ as logical primitives, with negation defined by implication into $\bot$, and $\exists z\,F$ by $\neg\forall z\,\neg F$. These suffice in classical natural deduction. Assign names to every free variable. Define $p\Vdash F$ by ordinary external recursion on the formula.

* For an atom or $\bot$, require $\vdash_c p\to F^*$, where $F^*$ is the translated number formula. Use $0=1$ for $\bot$.
* A conjunction requires both conjuncts at $p$.
* For $A\to B$, require that every $q\le p$ forcing $A$ forces $B$.
* A universal quantifier requires the instance at $p$ for **every** name of the indicated sort. Names may use constants absent from $p$.

Strengthening a condition preserves forcing, by induction on formulas and transitivity of $\le$. The same induction shows that $p\Vdash\bot$ implies $p\Vdash F$ for every $F$. Instantiating a variable in the syntax agrees with assigning the corresponding name, first for terms and membership by substitution, then for the logical clauses by renaming bound variables.

Classical reductio holds at each condition. To see this, prove by induction on $F$ that $p\Vdash\neg\neg F$ implies $p\Vdash F$. For an atom take $q=p\land\neg F^*$. Every extension of $q$ forcing the atom forces $\bot$. Thus $q\Vdash\neg F$, whence $q\Vdash\bot$ and $\vdash_c p\to F^*$. This includes $\bot$. For a conjunction, a condition forcing the negation of either conjunct forces the negation of the conjunction. Hence each conjunct is forced doubly negated, and the induction hypothesis applies. The same argument works for each instance of a universal quantifier. For $F=A\to B$ let $q\le p$ force $A$. Any $r\le q$ forcing $\neg B$ forces $\neg(A\to B)$, since $A$ persists. Thus $r$ forces $\bot$. So $q$ forces $\neg\neg B$ and therefore $B$, as required.

Every derivation from forced premises now preserves forcing. Conjunction and universal elimination use the defining clauses, as does implication elimination at $q=p$. For implication introduction carry the undischarged premises to any stronger condition forcing the temporarily assumed antecedent. For universal introduction vary the name of the eigenvariable, which is absent from the undischarged premises. The contradiction and classical rules were just checked. Equality axioms for numbers, functions and number predicates translate to the ordinary ones. Congruence for membership in a named set follows by substituting equals in its defining number formula. Congruence for compound formulas follows by the usual induction through the logical connectives and quantifiers. If set equality is written explicitly, agreement on all membership atoms gives the same induction.

For every formula $F$ with no bound set variables, substituting the assigned names gives a number formula $F^*$, and
$$
 p\Vdash F\quad\Longleftrightarrow\quad \vdash_c p\to F^* .
$$
The atomic and conjunction steps follow from the definitions. In the forward implication step test $A\to B$ at $q=p\land A^*$. In the reverse step compose implications at each $q\le p$. For a number universal, use a fresh constant absent from $p$ and the other names to generalize in the forward direction. The reverse direction is instantiation.

It follows that the arithmetic axioms and each induction instance are forced with all assignments, since after substitution the induction instance is an instance in PA with number parameters. For comprehension, fix names for the parameters of $\theta(v)$ and use $\theta^*(v)$ itself as the set name. The universal equivalence in the comprehension axiom is forced at every condition, by the displayed equivalence. This witness forces the existential in the defined classical sense, since any extension forcing the negation of every instance forces $\bot$.

Apply preservation of forcing at $p=(0=0)$ to the given proof. The displayed equivalence gives $\vdash_c \sigma$, hence a PA derivation by the fresh-variable argument. The reasoning concerns the particular finite proof in the metatheory. It asserts neither a truth predicate inside PA nor a proof in PA of its own soundness.

## AC-2. Eliminating a fixed list of tables

Suppose the auxiliary objects are tables $D_1,\ldots,D_h$ for a **fixed** natural number $h$, each defined by a number formula using ordinary parameters and membership in earlier tables. Suppose all inductions and all other quantifiers after these definitions are numerical. Substitute the definitions in reverse order. The resulting single formula for each induction is still a number formula with number parameters, so PA induction applies. In particular, a machine run relative to a previously defined table is described by a number coding a finite trace with the indicated membership or nonmembership test for each oracle answer. Totality is an assertion about existence of halting traces on every input. No table of all total machines is required.

Here are elementary coding details for this use of PA. Pair numbers by $(a+b)^2+a$, whose successive blocks are disjoint. For entries $a_0,\ldots,a_{t-1}$ choose $b$ larger than every entry and divisible by $1,\ldots,t$. The moduli $1+(i+1)b$ for $i<t$ are pairwise coprime. A common divisor of two is prime to $b$, divides their index difference and hence divides $b$. Store the length, $b$ and a simultaneous residue with these entries. For two coprime moduli the Euclidean algorithm gives an integer linear combination equal to 1 by back substitution. Multiplying its two terms by the desired residues in the opposite order and adding gives the combined residue. Iterate on the number of moduli, keeping the product as new modulus. Existing sequences can be extended by reading their residues and recomputing with a larger common multiple. The latter exists by multiplying a candidate by the next positive index at each step of induction, keeping it larger than the known bound. This proves the finite sequence extension used for primitive recursion. Induction on input length appends a uniquely determined next value to a trace of earlier values, and comparison by induction gives uniqueness. Finite choices with an arithmetic existence proof at every index of a bounded interval can likewise be collected by induction on its length.

A table may include entries at arbitrarily large numerical indices. For instance, a fixed predicate can handle words of all lengths or all finite products of previously available operators if the product algorithm has been justified uniformly. Allowing a separate jump for each letter of an unbounded input word would not be licensed by this argument. Claims about such uniformity need their own application checks. In particular see [the polynomial recurrence inventory](sz.md).

## Evidence and scope

The source for AC-1 and AC-2 is the proof in this file. The argument uses the rules and axiom schemes specified above. It takes no results about completeness, cut elimination, relative consistency or reverse mathematics as black boxes. In particular AC-1 applies only after the argument has been shown to use the indicated theory and its conclusion has been expressed in the first-order language. It gives no new numerical rate and no machine-checked derivation.
