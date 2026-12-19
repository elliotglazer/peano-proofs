# A wider local test using Parrott's 1973 theorem

This consequence is separate from the [reviewed article](../Tits/tits.tex).
It permits the characteristic-two centralizers occurring in the
quasithin application without a preliminary determination of the
quotient of the centralizer by its two-core.

## E1. Statement

In $I\Sigma_1$, let $G$ be a finite nonabelian simple table with an
involution $z$. Put $D=C_G(z)$ and $J=O_2(D)$. Assume

1. The only primes dividing $|D|$ are two and five, and $O_5(D)=1$.
2. $|J|=512$ and $[J,J]\not\le Z(J)$.
3. There exists $p\in D$ of order five with $C_J(p)\le Z(J)$.

Then the whole table $G$ has an accepting answer at tag 2, index
$(16,0,2,1)$. In fact $D/J$ is the affine group of the line over
$\mathbf F_5$. The same conclusion holds if the premise $O_5(D)=1$
is replaced by $C_D(J)\le J$. Indeed every normal five-subgroup
centralizes the normal two-subgroup $J$ by the commutator inclusion
in their intersection, and hence would be contained in $J$.

The order-five element in (3) need not be assumed to generate a
Sylow subgroup. All tests concern the actual centralizer.

## E2. A uniform two-prime calculation

Here is the only input needed when $C_D(J)\le J$ is not given.
In $I\Sigma_1$ every group of order $2^a\ell^b$ for an odd prime
$\ell$ is solvable. We prove just this special case of the two-prime
theorem using the general ordinary character calculation in Part I.

Suppose first that $X$ is a nonabelian simple group of this order.
Both prime factors occur, since a nonidentity group of prime-power order
has nontrivial center. Choose an involution $v$ in the center of a
Sylow two-subgroup. Its conjugacy class $K$ has size a power of
$\ell$, since its centralizer contains that Sylow two-subgroup.

Use the [ordinary character list](../../OddOrder/03-characters.tex#L974-L1069)
with ambient order $|X|$. Every character value $\chi(v)$ is an
integer between $-d$ and $d$ for $d=\chi(1)$, by the two eigenvalues
$1,-1$. For a nonprincipal irreducible both inequalities are strict.
Indeed its representation is faithful by simplicity, so a scalar
image of $v$ would force $v$ central. The class-sum scalar

$$
                   \omega_\chi(K)=|K|\chi(v)/d
$$

is a rational integer. It is rational by the preceding calculation,
and it is a root of the monic characteristic polynomial of the class
sum on the regular basis, an integer matrix, as in the
[degree lemma](../../OddOrder/03-characters.tex#L1077-L1095).
For $\ell\nmid d$ it follows that $d\mid\chi(v)$, so every such
nonprincipal irreducible has $\chi(v)=0$. The regular character at
$v$ now gives

$$
              0=\sum_{\chi\in\operatorname{Irr}(X)} d_\chi\chi(v)
                \equiv 1\pmod{\ell},
$$

since the principal term is one. This contradiction rules out $X$.

For a general table, nontrivial failure of solvability passes to a
smaller nonsolvable normal subgroup or quotient whenever the table
is not simple, by [the extension lemma](../../OddOrder/02-solvable.tex#L307-L340).
One can take a smallest nonsolvable section of the given table by
search through subgroup masks and normal subgroup masks, lifting
successive sections by inverse image. Its order still has the same
prime restriction. The resulting simple section cannot be abelian
and was excluded above. This argument uses bounded list operations
on the supplied table and the uniform character constructions in
Part I. There is no use of a fixed-instance principle for the
variable group or prime.

## E3. Bounding the centralizer in arithmetic

Apply E2 to $D$. The [Fitting lemma](../../OddOrder/02-solvable.tex#L360-L387)
now yields $C_D(J)\le J$ since $F(D)=O_2(D)O_5(D)=J$.
Alternatively, if $C_D(J)>Z(J)$, choose a minimal nontrivial
$D/Z(J)$-normal subgroup inside $C_D(J)/Z(J)$. It is elementary
abelian by solvability. Its inverse image in $D$ is the product of
$Z(J)$ and one of its Sylow subgroups for that prime. The Sylow
subgroup is characteristic in this product because $Z(J)$ is central
there. It would enlarge $O_2(D)$ or give a nontrivial $O_5(D)$.

With $C_D(J)\le J$ obtained or given, the kernel of conjugation on
$J$ is $Z(J)$. At most nine elements generate $J$, by adjoining an
element outside the preceding subgroup and at least doubling its size
at each step. Images of these generators distinguish automorphisms,
so a convenient bound in $I\Sigma_1$ is

$$
          |D|\le |Z(J)|\cdot|\operatorname{Aut}(J)|
                  \le 512^{10}.
$$

The characteristic-two application needs neither E2 nor any general
character argument.

## E4. Ordinary recognition and transfer

In ordinary mathematics $G\ne D\,O(G)$ by simplicity and
noncentrality of $z$. The assumptions in E1 are those of David
Parrott, [*On the Simple Group of J. Tits*](https://doi.org/10.4153/CMB-1973-018-2),
Canadian Mathematical Bulletin **16** (1973), 87–92, [theorem on
p. 87](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/96F03C079CCCA10832ED215E683C831D/S0008439500059932a.pdf/on_the_simple_group_of_j_tits.pdf#page=1).
More specifically, in the nonexceptional case Lemma 2, stated on
p. 88 and concluded on p. 91, identifies $D/J$ as $F_{20}$.
Consequently $|D|=512\cdot20$ and $\langle p\rangle$ is a Sylow
five-subgroup. All such subgroups are conjugate and $Z(J)$ is
normal in $D$. Thus every Sylow five-subgroup $P$ satisfies
$C_J(P)\le Z(J)$. We can now apply the 1972 theorem as in the
[main argument](../Tits/tits.tex), identifying the full group with
the prescribed row. Equivalently, the ordinary conclusion about
$D/J$ activates the three conditions of the reviewed article.

Take $b=512^{10}$ in the [bounded centralizer transfer](../../Double/01-transfer.tex#L155-L185).
The marked involution and any element of order five are entries of
the given table. The normal subgroups, class and fixed-point
conditions are finite tests on its masks and multiplication lists.
The quotient identification and the tag-2 bijection can both be
included in the output test and transported under a relabelling.
E3 proves the bound inside arithmetic, and the ordinary argument
applies over the entire fixed list of marked inputs up to $(b^2)!$.
This proves the one uniform implication in E1.

## E5. Source check and possible subscript error

I checked the published Cambridge text of both the
[1973 theorem](https://www.cambridge.org/core/journals/canadian-mathematical-bulletin/article/on-the-simple-group-of-j-tits/96F03C079CCCA10832ED215E683C831D)
and the [1972 theorem](https://doi.org/10.4153/CJM-1972-063-0).
The 1973 statement uses the centralizer in $J$ of one element.
The 1972 statement uses the centralizer in $J$ of a Sylow subgroup.
The new result extends the recognition conditions. It does not
change the root or matrix tests.

In the searchable texts of [p. 91, Lemma 3(iii)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/96F03C079CCCA10832ED215E683C831D/S0008439500059932a.pdf/on_the_simple_group_of_j_tits.pdf#page=5)
and [its alternate publisher link](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/96F03C079CCCA10832ED215E683C831D/S0008439500059932a.pdf/div-class-title-on-the-simple-group-of-j-tits-div.pdf#page=5),
the subscript on that last centralizer appears as $H$, the article's
name for $D$. This reading is impossible since $P\le C_H(P)$ and
$Z(J)$ is a two-group. The page image was unavailable in this
review, so I cannot distinguish a print error from a text-extraction
error. E4 proves exactly the needed statement using the unambiguous
theorem hypothesis on p. 87 and the preceding Lemma 2. No assertion
that $C_H(P)\le Z(J)$ is used. The original 1972 theorem has the
correct subscript. The journal records and searches on both titles
and DOIs for errata and corrigenda disclosed no applicable correction
on 19 December 2026.
