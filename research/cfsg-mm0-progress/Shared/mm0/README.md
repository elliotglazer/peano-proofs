# Arithmetic proofs for the classification project

Start with [the eight-premise reduction](Eight.md) and [the expanded local tests](Local.md) for the current conditional root. The proof of the abelian case below has no theorem premises.

| Package | Result | Verification |
| --- | --- | --- |
| [Input](Input.md) | Normal masks and existence of an equivalent ranked table | [Replay](replay_reverse.txt) |
| [Abelian](#an-mm0-proof-for-the-abelian-branch) | Tag 0 for an arbitrary commutative passing input | [Replay](replay.txt) |
| [Data](Data.md) | Numerical graph compiler, bounded selection and counting | [Replay](replay_data.txt) |
| [Collection](Collection.md) | One bound and a list for all positive existential queries | [Schema](replay_collection.txt) and [original rules with one hypothesis](replay_collection_legacy.txt) |
| [Assembly](Assembly.md) | Prefix bounds for previous answers | [Replay](replay_assembly.txt) |
| [Schedule](Schedule.md) | Conditional root on a supplied section archive | [Replay](replay_schedule.txt) |
| [Eight](Eight.md) | Bounded enumeration of representatives proves the induction step for proper sections | [Replay](replay_eight.txt) |
| [Local](Local.md) | The same reduction with all local subgroup tests expanded | [Replay](replay_local.txt) |
| [Alternating](Alternate.md) | Tag 1 traced inside the conditional root | [Inventory](alternate_inventory.json) |
| [Signed words](WordSums.md) | 124 integer identities and the induced cyclic congruences | [Replay](replay_words.txt) |

Each binary is self-contained. The files share many proofs, so their theorem counts overlap. Only the collection package offers the alternative [induction schema](Collection.md). All other packages retain the [original rule inventory](Foundation.md).

## An MM0 proof for the abelian branch

The [conditional root theorem](Schedule.md) uses this entire file, the [prefix argument](Assembly.md) and a concrete numerical section list. See its [dependency inventory](inventory.json) for individual statements and immediate dependencies. The following guide covers the standalone abelian proof.

**Scope.** The theorem `abelianTagZero` in [abelian.mm0](abelian.mm0) has zero theorem premises. It says
$$
\mathrm{In}(n,b,c)\ \wedge\ \mathrm{Commutative}(T)
    \ \Longrightarrow\ \exists w\ \mathrm{Out}_0(n,b,c,w).
$$
The input is the literal [v2 rank formula](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0/proof/front.py). The output is a bounded specialization of §3 of the [manuscript](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex). It uses the actual pair encoding and list representation. `tagZeroBounded` derives syntactic boundedness.

The [binary proof](abelian.mmb) checks against the [text specification](abelian.mm0). Its 90 theorems include the three results of the original rank file. There are 67 primitive rules, including formation and substitution judgements. Every additional order law, polynomial identity, list principle and group-theoretic claim used in this implication is proved. The induction rule requires an explicit syntactic proof that its formula is existential over a bounded matrix.

This handles the tag-0 case of A2 and the abelian implication with that specific consequent. A3 still requires a shared definition of Out for all four tags. The [arithmetic library and compiler](Data.md) provide the numerical traces and counting theorems of M1. Full catalogue verification, section transport and the nonabelian classification proof remain open.

The [input equivalence proof](Input.md) extends this same base in a second direction. It proves that a nontrivial group table has a ranked copy with exactly the same operation if and only if it has no proper nontrivial normal mask.

## Reading the statement

The numerical labels range from $0$ through $n-1$ and label 0 denotes the identity. The code $b$ uses moduli $1+(k+1)c$. Write $R_a(h)$ for the numerical remainder in slot $n^2+na+h$. Only $a>0$ is used. Each read in the theorem explicitly supplies the remainder bound and a quotient at most $b$.

For $P(x,y)=(x+y)^2+x$ the answer is
$$
 w=P(0,P(n,P(n,P(B,C)))) .
$$
Thus the family tag is 0, the parameter is $n$ and the variable list is $(n,B,C)$. Both $B,C$ are quantified below $w+1$, and $C>0$. The grouping is exactly $(0,n,(n,B,C))$ with right-nested pairs. The output rechecks totality, identity, inverses and associativity. The prime test excludes $1<d<n$ with $n=ud$ and $u\le n$. For each $x<n$, the list read $L(x)$ exists below $n$, is injective, and attains every element of $[n]$. For $xy=h$ and the three corresponding reads $i,j,t$, the formula tests
$$
 i+j=t\quad\lor\quad i+j=n+t.
$$
Because $i,j,t<n$, this is addition modulo $n$. Thus the output is a witness of the tag-0 clause of Hit. The arithmetic test uses bounded reads directly, so no general-purpose trace interpreter is needed for this clause. If a version of Out additionally requests a run of a fixed primitive recursive verifier, append the accepting evaluation trace by §2 of the manuscript. That final compiler step for a future unified verifier is a paper observation.

## Why the supplied labels work

Take $R=R_1$ and $F(x)=x\cdot 1$, where 1 here is the **label one**, distinct from the identity. The proof does not construct an independent power list.

1. `leftCancel` uses the given inverse and associativity cells. In the rank clause $gd=ag$, commutativity and cancellation give $d=a$. Thus every nonzero $h$ has a predecessor $x$ with $F(x)=h$ and $R(x)<R(h)$. All ranks exist below $n$, and rank zero occurs only at 0.
2. `crossing` proves by bounded induction on $k$ that at most one starting label $x$ has $R(x)<k\le R(F(x))$. For a crossing at $k+1$ with $R(x)<k$, reuse the same edge at $k$. If $R(x)=k>0$, use the predecessor edge ending at $x$. Two old edges agree by induction. Two new edges have the same predecessor and hence the same endpoint. An old and a new edge would have to end both at rank $k$ and above it. The first threshold is handled by rank zero.
3. Equal positive ranks force the two incoming edges to start at the same label, hence their targets agree. `betaPigeonhole` now supplies surjectivity. If an increasing edge skipped an intermediate rank, the incoming edge at that intermediate rank would contradict crossing uniqueness. Hence every edge ending off zero increments the rank exactly. An edge ending at zero must start at rank $n-1$, or a successor rank would force another endpoint for the same starting label.
4. `rankProduct` inducts on a bound for the second factor's rank. Write that factor as $v\cdot 1$. Associativity gives $x(v\cdot1)=(xv)\cdot1$. The two increment laws and the previous sum check imply the next sum check. A double wrap is excluded by $i+j<2n$.
5. `divisorRow` assumes $d\mid n$, $d>0$ and a nonzero label $a$ of first-row rank $d$. It inducts on a bound for the **different** row $R_a(h)$. Starting at zero, each predecessor step adds $d$ modulo $n$, so $d\mid R(h)$. If $1<d<n$ and $d\mid n$, surjectivity provides both $a$ and a target of rank 1. Thus $d\mid1$, impossible. `primeOrder` expresses this in the stated prime test.
6. `betaWindow` copies the rank window to a list starting at index 0. `transportVector` transfers totality, injectivity, surjectivity and multiplication. `pairBounds` proves that the two list parameters fit under the numerical answer bound.

## Arithmetic proof boundary

[foundation.mm0](foundation.mm0) is the literal fixed prefix of the checked file. Its [rule guide](Foundation.md) explains the first-order interpretation. The numerical axioms are recursion on the right for addition and multiplication, successor injectivity, disjointness of zero and successor, and the two directions of the definition of strict order by a positive difference.

[base_arithmetic.py](base_arithmetic.py) and [ordering.py](ordering.py) derive 38 previously imported arithmetic facts and three auxiliary lemmas. [link.py](link.py) checks exact agreement of the target judgements, inserts derivations ahead of their uses, and reallocates fresh variables. The resulting single proof has no external theorem imports. Only the linked output is meant for verification. Intermediate Python builders use temporary declarations.

### Verified list construction

The two numerical lemmas are theorems in the same specification. Each uses the restricted induction rule with a separate formation proof. Here is the construction behind them.

* [arithmetic.py](arithmetic.py) proves existence of a step $c$ exceeding a prescribed size and divisible by $1,\ldots,n$. At the next stage multiply the old witness by the successor index. It implements guarded existential induction using the same induction rule throughout. With a false guard the proof supplies zero witnesses.
* [crt.py](crt.py) proves that every earlier modulus $P=1+(j+1)c$ is a unit modulo a later one $M=1+(i+1)c$, $j<i<n$. Write $c=(i-j)e$, $l=(i+1)^2e$, $p=P-1$, $t=M-1$. Then $tl=pl+t^2$. The identity
  $$
  P(tl+2M)=1+M(p(l+2)+M)
  $$
  gives a positive inverse certificate directly. Multiply these certificates by induction to find $W,u,v$ with every earlier modulus dividing $W$ and $Wu=1+Mv$. [polynomial.py](polynomial.py) constructs equality derivations. Its normalizer is outside the trusted checker.
* [vectors.py](vectors.py) writes $r<c$ into position $i$. For current code $B$ let $x=r+B(M-1)$. The new code $B+Wux$ equals $r+M(B+vx)$, and the difference from the old code is divisible by every earlier modulus. Induction therefore encodes a choice from any of the specific bounded, total relations used here. The generator expands the relation each time. The theorem `betaWindow` copies a total window with values below $n$ to a new list beginning at index zero. Uniqueness of remainders gives the two directions of the read equivalence.
* [pigeon.py](pigeon.py) contracts a hypothetical injection on $m+1$ positions with an omitted value $d$. Replace any occurrence of $m$ by $d$. The new values are below $m$, even when $d=m$ since that value was omitted. No collision is introduced. Re-encode the new relation and delete the last position. Its value becomes an omitted value for the first $m$ positions.
* [density.py](density.py) iterates contraction with the existential invariant that there is a counterexample of size $t$ with $i+t=n$ when $i\le n$. A missing value at size zero is impossible. This proves `betaPigeonhole` for the total bounded window. In particular the induction never quantifies universally over all possible array codes.

The dependency report records every theorem and primitive rule used by the final implication. Neither list theorem is trusted by declaration.

## Files and verification

The [replay log](replay.txt) records both content hashes, the transitive dependencies, 737 input and 736 output comparisons, the two verification runs and all 97 negative cases. Removing any of the 90 theorem proofs failed verification. The additional tests in [kernel_test.py](kernel_test.py) compare the fixed primitive text and check attempts to misuse induction.

The files [emit.py](emit.py), [pilot.py](pilot.py), [front.py](front.py), and [rank.py](rank.py) are unchanged from the [v2 source](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/research/cfsg-mm0/proof). [deduce.py](deduce.py) and [cyclic_proof.py](cyclic_proof.py) construct the extension. [boundary.py](boundary.py) independently parses the theorem text, checks the packing syntax, and compares its interpretation against [the Python implementation](../cyclic.py). That sampling is a specification check, separate from proof verification.

Run from this directory with ordinary CPython 3.12, assertions enabled. The first command needs only the standard library. The second requires a built C checker and the indicated TypeScript directory at [digama0/mm0 d2ba6e7d](https://github.com/digama0/mm0/tree/d2ba6e7d019bdd6134dd89b477becb7fc6e71e43), with Node 24 available. The script never downloads dependencies.

~~~sh
python -B replay.py
python -B replay.py --ccheck /path/to/mm0-c --js /path/to/mm0/mm0-js/src --mutations
python -B kernel_test.py --ccheck /path/to/mm0-c
~~~

On the verification host, Zig 0.13.0 built the C checker in Windows mode with a wrapper that includes the Windows header before renaming a conflicting global. The seven upstream C files are unchanged. To reproduce on a comparable Windows installation, place the following wrapper beside the pinned main.c and run the command below. On POSIX use the upstream build instructions.

~~~c
#include <io.h>
#define eof mm0_end_of_input
#include "main.c"
~~~

~~~sh
zig cc -O2 -Wno-format -DWIN32 -o mm0-c.exe win.c
~~~

The C checker reads the text and binary together. The JavaScript checker reads the binary only. [verify.mjs](verify.mjs) verifies the Git blob hashes of its eight TypeScript sources before loading them. Both checkers use the same MM0 format. Neither checks the mathematical interpretation of the axioms.
