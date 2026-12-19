# Wreathed Sylow subgroups and local characters

Assume case W of [the fusion argument](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/fusion.md) and use the dihedral recognition premise of [the involution centralizer argument](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/centralizer.md). We shall determine global degrees without any assumption on the odd core or the field extension. In this note we give the local calculation and the integral isometry used in [the Fourier calculation](w-fourier.md). The comparison point in the reference development is the [wreathed principal-section calculation](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CharacterTheory/Wreathed/ConditionalGeneralBaseSections.lean).

Let $G$ be nonabelian simple with Sylow 2-subgroup $S=B\rtimes\langle t\rangle$, where $B=C_m\times C_m$ and $t$ interchanges the factors. Write
$$
    m=2^a\ge4,\qquad M=m/2,\qquad Z=Z(S)=\langle d\rangle,\qquad
          z=d^M,\quad H=C_G(z),\quad O=O_{2'}(H).
$$
The quotient $\widehat H=H/O$ has the structure of [centralizer.md §§2–4](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/centralizer.md) with $q$ an odd prime power, $\delta=\pm1$ chosen so that $h=\delta q\equiv1\bmod4$, and $m=(q-\delta)_2$. Write $k=(q-\delta)/m$. Let $Y$ be the inverse image of $\operatorname{PGL}_2(q)$ under $\widehat H\to \widehat H/Z$, so that $\widehat H/Y=\Gamma$ is a cyclic group of field automorphisms of odd order. We identify $S$ with its image in $Y$ where convenient.

## 1. The plane model and the two tori

We have
$$
                 Y\cong J/C_k,\qquad
        J=\begin{cases}\operatorname{GL}_2(q)&\delta=1,\\
                       \operatorname{GU}_2(q)&\delta=-1,
           \end{cases}
               \qquad |Y|=m q(q^2-1).
$$
Here the unitary group is the full isometry group and the quotient is by the unique odd scalar subgroup of order $k$. To check this against the central extension data, the plane group has scalar group of order $q-\delta$ and determinant-one group isomorphic to $\operatorname{SL}_2(q)$ with projective quotient $\operatorname{PGL}_2(q)$ as in [sd-models.md §1](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-models.md). For the unitary sign that calculation uses a trace-zero scalar multiple of the alternating form for rational projective coordinates. In an orthonormal basis in the unitary case, take a scalar generator $c$ of the 2-part of the scalar group. The diagonal 2-group and the swap give $S$, and the element
$$
                           v=\begin{pmatrix}0&c\\1&0\end{pmatrix}
$$
has square $d=cI$. Its determinant $-c$ is a nonsquare in the determinant group since $4\mid m$. Hence its projective class is outside the special group. In rational projective coordinates its action on the determinant-one group is by a trace-zero matrix of nonsquare determinant. These data are exactly (2)–(3) in [centralizer.md](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/centralizer.md), since all such projective involutions are conjugate and the generator of the cyclic center may be matched to $cI$. The equality of orders follows by counting bases as in [sd-models.md](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-models.md).

The two tori are the diagonal group $U$ modulo odd scalars and a cyclic group $V$ of order $m(q+\delta)$. We have
$$
            U=B\times U_{\rm odd},\quad |U_{\rm odd}|=k,\qquad
            V=\langle v\rangle\times V_{\rm odd},\quad |v|=2m.
$$
For the linear sign the second torus is obtained from the units of the quadratic extension acting by multiplication. For the unitary sign it consists, in hyperbolic coordinates, of the matrices with diagonal $s,\bar s^{-1}$ for a nonzero quadratic-field scalar $s$, modulo the same scalar kernel. In either case the projective tori are the stabilizers fixing individually two distinct rational lines or two lines interchanged by the quadratic field involution. The diagonal torus is the rational pair for $\delta=1$ and the conjugate pair for $\delta=-1$, by the identification of isotropic lines with rational lines in the latter sign. The projective involution outside the special group has its eigenlines of the other type, so one may take this $V$ containing the displayed $v$.

All elements of $Y$ over a projective element with distinct eigenlines are called regular here. Each such class meets exactly one of $U,V$ in two elements interchanged by the eigenline swap $w$. Its centralizer in $Y$ is that torus. Indeed the eigenline pairs of each type form a single orbit by rational basis change or the quadratic-field description, and lifting a projective swap gives the usual interchange in $U$ or exponent $h$ in $V$. The fixed group of either swap is $Z$. In $U$ this is immediate on $B$ and the odd factor is inverted. In $V$ use $\gcd(h-1,m(q+\delta))=m$. Thus even if the projective element has order two its lift is not centralized by the swap. The remaining classes are the central elements $c\in Z$ and the $c u$ for a single fixed nonidentity translation $u$ of $\operatorname{SL}_2(q)$. Indeed the projective translations are one class of size $q^2-1$, lifted uniquely to elements of odd order over the scalar 2-kernel, and $C_Y(u)$ consists of the translations times $Z$.

## 2. The ordinary table

Subscripts indexing cyclic groups are taken modulo their orders. Let $\zeta$ be a primitive $m$th root. Write $A_i$ for the determinant character of exponent $i$ on the cyclic determinant quotient by its odd part, and $B_i$ for $A_i$ times the signed Steinberg character, namely $\delta$ times the projective line permutation character with its constant summand removed. Choose $A_1$ so that on the diagonal 2-group in its initial two coordinates $A_1(x,y)=\zeta^{x+y}$. For a character $\theta$ of $U$ and a character $\phi$ of $V$ the signed table is as follows. Write $c\in Z$, $b\in U\setminus Z$, $v_1\in V\setminus Z$.

| row | $c$ | $cu$ | $b$ | $v_1$ |
|---|---:|---:|---:|---:|
| $A_i$ | $A_i(c)$ | $A_i(c)$ | $A_i(b)$ | $A_i(v_1)$ |
| $B_i$ | $h A_i(c)$ | $0$ | $A_i(b)$ | $-A_i(v_1)$ |
| $P_\theta$ | $(h+1)\theta(c)$ | $\theta(c)$ | $(\theta+\theta^w)(b)$ | $0$ |
| $C_\phi$ | $(h-1)\phi(c)$ | $-\phi(c)$ | $0$ | $-(\phi+\phi^w)(v_1)$ |

The first two lines follow from double transitivity and the fixed-point counts. For the other two take the translation group $D$ of order $q$, a nonprincipal linear character $\nu$ on it and $F_\eta=\operatorname{Ind}_{Z D}^Y(\eta\otimes\nu)$. Its values are $(q^2-1)\eta(c)$ at $c$ and $-\eta(c)$ at $cu$, with zero on the regular classes, since $\sum_{r\in D^\#}\nu(r)=-1$. Therefore
$$
         P_\theta=\operatorname{Ind}_U^Y\theta-F_{\theta|_Z},
        \qquad C_\phi=F_{\phi|_Z}-\operatorname{Ind}_V^Y\phi .
$$
These are integral virtual characters. For a nonfixed label under the swap, the squared norm of $P_\theta$ is
$$
          \frac{m((h+1)^2+q^2-1)}{|Y|}
                         +\frac{2|U|-4m}{2|U|}=1
$$
and likewise for $C_\phi$ with $h-1,V$. This uses the two distinct linear characters on the torus and deduction of the $m$ scalar terms of squared modulus four. The nonfixed labels therefore give signed irreducibles, distinct up to the swap by their values and degree. The first two families are distinct within each family by evaluation on regular elements with generating determinant, and all four families have different absolute degrees since $q\ge3$. The number
$$
                  2m+\frac{|U|-m}{2}+\frac{|V|-m}{2}
$$
is the class count. Here the number of fixed characters equals the order of the fixed subgroup by taking the quotient by the swap commutators. The fixed characters are exactly the restrictions of the $A_i$ in both tori, since the determinant is onto the determinant quotient there. They give $P_\theta=A_i+B_i$ or $C_\phi=B_i-A_i$ respectively.

## 3. Selection, including the field quotient

Use the ordinary selection at two of [sections.md](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sections.md), given by odd eigenvalue of the sum of all odd-order elements. The selected rows of $Y$ are precisely
$$
      A_i,\quad B_i,\quad P_{ij}\ (i\ne j,\ \text{unordered}),\quad
                           C_j\ (j\text{ odd}),\qquad i,j\in\mathbb Z/m .
\tag{1}
$$
For the last two families the torus characters kill the odd part. The $P_{ij}$ use exponent pair $i,j$ on $B$. The $C_j$ use any lift of the odd exponent $j$ to $\mathbb Z/(2m)$ on $v$, using a primitive $2m$th root squaring to $\zeta$. The two lifts give the same row because $h\equiv1+m\bmod 2m$. For the selection, $A_i,B_i$ have odd degrees and take rational integer values on odd-order elements, so inverse pairing gives an odd sum. The eigenvalues at $P_\theta,C_\phi$ are respectively
$$
                h\sum_{a\in U_{\rm odd}}\theta(a),\qquad
               -h\sum_{a\in V_{\rm odd}}\phi(a)
$$
by summing the table over $1$, the translation class and the two-element torus class pairs. This proves (1).

Every selected row in (1) has exactly one selected extension to $\widehat H$, and there are no other selected rows. We include the argument since the odd group $\Gamma$ may have order sharing primes with $|Y|$.

First $\widehat H=Y C_{\widehat H}(S)$. In fact $Y$ acts transitively on its Sylow 2-subgroups and the automorphism group of $S$ is a 2-group by [fusion.md §3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/fusion.md) applied to $P=S$. Hence the normalizer of $S$ in $\widehat H$ has the same action on $S$ as the normalizer in $Y$. In particular $\widehat H$ preserves all the $Y$-classes of 2-elements. Also the selected rows in (1) are invariant. The regular torus type is preserved under field automorphisms and their values depend only on that type and the 2-part up to the prescribed swap. To see the latter assertion also when the 2-part is central, observe that each swap fixes the central element, so either term gives the same value there. The translations and all central elements are preserved up to $Y$-conjugacy as well.

If $b$ is a noncentral 2-element, its centralizer in $Y$ is one of the tori. In $\widehat H$ the Sylow subgroup at two of this centralizer is central, using $\widehat H=Y C_{\widehat H}(S)$ with a Sylow containing that torus's Sylow subgroup. Transfer gives a normal odd complement and this complement maps onto $\Gamma$.

For any irreducible of $\widehat H$ its restriction to $Y$ is a single orbit of irreducibles with multiplicity one, by the cyclic inertia quotient argument in [sections.md §3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sections.md). If that restriction has nonzero value at the given $b$, summing the section average of [B3.2](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/SectionAverages.md) over all twists by characters of $\Gamma$ gives the following test. The number of selected twists times the common value at $b$ equals the average of the restriction over $b$ times the odd complement in $C_Y(b)$. Indeed quotient orthogonality keeps exactly the kernel of the map of complements onto $\Gamma$. Thus an unselected orbit of $Y$ with nonzero value there has no selected lift, and an invariant selected row with such a value has exactly one selected extension.

This handles all $A_i,B_i$ and all the $P_\theta$. For the last assertion evaluate at a base generator with one coordinate one and the other zero and at its square. The two torus terms cannot cancel on both elements. This test also handles $C_\phi$ whose exponent on $v$ is even, since the two terms then agree at $v$. For an odd exponent replace it by zero, keeping the odd-part character unchanged, to obtain $\phi'$. The difference $C_\phi-C_{\phi'}$ vanishes on odd elements. Its induction to $\widehat H$ and projection there still vanishes at one by [sections.md](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sections.md). If the odd part of the character is nontrivial, $C_{\phi'}$ is a nonfixed label with no selected lift, so the projected induction of $C_\phi$ has degree zero and is zero since its constituents have one sign. For trivial odd part, $C_{\phi'}=B_0-A_0$ has projected induced degree $h-1$. Thus the invariant signed row $C_\phi$ of degree $h-1$ has exactly one selected extension. This proves the assertion. Inflation gives the selected rows of $H$ by the same projection lemma.

## 4. Coordinates for the fusion at $B$

The action of $N_G(B)$ on $B$ is $S_3$ by [fusion.md §3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/fusion.md), containing the swap $t$. Let $s$ induce a three-cycle. In additive notation $1+s+s^2=0$, since the fixed subgroup of $s$ is trivial. Indeed any nonzero fixed subgroup would contain an involution, contrary to its action modulo two on the subgroup of elements killed by two. Use new generators
$$
                          a_1=-d^s,\qquad a_2=-d^{s^2}.
$$
They form a basis since they give a basis modulo two, they are swapped by $t$, and $a_1+a_2=d$. Henceforth use coordinates $(x,y)$ on $B$ in this basis. The sum of their two old coordinates for each new generator is one because they are interchanged and add to $(1,1)$. Thus the formula for $A_i$ is unchanged. Label the $P_{ij}$ by their exponents in these new coordinates, which still permutes the unordered pairs. The action of $S_3$ on characters with exponents $i,j$ permutes the three entries of
$$
                          (i,j,-i-j)
\tag{2}
$$
because it permutes $a_1,a_2,-d$. The three axes in $B$ are the lines generated by these three elements, meeting pairwise only in zero.

Every nonzero $b\in B$ can be moved by this action to a member whose involution power is $z$. This follows from transitivity on the three involutions. The choices differ by the swap because the stabilizer of $z$ has order two. In particular the nonzero members of the axes go to the nonzero members of $Z$, and those off the axes go to regular members with involution power $z$.

## 5. The isometry

Let $\mathcal L$ be the span over the coefficient field of the selected rows in (1) restricted to the subspace of functions supported on elements of $Y$ whose involution power is $z$. This means that the functions themselves must vanish elsewhere. For each row take its uniquely selected extension to $\widehat H$ and inflate it to $H$. For a function in $\mathcal L$ induce the resulting combination to $G$, writing $I$ for this map. The output before induction has the same section support condition by [sections.md](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sections.md), since the extension operator on the selected rows is induction to $\widehat H$ followed by projection. Inflation preserves the condition because $zO$ has the unique involution $z$.

Conjugations between supporting elements in $H$ belong to $H$, and each relevant 2-part has centralizer contained in $H$. Thus $I$ is isometric, sends integral virtual characters to integral virtual characters, and uses only selected global rows by [sections.md (2)](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sections.md). All evaluations of the extension at elements mapping into $Y$ agree with the indicated local row. If $\chi$ is a selected global row and $n_\rho(\chi)$ is its signed multiplicity against the local row above $\rho$ in (1), the coordinate of $If$ at $\chi$ is $\sum_\rho f_\rho n_\rho(\chi)$ for $f=\sum_\rho f_\rho\rho$. For any element $b$ of $S$ with involution power $z$,
$$
                      \chi(b)=\sum_\rho \rho(b)n_\rho(\chi).
\tag{3}
$$
This follows from the projection lemma (1) of [sections.md](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sections.md), first in $G$ and then after restriction to $H$ since their centralizers of $b$ coincide. The formal local vector $(\rho(b))_\rho$ itself belongs to the domain of $I$ in row coordinates. Indeed its conjugate represents the projection of the weighted class indicator of $b$, supported on its section, and conjugation preserves the selection.
