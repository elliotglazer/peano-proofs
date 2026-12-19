# Arithmetic and computation traces

[The text specification](data.mm0) and [its binary proof](data.mmb) extend the [abelian library](README.md) with the numerical operations of [v2 §§2 and 30](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex). This package has 243 theorems in total, including the earlier 90. Of these, 238 have no premises. The other five accept only syntactic judgements of boundedness and substitution. All use the same [67 primitive rules](Foundation.md).

## Results

* [Pairing and division](pairing.py) proves that $(x+y)^2+x$ is injective on ordered pairs. For any dividend and any successor modulus it proves there is a bounded read, including at modulus 1. `cellUnique` gives uniqueness.
* [Arbitrary append](append.py) starts from any old code and any new value. It returns a positive stride, a final cell holding that value and matching reads at all earlier indices. There is no input cap on the new entry. Internally it re-encodes a finite relation under a new stride, bounding every old value by the old dividend.
* [Bounded selection](selection.py) applies to a bounded binary formula on a finite rectangle. When every row has a permitted column the theorem supplies one permitted entry per row in a single remainder array. [The mask specialization](mask_selection.py) encodes every bounded unary predicate by testing whether the corresponding remainder is 1.
* [The program register](programs.json) includes 29 fixed functions. It contains the pair projections with default zero on a malformed code, remainder reading, predecessor, recursive addition, multiplication using that addition, exponentiation, factorial and mask counting. `numFirstField` and `numSecondField` prove the projection equations on all pair codes.
* [Cardinality](cardinality.py) proves `countComparison`, `countStrict` and `countBound`. For two masks on $[n]$ with counts $x,y$, inclusion in that order gives $x\le y\le n$. Equality implies reverse inclusion. A proper subset has strictly smaller count. [The general counting construction](bounded_count.py) proves existence of an exact count $k\le n$ for an arbitrary bounded predicate and equality between any two such counts. The two encodings may have different strides, remainders outside membership and computation witnesses.

## Meaning of the compiler output

For each fixed program $F$, [prgraph.py](prgraph.py) builds a bounded graph $D_F(\vec x,y,w)$. Here $w$ is a numerical upper bound on the local witnesses needed to verify a computation. This choice permits different witnesses for the same value. Every witness inside the matrix is explicitly bounded. All subroutine calls expand in the arithmetic language. Define
$$
 V_F(\vec x,y)\equiv\exists w\,D_F(\vec x,y,w).
$$
For each entry of the register the generated MM0 text contains `FTotal`, proving $\exists y\,V_F(\vec x,y)$, and `FUnique`, proving that two such outputs agree. The arguments $\vec x$ are arbitrary numerical parameters. [prproof.py](prproof.py) also generates `FSound` and `FComplete` for elementary functions and composition. In composition the right hand side is a chain of existentially witnessed evaluations of the component functions, followed by the outer function. A sum of the intermediate values and trace bounds suffices for the new bound.

For a recursion $R$ from $F,G$, [prsteps.py](prsteps.py) generates both directions of each equation
$$
\begin{aligned}
V_R(\vec x,0,y)&\iff V_F(\vec x,y),\\
V_R(\vec x,k+1,y)&\iff
 \exists v\,(V_R(\vec x,k,v)\land V_G(\vec x,k,v,y)).
\end{aligned}
$$
The matrix supplies a list of values with indices 0 through $k$. The initial call and each transition must have their own bounded evidence. The step proof copies all prior rows, appends the new value and increases the bound to cover the larger code. Existential induction proves totality. [prunique.py](prunique.py) uses bounded induction on the common row index with two traces already supplied. Functionality of the base and step calls gives equality of every pair of corresponding reads.

The extra elementary operations in [prnative.py](prnative.py) have separate proofs. For instance, `countRule` increments the accumulator precisely at cells with remainder 1. `maskCount` is the ordinary recursion from zero using this operation. Its comparison proof works on the actual supplied traces.

This is a compiler for fixed definitions. It makes no assertion of an arithmetic evaluator for all primitive recursive programs. Full expansion and the current emitter's limit of 55 bound numerical variables per theorem restrict the examples that fit in one compilation. An oversized input can fail generation. Every resulting binary still needs checking against its text. A unified verifier for the four classification tags is a separate goal.

## Reproduction

Run with assertions enabled. Use the [same verifier builds](README.md) as for the abelian proof.

~~~sh
python -B data_boundary.py
python -B replay_data.py
python -B replay_data.py --ccheck /path/to/mm0-c --js /path/to/mm0/mm0-js/src --mutations
~~~

[The audit](data_index.py) compares the proof references decoded from MMB with the generator's dependency graph. [The inventory](data_inventory.json) gives typed declarations, hashes, positions, generator origins and immediate dependencies. Its summary traces `countStrict`. The same inventory covers every other declaration. The binary has 744,341 proof instructions.

[The independent parser](data_boundary.py) checks the totality, uniqueness and defining equations of all 29 functions against the register, including expansion of every subroutine. It checks the append, pair, mask and count statements separately. It accepts 870 supplied paths and detects 870 changed answers, 590 out-of-range witness entries and 571 insufficient outer bounds. These sample checks exercise specific supplied paths. The universal result is carried by the formal derivations.

[The replay record](replay_data.txt) shows both verifiers accepting the library and the C verifier rejecting 260 changes. Those include removing the proof of each of the 243 theorems separately and changing 17 statements.

### Custom definitions

Supply a topologically ordered JSON list using the five fields in [programs.json](programs.json). A projection's `slot` is zero-based. Use $-1$ elsewhere. For `comp`, `parts` lists the outer function first and then one inner function per outer argument. For `rec`, `parts` gives the base and step, with the recursion variable last. For arity $r$, the base takes $r-1$ arguments and the step takes $r+1$, ending in the previous index and previous value. The following command creates a new directory.

~~~sh
python -B data.py --programs custom.json --out compiled
/path/to/mm0-c compiled/trace.mmb < compiled/trace.mm0
~~~

The custom mode emits the arithmetic library and the selected functions. The fixed counting corollaries and schematic selection proofs are added only in the reference package.
