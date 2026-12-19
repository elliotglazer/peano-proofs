# B1. Arithmetic interface and proof checks

## 1. The exact premise

The [specification](odd.mm0) extends
[local.mm0](../Shared/mm0/local.mm0) with two theorems.
The first, **oddSimpleEven**, has a single mathematical premise.
Use \(u=(n,b,c)\) for a triple of natural numbers and \(v=(m,d,e)\)
for another such triple. The following names abbreviate arithmetic
formulas, all expanded in the specification.

* \(I(u)\) is the passing input test of the
  [v2 arithmetic manuscript, §2](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0/parts/02-arithmetic.tex).
  The tests read a group operation on \(0,\ldots,n-1\) with
  identity 0 and a rank table for normal generation.
* \(C(u)\) says that whenever \(xy=z\) in the operation table
  one also has \(yx=z\).
* \(E(n)\) is \(\exists f<n+1\ (f\cdot2=n)\).
* \(B(u)=I(u)\land(C(u)\to\bot)\land(E(n)\to\bot)\)
  where \(\bot\) abbreviates \(0<0\).
* \(P(u,v)\) is the [proper image test](../Shared/mm0/images.py).
  It uses two arrays with positive strides and an omitted label.
  The first array marks a proper subgroup by the entries equal
  to 1, requiring 0, product closure and inverse closure. The
  second assigns one output label below \(m\) to every member,
  hits every such label, and respects products. All lookups are
  remainder tests with a bounded division witness.
* \(D(u)=\exists v\,(B(v)\land P(u,v))\), quantifying all
  three coordinates with no code bound.

Then the theorem is
\[
 \frac{\displaystyle
       \bigl(\exists u\,[B(u)\land(D(u)\to\bot)]\bigr)\to\bot}
      {\displaystyle I(n,b,c)\land\neg C(n,b,c)\to E(n)}.          \tag{1}
\]
The conclusion is a theorem in the three numeric variables.
The premise is a closed first-order formula of arithmetic. It
contains neither a catalogue predicate nor a premise about tables
that already have accepted outputs. In particular it does not
rely on the semantics or boundedness of any unfinished catalogue.

The second theorem, **localFromOddMinimum**, has the conclusion of
[localInputs](../Shared/mm0/Local.md) verbatim. Its sixth premise
is the numerator of (1). Its other twelve premises, namely five
syntax judgements and seven mathematical branches, are unchanged.
The proof uses (1) on the first two conjuncts of the original B1
antecedent, dropping the proper-image induction hypothesis \(K\).

## 2. Why the group proof supplies the numerator

Here is the argument on paper for the single premise of (1).
It specifies exactly what a formal proof of that premise must
bridge. Suppose \(I(u)\) holds. The uniqueness of the remainder
at each position makes the product entries functional. The guard
asserts the other group laws. For each \(a\ne0\), rank descent
shows every element belongs to every normal subgroup containing
\(a\). Indeed a nonidentity target \(h\) has a predecessor \(b_0\)
of strictly smaller rank and \(g,d\) with \(gd=ag,\ b_0d=h\).
Thus \(d=g^{-1}ag\) belongs to the subgroup. At the bottom no
nonidentity target is possible. This proves simplicity, and \(B(u)\)
additionally gives noncommutativity and odd order.

Conversely, for a nonabelian simple group table with identity 0
one can supply the input arrays. For each \(a\ne0\) begin at the
identity, adjoining all right products by conjugates of \(a\)
at each step while keeping the old elements. A stabilized set
is a subgroup since inverses of generators are positive powers.
It is normal and contains \(a\), so it is the whole group.
With \(m\) labels there are at most \(m-1\) strict enlargements.
First entrance times give the ranks below \(m\). All arithmetic
encodings are by finite arrays. For a list of length \(l\) with
entries at most \(k\), take a positive stride \(c>k\) divisible
by every positive integer at most \(l\), for example
\((k+1)l!\). The moduli \(1+(i+1)c,\ i<l\), are pairwise coprime
since a common prime would divide \((j-i)c\) and would divide
neither \(c\) nor \(j-i\). Successive Bézout combinations give
one nonnegative dividend below the product of the moduli.
Use a single concatenated list for products and ranks and fill
unused entries with zero. See also the checked
[rank equivalence](../Shared/mm0/Input.md). This paragraph gives
the paper interpretation in both directions independently of
transporting an answer between two codes.

Suppose now \(B(u)\land\neg D(u)\) and let \(G\) denote its
group. If \(G\) has a nonsolvable proper subgroup \(H\), take
a nonsolvable section \(R/L\) of \(H\) of least order. The list
of sections consists of \(L\triangleleft R\le H\). Any section
of a member is also represented in this list by preimages.
Consequently all proper subgroups and proper quotients of
\(R/L\) are solvable. If it has a proper nontrivial normal
subgroup \(N\), solvability of its quotient and of \(N\) would
imply solvability of \(R/L\). Indeed if their derived lengths
are \(a,b\), the \(a\)-th derived subgroup lies in \(N\) and
the \((a+b)\)-th is trivial. Thus \(R/L\) is nonabelian simple
and has odd order by the coset formula. Reindex it with the
identity coset labelled 0, using the preceding rank and coding
construction to get \(B(v)\). The mask of \(R<G\) and its
quotient projection, with arbitrary entries outside \(R\),
supply \(P(u,v)\) by the same array construction. This gives
\(D(u)\), impossible.

It follows that \(G\) has every proper subgroup solvable.
[The B1 paper argument](README.md) excludes just such \(G\).
This proves the numerator of (1) at paper level. Conversely
the absence of such minimal tables excludes every group in
the paper's hypothesis, since an image of a proper solvable
subgroup would be solvable. The group statement is therefore
exactly the mathematical issue left by (1).

The same smallest-section argument in any odd-order group,
including the whole group among its sections, shows that excluding
the minimal simple group implies **every finite group of odd
order is solvable**. The search is bounded by the original
table's two subgroup masks. This is the implication needed by
consumers of the full row 1 of
[the v2 assembly](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0/parts/06-induction.tex).
It is separate from the narrower evenness conclusion needed
in localInputs.

## 3. The checked descent

The MM0 proof of (1) does not translate solvability. Its
induction formula at step \(i\), for an arbitrary fixed root
\(u=(n,b,c)\), is
\[
     \exists m\,d\,e\
       \bigl(B(u)\to(B(m,d,e)\land m+i\le n)\bigr).
\]
This is a \(\Sigma_1\) formula. All tests inside the three
leading existential binders are bounded. With \(B(u)\) false,
dummy entries suffice. With \(B(u)\) true take the original
triple at step zero. At any later step the closed premise
gives \(D(m,d,e)\) by a classical split on that formula.
From its projection witness the earlier checked theorem
**properSmaller** gives \(m'<m\), whence
\(m'+(i+1)\le n\). The unbounded subgroup, map and image
witnesses used in proving that step do not have to be carried
in the induction matrix. At \(i=n+1\) the resulting inequality
contradicts \(n<n+1\). This is how the proof handles arbitrary
dividend sizes and strides without any minimization axiom.

## 4. Reproduction and limitations

Run from the directory containing this file, with Python 3.10
or newer and a Node version supporting TypeScript transformation.

~~~sh
python -B odd_adapter.py
python -B odd_audit.py --ccheck /path/to/mm0-c --js /path/to/mm0/mm0-js/src --mutations
~~~

[odd_adapter.py](odd_adapter.py) uses the sibling
[Shared/mm0](../Shared/mm0) producer to build the preceding
theorems in memory. It writes only the new specification and
proof here. [odd_audit.py](odd_audit.py) parses the two new
formulas, rebuilds their exact arithmetic interpretation using
the earlier independent readers, checks binary dependency order
and premise counts, and regenerates the files in memory. Without
external checker paths it explicitly reports which checks it
skipped. The [recorded run](odd-results.txt) includes both
checkers, the [binary proof](odd.mmb) and 24 negative tests.
The C verifier checks the MMB against the specification. The
JavaScript verifier checks the binary. A successful replay proves
the two **conditional** inferences, relative to the original
[67 primitive rules](../Shared/mm0/Foundation.md). Neither checker
was given a proof of the numerator of (1). The other seven
branch premises and the catalogue interpretation likewise require
separate proofs.
