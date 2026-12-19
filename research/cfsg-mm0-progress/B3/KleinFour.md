
# B3.8 · The Klein four case and its odd centralizer

Let $G$ be a nonabelian simple group with Sylow subgroup $P=\langle t,u\rangle\simeq C_2^2$. Suppose $G$ has no strongly embedded subgroup. Write
\[
 H=C_G(t),\qquad U=O(H),\qquad B=C_U(u),\qquad
 I=\{x\in U:x^u=x^{-1}\},\qquad m=[U:B],\quad r=[G:H].
\]

**Theorem.** If $\gcd(m,r)=1$, then $B\le U'$. In particular suppose that $I$ is a subgroup and $C_G(x)\le H$ for every $x\in I\setminus\{1\}$. Assuming odd-order solvability in this last application, $G$ is $\operatorname{PSL}_2(4m\pm1)$ for a parameter which is a prime power.

The first assertion uses no odd-order solvability. The second can use just the existence of a nontrivial linear character of $B$ when $B\ne1$. The argument gives a restricted local-to-global step for B3, with the local conditions on $I$ and its centralizers still to be supplied in general. The comparison is with the four-group case of the [Bender–Glauberman character argument](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/BenderGlauberman/TheoremC.lean) and the [local configuration in Gorenstein–Walter](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/GorensteinWalter/Section2/Lemma22.lean). Here the separation of character columns uses only reduction of virtual characters of $B$ modulo two.

## 1. Conjugacy and integral columns

By [B3.3 §1](AbelianSylow.md), $H=U\rtimes P$, all involutions of $G$ are conjugate, and $N_G(P)$ cycles the three involutions. Since $t$ is central in $H$, $C_G(P)=B\times P$. The group $B$ is characteristic in this centralizer and is normalized by $N_G(P)$. If $m=1$, then $H=C_G(P)$ and the involutions in $H$ are just $P\setminus\{1\}$. Distinct conjugates of $P$ would intersect trivially since $C_G(v)=H$ for all $v\in P\setminus\{1\}$, and $N_G(P)$ would be strongly embedded. Hence $m>1$.

Every member of $I$ is the commutator $v^{-1}v^u$ of some $v\in U$, since on $I$ the map is $v\mapsto v^{-2}$, a bijection by odd order. Its fibres in $U$ are the left translates $Bv$ of size $|B|$. Hence $|I|=m$. Also $U=BI$ uniquely since $I$ supplies all commutator values and hence representatives of the fibres.

For $\chi\in\operatorname{Irr}(G)$ write $d_\chi=\chi(1)$ and $h_\chi=\chi(t)$. For $\theta\in\operatorname{Irr}(U)$ put
\[
 q_\theta(\chi)=\frac1{|U|}\sum_{k\in U}\chi(tk)\overline{\theta(k)}.
\]
These are integers, since the $+1$ and $-1$ spaces of $t$ are $U$-invariant and the coefficient is a difference of multiplicities. Write $\theta^u(k)=\theta(k^u)$. We have $q_{\theta^u}=q_\theta$. The virtual character $Y_\theta=\sum_\chi q_\theta(\chi)\chi$ vanishes off the conjugates of $tU$ and has values
\[
                Y_\theta(tk)=2(\theta(k)+\theta^u(k)).
\]
Indeed $tk,tl$ are conjugate only by a member of $H$ since their 2-part is $t$. Ordinary column orthogonality counts the conjugators in $H$, whose action on $U$ is via $U$ and $u$. In particular
\[
  q_\theta\cdot d=0,\quad q_\theta\cdot h=4\theta(1),\quad
  q_\theta\cdot q_\psi=2\big([\theta=\psi]+[\theta^u=\psi]\big). \tag{1}
\]
Take one representative per $u$-orbit. The columns are orthogonal. A nonfixed orbit gives two signed entries, of opposite sign and equal underlying degrees by $q_\theta\cdot d=0$. A fixed orbit gives four signed entries since one entry of magnitude two is impossible by that same identity.

## 2. Correspondence with characters of $B$

For fixed $\theta$ let $e=\theta(1)$ and extend $\theta$ to $L=U\rtimes\langle u\rangle$. This is a finite index-two calculation. Induction has norm squared two and restricts to $2\theta$, so each of the two distinct constituents restricts to $\theta$. For one extension $\tilde\theta$, put
\[
                       \beta_\theta(b)=\tilde\theta(ub)
                       \qquad(b\in B).
\]
This is a virtual character of $B$ by the eigenspaces of $u$. Every element of $uU$ is conjugate in $L$ to a member of $uB$, by putting its involution part into $\langle u\rangle$. Conjugacy of $ub,ub'$ then reduces to $B$-conjugacy of $b,b'$, and the centralizer of $ub$ in $L$ has size $2|C_B(b)|$. Therefore
\[
 \langle\beta_\theta,\beta_\psi\rangle_B
   =\frac1{|U|}\sum_{v\in U}
       \tilde\theta(uv)\overline{\tilde\psi(uv)}
   =[\theta=\psi].
\]
The last equality subtracts the $U$ contribution from ordinary orthogonality in $L$. Thus $\beta_\theta=\pm\nu_\theta$ for distinct irreducibles $\nu_\theta$ of $B$. The eigenspace formula gives
\[
                    \theta|_B\equiv\nu_\theta\pmod2             \tag{2}
\]
in integer character multiplicities.

We shall use a strict degree bound if $\nu_\theta$ is linear:
\[
                             e<m.                              \tag{3}
\]
Indeed $\theta$ occurs in $\operatorname{Ind}_B^U\nu_\theta$ by (2). This induced character of degree $m$ is reducible. To see this without any induction machinery beyond the finite sum formula, take its inner product on restriction to $B$ with $\nu_\theta$. Split the sum into $B$ double cosets. A representative $x$ contributes 1 if the two linear characters on $B\cap B^x$ obtained by transport agree and 0 otherwise, by linear orthogonality. Explicitly, in the formula
\[
 \frac1{|B|^2}\sum_{g\in U}\;
   \sum_{b\in B\cap B^g}
       \overline{\nu_\theta(b)}\nu_\theta(gbg^{-1})
\]
the inner sum is either zero or $|B\cap B^g|$, and the double coset size is $|B|^2/|B\cap B^g|$. The identity coset contributes 1. For any $x\in I\setminus\{1\}$, $x\notin B$ and $B\cap B^x=C_B(x)$. Indeed $b$ and $xbx^{-1}$ fixed by $u$ imply that $x^2$ centralizes $b$ and hence $x$ does. This supplies a second contribution and proves (3).

## 3. Squaring the involution class

Let $\tau=8m^2/r$. We claim
\[
 \sum_\chi q_\theta(\chi)\frac{h_\chi^2}{d_\chi}=
 \begin{cases}
  0&\theta^u\ne\theta,\\
  \tau\,\nu_\theta(1)^2/\theta(1)&\theta^u=\theta .
 \end{cases}                                                  \tag{4}
\]
Compute the trace of the square of the sum of all $r$ involutions in $Y_\theta$ and divide by $r^2$. A product with 2-part $t$ is inverted by each factor, so both centralize $t$. In $H/U$ their images must be $u,tu$ in either order. All involutions with these images are $ux,tuy$ with $x,y\in I$. Each ordering gives the multiset of products $t x^{-1}y$. Counting all $r$ choices of the 2-part gives the left side of (4) as
\[
                      \frac8r\sum_{x,y\in I}\theta(x^{-1}y).
\]
Here the sums for $\theta^u$ and $\theta$ are equal since $u$ permutes $I$.

For a representation $\rho$ of character $\theta$ the average of $\rho(x)$ over $I$ equals
\[
               \frac1{|U|}\sum_{v\in U}\rho(v)^{-1}\rho(v^u).
\]
It vanishes when $\theta^u\ne\theta$ by the intertwining calculation. In the fixed case put $A=\tilde\rho(u)$ for the extension above. The average is $(\operatorname{tr}A/e)A$ by averaging conjugates of $A$, since $A^2=1$. As $I$ is inverse-closed, the average of $\theta(x^{-1}y)$ is the trace of the square of this matrix, giving (4).

If $\theta$ is nonfixed, the two entries of $q_\theta$ can be ordered $1,-1$. Equations (1) and (4) give $h_1=2e$, $h_2=-2e$ since the degrees coincide. These two rows occur in no other column. Indeed the sum of the squares of the normalized column entries at any row is strictly less than 1. The perpendicular degree column has a nonzero entry there, so this follows by ordinary rational projection onto the orthogonal integer columns. A nonfixed column uses $1/2$ and each fixed column $1/4$, permitting at most one extra fixed column. Such a column would change $h_1$ or $h_2$ by a nonzero signed degree in the expansion
\[
               h_\chi=\sum_{\psi\in\operatorname{Irr}(U)}
                               q_\psi(\chi)\psi(1).
\]
The two members of the nonfixed orbit already account for its full value.

## 4. Separation by normalizer orbits

Let $n\in N_G(P)$ send $t$ to $u$. Conjugation by $n$ permutes the irreducibles of $B$ by a permutation $\alpha$ of order dividing three, since $n^3\in C_G(P)=B\times P$. For a row $\chi$ meeting fixed columns put $f(b)=\chi(tb)$ on $B$. By (2) the odd coefficients of this virtual character are precisely the labels $\nu_\theta$ of the columns meeting the row. Since $\chi(tb)-\chi(ub)$ is twice a virtual character of $B$ and conjugation by $n$ relates these two functions, that label set is a union of $\alpha$-orbits.

In fact it is a single orbit. The key is that two elements of $B$ conjugate in $G$ are conjugate by $N_G(P)$, since the transporter can be adjusted within the centralizer of the target using its two Sylow subgroups. Take an $\alpha$-orbit $\mathcal O$ and the ordinary central idempotent of $B$
\[
             z_{\mathcal O}=\frac1{|B|}
                 \sum_{b\in B}\sum_{\nu\in\mathcal O}
                         \nu(1)\overline{\nu(b)}\,b.
\]
Its coefficients are constant on the intersections with $B$ of $G$-classes. Extend them to those whole classes and put zero elsewhere, giving a central element $z$ of the group algebra of $G$. All its indices are odd-order elements, with coefficients in $\mathbb Z_{(2)}[\zeta]$ for a common cyclotomic root $\zeta$.

Let $f_z(b)=\chi(tb z)$ by linear extension. Since $z$ is central, this is a scalar multiple of $f$. Modulo two, for any $b\in B$, the terms of this sum on each nontrivial $P$-orbit of indices cancel because $P$ centralizes $tb$. The remaining indices are the odd-order members of $C_G(P)$, precisely $B$. Consequently
\[
                     f_z(b)\equiv\chi(tb z_{\mathcal O})\pmod2.
\]
The right side is the projection of $f$ onto its $\mathcal O$-constituents by the two eigenspaces of $t$. Taking the scalar product with any $\nu\in\operatorname{Irr}(B)$ preserves congruence since $|B|$ is odd. If two odd multiplicities of $f$ lay respectively inside and outside $\mathcal O$, the two corresponding coefficient pairs of $(f,f_z)$ would have determinant 1 modulo two. Their determinant is exactly zero by scalar proportionality. Here reduction uses just the polynomial ring modulo the cyclotomic polynomial and two, in which 1 is nonzero. This proves the single-orbit assertion.

Thus a fixed column whose label is fixed by $\alpha$ has four rows supported on that column alone. A label moved by $\alpha$ gives three columns on the same four rows. All their entries there are signs and the columns are mutually orthogonal. For these three columns the product of their signs in each row is a fourth sign column perpendicular to them, since the product of any two columns sums to zero. The degree vector on these four rows is perpendicular to all three, so it is a scalar multiple of the fourth sign column. The degrees are positive. Hence the four degrees are equal to some $d$ and the product of the three signs is constant, say $\epsilon$. Writing $e_1,e_2,e_3$ for the three $U$-degrees and $v$ for the common $B$-degree gives from (4)
\[
          \frac{8\epsilon e_2 e_3}{d}
                      =\frac{8m^2 v^2}{r e_1},
 \qquad \epsilon=1,\qquad d=\frac{r e_1e_2e_3}{m^2v^2}.       \tag{5}
\]
Indeed $h$ on these rows is the sum of the three signed columns weighted by $e_i$. In its square only the cross term of the other two columns contributes against the first one.

## 5. Excluding a linear constituent from the odd centralizer

First consider $\theta=1_U$, with fixed label $1_B$. Its four rows have $h_\chi=q_\theta(\chi)=\pm1$ and $\chi(tk)=h_\chi$ for all $k\in U$. For any $v\in P\setminus\{1\}$ and $k\in U$, $vk$ is conjugate to $v$ times an odd-order member of $C_G(v)$, by its 2-part in $\langle v\rangle U$. The odd-order members of $C_G(v)$ belong to its normal odd complement. Thus all these rows satisfy $\chi(vk)=\chi(v)$ by conjugacy with the case $v=t$. As in B3.6 §4 the complementary space to the $U$-fixed space restricts to a positive multiple of the regular character of $P$ for each nonprincipal row, since $U\ne1$. Hence each such degree is at least four.

All rows satisfy $d_\chi\equiv h_\chi\bmod4$ since the three involutions are conjugate and $(d_\chi-h_\chi)/4$ is the multiplicity of any nontrivial linear character on $P$. Thus in the principal column each signed degree $q_\theta(\chi)d_\chi$ is 1 modulo four. A negative one is at most $-7$. Among the three nonprincipal signed degrees at most two are negative unless all three are negative, which is impossible since their sum is $-1$. Applying (4) gives
\[
                        \tau\ge 1-2/7=5/7.                    \tag{6}
\]

Suppose $B\not\le U'$. Choose a linear character of $U/U'$ nontrivial on the image of $B$. Multiplying by its $u$-conjugate gives a $u$-fixed linear $\theta$ nontrivial on $B$, since $B$ has odd order and $u$ centralizes it. The corresponding $\nu_\theta$ is nontrivial linear by (2).

If its label is fixed by $\alpha$, the four rows of the column are disjoint from the principal column and have $h_\chi=q_\theta(\chi)$. Each positive signed degree is at least five by the congruence and perfectness. At most three can be positive since the signed degrees sum to zero. Thus (4) gives $\tau\le3/5$, contrary to (6).

If its label is moved by $\alpha$, use (5) with $v=e_1=1$. For $\gcd(m,r)=1$ the integer $d$ forces $m^2\mid e_2e_3$. This is impossible by (3). This proves $B\le U'$ under the coprimality hypothesis.

## 6. Application when $I$ is a subgroup

If $I$ is a subgroup, it is abelian since $u$ inverts it. It is normalized by $B$ and therefore normal in $U=IB$. For $x\in I\setminus\{1\}$ assume $C_G(x)\le H$. The only involution of $H$ centralizing $x$ is $t$, since all others have form $uy$ or $tuy$ with $y\in I$ and invert $I$. Hence $I$ acts freely by conjugation on the $r-1$ involutions other than $t$. This proves $m\mid r-1$, and in particular $\gcd(m,r)=1$.

Now $B\le U'$ and $U/I\simeq B$ give $B=B'$. By B1 or just solvability of $B$ one gets $B=1$. Therefore $H$ is generalized dihedral on $T=I\times\langle t\rangle$ of order $2m$. The last paragraph of [B3.7](TorusRecognition.md) gives the intersection property from the assumed centralizers. That theorem gives the claimed isomorphism, and the model conversions in [B3](B3.md) supply the exact catalogue witness.

The local hypothesis $C_G(x)\le H$ is sufficient throughout this application. It is enough to test it on nonidentity prime-order elements of $I$, by taking powers.

## 7. Arithmetic cost and remaining scope

All groups here are table sections or subgroups of the original table. The virtual character columns use only finite sums, eigenspaces of involutions and the ordinary character list of [v2 §27](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex). In §2 index-two extension is realized by testing the constituents of the finite induced character. In §4 the central element is built by loops over the classes and the action of $n$ on the finite list. Reduction modulo two uses odd denominators and finite polynomial division, and no choice of a prime ideal is needed. In §5 one can enumerate the linear character labels of $U/U'$ and test the image of $B$. Every count is bounded by the lengths of finite subgroup, coset, element or character lists. These give primitive recursive predicates for the induction steps.

This proof leaves the cases where the local hypothesis of §6 fails. It also gives the unconditional constraints (1), (4), (5), (6) for any proposed counterexample of Sylow order four without strong embedding.
