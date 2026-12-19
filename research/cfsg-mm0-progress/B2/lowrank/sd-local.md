# The semidihedral local character calculation

Use the notation and the single smaller-section premise of [centralizer.md](centralizer.md) in case SD. This calculation allows every odd field subgroup and an arbitrary odd core $O$. No solvability assumption is added. We use the ordinary projection $P$ from [sections.md](sections.md), with “selected” in exactly its sense. The purpose is to reduce the character calculation to $m+4$ local rows and isometric induction. Compare [the semidihedral principal character work in the reference development](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CharacterTheory/Semidihedral/Principal).

Write
$$
   h=\delta q,\qquad \delta=\pm1,\qquad h\equiv-1\bmod4,\qquad
   m=(q+\delta)_2,\qquad \widehat H=H/O.
$$
Thus positive $h$ is the linear sign, negative $h$ the unitary sign. Let $Y$ be the inverse image of $\operatorname{PGL}_2(q)$ in $\widehat H$. We have
$$
   Y=L\rtimes\langle v\rangle,\quad L=\operatorname{SL}_2(q),\quad
   v^2=1,\qquad \widehat H=Y\rtimes\Gamma.
$$
The involution $v$ acts by a trace-zero matrix $A$ of nonsquare determinant. Its image is in the class of $yZ$ from [fusion.md](fusion.md). The subgroup $Z=\langle z\rangle$ here is the center of $Y$, with $z=-I$. The element $x$ has order $2m$ as in that note.

## 1. Two tori

Here are the class data in $Y$. A regular semisimple element means one whose projective matrix has two distinct eigenlines over the quadratic extension. Use the torus of projective transformations fixing each of the two lines, and take its full preimage in $Y$. The possibilities are
$$
   U=\langle v\rangle\times C_{q-\delta},
        \qquad V=C_{2(q+\delta)} .
\tag{1}
$$
The symbols on the right denote cyclic groups. We take $x$ in $V$ and choose $v$ conjugate to $y$. Each regular semisimple class meets one of these groups in one pair interchanged by the nontrivial action of its normalizer modulo that group. Its centralizer in $Y$ is the indicated torus. For $U$ this action inverts the second factor and sends $v$ to $v z$. For $V$ it is the $h$-power map.

To check this, the two projective types are a pair of rational lines, or two lines interchanged by the field automorphism of the quadratic extension. The corresponding matrix groups fixing the individual lines are the diagonal matrices or the units of the quadratic field acting by multiplication on a two-dimensional space. Modulo scalars the orders are $q-1,q+1$, both cyclic. A swap gives inversion in either case, by swapping basis vectors or by quadratic field conjugation. These descriptions also give conjugacy of all tori of either type, by using a basis or identifying the two copies of the quadratic field. The intersection above each torus with $L$ is cyclic of the same order as the projective torus, by taking determinant one, respectively norm one. The full preimage is abelian since it is a central extension of a cyclic group.

The projective involution outside $\operatorname{PSL}_2(q)$ is represented by $A$ with $A^2=cI$ and $-c$ nonsquare. Its two lines are rational precisely for $q\equiv3\bmod4$. Thus its torus has projective order $q-\delta$. Its lift $v$ has order two, giving the product $U$ since it is outside $L$. A swap of the lines can be taken in $L$, correcting its determinant by a commuting matrix, since both the diagonal determinant and the quadratic norm are onto. Such a swap $w$ satisfies $A w A^{-1}=-w$ and hence $v^w=v z$. The second torus has projective order $q+\delta$. The image of $x$ has order $m\ge4$, so must be in this second type. Its lift has order $2m$. Since the odd part of a central extension of a cyclic group by an involution is cyclic, this gives $V$ in (1). On $V\cap L$ the swap is inversion. On the Sylow subgroup of $V$ it sends $x$ to $x^{m-1}$ by the SD presentation, since $y$ inverts the projective rotation and normalizes its torus. Together these actions give exponent $h$ on $V$ since $h\equiv m-1\bmod 2m$ and $h\equiv-1\bmod q+\delta$.

In either torus the swap fixes exactly $1,z$. In the first, an element $v t$ could be fixed only if $t^2=z$ in the cyclic factor of 2-part two. In the second, use $\gcd(h-1,2(q+\delta))=2$. As the unordered eigenline pair is determined by each regular element, this proves the claims on classes and centralizers, including the projective involutions.

The remaining classes consist of $1,z$ and two unipotent classes represented by $u,zu$ with
$u=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)$. Indeed every projective nonidentity element with only one eigenline has one of the two signed determinant-one lifts of this form up to projective conjugacy. The traces distinguish the signs, and all nonzero parameters for the upper shear are conjugate by diagonal conjugations. Each class has size $q^2-1$ by the centralizer in the projective group, of order $q$ consisting of the translations. This accounts for every element.

## 2. Ordinary characters without a table assumption

Put $A_0=1$ and $A_1$ equal to the sign of the quotient $Y/L$. Let $B_i$ be $A_i$ times $\delta$ times the permutation character on the projective line minus its constant summand, with the subtraction taken before multiplying. The latter complement is irreducible by double transitivity. Its projective fixed-point counts give the rows below.

For a linear character $\theta$ of $U$ and $\phi$ of $V$, define signed virtual characters $P_\theta,C_\phi$ by the following values. Write $c\in Z$, $a\in U\setminus Z$ and $b\in V\setminus Z$. The superscript $w$ denotes the nontrivial swap.

| row | $c$ | $cu$ | $a$ | $b$ |
|---|---:|---:|---:|---:|
| $A_i$ | $1$ | $1$ | $A_i(a)$ | $A_i(b)$ |
| $B_i$ | $h$ | $0$ | $A_i(a)$ | $-A_i(b)$ |
| $P_\theta$ | $(h+1)\theta(c)$ | $\theta(c)$ | $(\theta+\theta^w)(a)$ | $0$ |
| $C_\phi$ | $(h-1)\phi(c)$ | $-\phi(c)$ | $0$ | $-(\phi+\phi^w)(b)$ |

For the virtual character assertion let $D$ be the translation subgroup of order $q$, choose a nonprincipal linear character $\nu$ of $D$ and set $F_\eta=\operatorname{Ind}_{ZD}^Y(\eta\otimes\nu)$ for $\eta$ a character of $Z$. Its values on $c,cu$ are $(q^2-1)\eta(c),-\eta(c)$, and it vanishes on the regular tori. This follows from the single conjugacy class of the nonidentity translations, the centralizer order $2q$ and $\sum_{d\ne1}\nu(d)=-1$. Now
$$
 P_\theta=\operatorname{Ind}_U^Y\theta-F_{\theta|Z},\qquad
 C_\phi=F_{\phi|Z}-\operatorname{Ind}_V^Y\phi .
$$
The two degrees simplify to $h+1,h-1$. The formulas follow from §1.

For either family take one label per nonfixed swap orbit. These rows are signed irreducibles. For example the squared norm of $P_\theta$ is
$$
 \frac{2(h+1)^2+2(q^2-1)}{|Y|}
   +\frac1{2|U|}\left(2|U|-8\right)=1 .
$$
Here the last expression uses orthogonality of the two distinct linear characters and removes their values at $1,z$. For $C_\phi$ replace $h+1,U$ by $h-1,V$ and obtain the same result. Norm one for an integral virtual character proves the assertion. The rows within a family are distinct up to sign, since equal degrees force equal signs and their values recover the entire sum of the two linear characters including on $Z$. The four first rows are distinct up to sign by the action on $U$ or $V$, and all cross-family absolute degrees are distinct for odd $q\ge3$. Each swap fixes two linear characters by the cyclic calculation in §1 or by the order of the quotient by the swap commutator. We get
$$
   4+(|U|-2)/2+(|V|-2)/2=2q+2
$$
rows, exactly the class count. For later use, the two fixed labels of $U$ give $P_\theta=A_i+B_i$ by the table.

## 3. Which rows survive projection?

The selected rows of $Y$ are exactly
$$
      A_0,A_1,B_0,B_1,\quad P,\quad C_\ell
                 \quad(1\le \ell\le m-1).
\tag{2}
$$
Here $P$ is the unique nonfixed pair of characters of $U$ trivial on its odd part. It has $\theta(z)=-1$. In $V$, labels trivial on the odd part are indexed by $j\bmod 2m$ by $\phi(x)=\zeta_{2m}^j$. Omit $0,m$ and choose one representative per orbit of multiplication by $h$. The notation $\ell$ enumerates these $m-1$ pairs, with $j_\ell$ the actual chosen exponent.

Indeed $A_i,B_i$ are selected by [B3.2](../../B3/SectionAverages.md) at $v$, since $C_Y(v)=U$ and each value is constant and nonzero upon multiplication by any odd element there. The selection integer for $P_\theta$ equals
$$
 1+\frac{q^2-1}{h+1}
       +\frac{|Y|}{|U|(h+1)}
                  \sum_{a\in U_{\rm odd},\ a\ne1}\theta(a)
      = h\sum_{a\in U_{\rm odd}}\theta(a).
$$
This uses the class pairs of §1. For $C_\phi$ it is $-h\sum_{b\in V_{\rm odd}}\phi(b)$ by the same calculation. These integers are odd exactly at the stated labels.

## 4. Allowing the field automorphisms

The selected rows of $\widehat H$ restrict bijectively to the rows (2). This assertion needs care because $|\Gamma|$ may have common primes with $|Y|$.

First, each 2-element of $Y$ is conjugate in $Y$ to all its images under $\Gamma$. For involutions this follows from §1. For an element of order greater than two conjugate the torus back to $V$ and use its cyclic Sylow subgroup. The normalizer of that cyclic subgroup in $\widehat H$ has a 2-group image in its automorphism group. The part induced by $Y$ has odd index in this image and is therefore the whole image. Thus $Y C_{\widehat H}(a)=\widehat H$ at every 2-element $a$. For $a=v$ or $a=x^j$ of order greater than two, $C_Y(a)$ is one of the abelian tori, a normal subgroup of odd index in the full centralizer. Its Sylow subgroup at two is characteristic and is centralized by the full centralizer. On the cyclic Sylow the automorphism group is a 2-group, and on the four-group the action fixes $z$ and $v$. Transfer to this central Sylow gives a normal odd complement in the full centralizer.

The rows (2) are invariant under $\Gamma$ by their values. Indeed on regular elements the formulas depend just on the torus type and the 2-part up to swap. The type itself is preserved under field maps, and the preceding normalizer argument handles the 2-part inside a torus, with $v,vz$ interchanged by a swap. The unipotent and central classes are fixed. More generally, any irreducible of $\widehat H$ restricts to the sum of the distinct $Y$-conjugation-orbit rows under $\widehat H$ lying below it. To see this, the stabilizer of one isotypic space acts irreducibly there, since otherwise translating a proper constituent gives a proper invariant subspace of the whole representation. The quotient of that stabilizer by $Y$ is cyclic. The multiplicity-one argument of [sections.md §3](sections.md) applies to that space. The orbit assertion follows by transitivity on the isotypic spaces.

An irreducible of $Y$ which is nonzero at $a=v$ or a power of $x$ of order greater than two can lie under a selected row of $\widehat H$ only if it is selected in $Y$. Indeed all its orbit rows have the same nonzero value there. If none is selected, the average on the odd complement of $C_Y(a)$ vanishes by B3.2. The same holds for the sum of these rows.

If $\psi$ is an irreducible of $\widehat H$ above this orbit, sum [B3.2](../../B3/SectionAverages.md) at $a$ for all $|\Gamma|$ twists of $\psi$ by quotient characters, counting repetitions. The right side is the number of selected twists times the common value $\psi(a)$. By quotient orthogonality and surjectivity of the odd complement onto $\Gamma$, the left side is **exactly** the average of $\psi(a k)$ over the smaller complement $k\in C_Y(a)_{\rm odd}$. Thus when that average vanishes, no twist can be selected. This establishes the desired implication. When the row downstairs is invariant and selected the same calculation gives exactly one selected extension by [sections.md §3](sections.md).

This handles $A_i,B_i$ and every $C_\phi$. Indeed $C_\phi$ is nonzero on $x^{m/2}$ if its exponent on $x$ is even. For odd exponent $j$ it is nonzero at $x$ since $\zeta_{2m}^j-\zeta_{2m}^{-j}\ne0$. It handles $P_\theta$ with $\theta(z)=1$ by evaluating at $v$.

For $\theta(z)=-1$, take $\theta'$ with the same odd part and trivial on the Sylow subgroup of $U$ at two. The virtual character $P_\theta-P_{\theta'}$ vanishes on all odd-order elements of $Y$ by the table. Induce to $\widehat H$ and project. The result still vanishes on the odd-order elements by [sections.md](sections.md). In particular the projected inductions from $P_\theta$ and $P_{\theta'}$ have equal degrees. If the common odd part is nontrivial, $\theta'$ is nonfixed by the swap and unselected, so its projected induction vanishes by the preceding paragraph. All constituents on the other side have one sign, forcing their projected induction to vanish too. For trivial odd part the second label gives $A_0+B_0$, whose projected induction has degree $1+h$ by the unique extensions just proved. The first gives $P$, invariant of signed degree $h+1$, so exactly one extension is selected. This proves the bijection. Inflation now gives all selected rows of $H$ by [sections.md §3](sections.md).

## 5. The local isometry

Let $\mathcal L$ be the space of selected class functions on $Y$ vanishing on its odd-order elements and on the 2-section of $v$. On this space apply induction to $\widehat H$, projection there, inflation to $H$ and induction to $G$, in that order. Call the composite $I$.

The first two operations together send the selected row basis to the signed orthonormal rows just constructed and are therefore isometric on their span. Their output on $\mathcal L$ still vanishes on the two prohibited sections by [sections.md](sections.md). Every element of the remaining sections in $H$ has unique involution power $z$. Indeed the same holds modulo $O$ and $zO$ contains only one involution since $z$ is central. Any conjugation between these elements must lie in $H$. Thus induction from $H$ to $G$ preserves the inner products on this space and its images are selected by [sections.md (2)](sections.md). All operations preserve integral virtual characters.

For each selected irreducible $\chi$ of $G$, let $n_\rho$ denote the signed multiplicity in its restriction to $H$ of the selected row above $\rho$ in (2). For $f=\sum_\rho f_\rho \rho\in\mathcal L$,
$$
  \langle I f,\chi\rangle=\sum_\rho f_\rho n_\rho,\qquad
  \chi(z)=\sum_\rho \rho(z)n_\rho .
\tag{3}
$$
The first assertion is reciprocity, the second follows from (1) of [sections.md](sections.md) at $z$ since $C_G(z)=H$. The vector $(\rho(z))_\rho$ itself belongs to $\mathcal L$ in row coordinates. Indeed these values are rational, and this vector represents the projection of the class indicator of $z$ times $|Y|$, supported on its 2-section by the projection lemma. As a result the isometry determines the actual involution values of its constituents.

The class and torus enumeration uses matrices over at most the quadratic extension, with the parameter bound of [centralizer.md §5](centralizer.md). The character calculations are ordinary finite sums on group sections of the input, bounded as in [sections.md](sections.md).
