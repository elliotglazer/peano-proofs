# Eight group-theoretic premises suffice for the arithmetic implication

[The specification](eight.mm0) and [the proof](eight.mmb) end in `eightInputs`. Both MM0 checkers accepted the 138-theorem file against the [original 67 primitive rules](Foundation.md). The last theorem has **eight mathematical premises and five syntax premises**. Its conclusion is byte-for-byte the same formula as the final conclusion of the [earlier conditional reduction](Schedule.md).
$$
 \forall n\,\forall b\,\forall c\ \bigl(\mathrm{In}(n,b,c)\ \to\
 \exists z\,(\mathrm{Out}_0(n,b,c,z)\lor P(n,b,c,z))\bigr).
$$
`In` and `Out₀` are the actual expanded arithmetic tests. $P$ is a bounded formula parameter for the other tags, with any additional trace data to be included in the witness. Four local predicates are also parameters in this file. The eight implications have **not** been proved in MM0. This inference is conditional and does not claim classification.

## What the induction supplies

Every passing input encodes a simple group table with identity 0. For a current table $G$, the literal hypothesis $K$ is the following.

For every passing, noncommutative table $Y$ for which a proper subgroup of $G$ maps onto $Y$ by a surjective homomorphism, there is a passing table of the same order having exactly the same products on all labels as $Y$, together with an accepted answer for that copy.

[images.py](images.py) spells out a positive-stride subgroup mask with identity, closure under products, inverses and an omitted label. A second positive-stride list is total on members, hits every image label and preserves products. These data name the quotient by the kernel without computing fresh coset labels. For an actual quotient one supplies its projection. The [rank equivalence](Input.md) addresses the passage from a simple operation to a passing representation.

The conclusion inside $K$ is existential over re-encodings. The identity of operations is checked for every triple of labels in both directions. The argument makes no supposition that an arbitrary $P$ ignores the rank code. A branch that needs to move an accepted witness to a prescribed raw code must prove that transport for its chosen verifier. At the root the answer is for the **original** triple, including its original stride.

## The eight implications

Take a passing nonabelian input with $K$. Let $E$ mean even order, $S$ the existence of a strongly embedded subgroup, and $H$ a 2-rank of at least three. The tests for these three conditions are expanded in [eight.py](eight.py).

* Evenness is divisibility of $n$ by 2.
* The test for $S$ is a proper subgroup containing an involution such that every element conjugating one of its involutions into the subgroup is itself a member. This is the involution form of the finite-group definition.
* The test for $H$ is three strictly ordered, pairwise commuting involutions with the product of the first two different from the third. They generate an elementary abelian subgroup of order eight. Conversely any three independent involutions in an elementary abelian subgroup may be placed in increasing order.

The remaining parameters are $M$ for component type, $T$ for characteristic two type, $L$ for $e(G)\le2$ and $D$ for $e(G)=3$, in [v2 §§5–6](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex). Write $R=E\land\neg S\land H$ and $J=R\land\neg M\land T$. Every row also assumes the standing input conditions and $K$. An answer always means the common existential consequent above.

| Branch | Further assumptions | Required conclusion |
| --- | --- | --- |
| B1 | None | $E$ |
| B2 | $E\land S$ | An answer |
| B3 | $E\land\neg S\land\neg H$ | An answer |
| B4 | $R\land\neg M$ | $T$ |
| B5 | $R\land M$ | An answer |
| B6 | $J\land L$ | An answer |
| B7 | $J\land\neg L\land D$ | An answer |
| B8 | $J\land\neg L\land\neg D$ | An answer |

This is a refinement for proving exhaustiveness. Earlier successes can be removed from later cases and $K$ is supplied throughout. There is a direct split on strong embedding, so no commuting-graph equivalence is needed at this step. B4 asks for the resulting type implication. A proof by odd cores would still have to justify the transfer to that conclusion. The other five premises check boundedness of the stored output formula and four capture-free renamings of its order, code, stride and result.

## Why neither of the two archive premises is needed here

The [v2 §6 proof](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex) obtains a small set of sections by pulling back quotient maps. The current formal proof uses the larger all-tables enumeration mentioned there. It trades the small search bound for an elementary arithmetic construction. The [executable section implementation](../Sections.md) retains the more economical enumeration.

1. **One range.** Take $N=n+b+c$ for the root. [ranges.py](ranges.py) chooses $D_0>N$ divisible by every positive integer at most $2N^2$. Choose $W+1>D_0$ divisible by all positive integers at most $1+2N^2D_0$. These common multiples exist by existential induction.
2. **An exact representative.** For any passing table of order $m\le N$, [smallcode.py](smallcode.py) writes every original in-range read from the two squares into a new list of stride $D_0$. Out-of-range values may use dummy entries. Every required rank is preserved. Reducing the dividend modulo $W+1$ preserves all those reads by the divisibility condition. The result has dividend at most $W$, passes the original guard and agrees on every product. The unused rank row needs no input restriction.
3. **A strict ordering.** In [addresses.py](addresses.py), the address of $(m,d,e)$ is $(W+1)^2m+(W+1)d+e$. For $m\le N$ and $d,e\le W$ it determines the whole triple. Every smaller order has a strictly smaller address.
4. **Half size.** For a surjection from a proper subgroup onto $m$ labels, choose one preimage per label. Also use a translate by an outside element. The two sets are disjoint, and equality within one translate cancels. The [verified numerical injection bound](halfsize.py) gives $m+m\le n$. This proves the needed size part of the section argument for the quotient itself.
5. **Collection and lookup.** [flat.py](flat.py) uses the [prefix proof](Assembly.md). At every earlier address an invalid slot is harmless. A valid slot has an answer below a shared bound. [earlier.py](earlier.py) recovers the exact selected triple by uniqueness of the address. [proper_prior.py](proper_prior.py) puts the preceding results together to derive $K$. Only four syntactic substitutions are required for `properSectionsFromPrefix`.
6. **Root.** [The last step](root_eight.py) selects the original triple at its own address, discharges the range parameters and closes the three input variables. The abelian case uses [the checked tag-0 proof](README.md).

## Reproduction and independent tests

~~~sh
python -B eight_boundary.py
python -B eight_samples.py
python -B replay_eight.py --ccheck /path/to/mm0-c --js /path/to/mm0/mm0-js/src --mutations
~~~

The [inventory](eight_inventory.json) shows 129 earlier theorems and 66 primitives in the last theorem's dependency closure. It binds each declaration to its text, proof block, parameters and immediate prerequisites. The [recorded replay](replay_eight.txt) includes 542,185 proof instructions in the JavaScript verifier and 159 rejected changes. [Local](Local.md) specializes the four remaining group tests.

[The independent reader](eight_boundary.py) reconstructs every premise and compares the final formula directly to `conditionalRoot`. Each of the eight branches individually blocks at least one of the 128 Boolean assignments with a failed nonabelian conclusion. [The sample tests](eight_samples.py) exercise 15 groups, 83 subgroups, 126 proper images and 274 corrupted records. They also test 2,024 address positions and 16 re-encodings. For the larger numerical examples the samples use the product of the actual moduli. The theorem uses the stated, generally much larger sufficient multiple.
