# Arithmetic hypotheses for the eight cases

[local.mm0](local.mm0) and [local.mmb](local.mmb) give the conditional theorem `localInputs`. Its conclusion and its five syntax premises agree exactly with [eightInputs](Eight.md). The other eight premises now use arithmetic for **all** their local group tests. The only formula parameters left are the nonzero-tag output condition $P$ and four renamings of it. Proving the eight implications and finishing the catalogue still require separate work.

[local_group.py](local_group.py) substitutes the tests inside each inference of the case analysis, then applies the previously proved induction over tables. The external checkers see the expanded deductions. No definition, new predicate symbol or classification axiom is added to the [67 primitive rules](Foundation.md). The tests can quantify over arbitrary numbers coding subgroups and auxiliary lists. These quantifiers occur in the branch premises. They do not enter the induction matrix or the bounded answer test.

## Reading the four tests

All subgroups in [local_tests.py](local_tests.py) are masks with positive stride. Membership means a remainder of 1. Each subgroup contains 0 and is closed under products and inverses. Two different masks can denote the same subgroup. All comparisons use inclusion of memberships. For a subgroup $U$, the test for $g$ to normalize it is $gU g^{-1}\subseteq U$. Since conjugation is injective and $U$ finite, this implies equality.

**Component type.** Choose an involution $t$, its full centralizer $A$, and $B=O_{2'}(A)$. The condition on $B$ is normality in $A$, absence of involutions and containment of every normal subgroup of $A$ without involutions. In a finite group, pairing elements with their inverses identifies absence of involutions with odd order.

Seek $B\le C\le A$ and $B\le D\trianglelefteq C$ such that

* $C$ is subnormal in $A$,
* there is no proper normal subgroup $F$ of $C$ containing $B$ for which $C/F$ is abelian,
* $D/B=Z(C/B)$ and $C/D$ is nonabelian simple.

The second test says $C/B$ is perfect, since the derived subgroup gives the smallest kernel of an abelian quotient. Two elements commute modulo $B$ just when $xy=w(yx)$ for some $w\in B$. Thus all calculations take place in the supplied table. The preimage correspondence for subgroups gives exactly a subnormal quasisimple subgroup of $A/B$.

For the first test the formula requires that for every $C<H\le A$ there exists $C\le F\trianglelefteq H$ with $F<H$. To see necessity, intersect a subnormal chain with $H$ and take the last strict step. Conversely, start at $A$ and descend through the supplied proper normal subgroups until reaching $C$. This is a finite argument about the interpretation of the formula.

**Characteristic two type.** For every nontrivial 2-subgroup $A$, take $B=N_G(A)$ and require a largest normal 2-subgroup $C$ of $B$ with $C_B(C)\le C$. The cardinality test is a renaming of the graph in [maskCountTotal](Data.md). For positive size $k$ it requires every divisor of $k$ greater than 1 to be even. The size 1 passes.

**The two thresholds for $e(G)$.** For $r=3,4$ the test seeks a nontrivial 2-subgroup $A$, an odd prime $p\le n$ and an abelian subgroup $B$ normalizing $A$, of exponent dividing $p$ and size at least $p^r$. Each power calculation records the identity at step zero, a right multiplication at every step, and the identity at step $p$. Such a $B$ is an elementary abelian $p$-group of rank at least $r$. The low case denies the first test. The middle case affirms the first and denies the second.

## What was checked

The [inventory](local_inventory.json) includes 138 theorems. The final deduction uses 129 earlier theorems and 66 primitives. The [recorded replay](replay_local.txt) includes 545,631 proof instructions in the JavaScript checker, acceptance of the specification and proof by the C checker and 165 rejected changes.

[local_boundary.py](local_boundary.py) reads the specification independently of the proof producer. It matches the previous eight-premise statement, isolates the four replacements and checks every free variable. It recognizes exact arithmetic patterns, including the counting graph taken from [data.mm0](data.mm0). [local_samples.py](local_samples.py) checks the subgroup guards and interprets the resulting formulas over enumerated subgroup lattices. It compares all four answers to the independent calculations in [route.py](../route.py).

The 24 example tables have 1,115 subgroups in total. They include $\mathrm{SL}_2(5)\times C_3$ with a nontrivial odd core in the relevant centralizer and $C_2\times C_3^r$ for $1\le r\le4$. Both truth values occur for every test. These are checks of the interpretation on examples. The characterization of the group predicates above remains a paper argument.

~~~sh
python -B local_boundary.py
python -B local_samples.py
python -B replay_local.py --ccheck /path/to/mm0-c --js /path/to/mm0/mm0-js/src --mutations
~~~
