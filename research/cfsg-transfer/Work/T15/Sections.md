# T15.L. Testing the new involution centralizer on proper sections

## 1. A comparison for large linear groups in characteristic two

Let $r\ge28$, $q=2^f$, $L=\operatorname{PSL}_r(q)$. A nonabelian simple $K$ is supplied with a tag-1 or tag-2 witness, or satisfies $|K|<|L|$. Suppose an automorphism $\alpha$ of $K$ has order dividing two and
$$
       L\text{ is a composition factor of }C_K(\alpha),\qquad
                |O_2(C_K(\alpha))|\le q.                       \tag{11}
$$
Then precisely the following types are possible.

1. $K\cong L$ and $\alpha=1$.
2. $K\cong\operatorname{PSL}_r(q^2)$, and after a projective change of coordinates $\alpha$ acts by the field involution. Every involution in its coset modulo inner automorphisms is conjugate to $\alpha$ by an inner automorphism.

The statements concern isomorphism types. An input label for $K$ need not be unique. We prove this comparison in §§2–4 and apply it in §5, where a test on the remaining literal labels is isolated.

## 2. Alternating, exceptional and odd classical possibilities

Write $\rho_p$ for the maximum rank of an elementary abelian $p$-section. This is monotone on sections. We have
$$
 \rho_2(L)\ge f\lfloor r^2/4\rfloor,\qquad
 \rho_3(L)\ge\lfloor r/2\rfloor,\qquad
                  |L|_2=q^{r(r-1)/2}.
 \tag{12}
$$
Use arbitrary rectangular upper shears, then elements of order three in disjoint binary two-by-two blocks. No nonidentity product of those order-three operations is scalar, even over an extension field. The last formula follows by counting bases. We use two bounds of [SmallFields §§2–3](../../HighRank/outer/SmallFields.md), with their section convention.

* In degree $e$ outside characteristic $p$, $\rho_p\le 2e$ by the monomial bound (3). In particular $\rho_p(L)\le2r$ for odd $p$.
* In the indexed exceptional and half rows, including the derived small rows, $\rho_2\le27$ in odd characteristic and $\rho_3\le13$ in characteristic two by (1). The bound uses extension of the split letter group, followed by a Sylow index bound over the torus. It applies to an arbitrary section of such a model.

These bounds exclude all the exceptional and half hosts by (12), and order excludes $|K|<|L|$. For $K=A_m$, $m\ge8$, the automorphism is induced by a permutation by [B5 Alternating §1](../../B5/Alternating.md). Its order divides two by faithfulness. The only possible nonabelian composition factors of the fixed group are alternating by the actions on moved pairs and on fixed letters. If $L=A_j$ in isomorphism type, then $j\ge f r(r-1)/2$ by $v_2(j!)<j$. The disjoint triples yield $\rho_3(L)\ge\lfloor j/3\rfloor>2r$, impossible. Smaller alternating hosts fail by order.

In odd characteristic $p$ the natural degree of a classical host, and of any natural block with a section $L$, is at least $\lfloor r^2/4\rfloor/2$ by (12). In particular it is at least 98. Thus the descriptions of [TypeAFactors §§2–3](../../HighRank/outer/TypeAFactors.md) apply. They give the composition factor as the full projective simple group of a natural block in characteristic $p$. They allow split and nonsplit linear actions, paired dual spaces, field changes and duality. Small blocks are again ruled out by (12). For a block of degree $e\ge98$, [SmallFields §3 (2)](../../HighRank/outer/SmallFields.md) gives $\rho_p>2e$ by the rectangular and skew shear groups on hyperbolic pairs. This contradicts $\rho_p(L)\le2r$.

## 3. Classical blocks over fields of characteristic two

A section $L$ of a linear group in characteristic two and degree $e$ forces $e\ge r$. Indeed a Sylow 2-subgroup of $L$ has class $r-1$, by the unitriangular group and nested commutators along successive elementary positions. A Sylow subgroup of a section is an image of a subgroup of a Sylow subgroup. The successive superdiagonals in degree $e$ give class at most $e-1$. This test applies to hosts and to all blocks, and excludes triality and root-length interchange from the dimensions needing an automorphism argument.

We use [EvenFactors §§2–4](../../HighRank/outer/EvenFactors.md), specifically its series of fixed groups, independently of the cutoff on alternating groups in that paper. For tag 2 the first six rows use the matrix comparisons of [B5 Generators](../../B5/Generators.md), [B5 Orthogonal](../../B5/Orthogonal.md) and [Symplectic §5](../../HighRank/balance/Symplectic.md), with the odd-dimensional quadratic model read on its even-dimensional symplectic quotient. Nonabelian composition factors of the fixed group, if of degree at least 28, are full projective simple classical groups on the indicated blocks.

Consider a nonidentity **linear** automorphism given by $1+N$, $N^2=0$. In the linear host its fixed group's possible large blocks are linear on the image and on the kernel modulo the image. For formed hosts the blocks in [EvenFactors §4](../../HighRank/outer/EvenFactors.md) are unitary, symplectic or quadratic, including the symplectic quotients of symmetric bilinear isometry groups. To track the 2-core, except for a symmetry of a quadratic space, one has the following normal subgroups.

* In the linear, unitary and symplectic cases take the unipotent group $U$ in [Roots §§6–7](Roots.md). It is the kernel of the diagonal actions on the image-kernel flag in the relevant matrix group before projective quotient, hence normal under the fixed group. Projective centralization preserves the representative by its eigenvalue one. For image rank at least two its upper-right block alone has order at least four. In rank one the middle space has dimension at least 26 and supplies the free off-diagonal parameter.
* In a quadratic space of degree $e$ let $R=\operatorname{im}N$ and let $A$ be its singular subspace as in [Quadratic §8](Quadratic.md). Unless this is a symmetry, $A\ne0$. The subgroup generated by $t_v(z)$ for $0\ne v\in A$, $z\in R^\perp$, is a 2-group in the flag radical and lies in the simple group. It is normalized by the whole fixed group since $R$ and $A$ are preserved, and it centralizes $1+N$ since both parameters are fixed. Already for one $v$ it has order at least $q_0^{e-\dim R-1}$ over parameter $q_0$, by the kernel $k v$ of the parameter map. This exceeds two since $\dim R\le e/2$. For a symmetry the only possible large factor is symplectic by [Quadratic §11](Quadratic.md).

By EvenFactors §3 a nontrivial field descent gives the same classical family over the fixed field for the linear, symplectic and quadratic cases, allowing a change of quadratic sign. A field change on unitary matrix entries gives symmetric bilinear isometries and hence a symplectic factor. A duality on a linear group gives symmetric bilinear or Hermitian isometries, hence a symplectic or unitary factor. The trivial action contributes the original simple group.

Here are the order comparisons to distinguish $L$ among all these groups. Write $o$ for the parameter of the large block, $P$ for the 2-part of its order. The centers of Sylow 2-subgroups have orders $o$ in linear, unitary and quadratic types and $o^2$ in symplectic type, by [Linear §1](../../HighRank/balance/Linear.md), [Unitary §1](../../HighRank/balance/Unitary.md), [OrthogonalGeometry §1](../../HighRank/balance/OrthogonalGeometry.md) and [Symplectic §1](../../HighRank/balance/Symplectic.md). In particular for symplectic degree $2h$ we need $q=o^2$ and $o^{h^2}=P=q^{r(r-1)/2}$, impossible since $r(r-1)$ is strictly between consecutive squares.

For a quadratic block of degree $2h$ we have $o=q$. The full isometry group has order
$$
       2q^{h(h-1)}(q^h-\epsilon)\prod_{i=1}^{h-1}(q^{2i}-1),
                  \qquad \epsilon=\pm1 .
$$
Indeed [EvenFactors §2](../../HighRank/outer/EvenFactors.md) gives difference $\epsilon q^h$ between zero and unit fibers of the norm, so there are $(q^{h-1}+\epsilon)(q^h-\epsilon)$ choices of a nonzero singular vector. There are $q^{2h-2}$ singular partners with pairing one, by the free perpendicular coordinate. Continue on the complement, starting in degree two with order $2(q-\epsilon)$ by scaling and exchange, or by norm-one multiplication and conjugation in the anisotropic plane. The index of the derived group is at most two by the hyperbolic exchanges in [B5 Orthogonal §1](../../B5/Orthogonal.md), and its scalar kernel is trivial. Thus $P\ge q^{h(h-1)}$ and equality to $L$ requires $h\le3r/4$. Dividing the order by $P^2$ gives at most $4q^h$. For $L$ the same ratio is
$$
   \frac{q^{r-1}}{(r,q-1)}\prod_{i=2}^r(1-q^{-i})
                       >\frac{q^{r-1}}{2(q-1)}.
$$
Subtract the sum of the losses, less than or equal to $1/2$ with strict inequality for the finite list. Since $r\ge28$ gives $q^{r-h-2}>8$, the bounds are incompatible.

In linear and unitary degree $e$ we get $o=q$ and $e=r$ by the 2-part $o^{e(e-1)/2}$. For the unitary count, the number of vectors of norm one in degree $i$ is $u_i=(q+1)q^{2i-2}-q u_{i-1}=q^{i-1}(q^i-(-1)^i)$, starting with $u_0=0$. Count choices of the last coordinate and continue on the perpendicular complement. In both cases pass to determinant one, then divide by the scalar divisor $(r,q\mp1)$ respectively. Before the scalar divisors the unitary-to-linear ratio is
$$
 \prod_{\substack{3\le i\le r\\ i\ \mathrm{odd}}}
             \frac{q^i+1}{q^i-1}.
$$
It lies strictly between $1$ and $1+2/(q-1)$. Its reciprocal exceeds $1-2/(q(q^2-1))\ge 1-2/(q+1)$ by subtracting the sum of the losses. But a ratio of the unitary to the linear scalar divisor greater than one is at least $1+2/(q-1)$, since both are odd. This excludes the unitary type.

Thus only a linear block can occur. For a unipotent linear involution of a linear host the parameter of this block is the original field size, now known to equal $q$. Write $j$ for the image rank and $b$ for the kernel modulo image dimension. Either $j=r$ or $b=r$. The radical in [Roots §6](Roots.md) is normal of order $q^{j^2+2jb}>q$, contradicting (11). The list above leaves precisely the identity and a pure field descent of a linear host. This proves the type assertion of §1.

## 4. Inner adjustment in the field case

In $\operatorname{PSL}_r(q^2)$ let $\sigma$ denote entrywise $q$-power. A field involution as in §3 is conjugate to $\sigma$ by a projectivity. Rescale its semilinear representative to square one by norm surjectivity and take a fixed basis as in [Roots §4](Roots.md).

Suppose $\operatorname{Int}(u)\sigma$ is also involutive for $u$ in the simple group. Lift $u$ to $a\in\operatorname{SL}_r(q^2)$. Then $aa^\sigma=\lambda I$ with $\lambda^r=1$ and $\lambda^\sigma=\lambda$, the latter by interchanging the two factors. Multiply $a$ by the unique inverse square root of this scalar, still fixed by $\sigma$ and still of determinant one as a scalar matrix. Taking a fixed basis now gives $a=b(b^\sigma)^{-1}$ for the corrected matrix. The determinant of $b$ belongs to the fixed field and can be corrected to one on the right by a matrix over that field. Hence the two actions are conjugate by an inner automorphism. This works after conjugating back by the original projectivity.

## 5. A centralizer giving a sign

Let $Y,\tau,W$ be as in [Theorem L](Rectangle.md), retaining (8) but for now omitting the no-sign conclusion. Assume the comparison of §1 on every simple section of $Y$ at the indicated $L$ whenever (11) holds. We show that $Y$ has a sign nonzero at $\tau$. In fact only (8), the commuting normal special images with odd index in $W$, and the proper-section comparison are needed.

Set $J=Y/O(Y)$ and $s=\tau O(Y)$. Centralization of $s$ lifts by odd-kernel adjustment. The odd kernel on $C_Y(\tau)$ has trivial projection to the order-two factor. Thus
$$
    C_J(s)=\langle s\rangle\times W_0,\qquad
    R_1 R_2\lhd W_0,\qquad [W_0:R_1R_2]\text{ odd},
$$
where $R_i$ are the images of the two special groups. They are commuting normal perfect groups each with simple quotient $L$ and center odd. Indeed they have only central proper normal subgroups and an odd kernel cannot kill a full factor. Their overlap is central. In particular $C_J(s)$ has exactly two nonabelian composition factors, both $L$, using odd-order solvability from Part I. Every solvable normal subgroup has 2-part at most two, and if even its only involution is $s$. To see this intersect with $R_1R_2$, where a solvable normal subgroup is central by projection to $L\times L$, and use the odd index in $W_0$.

If $O_2(J)\ne1$, its fixed group under $s$ is nontrivial by parity, normal in $C_J(s)$ and thus equals $\langle s\rangle$. Hence $s\in O_2(J)$, and normalizer growth forces $O_2(J)=\langle s\rangle$. Then $J=C_J(s)$ supplies the required sign. Assume $O_2(J)=1$. Now $E=E(J)$ is a direct product of nonabelian simple groups and $C_J(E)=1$. For details see [B5 Components §§1,3.1](../../B5/Components.md). Here $O(J)=O_2(J)=1$ rules out every nontrivial abelian normal subgroup, and hence the center of the layer. A nontrivial centralizer would have a minimal nonidentity subnormal subgroup of $J$ inside it, necessarily simple, giving either a subnormal prime-order group or a component centralizing itself. A subnormal prime-order group is contained in the normal core at that prime by induction along its subnormal chain.

For each orbit of $s$ on the factors take the product $B$ of its one or two factors and put $F_B=C_B(s)$. Then $C_E(s)$ is the direct product of these $F_B$, permuted by $C_J(s)$. Each $F_B$ is even by parity on $B$, using even order of nonabelian simple groups. No $F_B$ can be solvable. Otherwise its conjugates generate a solvable normal subgroup of $C_J(s)$, forcing $s\in F_B$ and $|F_B|_2=2$. Normalizer growth on $\langle s\rangle$ in a Sylow group of $B$ gives $|B|_2=2$. This contradicts perfectness of $B$ by transfer, since every subgroup of order two is then Sylow and the only nonidentity value possible at a fixed coset is its generator.

Consequently each $F_B$ has a composition factor $L$ as it is subnormal in $C_J(s)$. Also $|O_2(F_B)|\le2$ by the characteristic 2-core of $C_E(s)$, which is normal in $C_J(s)$. There are at most two orbits. In a two-element orbit the fixed group is a diagonal simple group and both factors are $L$. On a singleton apply (11). Each orbit is therefore of one of three kinds.

* One copy of $L$ fixed pointwise.
* Two copies of $L$ exchanged by $s$.
* A field involution on $\operatorname{PSL}_r(q^2)$.

Since there are at most four factors in $E$, both perfect groups $R_i$ fix all of them in the permutation action. The outer groups of these linear factors are solvable by [Linear §1](../../HighRank/balance/Linear.md). Hence each $R_i$ acts by inner automorphisms on every factor, so $R_i\le E$ by $C_J(E)=1$. Further $s\notin E$, since it must act nontrivially somewhere and the exchange and field actions are outer. A field change cannot be inner, as seen on scalar multiples of the elementary directions.

We claim
$$
                       C_{J/E}(sE)= C_J(s)E/E .               \tag{13}
$$
Suppose $s^g\in sE$. On the factors of $E$ it has the same permutation as $s$. On a fixed factor of type $L$ it still acts trivially, since conjugation carries fixed factors to fixed factors, and the field factors have strictly larger order. On a field factor the difference is inner and §4 corrects it by conjugation from that factor. On an exchanged pair the maps from the first to the second for $s$ and $s^g$ differ by an inner automorphism of the second. Correct this by conjugation from the second factor. The reverse map is then correct automatically since the actions square to one. Multiplying the independent corrections makes the actions equal on $E$, hence the elements equal since $C_J(E)=1$. This proves (13).

By (13) and $R_1R_2\le E$, the centralizer of $sE$ has 2-part two. Normalizer growth now forces a Sylow 2-subgroup of $J/E$ containing $sE$ to have order two. Transfer gives the sign as before, and inflation to $Y$ proves the claim.

## 6. Application and catalogue boundary

Under (1) and $K_C(G)$ every simple section used in §5 is covered by the proper-section hypothesis. Namely $Y=M/C$ with $M=N_G(V)<G$ by [Normalizer §7](Normalizer.md). Pull a subgroup and its normal subgroup back by the section maps to a subgroup of $M$ and a normal subgroup there. Using the resulting indexed witness requires no induction on a group as large as $G$. Thus §5 contradicts [Normalizer §10](Normalizer.md) provided the comparison holds. By [Theorem R](Roots.md) the conclusion applies also if (1) is stated with $r_2(C_X(S))=1$ in place of $C_X(S)=\langle\bar t\rangle$.

For clarity the tag-2 model for $S$ is row zero, rank $2r-1$, prime two, exponent $f$. The comparison uses the linear groups in row zero of ranks $r-1$, exponents $f$ and $2f$ with prime two. The comparison never needs to supply a new witness for the original table since the outcome is exclusion.

Here is the precise residual numerical input. It is sufficient for each **accepted** tag-3 simple table in this comparison to have order less than $|L|$. An alternative is to check §1 directly for its fixed groups. The following are input tests on such tables, independently of output recognition.

* For $0$–$18$, $21$, $22$ use the orders in [T29 Table L](../T29/Catalogue.md), each below $2^{67}$. For $19,20$ use [T11 D1–D6](../T11/Diagrams.md), below $2^{81}$. For $24,25$ use [T11 O2](../T11/Orders.md), below $2^{181}$ with the published fixed-presentation input there. All three bounds are smaller than (12) already at $r=28$.
* For $23$ use [T11 T1–T5](../T11/Thompson.md). The presentation index bounds give $12096\cdot3\cdot17472\cdot143127000=90745943887872000<2^{57}$. This upper bound already applies to every accepted table by the generating tuple and relators. Independently, for $r>248$ the binary degree $248$ from [T11 O5](../T11/Orders.md) suffices by §3. The former restriction to that latter range is removed by the index computation.

Accordingly the exclusion holds for $r\ge28$ on the stated T11 and T29 input comparisons. In particular in [Rectangle (1)](Rectangle.md) the dimension threshold is $2r\ge56$. No claim about an arbitrary abstract presentation follows merely from a binary image.

## 7. Arithmetic

The table, group masks, sections and conjugation actions in §5 are bounded by the original table and lists of maps on it. The number of simple factors or orbits is at most the table size before any sharper estimate. Subnormal chains, normal cores and composition series can be searched with this same length bound. Intersecting a series or pulling it back uses the given maps on coset lists. All uses of even order and odd solvability are those of Part I, with no stronger classification assumption. For (11) the parameter and rank bounds on accepted tag-2 labels are the bounds in [the catalogue](../../../../releases/cfsg-v2.0.0/cfsg.tex#L445-L495). The field extensions used in §2 are the bounded ones of SmallFields §2 at $\ell=2,3$. The new computations in §§3–4 have degree at most two over the displayed parameter fields. Products, basis extensions, strings of elementary operations, counts and inequalities are bounded matrix or integer calculations. With section order at most $n$, the new spaces can all be listed using coordinate tuples of length at most $(8n+8)^4$ over alphabets of size at most $(n+3)^4$. Earlier split-letter extensions retain their own bounds. Tag-3 transitions are used only by the cited input comparisons with the witness as a parameter. Joint choice of the finitely many witnesses, if needed, uses $\Sigma_1$ collection as in [Part I](../../OddOrder/01-arithmetic.tex). No word problem for arbitrary presentations is used.

