# B1. The signed row forced by a prime fixed subgroup

This paper treats the side with trivial inner complement in a pair
of witnessed configurations. It will be used in
[the one-inner-complement argument](one-inner.md). It does not
assume any character coherence theorem.

## 1. Statement

Let \(G\) be a finite perfect group of odd order \(g\), and suppose
\[
                  T=Y\rtimes A,\qquad A\cong C_n,\quad n>1,
                  \qquad (|Y|,n)=1 .
\]
Assume \(Y\) is nilpotent, \(Y^\#\) has trivial intersections
outside \(T\), and for every \(1\ne a\in A\) we have
\[
             C_Y(a)=B,\qquad B\le Y',\qquad |B|=q\text{ prime}.
\]
Assume the Sylow \(q\)-subgroup \(Q\) of \(Y\) is Sylow in \(G\).
Write \(W=B\times A,\ W_0=B^\# A^\#\). Let
\(\mathcal Y,\mathcal W\) be the unions of the \(G\)-conjugates
of \(Y^\#,W_0\), respectively. Write \(\alpha_i,\beta_j\) for
the characters of \(B,A\), indexed by powers of generators modulo
\(q,n\) respectively.

**Theorem.** There is a signed array of \(qn\) mutually orthogonal
irreducible characters \(\eta_{ij}\) of \(G\), with \(\eta_{00}=1\),
satisfying
\[
  \operatorname{Ind}_W^G((\alpha_i-1)(\beta_j-1))
            =\eta_{ij}-\eta_{i0}-\eta_{0j}+1,
  \qquad \eta_{ij}(ba)=\alpha_i(b)\beta_j(a)\quad(ba\in W_0).          \tag{1}
\]
Power changes act on its indices by multiplication. Put
\(R_i=\sum_j\eta_{ij}\), \(C_j=\sum_i\eta_{ij}\). There is a
signed power \(D\) of \(q\) with
\[
                D=1+nk,\qquad k\ne0\text{ even},
\]
and \(q-1\) signed irreducible characters \(\theta_i\) of \(Y\)
of signed degree \(D\). For \(i\ne0\) we have
\[
            Y_i=\operatorname{Ind}_Y^G(\theta_i-D)=R_i-D R_0.         \tag{2}
\]
In particular the mean squared value of \(R_0\) off
\(\mathcal Y\), with the whole group as denominator, satisfies
\[
             \frac1g\sum_{z\notin\mathcal Y}L(R_0(z))
                        \le\frac{n}{1+(q-1)D^2}.                    \tag{3}
\]
Here \(L\) is the rational squared norm in
[the reciprocal estimate, §2](paired-characters.md). The
ground field is \(\mathbb Q[\zeta_{4g}]\) with the same bar and
inner products as there.

## 2. The array and the local characters

Every conjugator returning a member of \(W_0\) to \(W_0\)
normalizes \(B\), by taking the \(q\)-part. Thus it lies in
\(T\), by the intersections of \(Y\). It takes the \(A\)-part
to itself by the quotient \(T/Y\), so belongs to \(W\).
The same conclusion holds inside \(T\) for the larger set
\(B A^\#\), without requiring a nonidentity \(B\)-part.

To get (1) when \(n\) is composite, group the nonzero columns
according to the order \(m\) of \(\beta_j\). Inside one such
block the power changes are transitive on pairs of nonzero
indices and both dimensions \(q-1,\varphi(m)\) are even.
The triple argument in [the reciprocal estimate, Lemma 4.1](paired-characters.md)
therefore gives common signed entries for the rows and columns,
and one private signed entry in each triple. Recall the triples
are the characters on the left of (1) with the principal constituent
removed. Each has squared norm 3 and value \(-1\) at the identity.

For two triples in the same row in different blocks the inner
product is 1. They share precisely one underlying irreducible,
with the same sign. Indeed the alternative of three underlying
irreducibles in common with one sign changed would give different
values at the identity. The block of order \(n\) has at least
four columns since \(n\) is odd composite. An outside triple in
the same row meeting all of these must contain that common row
entry. All other entries in this row of the large block are
pairwise distinct. Hence common row entries agree throughout.
The two non-row entries in each triple avoid all row entries,
by the construction inside its block. A common column entry in
one block cannot occur in another block since this would give
a second intersection in the same row. Thus triples in different
rows and blocks could share only a private entry, impossible
since their inner product is zero. This proves the whole array.
The power action and the values on \(W_0\) now follow as in
Lemma 4.1 by the intersections and the restriction computation.
For prime \(n\) that lemma applies directly.

We record two elementary action facts. For a cyclic group
\(\langle a\rangle\) acting on a solvable group \(H\) of coprime
order, every element \(ha\) of order \(|a|\) is conjugate to \(a\)
by \(H\). Induct modulo a nontrivial characteristic elementary
abelian subgroup of \(H\), as in
[the core reduction, §2](core-reduction.md), reducing to \(h\)
in that subgroup. There the norm sum of \(h\) is zero, hence
\(h\) lies in the image of \(a-1\) by averaging. In particular
every \(a\)-invariant conjugacy class of \(H\) contains an
\(a\)-fixed point. Some element \(ha\) fixes a representative,
and taking the part of \(ha\) on the primes of \(|a|\) gives an
element of order \(|a|\) in the same coset fixing it. Conjugate
that part to \(a\). Here and below such parts are powers obtained
by the Chinese remainder calculation.

Every \(1\ne a\in A\) fixes precisely \(q\) classes of \(Y\).
Each meets \(B\), and distinct elements of \(B\) are not conjugate
in \(Y\). Indeed only \(Q\) can act on \(B\) in the nilpotent
direct product, and a \(q\)-group normalizing \(B\) centralizes
it. Thus \(a\) fixes precisely \(q\) irreducibles by the trace
of the permutation on class functions.

Choose a quotient \(Q_0\) by an \(A\)-invariant normal subgroup
of \(Q\), of smallest order retaining \(B\) injectively.
Continue to write \(B\) for its image. We have \(B\le Q_0'\),
and \(C_{Q_0}(a)=B\) for \(a\ne1\) by fixed-point lifting.
Every nontrivial \(A\)-invariant normal subgroup contains \(B\)
by minimality. In particular \(B\le Z(Q_0)\).
Put \(T_0=Q_0\rtimes A\) and identify \(W\) with its image.

For fixed \(i\ne0\) put \(\omega_i=\operatorname{Ind}_W^{T_0}\alpha_i\),
and extend the \(\beta_j\) trivially across \(Q_0\). For \(j\ne0\),
\[
          (\beta_j-1)\omega_i
             =\operatorname{Ind}_W^{T_0}(\alpha_i(\beta_j-1))
\]
has squared norm 2, by trivial intersections on \(B A^\#\)
inside \(T_0\) as above. For \(\beta=\beta_1\), its two unit
entries are opposite and lie in a single cycle of the twisting
permutation by \(\beta\). This follows by summing the differences
of coefficients in each cycle. The norm at \(j=2\) shows the
entries are adjacent in that cycle, since adding the translate
by \(\beta\) must cancel one positive and one negative entry.
Thus for a signed irreducible \(\psi_i\),
\[
      (\beta-1)\omega_i=(\beta-1)\psi_i,\qquad
                    \psi_i(ba)=\alpha_i(b)\quad(ba\in B A^\#).
\]
The value formula follows by evaluating the induction and
cancelling \(\beta(a)-1\). The cycle has length \(n\) since
\((\beta_j-1)\omega_i=(\beta_j-1)\psi_i\ne0\) for each \(j\ne0\).
Its restriction \(\theta_i\) to \(Q_0\) is signed irreducible,
since the squared norm of the restriction is the sum of the
inner products with its \(n\) twists, hence 1. Inflate both
characters to \(T,Y\), respectively.

Schur scalarity on \(B\) in \(T_0\) and the value formula give
\(\theta_i(b)=D_i\alpha_i(b)\) where \(D_i=\psi_i(1)\).
The signed character \(\psi_i\) with the displayed values is unique.
In fact any other signed irreducible with those values gives the
same difference on multiplying by \(\beta-1\), including on \(Q_0\)
where both differences vanish. Every element outside \(Q_0\) is
conjugate into \(B A^\#\), by first conjugating its \(A\)-part
as in the cyclic action fact above and then centralizing that part.
The difference of two such signed units cannot be invariant under
twisting on the length-\(n\) cycle unless zero. Hence the power
changes permute the \(\psi_i\), and \(D_i=D\) is independent of
\(i\). Each \(\theta_i\) is \(A\)-fixed and the underlying
irreducibles are distinct. Together with the principal character
these account for all fixed irreducibles for each \(a\ne1\).

The degree \(|D|\) divides \(|Q_0|\) by
[the supporting character bounds, §2](support-characters.md).
It is greater than 1 since \(B\le Q_0'\). On \(A\) the character
\(\psi_i\) equals 1 off the identity. Thus
\(\psi_i|_A=1+k\operatorname{reg}_A\), giving \(D=1+nk\) with
\(k\) even and nonzero. In particular
\[
                   |D|\ge2n-1,\qquad |Q_0|\ge qD^2,                 \tag{4}
\]
the second inequality by the contribution of \(B\) to the norm
of \(\theta_i\) on \(Q_0\).

## 3. The integral correction and its norm

Abbreviate \(x_i=\eta_{i0},\ y_j=\eta_{0j}\). By trivial
intersections and induction from the normal subgroup \(Y\) first
to \(T\), the characters \(Y_i\) in (2) satisfy
\[
       [Y_i,1]=-D,\qquad [Y_i,Y_l]=n([i=l]+D^2).
\]
The difference \(Y_i-R_i+R_0\) is divisible by \(n\) as an
integral virtual character. Indeed put
\[
         I_i=\operatorname{Ind}_T^G
                         \left(\psi_i-1-k\sum_j\beta_j\right).
\]
The induced function on \(Y\) agrees with \(Y_i/n\), since the
local function equals \(\theta_i-D\) there. Every other element
of \(T\) is conjugate into \(B A^\#\), as in Section 2, and the
local function takes the value \(\alpha_i(b)-1\) there. This
vanishes when \(b=1\), and the only returning conjugators from
\(W_0\) into its \(T\)-saturation belong to \(T\). As
\(\mathcal W\) and \(\mathcal Y\) are disjoint by element orders,
\[
             (Y_i-R_i+R_0)/n=I_i-x_i+1
\]
by summing (1) over \(j\). In particular \(Y_i-Y_l\) is congruent
to \(R_i-R_l\) modulo \(n\). For distinct \(i,l\ne0\) the array
already costs squared norm \(2n\) in this congruence, the entire
norm of the difference. Oddness gives \(Y_i-Y_l=R_i-R_l\).

Write
\[
                       Z=(Y_i-R_i+R_0)/n .
\]
It is independent of \(i\ne0\) and fixed by all power changes, in
particular real. Its coefficient at 1 is \(-k\). It vanishes on
\(\mathcal W\) by (1), so by orthogonality to the left side of
(1) its coefficients at \(x_i,y_j,\eta_{ij}\), for \(i,j\ne0\),
are of the form \(r,s_j,r+s_j+k\). The same \(r\) works for
all nonzero \(i\) by power changes. Expanding the norm of
\(Y_i=R_i-R_0+nZ\) gives
\[
       \|Z\|^2=nk^2-2r,\qquad
       \|Z_{\rm out}\|^2<(D^2-1)/n,                                \tag{5}
\]
where the subscript retains just the coefficients outside the
array. For the strict inequality the difference between the bound
and the squared norm is
\[
  k^2+2k+(q-1)r^2+2r+
      \sum_{j\ne0}\left(s_j^2+(q-1)(r+s_j+k)^2\right).
\]
Each of the first two quadratic expressions is nonnegative for
our integers. To have both zero would require \(k=-2\) and
\(r=0\) or \(-1\), in which cases the sum is positive.

## 4. Free orbits and orientation

Take one representative \(\gamma_a\) per free \(A\)-orbit of
irreducible characters of \(Y\), and set
\[
  d_a=\gamma_a(1),\qquad
  H_a=\operatorname{Ind}_Y^G(\gamma_a-d_a).
\]
These are exactly the nonprincipal orbits other than those of the
underlying \(\theta_i\). Write \(a^*\) for the dual index, distinct
from \(a\) by oddness. We have
\[
 \begin{aligned}
 [H_a,1]&=-d_a,&
 [H_a,H_b]&=[a=b]+n d_a d_b,& [H_a,Y_i]&=n d_a D .
 \end{aligned}                                                       \tag{6}
\]
This is again ordinary induction with trivial intersections.
The difference \(H_a-H_{a^*}=\rho_a-\bar\rho_a\) has squared norm
2 with \(\rho_a\) irreducible, by antisymmetry. The unordered
pairs for different dual pairs are disjoint. None occurs in the
array since a nonzero array coefficient of the difference would
cost at least \(\min(q,n)>2\), by the row-plus-column calculation
after Lemma 4.1 of [the reciprocal estimate](paired-characters.md).

For any single row \(H_a\) of degree parameter \(d=d_a\) the
array coefficients have the form
\[
            -d,\qquad u_a,\qquad v_{aj},\qquad u_a+v_{aj}+d          \tag{7}
\]
at \(1,x_i,y_j,\eta_{ij}\) with \(i,j\ne0\). Indeed orthogonality
to (1) gives the last expression, and orthogonality to
\(Y_i-Y_l=R_i-R_l\) makes the \(x_i\) coefficients equal. From
(6) we get
\[
                         [H_a,Z]=nkd-u_a .                          \tag{8}
\]

For linear indices \(l\), either \(u_l=-1\), or \(u_l=0\)
and \(v_{lj}=-1\) for every \(j\ne0\). To see this, the array
costs at most \(n\), as the pair of \(l\) costs at least 1 off
the array. If \(u_l+1\ne0\), each nonzero column costs at least
1, while the first column costs \(1+(q-1)u_l^2\). Equality leaves
only the stated values.

There are \(m=(|Y/Y'|-1)/n\ge2\) linear indices. This follows
from nilpotence and the free action on nonprincipal linear
characters, with \(m\) even. They admit a common **orientation**
\[
      H_l=\chi_l-\Xi,\qquad
      [\Xi,1]=1,\quad \bar\Xi=\Xi,\quad
      [\Xi,\chi_l]=t,\quad \|\Xi\|^2=n+2t.                           \tag{9}
\]
Here \(\chi_l\) is a signed irreducible on the pair of \(l\),
with dual indices giving dual signed irreducibles. For \(m\ge4\)
use the proof of [the supporting bounds, Lemma 3.1](support-characters.md)
up to the bound on \(t\). That argument only uses the differences
of the rows of equal degree. For \(m=2\), take either
\(\chi_l=\rho_l\) or \(\chi_l=-\bar\rho_l\) and its dual. Both
give (9) by (6). In particular \(1+mt^2\le n+2t\).
The linear array coefficients in (7) are independent of \(l\).

We prove in the following sections that
\[
                    [Z,\chi_l]=0\quad\text{for all linear }l.        \tag{10}
\]
These coefficients agree by (8) and (9), and changing orientation
when \(m=2\) merely changes their signs.

Two observations will be useful. If for further free indices
\(a\) we have \(H_a=\chi_a-d_a\Xi\) with signed units
\(\chi_a\) on their pairs, then \(u_a=d_a u_l\) by (7) and
\[
                      [Z,\chi_a]=d_a[Z,\chi_l]                      \tag{11}
\]
by (8). Hence (10) follows from (5) as soon as such a family
has \(\sum_a d_a^2\ge(D^2-1)/n\). Second, when \(Y=Q\times Y_0\)
with \(Y_0\ne1\) the \(q'\)-part, take the quotient
\[
                          H=(Q_0/B)\times Y_0 .
\]
The \(A\)-action is free on \(H^\#\) by fixed-point lifting.
Both direct factors are nontrivial and nilpotent. Each has
abelianization of order at least \(2n+1\) since the action
remains free on the quotient. Thus \(|H/H'|>4n^2\). Apply the
first consequence of [the supporting bounds, Lemma 3.2](support-characters.md)
to the family inflated from this quotient. The Gram relations
(6) are unchanged. This gives a common orientation on that family
as in (9), and its signed units satisfy (11). The weight sum is
\((|H|-1)/n\ge(D^2-1)/n\) by (4). This proves (10) on the linear
indices of the quotient. It gives (10) for the whole linear
family, since the quotient has more than two linear indices and
their orientation is determined by the differences. Indeed the
single entry of a difference on the pair of one of its indices
determines its signed unit whenever the two indices are from
different pairs.

## 5. A congruence for central subgroups

For the rest of the proof of (10) take \(Y=Q\). Suppose
\(1\ne J\le Z(Q)\) is \(A\)-invariant and either \(J=B\)
or \(A\) acts freely on \(J^\#\). If a signed irreducible
\(\chi\) of \(G\) has constant value \(c\) on \(J^\#\), then
\[
                         |Q|\mid\chi(1)-c .                         \tag{12}
\]
The value \(c\) is an integer. It is fixed by power changes,
and a rational algebraic integer is integral.

Here is a direct proof of the congruence. Let \(\mathcal I\)
denote the classes meeting \(J^\#\). They all have the same
size \(h_1\) prime to \(q\), since the centralizer of any such
element of \(J\) lies in \(T\) by trivial intersections and
equals \(T\) or \(Q\), according to the two cases. Choose one
class \(L_1\) in \(\mathcal I\), and let \(L_2\) be its distinct
inverse class. Write \(\widehat L\) for a class sum. In the
central group ring expand
\[
              \widehat L_1(\widehat L_2-\widehat L_1)
                                      =\sum_L c_L\widehat L .
\]
The identity coefficient is \(h_1\). For every \(L\) outside
\(\mathcal I\) other than the identity,
\(|Q|\) divides \(c_L |L|\). In fact the pairs with product
in \(L\), counted separately for both products, are acted on
freely by simultaneous conjugation by \(Q\). If \(1\ne w\in Q\)
fixes a factor lying in \(J^z\), then \(w\in T^z\) so
\(w\in Q^z\), forcing \(z\in T\). Thus both factors in a fixed
pair would be in \(J\).

On the representation for \(\chi\) the displayed product acts
as zero, since \(\widehat L_1,\widehat L_2\) have the same scalar
by their traces. Taking traces, with the sign of \(\chi\), and
subtracting \(c\) times the augmentation gives
\(h_1(\chi(1)-c)\) divisible by \(|Q|\) in the cyclotomic integer
ring. As the quotient is rational, it is integral. This proves
(12).

## 6. A free central subgroup

Suppose \(B\) is not central in \(Q\). Put
\(J=Z(Q)\cap Q'\ne1\), nontrivial by the last nontrivial
lower central term. Then \(J\cap B=1\), so the \(A\)-action on
\(J^\#\) is free. Call an index detecting if \(\gamma_a\)
is nontrivial on \(J\). All such irreducibles have free orbits
since their central characters are nonprincipal and \(A\) acts
freely on those characters by the bijections \(z\mapsto z^{-1}z^a\)
for \(1\ne a\in A\). All detecting indices are nonlinear. For
\(b=[Q:J]\) we have
\[
        d_a^2\mid b\quad(a\text{ detecting}),\qquad
        \sum_{a\text{ detecting}}d_a^2=(|J|-1)b/n.                  \tag{13}
\]
The divisibility follows since these are powers of \(q\) and the
contribution of \(J\) to the norm gives \(d_a^2\le b\).
The sum counts all degrees except those of the quotient \(Q/J\).
In particular it is a multiple of \(b\).

First orient the detecting indices separately, putting \(d_0\)
equal to their least degree and \(e_a=d_a/d_0\). There are a
real integral virtual character \(\Xi_0\) and signed units
\(\xi_a\) on the respective pairs such that
\[
          H_a=\xi_a-e_a\Xi_0,\qquad [\Xi_0,\xi_a]=e_a t_0
\]
with one integer \(t_0\). For \(e_a=1\) this is the same
equal-degree argument as (9), replacing \(n\) by \(n d_0^2\).
It gives \(\|\Xi_0\|^2=n d_0^2+2t_0\). At any larger degree, set
\[
           \Delta=(n d_0^2+t_0)e_a+[H_a,\Xi_0].
\]
Then \(\|H_a+e_a\Xi_0\|^2=1+2 e_a\Delta\), and its coefficient at
each previously assigned \(\xi_b\) of smaller degree equals
\(e_b\Delta\), by (6). The same letters \(a,b\) in subscripts
are indices. The positive sum of \(e_b^2\) over smaller
detecting degrees is divisible by \(e_a^2\), by (13) and the
chain of powers of \(q\). It is therefore greater than \(2e_a\)
since \(e_a\ge3\). The antisymmetric difference still costs at
least 1 on the new pair, so the integer \(\Delta\) must vanish.
The resulting unit on the new pair has the required coefficient
against \(\Xi_0\), proving the assertion by induction.

Fix a linear index \(l\) in (9). The multiplicities
\([\chi_l|_Q,\gamma_a]\) for all detecting irreducibles are
\(d_a\lambda\) for one rational \(\lambda\). Indeed
\[
 [\chi_l|_Q,\gamma_a]-d_a[\chi_l|_Q,1]
             =[\chi_l,H_a]=-e_a[\chi_l,\Xi_0]
\]
by disjointness of the assigned pairs. The multiplicities are
constant on orbits. Subtracting \(\lambda\operatorname{reg}_Q\)
from the restriction leaves only characters inflated from \(Q/J\).
Thus \(\chi_l\) is constant on \(J^\#\) and the drop from its
degree to that value is \(\lambda|Q|\). By (12),
\(\lambda\) is integral. It is independent of \(l\), since
\(\chi_l-\chi_{l'}=H_l-H_{l'}\) restricts to a difference of
linear orbit sums on \(Q\).

Likewise there is an integer \(c_0\) with
\[
           [\chi_{l'}|_Q,\gamma_l]=c_0+[l=l']                       \tag{14}
\]
for all linear indices. Within one restriction this follows
by pairing with the differences \(H_l-H_{l''}\), and across
restrictions by the same linear orbit sum formula.
For a detecting \(a\), the vector \(H_a-d_a H_l\) has squared
norm \(1+d_a^2\) and coefficients
\(d_a(\lambda-c_0-[l=l'])\) at the \(\chi_{l'}\).
Putting \(w=\lambda-c_0\), we obtain
\[
                  (w-1)^2+(m-1)w^2\le 1+1/d_a^2<2.
\]
Thus \(w=0\), or \(m=2,\ w=1\). In the latter case replace
both linear units by the negatives of their duals, making
\(w=0\) in the coefficient formula for every detecting \(a\).

Now \(H_a-d_a H_l\) has coefficient \(-d_a\) at \(\chi_l\).
Adding \(d_a\chi_l\) leaves a signed unit by the norm, necessarily
on the pair of \(a\) by the antisymmetric difference. This is
\(H_a+d_a\Xi\), so (11) applies to the whole detecting family.
Its weight in (13) is
\(|Q|(1-1/|J|)/n>(D^2-1)/n\) by (4). This establishes (10).

## 7. The central prime subgroup

Suppose \(B\le Z(Q)\). Again (14) holds, independently of the
argument using \(J\). Each \(\chi_l\) is constant on \(B^\#\).
In fact all the \(\chi_l\) agree there by the linear restriction
differences, since \(B\le Q'\). Power changes permute them by
uniqueness of orientation when \(m\ge4\). For \(m=2\) they
permute the underlying pair by their difference, and preserve
the common sign since the two units are dual. This proves the
constancy by transitivity on \(B^\#\).

Write \(h=[Q:B]\), so \(h\ge D^2>n\). By (12) the multiplicity
of every \(\alpha_i\), \(i\ne0\), in \(\chi_l|_B\) is an integral
multiple \(h w_0\), the same for all \(i,l\). Indeed this
multiplicity is the drop from \(\chi_l(1)\) to the constant
value divided by \(q\), and the signed degrees agree by (9)
at the identity.

For each \(i\ne0\) take the virtual character
\[
    \Pi_i=\operatorname{Ind}_Q^G
         \left(\operatorname{Ind}_B^Q\alpha_i-h\gamma_l\right).
\]
The character induced to \(Q\) has degree \(h\), squared norm
\(h\), is \(A\)-fixed, and contains no linear character since
\(B\le Q'\). The difference inside parentheses vanishes at 1.
Thus
\[
 \|\Pi_i\|^2=nh+h^2,\qquad
 [\Pi_i,\chi_{l'}]=h(w_0-c_0-[l=l']).
\]
The orientation argument of Section 6 now uses the bound
\(1+n/h<2\). Choose the common orientation with
\[
                     [\Pi_i+h\chi_l,\chi_{l'}]=0                     \tag{15}
\]
for every \(i\ne0,l'\).

In the decomposition of \(\operatorname{Ind}_B^Q\alpha_i\)
each irreducible with central character \(\alpha_i\) occurs
with multiplicity its degree. The only \(A\)-fixed one among
them contributes \(D\theta_i\). Consequently
\[
        \Pi_i+h\chi_l
            =D(Y_i+D\Xi)+\sum_a n d_a (H_a+d_a\Xi),
\]
where \(a\) ranges over the free orbits with central character
\(\alpha_i\). Here \(h=D^2+\sum_a n d_a^2\).
Pair this identity with \(\chi_l\). Every term on the right
contributes a nonnegative integer. Indeed for a free index put
\(\delta_a=[H_a+d_a\Xi,\chi_l]\). Relations (6) and (9) give
\(\|H_a+d_a\Xi\|^2=1+2d_a\delta_a\), forcing \(\delta_a\ge0\).
For the fixed term put \(\delta=[Y_i+D\Xi,\chi_l]\). Now
\(\|Y_i+D\Xi\|^2=n+2D\delta\). Since \(2|D|>n\), this forces
\(D\delta\ge0\). Equation (15) gives \(\delta=0\).
As \(\chi_l\) is outside the array,
\[
                   n[Z,\chi_l]=[Y_i,\chi_l]=-Dt .
\]
Since \(D\) is prime to \(n\), we have \(n\mid t\);
\(1+mt^2\le n+2t\) with \(n\ge3,\ m\ge2\) forces \(t=0\).
This proves (10) also in the central case.

## 8. Saturation of row zero

By (9) and (10), \([H_l,Z]=-[\Xi,Z]\) is even. Indeed both
characters on the right are real, and the principal contribution
is \(-k\), with the other irreducibles paired by duality. Now
(8) excludes \(u_l=-1\). Thus \(u_l=0,\ v_{lj}=-1\), and
the array costs \(n\). All that is left is a signed unit on
the pair of \(l\), so \(H_l=\widetilde\chi_l-R_0\).
These give the same orientation or the alternative in the
two-index case. In either case \([Z,\widetilde\chi_l]=0\),
and (8) gives \([Z,R_0]=-nk\).

In particular \(\sum_{j\ne0}s_j=-(n-1)k\). Row zero of \(Z\)
costs at least \(nk^2\), and each other row costs at least
\(nr^2\) by its sum \(nr\). From (5) we get
\(n(q-1)r^2\le-2r\), so \(r=0\) and the bound on row zero
is attained. Hence \(Z=-kR_0\), proving (2).

For (3), the characters \(Y_i\) are supported on \(\mathcal Y\)
and \([Y_i,R_0]=-nD\). Direct expansion using their Gram relations
gives
\[
     \left\| R_0+\frac{D}{1+(q-1)D^2}\sum_{i\ne0}Y_i\right\|^2
                            =\frac{n}{1+(q-1)D^2}.
\]
Retaining the nonnegative terms outside \(\mathcal Y\) gives
(3). \(\square\)

## 9. Arithmetic cost and source comparison

All the uses of ordinary characters, roots of unity, integer
class sums and positive rational norms are in the finite
framework of [the reciprocal estimate](paired-characters.md).
The additional loops are through the masks of subgroups and
quotients of \(Y\), the at most \(g\) characters of each group
or quotient, and sums over their ordered pairs or triples.
The orientation choices are finite choices of signed units.
Section 6 can process integer degrees through \(g\) in order,
with a trace listing the signed units already assigned and the
identities they satisfy. The divisibilities in Sections 5–7 are
integer tests on finite sums, using the integral cyclotomic
basis. These operations support existential trace induction
in \(I\Sigma_1\).

In the pinned development, the relevant comparison is
[PrimeFixedTIPGroupCoherence](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/PrimeFixedTIPGroupCoherence.lean).
Section 5 gives the class-product calculation used in
[ConstantCharacterCentralSectionCongruence](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/ConstantCharacterCentralSectionCongruence.lean).
Section 6 uses the divisibility behind
[FreeCentralSectionCoherentLayer](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/FreeCentralSectionCoherentLayer.lean),
and Section 7 uses the orientation idea of
[CentralPrimeOrientedProjection](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/CentralPrimeOrientedProjection.lean).
The proof here ends the central case directly by the sign of
\(D\delta\) and the congruence \(n\mid t\). The conclusion
needed is the fixed-row identity (2) and its projection bound.
Its application, including the role of the hypotheses on \(T\),
is in [the one-inner proof](one-inner.md).
