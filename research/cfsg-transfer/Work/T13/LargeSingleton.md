# The spare transposition at large degree

## 1. Result and a counting device

Let $G$ be finite nonabelian simple. Write $H_u=C_G(u)$,
$B_u=O(H_u)$ (odd core), $X_u=H_u/B_u$. Assume
$$
 \tag{M}
 |L/Z(L)|\le |A_m|\quad
 (u\text{ an involution},\ L\text{ a component of }X_u).
$$

**Theorem LSg.** With (M), $X_t=\langle\bar t\rangle\times S_m$
is impossible for $m=4k+2,4k+3$ with $k\ge3$.

Here and in [the plane argument](Planes.md) we use
the following observation about involutory operators on
a finite group $Y$ with $O(Y)=1$. Use an external
involution $t$ if needed. Suppose $C_Y(t)/O(C_Y(t))$
has a component $A_\ell$ and let $A$ be its canonical
lift, the terminal derived subgroup of its full inverse
image in $C_Y(t)$. By
[LocalTransfer §§1–2](../../HighRank/outer/LocalTransfer.md),
$A$ is supported on one orbit of components under $t$
and projects on a simple coordinate $J$ with central
2-kernel. This projection is **injective**,
since $A/O(A)=A_\ell$ has no normal 2-subgroup.

Suppose that $v,v^g$ are commuting involutions in $A$
with different images modulo $O(A)$, $g\in A$, and
$y\in Y$ satisfies
$$
            t^y=tv,\qquad [y,v]=[y,v^g]=1.
$$
Then
$$
            t^{y^{-1}gy}=t vv^g.                              \tag{1}
$$
If the support is a single component $L$, it follows
that $y$ normalizes $L$. Indeed $t$ normalizes $L$,
and $t^y=tv$ normalizes $L$, so $t$ normalizes
$L^{y^{-1}}$. Also $t^{y^{-1}}=tv$ normalizes $L$,
so $t$ normalizes $L^y$. Thus $vv^g$ belongs to $L^y$,
and its projection on $L/Z(L)$ is nontrivial. Distinct
components commute. Consequently the operator $\tau$
of $t$ on $J$ is conjugate **by $J$** to $\tau$
times the inner action of $vv^g$. The image of $A$ in
$J$ centralizes $\tau$. Conjugating further by this
image gives at least as many different conjugates as
there are elements conjugate to the image of $vv^g$
in $A_\ell$. Counts for different cycle types add,
and we include $\tau$ itself.

In particular if $\ell\ge12$ and a quadruple
is obtained, then
$$
 \begin{split}
 [J:C_J(\tau)] &\ge 1+105\binom{\ell}{8}\\
 &>(\ell+1)(\ell+2)(\ell+3)(\ell+4).                          \tag{2}
 \end{split}
$$
Each even involution type is one alternating class by
a commuting transposition. Count the matchings on the
chosen moved letters. Already $105\binom{12}{8}=51975>43680$,
and the ratio of successive binomials
$(\ell+1)/(\ell-7)$ exceeds $(\ell+5)/(\ell+1)$.
Since $|C_J(\tau)|\ge |A_\ell|$, this forces
$|J|>|A_{\ell+4}|$.

## 2. A common singleton and the conjugations

Put $\ell=m-2\ge12$. Lift $t$ and independent disjoint
transpositions $p_0,p_1,\ldots,p_{2k}$ in $X_t$
to an elementary group $E$ by Sylow conjugacy over
$B_t$, writing additively. Call members of $t^G$ red.
We show there is a nonred singleton $c=p_0+\delta t$
and an element of $K=C_G(c)$ sending $t$ to
$t+p_1+p_2$ and fixing $p_1+p_2,p_3+p_4$.

First use [SplitFusion](../../HighRank/standard/SplitFusion.md)
for $a=p_1+p_2$. There is an interchange of $t,t+a$
fixing $a$. Modulo its odd core the common centralizer
$F$ is
$$
             \langle t\rangle\times D_8\times S_{m-4}
$$
where $D_8$ has order eight. Correct the interchange
by $F$ to act identically on the characteristic
terminal derived $A_{m-4}$ by the
[letter automorphisms](../../B5/Alternating.md).
It then acts identically on the projection to $S_{m-4}$,
and each spare transposition changes by a central
element of $\langle t\rangle\times D_8$. Indeed
it commutes with this characteristic centralizer
of $A_{m-4}$. This displacement is constant on the
spare transpositions and equals $\delta a$, since
the square of the interchange is inner on $F/O(F)$.
As in [SC §6](Singleton.md), an odd adjustment preserves
the actual elementary subgroup on $t,a$ and the spare
pairs. It fixes $c=p_0+\delta t$ and every even sum of
spare pairs.

If no singleton is red, this suffices. Otherwise choose
the splitting so that the $p_i$ are red. The other
orientation is excluded by
[MixedFour §1](../../HighRank/balance/MixedFour.md).
As in [SC §6](Singleton.md), we have interchanges on $E$
$$
          t\leftrightarrow p_i,\qquad
          p_j\longmapsto p_j+\epsilon(t+p_i)\quad(j\ne i).
$$
Indeed no other cycle type has $A_\ell$ as a section of
the common centralizer. With $s\ge2$ transpositions
the nonsolvable sections come from $S_s$ and $S_{m-2s}$,
both of order less than $|A_\ell|$. This also follows
directly from the two projections, killing solvable
kernels. The correction by $S_\ell$ and odd adjustment
in SC apply verbatim. If $\epsilon=1$, composing at
$1,2$ fixes $c=t+p_0$, takes $t$ to $t+a$ and fixes
$a,p_3+p_4$. If $\epsilon=0$, the earlier interchange
must have $\delta=1$. Otherwise in $C_G(p_0)$ it
would conjugate a singleton to a triple as seen
via the interchange at $0$. Again we have the claim.

## 3. The two factors

Write $Y=K/O(K)$ and keep the same names for images.
By odd lifting as in [SC §2](Singleton.md),
$$
           C_Y(t)/O(C_Y(t))=\langle t,c\rangle\times S_\ell.
                                                                  \tag{3}
$$
Let $A$ be the canonical lift in $C_Y(t)$ of the
alternating factor, and $v=p_1+p_2$, $w=p_3+p_4$.
Both $v,w$ are in $A$, since the inverse image of the
alternating factor modulo $A$ is odd. They are conjugate
there by lifting such a conjugation of images through
$O(A)$. Thus §2 supplies (1) with $v^g=w$, and (2)
excludes a singleton support by (M).

It follows by LocalTransfer §2 that $A$ is supported
on factors $D_1,D_2$ exchanged by $t$, both with
simple quotient $A_\ell$, and $A$ itself is simple
and projects onto their diagonal. Indeed the stabilizer
operator in that result is trivial and the simple
coordinate is its own canonical lift. The product
$D=D_1D_2$ is normal in $Y$. To see this, any extra
conjugate of a factor would lie in a $t$-orbit of
one or two components with this simple quotient,
disjoint from the first orbit. Its orbit product $Q$
centralizes $A$, so by (3), $|C_Q(t)|_2\le4$.
For two exchanged factors the fixed group projects
onto a full simple factor by the diagonal construction.
For a single factor with letter action $\sigma$
of order at most two, displacement into its center
as in SC §2 gives
$$
           |C_Q(t)|_2\ge |C_{A_\ell}(\sigma)|_2.
$$
In detail, projection loses $|C_{Z(Q)}(t)|$ and the
cokernel has order at most $|Z(Q)/[Z(Q),t]|$,
the same number. All these centers are 2-groups
since $O(Y)=1$. Both alternatives contradict the
estimate below.

For $\sigma$ on $\ell$ letters with $j$ transpositions
put $b=\nu_2(|C_{A_\ell}(\sigma)|)$. Then
$$
 \begin{split}
 b &= j+\nu_2(j!)+\nu_2((\ell-2j)!)-1\\
   &\ge \lfloor\ell/2\rfloor+\lfloor\ell/4\rfloor-2
       =3k-2 .
 \end{split}
$$
Use the first power of two for $j!$ and the first two
for the other factorial. In particular
$2b>1+\nu_2(m!)$. At $k=3$ the two sides are at least
$14$ and exactly $12$, respectively. For $k\ge4$
use $1+\nu_2(m!)\le m\le4k+3<6k-4$.

## 4. Transfer

Both factors are simple or both are double covers
by [V.2](../../Double/02-covers.tex). If they are
double, their central involutions coincide as in
[SC §4](Singleton.md), by squaring a diagonal double.
Thus $Z(D)$ has order at most two. Every red $x$ in
$K$ interchanges the factors. Otherwise its image in
$Y$ gives letter actions $\sigma_1,\sigma_2$ and
$$
 |H_x|_2\ge |C_Y(x)|_2\ge |C_D(x)|_2
          \ge |C_{A_\ell}(\sigma_1)|_2|C_{A_\ell}(\sigma_2)|_2.
$$
Here one lifts the centralizer through $O(K)$
and uses the displacement cancellation of §3 for $D$.
This contradicts the estimate since
$|H_x|_2=2(m!)_2$.

Apply [SC §5](Singleton.md) to this product. We
specify the degree issues. For a Sylow group $S$ of
$K$ through $t$ and $g\in N_G(S)$, $d=c^g$ centralizes
$S$ so induces inner actions on the factors. In each,
a Sylow group contains $k$ independent regular fours
up to conjugacy, leaving at most one letter. Any
permutation centralizing these is even. As there,
$d$ therefore acts by an inner automorphism on the
diagonal at $x=t^g$. This diagonal is covered by an
actual $A_\ell$ in $C_D(x)$, using $u\mapsto uu^x$
on $D_1$ and the common center. The presence of
$A_\ell$ in $C_K(x)/O(C_K(x))$ forces $c$ to be a
singleton at $x$ by the section comparison of §2.
Then $d$ is also a singleton there, and its inner action
on the surviving alternating factor excludes a disjoint
transposition. The two possible lifts in $C_S(x)$
are $c,xc$. The latter interchanges factors, so $d=c$.
Thus $S$ is Sylow in $G$ by normalizer growth,
and transfer to $K$ followed by its action on the two
factors is nonzero at $t$, impossible.

## 5. Finite scope

All sections and automorphisms in §§1–4 are represented
on subgroups or sections of $G$ by the bounds of
[LocalTransfer §7](../../HighRank/outer/LocalTransfer.md).
The growth comparison in (2) uses bounded induction
after cross multiplication up to $\ell\le|G|$. The
valuation bound uses only the divisibility of products
of consecutive integers and $\nu_2(n!)<n$ for $n>0$,
by halving. No indexed acceptance on a proper
section is needed beyond the imported finite lemmas.
The contradiction holds uniformly in $I\Sigma_1$.
