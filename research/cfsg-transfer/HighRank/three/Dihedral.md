# A dihedral quotient detects every involution class

**Theorem.** Let $G$ be a finite nonabelian simple group, $H$ strongly $p$-embedded for an odd prime $p$, and suppose there is a surjection
$$
                 \pi:H\longrightarrow D_{2p}
                         =\langle a,s:a^p=s^2=1,\ a^s=a^{-1}\rangle.
$$
Then **every** conjugacy class of involutions of $G$ has a representative in $H$ mapping to a reflection. For $p=3$ the quotient here is $S_3$.

No characteristic-two condition, assumption about $p$-rank, or local catalogue is needed in this theorem. Its proof uses the ordinary character operations in [Volume I, Chapter 3](../../OddOrder/03-characters.tex), in particular the lemma on induction on a set with trivial intersections.

## 1. Two signed degrees

Choose a primitive $p$th root $\zeta$ and let $\mu$ be the irreducible character of degree two with values $\zeta^j+\zeta^{-j}$ on $a^j$ and zero on reflections. One obtains the representation from the diagonal entries $\zeta,\zeta^{-1}$ and the interchange matrix. The rotation eigenspaces are distinct and interchanged, proving irreducibility. Write $\eta$ for the nonprincipal linear character of the quotient. Inflate to $H$ and set
$$
                           f=\mu-1-\eta,\qquad F=f^G .
$$
The support of $f$ consists exactly of the elements projecting to nonidentity rotations. Indeed $\zeta^j+\zeta^{-j}-2\ne0$ when $j$ is nonzero modulo $p$. Every element in the support has order divisible by $p$. Thus the support is disjoint from each of its translates by $g\notin H$, by strong embedding. Induction preserves its squared norm three and gives $F$ equal to the transported $f$ on each such translate, zero elsewhere. By adjunction the principal coefficient is $-1$. Hence
$$
               F=-1+\epsilon\chi+\delta\psi,\qquad
                  \epsilon,\delta\in\{1,-1\},
$$
where $\chi,\psi$ are distinct nonprincipal irreducibles. The coefficients are integers since $F$ is virtual. As $F(1)=0$,
$$
                  a_0=\epsilon\chi(1),\quad b_0=\delta\psi(1),
                         \qquad a_0+b_0=1.                         \tag{1}
$$
Thus after interchanging the rows if necessary $\epsilon=1$, $\delta=-1$, $\chi(1)=d$, $\psi(1)=d-1$.

Take an involution $y$ of $G$ with class $\mathcal I$. Put
$$
                 r=\chi(y)/\chi(1),\qquad s_0=\psi(y)/\psi(1).
$$
Since $F(y)=0$ we have $a_0 r+b_0 s_0=1$. On the other hand
$$
     \frac1{|\mathcal I|^2}\sum_{u,v\in\mathcal I}F(uv)
                        =-1+a_0r^2+b_0 s_0^2
                        =a_0 b_0(r-s_0)^2 .                       \tag{2}
$$
For the first equality the class average in an irreducible representation is scalar by commutation and its trace, so the average of products gives the square of that scalar. The second is the two-variable identity using (1). If the result were zero we would have $r=s_0=1$. But in an ordinary representation an involution of normalized trace one acts trivially, since its eigenvalues are $1,-1$. The kernel of a nonprincipal irreducible of $G$ is trivial by simplicity. Thus the average is nonzero.

## 2. Bringing both involutions into the subgroup

Choose $u,v\in\mathcal I$ with $F(uv)\ne0$, and conjugate so that $uv\in H$ projects to a nonidentity rotation. Both involutions invert $uv$. Hence each normalizes the nontrivial cyclic $p$-subgroup of $\langle uv\rangle$, so both belong to $H$ by strong embedding. Their images have order one or two, with product a nonidentity rotation. They are therefore both reflections. This proves the theorem.

More generally let $m=[G:H]$. For each involution $y$ let $h(y)$ count the cosets $Hg$ with $y\in H^g$ and $\pi(g y g^{-1})$ a reflection. This is well defined because the reflections form a conjugacy class. There is an exact identity
$$
                 \frac{(d-\chi(y))^2}{d(d-1)}
                               =\frac{2h(y)^2}{m}.                  \tag{3}
$$
Indeed the average in (2) is $-(d-\chi(y))^2/(d(d-1))$ by $a_0 r+b_0 s_0=1$. When we evaluate the average by adding the contributions from the $m$ cosets, the contribution at a fixed coset can come only from a pair of elements of its subgroup with both images reflections, by the preceding argument. The fraction of $\mathcal I$ mapping to reflections there is $h(y)/m$ by double counting, and the images among the reflections are uniform by surjectivity and conjugation. Two independently uniform reflections have a uniform rotation as product. The average of $\mu-1-\eta$ over the rotations is $-2$, since the two sums of nonprincipal $p$th roots vanish. Multiplying by $m$ gives (3).

A test of the constants is the subgroup $S_3$ in $A_5$ normalizing a three. There are ten conjugate subgroups and fifteen involutions, each belonging to two subgroups by counting the three involutions in each. Formula (3) gives $4/5$ on the right, agreeing with consecutive degrees five and four and the degree-five value one on involutions. Those values follow directly from the permutation representations on five letters and on the six Sylow 5-subgroups after removing constants. Both actions are doubly transitive, since the normalizer of a five acts transitively on the other five Sylow subgroups. An involution fixes one letter and two Sylow 5-subgroups, the latter also by double counting.

## 3. A cyclic Sylow 2-subgroup

Use now the hypotheses of [TwoPart](TwoPart.md). Set $D=H/O_{3'}(H)$, so $|D|_2\ge4$. If a Sylow 2-subgroup $B$ of $D$ is cyclic then $D$ has **no** quotient $S_3$. Indeed every involution in $D$ is a square in a cyclic Sylow subgroup, so has trivial image under every sign map to a group of order two. This also kills the sign image of every involution of $H$, contradicting §2 if such a quotient exists.

A cyclic Sylow subgroup $B$ of order $2^a$ has a normal odd complement $J$ in $D$. One can use the transfer criterion of [Intersections, §3](../../B7/Intersections.md) since on every nonidentity subgroup of $B$ the automorphism group is a 2-group. Thus $D=J\rtimes B$ with $J$ solvable by Odd Order. There is neither a trivial nor a sign summand for $B$ on
$$
                              J/J'J^3                              \tag{4}
$$
over $\mathbf F_3$. Indeed an invariant codimension-one kernel with trivial action on the quotient gives a three-quotient of $D$, impossible by [Three, §1](Three.md). The nontrivial linear action gives an $S_3$ quotient. Splitting holds by averaging over $B$. Consequently (4) has even dimension. A nontrivial root of unity of 2-power order other than $-1$ has even orbit length under cubing, since already modulo four the order of three is two.

If a Sylow 3-subgroup $P$ of $D$ is abelian, we get a contradiction. Indeed $O_{3'}(D)=1$ and solvability give a self-centralizing Fitting subgroup $O_3(D)$, so $P=O_3(D)$ and $C_D(P)=P$. Then $D/P$ embeds into $\operatorname{GL}_3(3)$ by the action on $P/\Phi(P)$, since the Frattini kernel is a 3-group and $P$ has rank three. Thus the odd part of $|D/P|$ divides thirteen. If thirteen occurs, the odd normal complement modulo $P$ has order thirteen. Its generator acts irreducibly, with exponents $1,3,9$ relative to one eigenvalue. The 2-group $B$ centralizes it because its normalizer can act on the eigenvalues only by powers of three modulo thirteen, a group of order three. It follows that $B$ is a subgroup of $\mathbf F_{27}^{\times}$, impossible since its 2-part is two. Thus $P=J$. But (4) then has dimension three, excluded above. This proves
$$
          P\text{ abelian}\quad\Longrightarrow\quad
                    B\text{ noncyclic under the hypotheses of TwoPart}.
$$

## 4. Scope

The involution statement applies separately to every quotient map. Two maps need not have the same representatives of an involution class in $H$. No assertion that a chosen involution of $H$ maps to a reflection is made. Formula (3) counts cosets, so it remains valid when several $H$-classes contribute.

The calculation uses the simultaneous splitting field of Volume I for the ordinary rows and rational operations on their integer degrees and involution values. The only roots used explicitly are powers of a primitive $p$th root. Thus the class averages and the integral-coordinate norm calculation do not require an analytic argument. The nonabelian Sylow 3-subgroup case with cyclic $B$ is left open by §3.
