# A second proof of the width comparison by insertion on an ordinary bar

Independent mathematical check, PR-D01–PR-D05, 17 December 2026 UTC. This gives a way to obtain the local nilpotence and the vanishing in `cl:width` without applying the category support lemma `cl:support`. The scalar Laurent result is still needed. The proof works on the first graded bar after taking internal cohomology. It explains why the free-letter issue in [PR-L01](support.md) can be avoided and why no common growth bound for the exponents of nilpotence is required.

## Versions and inputs

| Module | SHA-256 | Inputs |
|---|---|---|
| [width revision 02](../../drafts/cloud/02-cloud-width.tex) | `a23bd01b37e8ca409ad7d9bd97f5a793855f43f369ad84d84c2d81fc74db7fa4` | 317–395, 399–504, 538–589, 605–640, comparison with the proofs at 506–536 and 591–603 |
| [sweep revision 04](../../drafts/cloud/04-cloud-sweep.tex) | `8e3cd490f599017be4274030fc8ae98db2d7d2360d43452b01d31715e8267871` | placements on fixed bands, paired word identities, quotient isomorphism and locally nilpotent differences |
| [calculation revision 05](../../drafts/cloud/05-cloud-calc.tex) | `dd46115027080e3f802960c8de59b1e138fb22619219e766dc8fdd5264a85ba0` | 157–185 for the bar, `cl:quot` for the cofiber |
| A0 `pins.tex` | `d4fcf4f69f51b265ec6e735f44c06c50845f0de09543e8212235671546f371c2` | `pole:paired` in the scalar form checked in PR-S02–PR-S03 |
| `numbers.tex` | `55f6fc35c2c8211d744ab459ddd33fcdd88eaf40df443be2c8d8b160dd7cc1e0` | `num:prime` on a countable polynomial ring |

A0 is the combined manuscript with SHA-256 `49bfd42ee53510274ead57591ead030bf8a0301465469262214fa74139ea58a5`. This note supplies a proof of two inferences within the argument, using the prescribed geometry, coefficients and category calculations at the indicated scope. The alternate proof does not require any changes to the article.

## PR-D01. An insertion formula over the field

Use the direct-sum unnormalized bar of a right module $N$ and a left module $K$ over a graded category $A$, with zero internal differentials. Write a length-$s$ word in the form
\[
             n\mid f_1\mid\cdots\mid f_s\mid y ,
             \qquad f_i:x_i\longrightarrow x_{i-1},
\]
with $n\in N(x_0)$ and $y\in K(x_s)$. This reverses the numbering of the objects in `cl:bar` and retains the order of the factors. The differential $\partial$ multiplies adjacent entries with alternating signs from the left, starting with $+1$. The shift lowers $h$ by $s$.

Let $b_x$ be any family of even homogeneous endomorphisms of fixed bidegree $(d,q)$. Set $H_b$ equal to the sum over $0\le i\le s$ inserting $b_{x_i}$ at gap $i$ with sign $(-1)^i$. Here gap $0$ follows $n$ and gap $s$ precedes $y$. The operator has degree $(d-1,q)$. Direct cancellation gives
\[
 \partial H_b+H_b\partial
  = R_N(b)-L_K(b)
     +\sum_{i=1}^s
           \bigl[f_i\mapsto f_i b_{x_i}-b_{x_{i-1}} f_i\bigr].        \tag{1}
\]
The brackets mean to apply the indicated replacement in that factor only. Indeed the two faces meeting the insertion have signs $+1$ on multiplying it into the entry on its left and $-1$ on multiplying it into the entry on its right. A face strictly before the gap shifts the insertion index down by one after multiplication and a face strictly after the gap shifts its face index up by one before multiplication. These are exactly the canceled pairs. At $s=0$ the two surviving terms act at the two ends. This computation uses no centrality assumption and does **not** claim that the sum in (1) vanishes on the vector space of words.

For a central family the brackets vanish. In that case the two end operators are chain maps and are homotopic. Even if centrality fails, the full right side of (1) commutes with $\partial$ since $\partial^2=0$.

## PR-D02. Imposing the equalities without losing homology

For the first use, take $A$ to be the graded cohomology category of the tensor of the eleven match-band categories for fixed exterior object $l$. Take $N,K$ to be the cohomology modules at the polygon end and at the localized product and cable end respectively. Use opposites if necessary to put $N$ on the left of the displayed words. All rim shifts are retained. For each match $\ell$ and $j\in\mathbb Z$ write $b_{\ell,j}$ for the coefficient at this match. This is an even central family on $A$. Indeed the configurations at both ends of each band are fixed. At its specified end the coefficient acts by an endomorphism of the fixed identity band, so its naturality on the cohomology of this band category is ordinary interchange. The other placement agrees by `cl:sweep`(3). On a tensor of bands use the indicated factor. This is a stronger statement at a fixed end than the local nilpotence on the Hom of a general glued manifold.

Choose one match $\ell_0$ at each polygon. Let $\Delta_i$ run through
\[
           b_{\ell,j}-b_{\ell_0,j}
\]
for every other incident match and every integer $j$, each at its own degree. The polygon calculation at lines 437–462 of the width module says exactly that these operators are zero on $N$. Each exterior slot coefficient acts there as the corresponding $b_{\ell_0,j}$. By (1), $-H_{\Delta_i}$ is a homotopy for the action of $\Delta_i$ on the $K$ end of this ordinary graded bar. It commutes with every $\Delta_r$ acting on that end, since insertion leaves the endpoint module factors untouched.

Here is a way to use all these homotopies without needing them to anticommute with one another. For an index set $I$ take the exterior algebra on symbols $e_i$ of degree $|\Delta_i|-(1,0)$, with finite monomials, and use the differential
\[
 D(v\otimes\xi)=\partial v\otimes\xi+
           (-1)^{h(v)}\sum_{i\in I}\Delta_i(v)\otimes\iota_i\xi.      \tag{2}
\]
The $\Delta_i$ act on the last module throughout. Here $h(v)$ includes the bar shift and $\iota_i$ is the signed exterior contraction. The even chain maps commute, so $D^2=0$. The sum on each input is finite. When $i$ has not yet been added, $-H_{\Delta_i}\otimes1$ is still a nullhomotopy for its action. The terms in (2) with a contraction cancel because $H_{\Delta_i}$ is odd and commutes with the endpoint maps. Adjoining $e_i$ thus gives an injection on cohomology from the previous complex. In fact the quotient is the shift of the previous complex times $e_i$, with connecting map, up to sign, induced by $\Delta_i$. That map vanishes. Consequently inclusion in exterior degree zero gives an injection from the original graded bar homology to the homology of (2) for **all** indices. A boundary witness for an old cycle uses only a finite subset of the exterior variables.

This argument does not require a regular sequence on any of the coefficient modules. In particular it works when two ordinary pin readings or many of their higher coefficients coincide.

## PR-D03. The scalar obstruction at a single product object

Fix a negative index $j$ at a slot, and write $b=b_{\ell_0,j}$ for the chosen match of its polygon. Let $z$ be one geometric object of $A$. We show that $b$ acts locally nilpotently on the cohomology of
\[
       K(z)\otimes\Lambda(e_i),\qquad
       d(y\otimes\xi)=(-1)^{h(y)}
                       \sum_i\Delta_i(y)\otimes\iota_i\xi.             \tag{3}
\]
If $K(z)=0$ the claim is immediate. Otherwise use the following countable commutative polynomial ring $R_z$ over $k$. It has indeterminates for all match coefficients, for all coefficients of the basic words of `pin:polynomials` on both arguments of the product Hom on each of the three pages, and for the inverses of the tests `cl:pinlist` on one argument. In these tests it suffices to use the basic word lists. Give these variables their actions on $K(z)$ by the product placements, opposite actions, cable placements and fractions of lines 464–504. These actions commute. No action of an extra word or an inverse on a different object, or on an arrow of $A$, is necessary. At this stage one can sum over internal degrees, retaining parity.

Let $\mathfrak a$ be generated by the following list of polynomials.
* Include the $\Delta_i$ and the zeros beyond the specified principal parts for each series.
* Include the coefficients of the paired word identities on both arguments at their individual bounds, and equality of opposite coefficients of each word. Fill in zeros at different bounds.
* Identify each product match with its generator or commutator reading at the prescribed end. Include every equation of the form $v_D D-1$ for the chosen denominator $D$ with inverse indeterminate $v_D$.

If $b$ were outside the radical of $\mathfrak a$, the ideal would be disjoint from its powers. By `num:prime` choose a prime containing $\mathfrak a$ disjoint from those powers. Its quotient fraction field is countable of characteristic zero. At this point the two ends have equal word lists and the polygon equalities give all the matches in `pin:triples`. In particular the two repeated entries on bar $03$ agree as *series*. The inverse equations give the entire mixed test with the basic word lists. The scalar theorem `pole:paired` implies that all these page series are regular. Every polygon is incident to at least one such page. Thus $b$ is zero in the field, a contradiction. We conclude that for this $z$ some $b^r$ is a **finite** sum of polynomial multiples of the displayed equations.

On (3) the $\Delta_i$ are nullhomotopic, via $y\otimes\xi\mapsto(-1)^{h(y)}y\otimes e_i\wedge\xi$, since $\iota_t(e_i\wedge\,\cdot)+e_i\wedge\iota_t$ is $\delta_{it}$. The other generators of $\mathfrak a$ act by zero or locally nilpotently on $K(z)$ by the geometric identities and the end-action comparison. In the last case this remains true on the finite sums of terms of (3), and hence on their cohomology. A polynomial multiple still acts locally nilpotently by commutation. For a given class the exponents killing it for the finitely many terms in the expression for $b^r$ can be added. The multinomial expansion proves that this power of $b^r$ kills the class.

Thus (3) has the claimed local nilpotence. The radius of the Laurent principal part, the radical expression and the last exponent may all vary with the object. This is one reason to place (3) at the product end, where no simultaneous comparison of the extra words across match arrows is needed.

## PR-D04. Transfer through the two length arguments

Filter (2) by the ordinary graded bar length $s$. At each fixed $s$ the length-preserving differential is exactly that of (3) tensored with the other factors and shifted. Its sign in (2) includes all preceding degrees and the shift. Splitting vector spaces over the field, a class in a single layer is a finite sum of tensors of classes. The last factor therefore gives local nilpotence of $b$ at each layer. The action at the $K$ end is a chain map preserving length, since $b$ is a central family. A class represented at maximal length $s$ has an image in the cohomology of that layer. Kill the image by a power, lift the remaining class to smaller length and continue. This proves local nilpotence on the cohomology of (2). The injection in PR-D02 is equivariant for $b$, so local nilpotence holds on the homology of the original graded bar. By (1) this is the action of $b$ on the polygon end too, hence of the prescribed exterior slot coefficient.

One more transfer is necessary. The original pairing prior to internal cohomology is filtered by length. At length $s$ its internal cohomology is the length-$s$ vector space of PR-D01, and the next differential is $\partial$. The retained exterior action at leading length is the indicated polygon action. Any higher components lower length. For an original cycle with top length $s$ its top component gives a $\partial$-cycle after internal cohomology. Some power of the exterior coefficient takes this $\partial$-class to zero by the preceding paragraph. Represent a $\partial$-primitive at length $s+1$ by an internal cycle there. Its full boundary has zero component of length $s+1$ and removes the new top component up to an internal boundary at length $s$. Remove the latter with a primitive of that length. Continuing at strictly smaller lengths proves local nilpotence on $H^*G'_Z(l)$. This argument uses the direct sum, without assuming strong convergence of an infinite filtration.

## PR-D05. A direct contraction in the width quotient

Use now the changed category $C$ obtained by adjoining one positive width tuple, the previous category $C'$, the quotient $D=C/C'$, and the coefficient $b$ of $u^{-m}$ at a positive component $m$ of that tuple. For this application of (1) take the cohomology category $A=H^*C$, $N=H^*(G'_Z|_C)$ and $K=H^*D(a,-)$ for a new $a$. At each new $z$ the indicated $b_z$ is invertible up to shift on $K(z)$ by the leading coefficient conclusion of `cl:sweep`(4). Every smaller-width factorization used there passes through $C'$. At every old $z$ the value $K(z)$ is zero. Thus $L_K(b)$ is invertible on each graded string, allowing the zero space.

The other terms on the right side of (1) are locally nilpotent on that string. On $N$ this was proved in PR-D04, and on each Hom of $C$ it is the single-cut calculation of `cl:endactions`. These terms commute since they occur in different factors, and all commute with $L_K(b)$ and its inverse. Put $T=\partial H_b+H_b\partial$ and $F=T+L_K(b)$. On every finite sum of words the series
\[
            T^{-1}=-\sum_{r\ge0}(L_K(b)^{-1}F)^r\,L_K(b)^{-1}          \tag{4}
\]
is finite on that input by the multinomial argument. Each summand has the same degree, the negative of the degree of $b$. Equation (4) gives a two-sided inverse by telescoping. Since $T$ commutes with $\partial$, so does its inverse. The graded bar is contracted by $H_b T^{-1}$. This last argument needs neither centrality on the Homs of $C$ nor a comparison through any quotient letter of $D$.

To pass back to chains use the final paragraph of PR-D04 with multiplier $1$. The pairing with $D(a,-)$ is zero. Pairing the diagonal triangle `cl:quot` with the remaining module kills the cofiber of the change in sewing. Induction over the width tuples uses the given ordering by total width and the finite list at each total. A class or a boundary witness at the union uses a finite initial set. All maps at the vacuum are still the maps of `cl:widthmap`.

A shorter verification of just this last vanishing, conditional on `cl:fractions`(2), uses $C_b=C[b^{-1}]$ for the single family. Its hypotheses are the same even degree and locally nilpotent Hom differences. The extension $G'_Z|_C\otimes_C C_b$ vanishes by the ordinary telescope of the locally nilpotent end action. On the other hand $D(a,-)\to C_b\otimes_C D(a,-)$ is an equivalence on all generators, because the old values vanish and the new maps are units. Associativity gives the desired zero pairing.

### Arithmetic scope

The exterior contractions in (2) use finite monomials from a numerical list of variables. Finite subsets, monomials, words, sums and boundary witnesses are number codes in one presentation. The phrase “the previous complex” in PR-D02 means the same formula (2) with an input code for a finite subset. Injectivity at a new variable is an induction on that finite list of number predicates. In PR-D03 ideal membership is a finite polynomial identity, and if it contains no power then the ideal and the multiplicative set are disjoint. The proof uses a prime only for the fixed object under a contradiction hypothesis. Neither a sequence of fields indexed by geometric objects nor a new table of all resulting exponents is used. Each evaluation of (4) can stop when the next summand vanishes. Equivalently it has a unique value given by solving $T w=v$ in the finite-support presentation. The two length descents need only existence of the next power and a finite primitive. These observations also explain why nonuniform nilpotence is sufficient for this alternate proof.
