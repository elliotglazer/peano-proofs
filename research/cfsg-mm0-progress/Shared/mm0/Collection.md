# Finite existential searches in arithmetic

Suppose $R(i,w)$ is bounded, $N$ is fixed for a calculation and the question at position $i<N$ is $\exists w\,R(i,w)$. Even if some questions have no witness, a **single numerical bound** suffices for every positive answer. This is the last of the three arithmetic uses of induction in [v2 §2](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex).

The following three MM0 theorems have identical conclusions in two packages. All terms in the checked files are expanded.

1. `finiteCollection` proves
   $$
   \exists s\,\forall i<N\,((\exists w\,R(i,w))\to\exists w<s\,R(i,w)).
   $$
2. `finiteAnswers` supplies such an $s$ and a mask $M$ with positive stride, satisfying $M(i)\leftrightarrow\exists w\,R(i,w)$ for all $i<N$. As in [the rank proof](Input.md), membership means that the remainder is 1.
3. `finiteWitnesses` supplies a mask $M$ with this exact meaning and a second list, both with positive strides. There is a common width $d$ such that at each $i<N$ the second list has an entry $w<d$ satisfying $M(i)\to R(i,w)$. Negative positions may have dummy entries. The two reads use distinct quotient variables.

The result is existential. It supplies no algorithm guaranteed to find the final stage of a finite family of otherwise unrestricted searches.

## Two explicitly different proof bases

| Package | Primitive specification | Premises of each of the three theorems |
| --- | --- | --- |
| [collection.mm0](collection.mm0) and [collection.mmb](collection.mmb) | [IΣ₁ schema](foundation_i.mm0) | One boundedness judgement and four checked substitutions |
| [conditional.mm0](conditional.mm0) and [conditional.mmb](conditional.mmb) | [Original inference](foundation.mm0) | The same five syntax checks and one explicitly written induction instance |

Each base has 67 primitive rules. [induction_test.py](induction_test.py) compares the bytes, requiring **exactly one replacement**. Each base rejects the other. All earlier proofs retain the [original foundation](Foundation.md).

Write $[P]_u$ for $\forall i(i=u\to P(i))$ with $i$ absent from $u$. The original rule accepts a syntactic proof that $P$ is $\Sigma_1$ and two theorems, $[P]_0$ and $[P]_j\to[P]_{Sj}$. It concludes $\forall i\,P(i)$. In the maximum proof the step is obtained under a fixed assumption independent of the index. Inserting an arbitrary assumption inside the predicate would lose the syntax check.

[The alternate declaration](induction_formula.py) requires the same formation proof and concludes the following formula.
$$
 \big([P]_0\land \forall j\,([P]_j\to[P]_{Sj})\big)\to \forall i\,P(i).
$$
The binder $j$ is fresh for $P$. For every well-formed instance, equality identifies $[P]_u$ with the capture-free substitution $P(u)$. Thus this formula follows from the ordinary $I\Sigma_1$ axiom for **the checked $P$ itself**. The extra universal wrapper is used only to express substitution. This justification of the primitive is a mathematical interpretation, outside MM0. The original inference is then rederived as the MM0 theorem `induct` with exactly its previous type. This does not assert that the two proof systems prove all the same formulas.

The alternate prefix SHA-256 is `fc51f019ee64556f97f3f53d9ef64defb871e92fc4df2f240040a3cc79d1ca0e`. [The short tests](induction_test.py) accept a bounded and an existential instance. They reject coincident index and step variables, a free step variable in the induction predicate and a forged formation proof for an unbounded universal matrix.

## Construction

[maximum.py](maximum.py) considers scores $a\le N$ attained with evidence $h$ satisfying a bounded formula $D(a,h)$. Suppose some score is attained and there is no greatest one. The induction predicate at $j$ is
$$
 \exists a\,\exists h\,\big(D(a,h)\land a\le N\land j\le a\big).
$$
The first score suffices at zero. Each attained score has a strictly larger competitor, so the predicate advances. At $N+1$ it is impossible. The original package prints exactly the induction instance after expanding $D$ in this argument.

[stages.py](stages.py) takes the score at stage $t$ to be the number of $i<N$ admitting a witness below $t$. The evidence $h$ bounds the stage, both fields of a numerical mask and the trace of the [verified counting program](Data.md). The score is bounded even though $h$ need not be. Stage zero gives the first score.

[collection.py](collection.py) starts with a stage $t$ attaining a maximum. Given any witness $w$, the stage $t+w+1$ sees it and retains all previous successes. Its count is at least the previous count by inclusion and at most that count by maximality. Equality forces inclusion in reverse by `countComparison`. The original stage therefore also has a witness for the question. [finite_answers.py](finite_answers.py) encodes the now bounded test in a mask and uses bounded selection to collect one actual witness at each positive index.

## Audit and replay

Run with CPython 3.12, assertions enabled and the [reference checkers](README.md). Omitting the checker arguments rebuilds the files and checks the inventory and independent formulas only.

~~~sh
python -B induction_test.py --ccheck /path/to/mm0-c
python -B replay_collection.py --ccheck /path/to/mm0-c --js /path/to/mm0/mm0-js/src --mutations
python -B replay_collection.py --legacy --ccheck /path/to/mm0-c --js /path/to/mm0/mm0-js/src --mutations
~~~

The [schema inventory](collection_inventory.json) has 132 theorems and the [conditional inventory](conditional_inventory.json) has 130. Both include earlier numerical lemmas. Their theorem counts overlap and should not be added. [collection_boundary.py](collection_boundary.py) reconstructs the last three conclusions and, independently, the precise induction instance of the original package from the register. It checks 781 small families, including empty intervals and negative positions, and rejects 2,336 changes to the masks, witness lists or widths.

The [schema replay](replay_collection.txt) rejected 143 changes. The [conditional replay](replay_collection_legacy.txt) rejected 141.
