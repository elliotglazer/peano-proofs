# A certificate from a finite presentation bound alone

The full mask used in [the conclusion](../transfer.tex) can be fixed **before** identifying the tables with the native carriers. For this part of the proof it suffices that the literal groups $P_i$ are finite in ordinary mathematics. Neither their orders nor simplicity need be built into the certificate generator. This separates the positive assertion needed for the parameter $b$ from the stronger comparison in [s29:models](section.tex).

## Constructing the three lists

Use [Part II, the transition test](../../../../../releases/cfsg-v2.0.0/cfsg.tex#L496-L576). Let $d$ be the number of generators. Call letters $2j$ positive and $2j+1$ negative. Use two integers $0\le k<R$.

1. On all signed strings of length at most $R$, join two strings for a single allowed move in context. Compute connected components by finite search, saving paths. There are $V_R=\sum_{j=0}^R(2d)^j$ vertices. A path witnessing connectivity needs at most $V_R-1$ moves.
2. Restrict the resulting partition to **positive** strings of length at most $k+1$. Keep just the classes meeting this list. Name the states by their shortest positive representatives $u_x$, breaking ties lexicographically. Require every representative to have length at most $k$. Order the states by these names, with the empty word at the identity state $o$ numbered zero.
3. For each positive letter $a$ let $x\cdot a$ be the state containing $u_xa$. Require each of these maps to be a permutation. Use the inverse permutation for $a^{-1}$. Read letters from left to right. Require each listed relator to fix **every** state and require $o\cdot u_x=x$ for every $x$.

These tests involve only bounded lists and primitive recursion given $k,R$. In particular there is no requirement that equivalence among arbitrary boundary words be stable under multiplying by letters.

**Soundness.** The permutation checks give a right action of the presentation on the states. Let $\alpha(x)$ be the class of $u_x$ in the group and let $\beta(g)=o\cdot g$. For positive $a$ the saved path gives $\alpha(x\cdot a)=\alpha(x)a$. Bijectivity gives this equation for the negative letter as well. Induction on a signed word gives $\alpha\beta=1$ as maps, and the representative checks give $\beta\alpha=1$. Consequently the table
$$
 x*y=x\cdot u_y
$$
is the group table, with the indicated order of factors. Assign generator $j$ to $o\cdot (2j)$. Its right multiplication is precisely the tested permutation.

For a positive transition $u_xa\equiv u_y$, use a saved path in the graph, or the one-word path for identical endpoints. For the reverse transition start at $u_y a^{-1}$, run that path backwards with $a^{-1}$ appended to every string, and delete the final inverse pair from $u_xaa^{-1}$. This takes at most $V_R$ moves of width at most $R+1$. Sort the paths by state and signed letter as required. The graph uses only the actual listed strings, their inverses and the two orientations of each inverse pair. Even the abbreviated relators used in some coset proofs need no special moves here.

In fact if there are $n$ states, at most $(d-1)n+1$ positive paths require a nonempty sequence of moves. The positive representatives form a prefix tree. Any shorter or equally short lexicographically earlier substitute for a prefix would give an earlier word for the same element, hence in the same state by injectivity of $\alpha$ since the new word still has length at most $k$. The $n-1$ tree edges therefore have literally identical endpoints.

**Existence.** Suppose $P$ is finite of order $n$. Take $k=n-1$. Inverses of generators are positive powers, and the shortest positive path to each element is simple. Among the finitely many positive strings of length at most $k+1$, every pair equal in $P$ is connected by a finite sequence of the literal moves. Indeed unrestricted connectivity is a congruence by adjoining contexts. The quotient is a group by the inverse-pair moves, with exactly the presentation universal property. Take $R$ at least $k+1$ and at least the maximum word length occurring in one such path for each equal pair. The restricted partition is now exactly equality in $P$, so all tests pass. Allowing $R$ to exceed the radius used for representatives is essential to this reasoning.

Thus enumeration by increasing $R$, then $k<R$, specifies a particular successful pair for each of the 26 rows. This is an ordinary existence proof of a fixed joint numerical record. Include the resulting tables and all three lists in that record and apply the literal certificate test itself. Unroll the bounded tests on those numerals as in [Closed computations and bounded recognition](../transfer.tex). No assertion of uniform termination inside arithmetic occurs. The output is a generator description, without an expansion of all paths.

## Scope of the finite inputs

The requisite finiteness is on the **output** side of [Table L](../../T29/Catalogue.md). At $0$–$10$, $12$–$15$, $17$, $19$, $21$–$23$ use the presentation index bounds listed in [Sources §5](Sources.md), including the auxiliary subgroup bounds. At $20$ retain [E2–E6](../../T10/EvenPresentation.md), including the proof of the spider relation before using the bound for the extended diagram. At $24,25$ use the fixed quotient theorems with the corrections in [Sources §§1–4](Sources.md). The argument here does not independently prove those theorems.

**A shorter finiteness argument at 11, 16 and 18.** The fixed centralizer coset bounds [H1](../../T29/Held.md), [K3](../../T29/Conway.md), [F3](../../T29/Fischer.md) already suffice here without comparing the kernels with those of the native models. The three presentations have $a^2=b^s=(ab^e)^r=1$ with $(s,e,r)$ respectively $(7,1,17),(5,2,9),(13,1,11)$. In each abelianization the element $ab^e$ has order dividing both $2s$ and $r$, hence is trivial. Both generators are then trivial. Also killing $a$ alone kills $b$. Thus $P$ is perfect and generated by the conjugates of $a$. Their number is at most $h=24990,56925,3510$ respectively. Conjugation on this class has kernel $Z=Z(P)$, giving $n=[P:Z]\le h!$.

Take right coset representatives $r_U$ with $r_Z=1$. For a signed generator $c$ the at most $2dn$ elements $r_U c r_{Uc}^{-1}$ generate $Z$ by telescoping along words. The map
$$
 g\longmapsto\prod_{U\in Z\backslash P}r_U g r_{Ug}^{-1}\in Z
$$
is a homomorphism by reindexing, since the factors are central. Perfectness makes it trivial. At $z\in Z$ it gives $z^n=1$, so $|P|\le n^{1+2dn}$. This bound applies even before we have proved $P$ finite. The finer [lifting tests](../../T29/Central.md) and [nine-letter comparison](../../T29/Fischer.md) still matter for the exact carrier identifications.

For an input passing at the same index, evaluation between the two sets of representatives gives inverse isomorphisms by the signed paths. This verifies the full-mask choice in Proposition global. Separately the fixed comparisons of [T29 §§3–6](../T29.md) identify these tables with $N_i$. An isomorphism on a new table carries the images by direct image and reindexes the last two lists by inverse image. At 25 the entire $Y_{443}$ table may be taken to be $D_{25}\times C_2$ where $D_{25}$ is the table just constructed. The signed quotient generators in the first coordinate, each paired with $1$ in the second, give the specified projection and its restriction to the derived subgroup. This avoids demanding an enumeration of a preexisting infinite word carrier as an input to the construction.

## Literal alphabet check

I compared all signed multisets in [the numerical list](../../../Shared/catalogue_data/words.json) with a second expansion of the declarations in [the 29-object manifest](../../T29/tau-objects.txt), checking each Git blob identifier. The selector and indices come from the constructor list and declaration names at Tau Ceti revision 8da081f38942c3b2b4930ac863f772106d6ef9d8. Match the AxiomMath cases by constructor. In particular its native carrier clauses for Co and Fi precede HS, whereas the numerical indices put HS at 9 and start Co at 15.

Here is the independent expansion procedure. Use capital and lower-case versions of each letter for positive and negative respectively. Reduce the innermost parentheses first, storing a fresh symbol for the expanded string. Split on the local infix product, normalize receiver methods to prefix form, then scan each prefix string from right to left on a stack, popping arguments in their written order. Invert by reversal and case change. Use the operations in [S1](../../T29/Sources.md), including the inverse-first commutator. For the diagram pairs loop over the larger endpoint first. At 20 omit the diagonal and use both initial signs. Alternate signs by the position **before** deleting the first generator and shifting the others down by one. Sort the resulting strings without cancellation and compare with the signed codes decoded by parity, retaining multiplicities.

The comparison gives equality in all 26 rows, with 124 generators, 707 relators and 8422 letters. The maximum unreduced relator lengths in order are
$$
10,12,11,48,56,70,37,56,126,39,48,40,69,
78,20,351,70,29,63,90,221,20,83,45,90,90.
$$
Changing the sign of the first cubed inverse at 0, interchanging arguments of the first local conjugation at 8, redirecting the HS selector to McL, or swapping adjacent interior labels in the long arm at 24 each fails the comparison. These checks concern the literal data and do not infer any group order from them.
