# Returning the indexed table, including the exterior rows

## 1. Candidate

Let $G\simeq S(Z)$ with $m=\dim Z$ and odd parameter $q=p^f$. This is the output of [Return §7](Return.md) for $Z=\widehat V$ and $m\ge29$. The argument here also works in the smaller ranges $m\ge3$ for linear and unitary spaces, $m\ge6$ for alternating forms, $m\ge7$ for odd quadratic dimension and $m\ge8$ for even quadratic dimension. The group $G$ is nonabelian simple. Set $g=|G|$.

Use tag $2$ with the following tuple in [v2 §3](../../../../releases/cfsg-v2.0.0/cfsg.tex#L467). Rank ranges and omissions are those of [v2 §23](../../../../releases/cfsg-v2.0.0/cfsg.tex#L4147).

| $Z$ | $(\mathrm{row},r,p,f)$ |
|---|---|
| Linear | $(0,m-1,p,f)$ |
| Hermitian | $(1,m-1,p,f)$ |
| Odd quadratic | $(2,(m-1)/2,p,f)$ |
| Alternating | $(3,m/2,p,f)$ |
| Even quadratic, split | $(4,m/2,p,f)$ |
| Even quadratic, nonsplit | $(5,m/2,p,f)$ |

In particular the two twisted rows use the smaller parameter $q$ even when the defining matrices are over $q^2$. There is no omission in these ranges. We verify that the **computed** target $H'/Z(H')$ has the required isomorphism. This matters for the exterior rows where the native labels are matrices of dimension $2^r$.

## 2. The first two rows and the alternating form

For rows 0 and 1 apply [III.15, Lemma 15.4 and the transfer theorem](../../RankTwo/15-indices.tex). The integral determinant equations give the special linear group. Its graph-field equation is $M^*JM=J$ in the signed antidiagonal convention there. For even $m$ multiply the skew-Hermitian matrix by a nonzero trace-zero scalar to use the usual Hermitian form. The elementary form comparison gives precisely the special unitary group.

For row 3 the alternating form has the standard paired basis, and the equations of form preservation hold integrally on all charts. They form a Hopf ideal, by preservation under products and inverses, inside the defining ideal of the carrier. Conversely the adjacent elementary operations, the last plane operations, and their opposites generate the whole symplectic group by [B5, Generators §§2,4](../../B5/Generators.md). Thus every point of the finite form-preserving matrix group is a product of actual chart matrices. This proves the claimed equality on field points without computing an elimination basis. The same calculation gives perfectness by third-index operations and the commutator with coefficient two. Hence $H'/Z(H')=S(Z)$ after the paired basis change.

## 3. Integral restrictions on the exterior carriers

We give extra detail for rows 2, 4, 5 to obtain explicit finite tests for $H$ itself. The operator action and elementary generators are from [B5, Orthogonal §§1–2](../../B5/Orthogonal.md), with the integral span argument of [SpinModels §1](../../HighRank/large/SpinModels.md). The adjoint and orientation tests below give the converse on odd field points, also for the nonsplit row. No general uniform bound for computing ideal generators is needed.

Use the exterior basis $a_S$ for subsets $S$ of $\{0,\ldots,r-1\}$. The operators $c_i,c_{-i}$ here mean insertion and deletion at position $i$ with signs $(-1)^{|\{j\in S:j<i\}|}$, using **distinct signed labels even at zero**. Put $P a_S=(-1)^{|S|}a_S$. Write $c(v)$ for the corresponding linear combination of the signed operators, adjoining $P$ for row 2. Their span is an integral direct summand by reading entries in the empty and singleton columns, and the empty diagonal entry for $P$. They satisfy

$$
              c(v)^2=Q(v)I,\qquad c(u)c(v)+c(v)c(u)=B(u,v)I.
$$

Here $Q$ is the sum of paired products, with an additional square for $P$ in row 2, and $B$ is its polar form. Indeed two signed operations at distinct positions anticommute, as do $P$ and each signed operation. Exactly one of insert-delete and delete-insert succeeds at a given position.

Let $s=(-1)^r$. Use the unimodular bilinear pairing given by

$$
 \langle a_S,a_{S^c}\rangle=s^{|S|}(-1)^{\sum_{i\in S} i},
          \qquad \langle a_S,a_U\rangle=0\quad(U\ne S^c).
$$

For its adjoint $\dagger$ we have $c(v)^\dagger=s c(v)$. In fact adding position $i$ multiplies the specified value by $s(-1)^i$, and the insertion signs on the two complementary inputs differ by $(-1)^i$. Deletion gives the inverse ratio, which is the same. The grade signs on complements have ratio $(-1)^r$.

For an invertible exterior matrix $M$ test the following equations.

1. Conjugation by $M$ and by $M^{-1}$ preserves the operator span.
2. The induced matrix of conjugation there has determinant one.
3. $M^\dagger M=I$.

These are integral polynomial conditions with the reciprocal determinant coordinate. Reconstruct the induced operator columns by the entry readings above. One can include all conditions for both $M$ and its inverse. They generate a Hopf ideal. Modulo the two lists in the two tensor factors, conjugation by a product acts by the product of reconstructed columns, so both its span and determinant tests hold. The adjoint condition is multiplicative, inversion interchanges the lists, and identity satisfies both.

The pinned arrows in [v2 §23](../../../../releases/cfsg-v2.0.0/cfsg.tex#L4171) and their transposes are $I+t c(u)c(v)$ with $u,v$ perpendicular and at least one singular. The adjoint of the added operator is its negative and its square is zero. The span condition follows from the conjugation formula in B5, Orthogonal §2. The determinant on that span is one, since the induced transformation and its inverse are polynomial in $t$, so its determinant is a unit in $\mathbb Z[t]$ equal to one at zero. On the torus the insertion and deletion weights scale reciprocally and $P$ is fixed. The two diagonal entries at complementary subsets have product one by the displayed weights of v2, proving the adjoint condition as well. Thus these equations belong to the prescribed largest Hopf ideal killed by the charts. They hold after reduction on the **entire** carrier. In the other direction every product of specialized chart and torus matrices satisfies the prescribed ideal by its product law. These are the two uses of the integral prescription, before taking fixed points.

## 4. Sufficiency on rational points in odd characteristic

Add the specified fixed equation. Work over $\mathbf F_q$ in rows 2 and 4. For row 5 take $\mathbf F_{q^2}$ with conjugation denoted by a bar and impose

$$
                 M=R\bar M R^{-1},\qquad R=c_{r-1}-c_{-(r-1)}.
$$

The minus-twisted operator map $c(v)\mapsto -R\overline{c(v)}R^{-1}$ fixes the earlier basis operators and interchanges the last two. Its fixed space consists of $r-1$ hyperbolic pairs and the norm plane $b c_{r-1}+\bar b c_{-(r-1)}$. This spans after scalar extension by taking $b=1$ and a nonbase element. In the other two cases take the original operator space over the base field. Denote the resulting quadratic space by $Z_0$. It is the required type. Split off hyperbolic pairs of $Z$ and identify the last anisotropic plane by the determinant class. In odd dimension a common rescaling of the form makes the remaining line of norm one, without changing the isometry or derived group.

Every passing matrix acts by conjugation on $Z_0$ through $\operatorname{SO}(Z_0)$ by the square identity, the orientation condition and the fixed equation. The scalar kernel follows by commuting with all insertions and deletions after extension. The common kernel of deletions is the empty line, and insertion products generate every basis vector from it. Factor the induced isometry as an even product of reflections on nonsingular $v_1,\ldots,v_{2a}$ of $Z_0$. To see the bound, match a nonsingular vector to its image by one or two reflections using their difference and sum, and then restrict to the orthogonal complement. This takes at most $2m$ reflections, with even parity forced by determinant.

Conjugation by $c(v)$ acts as minus its reflection by the anticommutator formula. Hence

$$
                M=\lambda c(v_1)\cdots c(v_{2a}).
$$

In the twisted case every factor is negated by the graph-field map, so the even product is fixed. Consequently $\lambda\in\mathbf F_q^\times$ in **all** cases. The adjoint equation gives

$$
                     1=\lambda^2\prod_{j=1}^{2a}Q(v_j).
$$

Thus the spinor sign is trivial. By the reflection proof in [TypeAFactors §2](../../HighRank/outer/TypeAFactors.md) the induced image belongs to $\Omega(Z_0)=O(Z_0)'$. Directly, in the abelianization of the full isometry group there are only the two classes of reflections, one per norm square class, both of order at most two. Even length and square product make both counts even.

Conversely the image of $H$ contains the elementary generators of $\Omega(Z_0)$ by B5, Orthogonal §§1–2. For precision the adjacent arrows and fork supply the operations $X_{ij}(a)$ on signed pairs. In row 2 the last node supplies the line radical operations on the remaining line, and their three-letter products give individual pair exchanges up to scalings and the line reflection. In row 5 the earlier signed directions are fixed, and with $v(b)=b c_{r-1}+\bar b c_{-(r-1)}$ the fixed product

$$
     I+c_i v(b)=(I+b c_i c_{r-1})(I+\bar b c_i c_{-(r-1)})
$$

supplies the norm-plane directions on each earlier signed index. These are actual words over the splitting field whose **result** is fixed. The elementary group $E$ they give is perfect and $O(Z_0)/E$ is abelian by B5, Orthogonal §1, since there are at least three hyperbolic pairs. Hence $E=\Omega(Z_0)$.

Finally the kernel permitted by the adjoint test is just the two scalars $\pm I$. Both are in $H$. For $-I$ take the last torus parameter $-1$ in row 2. In the even rows use $-1$ on the fork and the adjacent difference of the last two bits. The sum of their weights is odd on every subset. The resulting scalar is fixed in row 5 as well. Every passing matrix therefore differs from a genuine member of $H$ by a member of $H$. This proves equality of the finite tests with the pinned fixed carrier.

The map $H'\to E$ is onto by perfectness of $E$ and has central kernel. The preimage of $Z(E)$ is $Z(H')$. Indeed its elements have central commutators with $H'$, giving homomorphisms into that kernel which vanish on the kernel itself and hence factor through the perfect $E$. Thus

$$
                       H'/Z(H')\simeq E/Z(E)=S(Z).
$$

This direction does not assume that the candidate $H'/Z(H')$ has already passed as a simple table.

## 5. Bounds and witness

Use $q\le g$, $r\le2g$. For rows 0 and 1 see III.15. In the alternating form use the independent upper additions on the hyperbolic pairs, giving $q^r$ elements modulo scalars. For the quadratic rows with $u\ge3$ hyperbolic pairs, the additions on disjoint positive pairs, acting by inverse transpose on their partners, give $q^{\lfloor u/2\rfloor}$ elements faithfully. Here $r\le u+1\le2\cdot3^{\lfloor u/2\rfloor}$ for $u\ge3$. In particular the claimed bounds apply to the new index independently of bounds on the input occurrence.

Choose field isomorphisms by the finite-field argument of III.15, then the required changes of bases. The ordinary and exterior matrices can be enumerated using fields of size at most $g^2$ and matrix degree at most $2^{2g}+2g+1$. Use the finite tests above, form $H'$ by closure of commutators and take least representatives modulo $Z(H')$ with identity first. All group masks, matrix inverses, entry readings, reflection lists and finite basis changes are bounded operations on these lists. The integral checks of §3 use explicit polynomial additions, multiplications and determinant expansions on the displayed arrays. In particular there is no search for a basis of a polynomial ideal.

Transport the isomorphism to these quotient labels, inverting the label map if necessary. Equivalently test the at most $g^g$ lists of length $g$ in the computed table and take the first bijection preserving multiplication, which exists by the proof. If a right-action convention produced an opposite multiplication, first compose with inversion. Output the accepted list $w$ together with tag and tuple of §1 in the right-nested and remainder formats of v2. This is the [I.1](../../OddOrder/01-arithmetic.tex) finite interpretation, with the pinned $H'/Z(H')$ order of operations.
