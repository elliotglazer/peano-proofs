# The three neighboring actions

Use the [domain and assumptions](PROJECT.md), including the notation
of [T19/01](../T19/01-four.md) for $C,M,Q,D,H,P,T,c,Y,L,V,Z,N=T\cap D$.
We write $A=U_H$, $K=C_H(A)$, and $J_2(X)$ for the join of all
elementary abelian subgroups of greatest order in a 2-group $X$.
Write $m(X)$ for their rank. Superscripts act on the right.

## 1. All three shears

Choose lifts $v,x,y$ of the three basis points of $A/Z$,
where $V=\langle z,v\rangle$, $Z=\langle z\rangle$.
Put $d=xy$, $w=vd$, and $W=\langle z,w\rangle$.
The all-ones vector spans an invariant line, so $W$ is normal in
$H$. The kernel on $A/Z$ is $P$ by [T19/01 (5)](../T19/01-four.md).
The group $P/K$ embeds by commutators in the binary dual of $A/Z$.
We have $K\le N$, $A\le K$, $P\not\le N$ by the shear on $V$,
and $T/P$ interchanges $xZ,yZ$.

In fact
$$
 P/K=(A/Z)^*,\qquad T/K\cong D_8\times C_2,\qquad N/K\cong D_8. \tag{1}
$$
Here $D_8$ has order eight. First, $\Omega_1Z(N)=V$ by the
fixed-space calculation in [T19/03 §3](../T19/03-distance.md).
By (14) there, $J_2(T)\le N$ since $C_{A/Z}(T)$ has dimension
two, and $J_2(T)\not\le P$. Take an involution $t\in N\setminus P$
in a largest elementary subgroup. It interchanges $x,y$ up to
the same factor in $Z$, by squaring, and hence fixes $d$.
The group $N$ does not centralize $d$, as $d\notin V$.
Thus $P\cap N$ moves $d$ since $N=(P\cap N)\langle t\rangle$.
A shear moving $d$ and fixing $v$ is a coordinate functional.
The $H$-orbit of this functional spans the whole dual.
This gives (1) by the dual action of $t$, with $N/K$ obtained
by discarding the shear on $v$.

## 2. Three local characters

Use suffixes $i\in\mathbf Z/3$ for conjugation by $c^i$ on
$H,P,T,K,A,z,Z,d,w,W,x$ and on the following two characters of $N$.
Let $\mu_0$ have kernel $P\cap N$ and let $\lambda_0$ be defined by
$[d,n]=z^{\lambda_0(n)}$ for $n\in N$.
This is a character because $N$ fixes $Z$ pointwise and stabilizes
$dZ$. The pairs of characters are permuted by $YT$ through its
full symmetric action on the three labels. Indeed $T$ fixes each
initial character by normality of $P\cap N$ and invariance of $dZ$.
All the subgroups $A_i$ are normal in $N$ and are permuted by $YT$.
Put $B_i=\langle z_i,d_i\rangle$. Then
$$
 [A_i,N]=B_i,\quad [B_i,N]=Z_i,\quad
 [A_i,A_j]=1,\quad A_i\cap A_j=V\quad (i\ne j).             \tag{2}
$$
The first two follow from (1). The cosets $d_i V$ are distinct
by their distinct commutator images on $N$, so $B_i\cap B_j=1$.
A mutual commutator belongs to both groups. An element in the
intersection of $A_i,A_j$ centralizes $N$ for the same reason.
It lies in $\Omega_1Z(N)=V$.

The three $\mu_i$ are distinct. Otherwise symmetry gives equality
of all three, so $[N,c]\le P$, contrary to
$L=[S,c]\not\le P$ with $S\le N$ by
[T19/01 (6)](../T19/01-four.md). Consequently
$\lambda_i\ne\mu_j$ for $i\ne j$, since the stabilizer of $i$
interchanges the other labels. The inequality also holds for
$i=j$ by (1). In particular
$$
             [d_i,P\cap N]=Z_i\qquad(i=0,1,2).            \tag{3}
$$

## 3. Largest elementary groups in the two kernels

Write $I=J_2(P)$ and $J=J_2(T)=J_2(N)$. We claim
$$
  m(P)=m(K)=m(T),\qquad I\le K,\qquad
  J\le\bigcap_i\ker\lambda_i.                              \tag{4}
$$
Suppose $E$ is a largest elementary group of $P$ moving $V$
and take $a\in E\setminus N$. Then $Z\le E$ by maximality.
The group $E_*=(E\cap N)V$ is elementary of the same size,
normalized by $a$ with $[E_*,a]\le Z$. Both $b=d_1$ and
$b^a$ lie in $P\cap N$ by (2) and $K\le P$. On $P\cap N$
their commutator images are $Z_1,Z_2$ by (3) and the action of
$a$ on $V$. They commute, and their centralizers on $E_*$
are equal since $[E_*,a]\le Z$. If they centralize $E_*$
then $b\in E_*$ by maximality and $b^a\in bZ$, impossible.
Otherwise the common kernel has index two and adjoining
$b,b^a$ enlarges $E_*$ in order by a factor of two, since on
each element outside the kernel the commutators are distinct
nonzero values in the two lines. This is impossible. Thus $I\le N$.
Normality of $I$ in $H$ now implies $I\le K$, since $I$
centralizes every $H$-conjugate of $V$.

If $m(P)<m(T)$ then a largest elementary group $E$ of $T$
has $E\cap P$ largest in $P$, as $[T:P]=2$. Hence
$E\cap P\le K$ and $A\le E\cap P$ by maximality in $P$.
This forces $E\le C_T(A)=K$, impossible. This proves the
rank equalities. Every largest elementary group of $T$ inside
$P$ therefore centralizes $d$. For any other such group $E$,
each element of $E\setminus P$ fixes $d$ by the squaring
argument of §1 since $E\le N$ by (14). Those elements generate $E$.
The $\lambda_0$ assertion follows, then all three by $c$-invariance
of $J$.

With $D_*=\Omega_1Z(J)$ and $D_P=\Omega_1Z(I)$ this gives
$$
 F=\langle V,d_0,d_1,d_2\rangle\le D_*\le D_P,\quad
 A\le D_P,\quad
 \mu_i(I)\ne0\ (i=1,2).                                  \tag{5}
$$
Indeed $F$ is elementary by (2) and centralizes every largest
elementary group of $T$, so lies in every one. The same
membership argument for $A$ inside $P$ uses $I\le K$.
If $\mu_i(I)=0$ then $I\le P_i$ and all the largest groups
of $P$ are largest groups of $P_i$. Hence $I\le I^{c^i}$,
giving equality by order. This contradicts the
[common normal subgroup test](../T19/01-four.md#1-notation-and-local-tests)
for $H,YT$. In particular $D_P\cap A_i=\langle V,d_i\rangle$
for $i=1,2$, since $I$ induces a transposition modulo $Z_i$
and centralizes $d_i$.

## 4. Size and finite operations

The elementary group $U=\langle A_0,A_1,A_2\rangle$ is
$YT$-normal and is contained in all $K_i$. We have
$$
         4\le\dim F\le 5,\qquad \dim U=\dim F+3.
$$
Indeed the three different nonzero $d_i V$ have at most the
single relation with all coefficients one. A relation on
$x_i$ modulo $F$, commuted with $n\in N$ modulo $V$, yields
a relation on the $d_i V$ with coefficients given by the
old coefficients times $\mu_i(n)$. Independence of each
single point and of each pair forces any nonempty support
to have size three. This would require all $\mu_i$ to be equal.
Thus $|K|\ge128$ and $|T|\ge2048$ by (1).

These steps are finite subgroup, orbit and commutator tests on
the original table as in [T19/01 §6](../T19/01-four.md#6-arithmetic-and-provenance).
For a table of order $n$ the largest elementary groups can be
listed among $2^n$ masks, with each join formed by at most $n$
strict enlargements. The characters have domain of size at most
$n$, and the vector spaces in (1) and the last independence
test have at most eight coordinates. These bounds and the
arguments above apply in $I\Sigma_1$.
