# Alternating recognition with arbitrary odd kernels

## 1. Statement

**Theorem AA.** Suppose the hypotheses of
[AR](17-Alternating.md) hold, with $M=A_m$, $m\ge8$.
Then $G\simeq A_{m+4}$, giving the alternating
catalogue entry at degree $m+4$.

In particular if $A_m$ attains maximum simple quotient
order and is its own largest occurring cover, apply
[J$^{++}$](10-ThirdPoint.md). Either a normal occurrence
has projected centralizer rank one, or AA applies.
The choice among tied simple types is unrestricted.
The theorem needs neither a lift centralizing the odd
core nor an assumption of standardness.

## 2. Actual groups in a common quotient

Use [AT and AW](18-CommonLetters.md) at the reciprocal
doubles $b,x$ and put
$$
                     N=N_G(W),\qquad Y=N/W .
$$
In $Y$ keep the names of involutions and groups whose
images are specified. We have
$$
 C_Y(b)=X_b,\quad C_Y(x)=X_x,\quad
 C_Y(b,x)=(D_8(A)\times D_8(B)\times S_D)^+ .                \tag{A8}
$$
Indeed $H_b,H_x\le N$ by AW and fixed elements lift
by parity over the odd $W$ for each of
$\langle b\rangle,\langle x\rangle,\langle b,x\rangle$.
The three kernels are $U_b,U_x,O(J)$ by (A6),(A3).
By AT the maps of the common centralizer agree with
the letter maps at both endpoints.

Write $L_s=C_Y(s)^{(\infty)}$ for the terminal derived
group, in particular
$$
                  L_x=A_{A\cup D},\qquad L_b=A_{B\cup D}
$$
by (A1) since each quotient by the alternating factor
is soluble. The copies agree on $A_D$ by (A8). Every
double $s$ on the letters of $L_x$ is conjugate to
$b$ in $L_x$, so $L_s$ and the joint action are obtained
by conjugation. The same holds with the endpoints
reversed. The definition of $L_s$ makes it equivariant,
and every perfect subgroup centralizing $s$ lies in it.

We need a little more than the common alternating group
on the spare letters. In fact
$$
                C_{L_x}(L_b)=A_A,\qquad C_{L_b}(L_x)=A_B.
                                                                  \tag{A9}
$$
The regular four $V_A$ in $L_x$ centralizes $L_b$
by (A8) and (A1). For $s\in V_A^\#$, $L_b\le L_s$
by perfection, hence equality by orders. Thus $A_A$
normalizes $L_b$. Its action centralizes $V_B$ and
$A_D$, since the former centralizes $L_x$ and the
latter has disjoint support in $L_x$. On the letters
of $L_b$ this puts the action in $V_B$ by the trivial
centralizer of $A_D$ on $D$ and regularity on $B$.
Three-cycle generation gives trivial action. Conversely
a member of $L_x$ centralizing $L_b$ centralizes $A_D$
so belongs to $A_A$. The reverse proof is identical.

Every member of $L_x$ preserving $A$ normalizes $L_b$
by the same attachment to $V_A$. It fixes $B$ pointwise
in its induced letter action since it centralizes $A_B$.
It acts on $D$ by its actual permutation there, since
conjugations on $A_D$ agree and $C_{S_D}(A_D)=1$.
This also holds in reverse.

## 3. The two sets of cycles

We give the joining argument from
[standard alternating recognition §5](../../HighRank/standard/Alternating.md)
with the centralizer conditions just obtained in $Y$.
For any double $s\in L_x$, conjugate the labelling
above by a member of $L_x$ carrying $b$ to $s$.
Then $L_s$ has as letters $B$ and the complement
of the support of $s$ among the $m$ letters at $x$.
The action on the complementary alternating group
agrees, and $A_B$ has its prescribed labels since
it centralizes $L_x$.

Fix $1,2\in D$ distinct. For every other letter $v$
take $p_v=(1\,2\,v)$ in either group containing it.
These choices agree for $v\in D$. We claim
$$
                  p_v^3=1,\qquad (p_vp_w)^2=1\quad(v\ne w).
                                                                  \tag{A10}
$$
Only $v\in A,w\in B$ needs proof. Choose two different
$a,a'\in A-\{v\}$ and two different $d,d'\in D-\{1,2\}$.
Set
$$
       s=(a\,a')(d\,d'),\quad A'=A-\{a,a'\},\quad
                              T=D-\{d,d'\}.
$$
In $L_s$ we have $A_{A'\cup T}$ from $L_x$ with its
given labels. Also $s$ acts on $L_b$ as $(d\,d')$,
so the perfect group $Q=A_{B\cup T}$ of $L_b$ lies
in $L_s$, since $|B\cup T|\ge6$.

The embedding of $Q$ uses an injection of letters,
by [the three-cycle criterion in §1](../../HighRank/standard/Alternating.md):
a three-cycle in $A_B$ is a three-cycle on both sides,
hence all are. The injection fixes the labels of $B$.
For $r,r'\in T$ distinct, $(a\,a')(r\,r')$ in $L_x$
centralizes $s$ and acts on the letters of $L_s$
as $(r\,r')$ by the transported action in §2. On
$Q\le L_b$ it induces precisely that transposition
too. Thus the injection carries $\{r,r'\}$ to itself.
Indeed on the image set the two conjugations on the
alternating group agree, hence so do the permutations.
For $|T|\ge3$ this fixes every label and (A10) follows.

### Orientation at eight

If $m=8$, $T=\{1,2\}$. Suppose the injection interchanges
the labels. With $u=1$ the groups on $A'\cup\{u\}$ in
$L_x$ and $B\cup\{u\}$ in $L_b$ commute by their disjoint
supports in $L_s$. Conjugating by $A_A$ gives this for
every choice of $A'$ since $A_A$ centralizes $L_b$.
Thus $A_{A\cup\{u\}}$ centralizes
$R_P=A_{B\cup\{u\}}$, where $P=A\cup\{u\}$ is a five-set
of the eight letters in $L_x$. The entire stabilizer of
$P$ in $L_x$ centralizes $R_P$. Besides $A_P$ it suffices
to use $A_{P^c}$ and a product of a transposition on
$A$ and one on $P^c$, acting as in §2.

Conjugate in $L_x$ to obtain such an $R_P$ for each
five-set, always containing the same $A_B$. They are
distinct. For two different five-sets $P,P'$ their
alternating groups generate the group on the union.
Together with $A_{P^c}$ this generates $L_x$ since
the union meets $P^c$. Equality $R_P=R_{P'}$ would
therefore give an $A_5$ centralizing $L_x$ inside
an $L_x$-conjugate of $L_b$, contradicting (A9).

A double $t$ in $L_x$ preserves twelve five-sets: four
using both pairs and one fixed letter, eight using one
pair and three fixed letters. All twelve corresponding
$R_P$ therefore centralize $t$, so lie in $L_t$ by
perfection. They contain the given natural $A_B$,
so each uses an injection of letters by the same
three-cycle criterion. There are only four possible
fifth letters. This contradiction finishes (A10).

## 4. Returning to the input table

The cycles generate $L_b,L_x$ together. The coset count
of [B5 Alternating §3](../../B5/Alternating.md) for
(A10) gives
$$
                         T_0=\langle L_b,L_x\rangle
                                  \simeq A_{m+4}.
$$
Explicitly join each cycle to its written permutation
as a pair in $Y\times A_{m+4}$. At adjoining the last
generator $a$ to the preceding group $U$, the cosets
$U,Ua,Ua^{-1},Ua^{-1}p_v$ for preceding generators
$p_v$ are closed under multiplication by generators,
by that calculation. Thus the order of the group of
pairs is at most $(m+4)!/2$, and the second projection
is onto. Its first projection is faithful by simplicity.
This also identifies $b$ as a double in $T_0$.

By (A1),(A8) the full centralizer $C_Y(b)$ has the
order of $C_{T_0}(b)$ and so lies in $T_0$. Take the
preimage $P_0$ of $T_0$ in $N$. We have
$$
                H_b\le P_0,\qquad W\triangleleft P_0,
                 \qquad P_0/W\simeq A_{m+4}.
$$
Since $b$ is an actual involution of $P_0$ over a
double and $m+4\ge12$, apply
[Overgroup, Theorem O′](../../HighRank/standard/Overgroup.md)
in the original simple $G$. This gives $P_0=G$,
$W=1$, proving AA, with no simplicity assumption on
$Y$.

All masks, lifts, normalizers and cosets in AT and AW
are over the input table. The sparse completion uses
[T12 §1](../T12/01-SparseSignalizer.md) on a space of
at most $|G|$ points. Its two incidence tests here
are just the counts of patterns on the $d$ pair indices.
The auxiliary permutations and paired group above use
at most $|G|(|G|+4)!$ entries before multiplication
tables. All choices of letter matchings can be made
by testing the stated action equalities. The resulting
isomorphism gives the explicit tag-one witness in
the ordering of [B5 Alternating §5](../../B5/Alternating.md):
invert the first projection and read the second after
the verified trivial kernel, placing the identity first.
These bounds have the finite-table interpretation in
[the transfer note](03-Transfer.md).
