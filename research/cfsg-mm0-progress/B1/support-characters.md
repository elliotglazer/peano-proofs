# B1. Character bounds on the two supporting subgroups

This paper supplies the character calculations for the
[ordered-pair theorem](ordered-pair.md). It uses
[the reciprocal character estimate](paired-characters.md), including
its notation and results through Section 5. In particular, \(G\) is
perfect of odd order and \(q<p\) are odd primes. The signed
irreducibles \(\eta_{ij}\) have \(q\) rows and \(p\) columns. Write
\[
 C_j=\sum_i\eta_{ij},\quad R_i=\sum_j\eta_{ij},\qquad
 x_i=\eta_{i0},\quad y_j=\eta_{0j}.
\]
The symbols \(C_j\) with an index denote the column sums, distinct
from the subgroup \(C=C_U(P)\). The calculation works even when
the reciprocal side has an action kernel \(C'\). As before,
\(u=|U/C|\), \(v=|V/C'|\).

## 1. Two integral virtual characters

For \(j\ne0\) abbreviate \(Y_{\lambda_j}\) to \(Y_j\), where
\(\lambda_j\) is the \(B\)-fixed extension of \(\beta_j\) to \(F\).
For distinct nonzero \(j,k\),
\[
                         Y_j-Y_k=C_j-C_k.                           \tag{1}
\]
Indeed the two orbits differ. Both stabilizers in \(S/F=D\rtimes B\)
equal \(B\), so a conjugating element would normalize \(B\) and thus
belong to \(B\), by its free action on \(D^\#\). The squared norm
on the left is \(2q\) by (4) of the reciprocal estimate. At every
cell of column \(j\), its coefficient is \(1\bmod q\), and at every
cell of column \(k\) it is \(-1\bmod q\), by (3) there. The norm
forces the claimed coefficients since \(q\) is odd. All other
coefficients vanish.

Outside \(\mathcal F\cup\mathcal W\), the values \(y_j(z)\) agree
for \(j\ne0\). Indeed the left side of (1) vanishes there and (2)
of the reciprocal estimate gives \(C_j-C_k=q(y_j-y_k)\) off
\(\mathcal W\). The common value is an integer. The power
automorphisms permute the indices, so the value is rational, and
character values are in \(\mathbb Z[\zeta_{4|G|}]\).
Reciprocally all \(x_i(z)\), \(i\ne0\), agree and are integers
outside \(\mathcal K\cup\mathcal W\).

Define
\[
                      Z=(Y_j-C_j+C_0)/q \qquad (j\ne0).
\]
It is independent of \(j\) by (1) and fixed by all power changes.
It is an **integral virtual character**. To see this, extend
\(\lambda_j\) to \(FB\) by making it trivial on \(B\), and put
\[
       I=\operatorname{Ind}_{FB}^G(\widetilde\lambda_j-1).
\]
On inducing first to \(S\), the resulting function on \(F\) is a
sum of \(u\) conjugates of \(\lambda_j-1\), hence agrees with
\(Y_j/q\) on \(F\). It vanishes on \(PU\setminus F\).
Every element of \(S\setminus PU\) is \(S\)-conjugate into
\(AB^\#\). First conjugate the image in \(U\rtimes B\) into \(B^\#\)
by freeness, then use \(P=A\times[P,B]\). For \(ab\in AB^\#\) there
is just one returning \(FB\)-coset, by freeness on \(D^\#\). The
value is \(\beta_j(a)-1\), zero for \(a=1\).
The trivial intersections for \(F^\#,W_0\) now give \(I=Y_j/q\)
on \(\mathcal F\), \(I(ab)=\beta_j(a)-1\) on \(W_0\), and zero
elsewhere off the two saturations. For the \(W_0\) computation, the
set induced from \(S\) is the union of its \(S\)-conjugates, and
an element returning a generator into this union belongs to \(S\).
Since
\[
 C_j-C_0=\sum_{i\ne0}X_{ij}+q(y_j-1),\qquad
 \sum_{i\ne0}X_{ij}(ab)=-q(\beta_j(a)-1)\quad(ab\in W_0),
\]
it follows that \(Z=I-y_j+1\).

Write \(Z_{\rm out}\) for the component on irreducibles outside
the signed array. Then
\[
               [Z,1]=0,\qquad \|Z_{\rm out}\|^2\le (u-1)/q.        \tag{2}
\]
The first assertion follows from the definition. Since \(Z\) vanishes
on \(\mathcal W\), its array coefficients are \(r_i+s_j\) with
\(r_0=s_0=0\). All \(s_j\) at nonzero indices have one value \(s\)
by invariance. Expanding \(\|Y_j\|^2=q(u+1)\) yields
\(\|Z\|^2+2s=(u-1)/q\). Row 0 alone contributes \((p-1)s^2\)
to the squared norm, and \((p-1)s^2+2s\ge0\) for integral \(s\).
This proves (2). Interchanging the two sides supplies \(Z'\)
with \([Z',1]=0\), \(\|Z'_{\rm out}\|^2\le(v-1)/p\).

## 2. Character families supplied by a subgroup

We use a finite nilpotent group \(H\) of order \(h>1\) with a
group \(E\) of order \(e>1\) acting freely on \(H^\#\).
In our applications \(e\in\{q,p,pq\}\). Both \(h,e\) are odd.
Use one index \(a\) per \(E\)-orbit of nonprincipal irreducibles
of \(H\), with degree \(d_a\) and dual index \(a^*\).
The orbits have length \(e\), and \(a^*\ne a\), by the class
permutation argument of [the noncovering proof, §4](odd-order.md).
Write \(A_H=|H/H'|\). Thus
\[
        \#\{a:d_a=1\}=(A_H-1)/e,\qquad
        \sum_a d_a^2=(h-1)/e.
\]

Every \(d_a\) divides \(h\). For an irreducible \(\gamma\) of degree
\(d\), the scalar of a class sum with class \(L\) and representative
\(x\) is \(|L|\gamma(x)/d\), by scalarity and trace. This scalar
is integral over \(\mathbb Z\) since the class sum acts by an
integer matrix in the regular basis. Summing its product with
\(\overline{\gamma(x)}\) over the classes gives \(h/d\) by
orthogonality. This rational algebraic integer is integral. For a
finite verification of closure under sums and products, use tensor
products of the integral matrices with chosen eigenvalues, letting
the factors act in separate tensor positions on a common eigenvector.
Use root-of-unity companion matrices for character values written
as sums of roots. The rational root test applies to the resulting
monic polynomial. In particular, the \(d_a\) are odd.

We require integral virtual characters \(\alpha_a\) supported on a
common set \(\mathcal H\) disjoint from
\(\mathcal F,\mathcal K,\mathcal W\), with
\[
 \begin{split}
 [\alpha_a,1]&=-d_a,\qquad
 \overline{\alpha_a}=\alpha_{a^*},\\
 [\alpha_a,\alpha_b]&=[a=b]+e\,d_a d_b.                              \tag{3}
 \end{split}
\]
Here are the two constructions used below.

* For a nilpotent subgroup \(H\) with
  \(N_G(H)=H\rtimes E\) split Frobenius and \(H^\#\) having trivial
  intersections outside this normalizer, take
  \(\alpha_a=\operatorname{Ind}_H^G(\gamma_a-d_a)\) and
  \(\mathcal H=(H^\#)^G\), the union of its conjugates.
  Equation (3) is [the noncovering proof, (1)](odd-order.md).
* Suppose \(J=PU\) has trivial intersections outside \(S\).
  Use \(H=J/F=D\), \(E=B\), inflate each \(\gamma_a\) to \(J\)
  and take \(\alpha_a=\operatorname{Ind}_J^G(\gamma_a-1)\).
  Now \(\mathcal H=(J\setminus F)^G\). The returning conjugates
  on \(J^\#\) are indexed by \(S/J=B\), so the same inner product
  computation applies using the quotient characters. We also use
  the reciprocal construction with \(QV,K,D',A\).

For the second construction the new support misses \(\mathcal F\)
by trivial intersections and normality of \(F\) in \(S\), and
misses \(\mathcal W\) by element orders. In its applications
\(K=Q\), so it misses \(\mathcal K\) since \(q\nmid|J|\).
In the reciprocal application we have \(F=P\).

Equation (3) implies
\[
               \alpha_a-\alpha_{a^*}=\rho_a-\bar\rho_a              \tag{4}
\]
for an irreducible \(\rho_a\ne1\), by the antisymmetric norm 2.
The pairs for different unordered indices are disjoint, and we
choose \(\rho_{a^*}=\bar\rho_a\). No such pair occurs in the array.
Indeed a nonzero array coefficient of the difference, with principal
coefficient zero, would cost at least \(\min(p,q)>2\) as in
[the reciprocal estimate, §4](paired-characters.md).

For any one \(\alpha=\alpha_a\) of degree parameter \(d=d_a\), its
coefficients at \(1,x_i,y_j,\eta_{ij}\), for \(i,j\ne0\), respectively
have the form
\[
                      -d,\quad a_0,\quad b_0,\quad a_0+b_0+d.       \tag{5}
\]
The constancy along the axes follows from Section 1 on \(\mathcal H\),
and the last entry follows by orthogonality to \(X_{ij}\).
By (4) its own pair costs at least 1, so
\[
 d^2+(q-1)a_0^2+(p-1)b_0^2+
      (q-1)(p-1)(a_0+b_0+d)^2\le e d^2.                              \tag{6}
\]
Disjoint supports give \([\alpha,Y_j]=0\), and the difference of
the column sums in (5) is \(q(b_0+d)\). Thus
\[
                  [\alpha,Z]=-b_0-d,\qquad
                  [\alpha,Z']=-a_0-d .                              \tag{7}
\]

## 3. Extending a common character identity

The identity sought in this section has the form
\[
        \alpha_a=\chi_a-d_a\Xi,\quad [\Xi,\chi_a]=0,\quad
        \|\Xi\|^2=e,\quad [\Xi,1]=1,\quad \bar\Xi=\Xi .               \tag{8}
\]
Here \(\Xi\) is integral virtual and each \(\chi_a\) is a signed
irreducible on the pair in (4), with \(\chi_{a^*}=\bar\chi_a\).
Consequently the \(\chi_a\) are mutually orthogonal.

**Lemma 3.1.** If \(m=(A_H-1)/e>e+1\), identity (8) holds on
all the linear indices.

*Proof.* For two linear indices \(a,b\) from different pairs, the
squared norm of \(\alpha_a-\alpha_b\) is 2. Its inner products with
\(\rho_a-\bar\rho_a\) and \(\rho_b-\bar\rho_b\) are 1 and \(-1\),
respectively. It therefore has a single unit on each pair and
no other entries. For a fixed pair the coordinates of all other
linear rows agree there, by comparing any two such rows, using
(4) for dual rows. Off all linear pairs the coordinates agree
throughout. Put these common entries into \(-\Xi\). Each row differs
from \(-\Xi\) by a single signed unit on its own pair. Duality makes
\(\Xi\) real and the units dual. Its principal entry is 1.
Writing these units as \(\chi_a\), the norm formula gives
\(\|\Xi\|^2=e+2t\) for the same integer \(t=[\Xi,\chi_a]\) at every
linear index. But \(1+mt^2\le e+2t\) forces \(t=0\) since
\(m>e+1\). \(\square\)

**Lemma 3.2.** Suppose (8) holds at all smaller degrees, and that
\(d=d_a>1\). Put \(L_d=\sum_{d_b<d}d_b^2\). Then
\[
            L_d\ge(d^2-1)/e,\qquad
            L_d>2d\ \Longrightarrow\ \text{(8) holds at }a.         \tag{9}
\]

*Proof.* Choose a quotient \(X\) of \(H\) of smallest order admitting
an irreducible of degree at least \(d\). Its center is nontrivial by
nilpotence. The contribution from the center to the character norm
shows \([X:Z(X)]\ge d^2\), since all central elements act by scalars.
All characters of the proper quotient \(X/Z(X)\) have smaller
irreducible degrees by minimality. Inflating and counting squares
of nonprincipal degrees proves the first inequality. The list of all
smaller degrees is \(E\)-invariant even if the chosen quotient is not.

Put \(\Delta=ed+[\alpha_a,\Xi]\). Then
\[
 \|\alpha_a+d\Xi\|^2=1+2d\Delta,\qquad
 [\alpha_a+d\Xi,\chi_b]=d_b\Delta\quad(d_b<d)
\]
by (3) and (8). The integer \(\Delta\) is nonnegative. The
antisymmetric difference on the pair of \(a\) still costs at least
1 since \(\Xi\) is real. Thus \(2d\Delta\ge L_d\Delta^2\).
If \(L_d>2d\) this forces \(\Delta=0\), and the norm 1 leaves
precisely the signed unit on the required pair. Its orthogonality
to \(\Xi\) follows from the definition of \(\Delta\). The same
argument on the dual gives its dual unit. \(\square\)

Two useful consequences follow.

1. If \(A_H>4e^2\), (8) holds at every degree. Indeed \(m\ge4e\).
   Use Lemma 3.1 and then (9), with \(L_d\ge m\) for \(d<2e\)
   and \((d^2-1)/e>2d\) for \(d\ge2e+1\). The degree \(2e\)
   is even.
2. If \(e=q\), (8) holds with \(\Xi=C_0\), regardless of \(A_H\).
   For \(d=1\), (6) forces \(b_0=0,\ a_0=-1\), since \(p>q\).
   The array already costs \(q\), so the only remaining entry is a
   signed unit on the pair of \(a\). This proves the start of (8).
   At a later degree, \(\Delta=(q-1)(d+a_0)\) in Lemma 3.2.
   Column 0 of \(\alpha_a+dC_0\) costs \(\Delta^2/(q-1)\) in
   addition to the pair of \(a\) and the smaller units. If
   \(\Delta>0\), it is at least \(q-1\), so
   \[
                2d\ge (q-1)(d^2-1)/q+1 .
   \]
   This is false already for \(q=d=3\), and the right side minus
   the left increases thereafter for \(q,d\ge3\).

## 4. Cyclic subgroups and abelianization

**Lemma 4.1.** Suppose \(E\) is cyclic. Let \(X\le H\) be cyclic
of order \(x>1\), normalized by a subgroup \(B_0\le E\) of prime
order \(l\). If \(A_H<(2e+1)^2\), then \(x\) is a prime \(r\)
and either \(H=X\) or \(A_H\ge x^2\).

*Proof.* Every nontrivial \(E\)-invariant section of \(H\) has order
at least \(2e+1\), by oddness and the free action on such sections
from [the noncovering proof, Lemma 2.2](odd-order.md).
Hence \(H/H'\) is elementary abelian and irreducible for \(E\).
Indeed a proper nontrivial invariant subgroup there would give two
sections with product of orders at least \((2e+1)^2\).
By nilpotence \(H\) is an \(r\)-group for one prime \(r\), since
each Sylow factor has nontrivial abelianization. Thus \(x\) is a
power of \(r\). By freeness on the characteristic subgroup of order
\(r\) in \(X\), \(l\mid r-1\).

On \(H/H'\) a generator \(b\) of \(B_0\) acts by a scalar
\(\omega\in\mathbb F_r^\times\) of order \(l\). Indeed the \(l\)-th
roots split over this field, and the eigenspaces are invariant under
the abelian \(E\). Put \(J_1=H,\ J_{i+1}=[J_i,H]\). On the elementary
abelian quotient \(J_i/J_{i+1}\), \(b\) acts by \(\omega^i\).
To verify this, commutation induces a biadditive map
\[
            (J_i/J_{i+1})\times(H/H')
                         \longrightarrow J_{i+1}/J_{i+2}
\]
whose image generates the target. In the indicated quotient all
such commutators are central, so the two product expansions are
additive and the second argument kills \(H'\). This proves both
the exponent and the scalar formula by induction. At \(i=l\) the
scalar is 1, forcing the quotient to be trivial by freeness and
hence \(J_l=1\) by nilpotence.

If \(z\) generates \(X\), then \(z^b=z^j\) for some integer \(j\).
Take the last term \(J_i\) containing \(z\), so
\(j\equiv\omega^i\bmod r\) and \(1\le i<l\).
If \(z^r\ne1\), its last term is strictly deeper because the quotient
is elementary abelian. Yet the same \(j\) acts on \(z^r\), impossible
since the scalars \(\omega,\ldots,\omega^{l-1}\) are distinct.
Thus \(x=r\).

If \(H\) is cyclic, it equals \(H/H'\) and has prime order, so
\(H=X\). Otherwise \(A_H\ge r^2\), since a finite \(r\)-group with
cyclic abelianization is cyclic. Indeed a lift of a generator would
generate the group. Any maximal subgroup containing that lift also
contains \(H'\), since maximals of an \(r\)-group are normal of
index \(r\). \(\square\)

In applying Lemma 4.1 it suffices for \(B_0\) to normalize \(X\).
This distinction matters on each side of the pair.

**Lemma 4.2.** Assume the numerical facts established in
[the ordered-pair theorem, §2](ordered-pair.md), in particular
\[
          u>p,\qquad v=(q^p-1)/(q-1)>2p q^2,\qquad qv>pu.
\]
Suppose \(E\) is cyclic and \(H\) contains a cyclic subgroup of
order \(v\) normalized by the subgroup of order \(p\) in \(E\).
Identity (8) holds in either of the following cases.

* \(e=p,\ h\ge v\).
* \(e=pq,\ h\ge(2p+1)v\).

*Proof.* In the first case \(v>4p^2\). For \(p=5\) use \(v=121\).
For \(p\ge7\), \(v>3^{p-1}>4p^2\) by induction. In the second case
\(h\ge(2p+1)v>4p^2q^2\). Thus \(h>4e^2\) and \(v>2e\) in both cases.
If \(A_H\le4e^2\), Lemma 4.1 gives either \(A_H=h\) or
\(A_H\ge v^2\), both impossible. Apply Section 3. \(\square\)

## 5. Parity and the norm outside the supporting set

Suppose (8) holds throughout, and let \(a_0,b_0\)
be the entries of (5) for a linear row. They are independent of
that row since the \(\chi_a\) lie off the array. For degree \(d_a\)
the entries are multiplied by \(d_a\). By (7),
\[
                   [Z,\chi_a]=d_a([Z,\Xi]-b_0-1).
\]
The integer \([Z,\Xi]\) is even since both characters are real,
\([Z,1]=0\), and every nonprincipal irreducible has a distinct dual.
If \(b_0\) is even each coefficient has absolute value at least
\(d_a\). Apply (2) to the distinct signed irreducibles and argue
reciprocally with \(Z'\) to obtain
\[
 \begin{split}
 b_0\text{ even}&\ \Longrightarrow\ (h-1)/e\le (u-1)/q,\\
 a_0\text{ even}&\ \Longrightarrow\ (h-1)/e\le (v-1)/p.             \tag{10}
 \end{split}
\]

For any subset \(X\) of \(G\), write
\(\|\Xi\|_X^2=|G|^{-1}\sum_{z\in X}L(\Xi(z))\), using the rational
norm of [the reciprocal estimate, §2](paired-characters.md).
One more consequence of (8) is
\[
                         \|\Xi\|_{G\setminus\mathcal H}^2\le e/h.    \tag{11}
\]
Indeed \(\sum_a d_a\alpha_a\) has squared norm \(s h\) by (3),
where \(s=(h-1)/e\). Its inner product with \(\Xi\) is \(-es\).
It is supported on \(\mathcal H\), giving
\(\|\Xi\|_{\mathcal H}^2\ge e^2s/h=e(h-1)/h\)
by projection. In both constructions of Section 2 the density of
\(\mathcal H\) is \((h-1)/(eh)\) by trivial intersections.
The densities of \(\mathcal F,\mathcal K,\mathcal W\) are, respectively,
less than \(1/(qu),1/(pv)\), and equal to
\((p-1)(q-1)/(pq)\) for the last set.

### 5.1. A supporting subgroup of order at least \(v\)

**Proposition 5.1.** Suppose the hypotheses of either case of Lemma
4.2 hold. Then the family (3) cannot exist.

*Proof.* When \(e=p\), (10) and \(qv>pu\) show that \(b_0\) is
odd. Equation (6) with \(d=1\) forces \(a_0=0,\ b_0=-1\).
These entries exhaust the norm of \(\Xi\), giving \(\Xi=R_0\).
Outside \(\mathcal F\cup\mathcal W\) its value is \(1+(p-1)y\)
for an integer \(y\), hence nonzero. Outside these sets and
\(\mathcal H\) the density is at least
\[
              (p-1)/(pq)-1/(qu)>1/(2q)
\]
since \(u>p\ge5\). This contradicts (11), as \(p/h\le p/v<1/(2q)\).

When \(e=pq\) and \(h\ge(2p+1)v\), both bounds in (10) fail using
\(qv>pu\). Thus \(a_0,b_0\) are both odd. All \(pq\) entries in
(5) for a linear row are odd, so (6) forces them all to be units.
The entire norm of \(\Xi\) is again in the array. Off
\(\mathcal F\cup\mathcal K\cup\mathcal W\), the entries on the two
axes have common integer values \(x,y\), and the mixed characters
have value \(x+y-1\). Consequently \(\Xi(z)\) is an odd integer
there, since the three nonprincipal blocks have even sizes and
constant signs in \(\Xi\). Outside these three sets and \(\mathcal H\)
the density exceeds
\[
             1/p+1/q-2/(pq)-1/(qu)-1/(pv)>1/(2q).
\]
Indeed \(1/p>2/(pq)\) and \(u,v>5\). But \(pq/h<1/(2q)\) by
\(v>2p q^2\), again contradicting (11). \(\square\)

### 5.2. A supporting subgroup of order at least \(u\)

**Proposition 5.2.** Let \(e=q,\ h\ge u,\ K=Q\). Assume one of
the following possibilities, as in the ordered-pair theorem.

* \(p=5,\ q=3,\ c=7,\ u=31\).
* \(c=1\), with \(m=(p^q-1)/(p-1)\), and the action of \(U\)
  is the field action of order \(u=m\) or \(u=m/q\). In the latter
  case \(p\equiv1\bmod q\).
* \(q=3,\ c=1,\ p\equiv11\bmod12\) and \(U\) is the full subgroup
  of diagonal matrices of determinant 1 with square entries, of
  order \(u=((p-1)/2)^2\), on three lines cycled by \(B\).

Then the family (3) cannot exist.

*Proof.* Section 3 gives (8) with \(\Xi=C_0\). Outside
\(\mathcal K\cup\mathcal W\) its value is \(1+(q-1)x\) for an
integer \(x\), hence nonzero. Outside these sets and \(\mathcal H\)
the density is greater than
\((q-1)/(pq)-1/(pv)\). In the first case this already exceeds
\(q/u\) by \(v=121\), contradicting (11).

Hence take \(F=P\). We show the additional estimate
\[
                 \|C_0\|_{\mathcal F}^2\ge
                         \frac q u(1-p^{-q}).                        \tag{12}
\]
Take \(a\in A^\#\). The common integer \(x_i(a)=x\) for \(i\ne0\)
satisfies \(x\equiv1\bmod q\) by the restriction to \(A\)
in [the reciprocal estimate, §4](paired-characters.md).
Explicitly the coefficients on \(A\), after subtracting the
principal character, are all congruent modulo \(q\), so the
value of the difference at \(a\) is in
\(q\mathbb Z[\zeta_{4|G|}]\), hence \(q\mathbb Z\).
Thus
\[
                     C_0(a)=q(1+(q-1)n)\qquad(n\in\mathbb Z).
\]
All \((p-1)u\) translates of nonidentity elements of \(A\) by \(U\)
are distinct. In the field case this follows from disjointness of
\(U\) from the prime-field scalars. In the split case a fixed
vector for \(B\) has all coordinates nonzero. A diagonal element
preserving the line would be scalar of cube 1, necessarily 1 since
\(3\nmid u\). These translates give the same value of \(C_0\) by
rationality on \(A^\#\) and conjugacy.

If \(u=m\) this accounts for all of \(P^\#\), with
\(|C_0|\ge q\). Otherwise \(p>2q\). If \(|C_0(a)|=q\), every
\(C_0(z)\), \(z\in P^\#\), is congruent to \(C_0(a)\bmod p\).
Indeed the character is integer-valued on each order \(p\) subgroup,
so the multiplicities at all nonprincipal linear characters of that
subgroup agree by power changes. Its value away from 1 differs
from its degree by a multiple of \(p\). It follows that
\(|C_0(z)|\ge q\) everywhere on \(P^\#\).

In the remaining case \(|C_0(a)|>q\). For \(q\ge5\) we have
\((C_0(a)/q)^2\ge(q-2)^2\ge q=m/u\).
For \(q=3\) we have \((C_0(a)/q)^2\ge9\), whereas
\(m/u=3\) in the reduced field case and
\(m/u=4(p^2+p+1)/(p-1)^2<7\) for the split case \(p\ge11\).
Hence in every case the sum of squares on \(P^\#\) is at least
\(q^2(p^q-1)\). Dividing by \(|S|=qu p^q\) proves (12).

Outside all four sets the density is greater than
\[
            (q-1)/(pq)-1/(pv)-1/(qu)>1/(2pq).
\]
Use \(u>p,\ v>2q,\ q\ge3\). Each value of \(C_0\) there contributes
at least 1 before normalization. This density exceeds
\(q/(up^q)\), since \(u>p,\ p^q>2q^2\). Together with (12) this
contradicts the upper bound \(q/h\le q/u\) of (11). \(\square\)

## 6. Distinct supporting sets

**Lemma 6.1.** Two disjoint supporting sets carrying families (3)
with \(e=pq\) cannot both have abelianization order \(A_H>e^2\).

*Proof.* Call the two families \(\alpha_a,\beta_b\), restricting to
linear indices. Each family has more than \(e-1\) such indices,
since \(e\mid A_H-1\). Their assigned pairs (4) are disjoint by
orthogonality of the differences, as the supporting sets are disjoint.
Fix one row \(\alpha_a\) with assigned pair \(\rho_a,\bar\rho_a\).
For each dual pair of rows \(\beta_b,\beta_{b^*}\) the coefficients
of \(\alpha_a\) on their assigned pair coincide. If all these
coefficients were nonzero their total squared cost would exceed
\(e-1\). The principal coefficient and its own pair already cost 2
in \(\|\alpha_a\|^2=e+1\), so choose \(b\) where they vanish.

The same argument on this row \(\beta_b\) gives an index \(a'\)
with both its coefficients zero on the pair assigned to \(a'\).
The coefficients of \(\alpha_{a'}\) on the pair of \(b\) still
vanish. Indeed the difference of any two linear rows of the first
family is supported on their own assigned pairs, by the argument
in Lemma 3.1. Now \([\alpha_{a'},\beta_b]\) has principal term 1,
zero from the two assigned pairs, and even contributions everywhere
else by (4) and duality. This contradicts disjoint support.
\(\square\)

## 7. Arithmetic scope

The class function calculations use ordinary character recognition in
[Peano Proofs §27](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L4704-L4785).
All family constructions are lists of inner products and signs on
the finite irreducible lists. The orthogonality tests use rational
Gram matrices as in the reciprocal estimate. To find the quotient
in Lemma 3.2, examine at most \(2^h\) normal subgroup masks, testing
the finite character list on each quotient. The induction on degree
has at most \(h\) steps and the nontrivial lower central quotients in
Section 4 have order at most \(h\). For the algebraic integer test
of Section 2 there are at most \(h\) classes and at most \(h\) roots
per trace. Tensor products of the indicated integral matrices have
primitive recursive dimension bounds, for instance
\((4|G|)^{2|G|^2}\). Each search or induction carries a checked
partial list with its computation trace as an existential invariant
in \(I\Sigma_1\).

The comparison points in the pinned Axiom development are
[TypeIPBridgeParity](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/TypeIPBridgeParity.lean)
and [ActualPairedSupportSaturation](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/ActualPairedSupportSaturation.lean).
Here the elementary paired cores supply the two integral characters
directly. Section 3 only extends (8) when the stated estimates suffice.
For two distinct large supporting sets Section 6 needs only the linear
indices. These calculations do not assert a general coherence theorem
for all split Frobenius groups.
