# Ordinary characters in the first noncoherence argument

**18 December 2026. Paper argument, version 1.** This is the ordinary
character contribution to the [first experiment](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/verification/public/transfer/earlier/R077/research/feit-thompson/README.md).
The target is the full induced family in
[the noncoherence statement](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/TypeIIIIVExclusionStatements.lean#L573-L578).
We prove the following under explicit finite group hypotheses.

* All ordinary character calculations in §§1–3 use uniform arithmetic
  data. The integral elementary-subgroup test is included in
  [Foundations §4](foundations.md#4-elementary-restrictions-suffice).
* A witnessed local group has a unique signed array with the prescribed
  induction rule. Section 4 gives the exact rows and degrees, including
  the common sign and degree when the second factor is prime.
  Section 5 constructs the ambient signed array and proves the
  restriction congruences, assuming perfection and one prime factor.
* Section 6 gives the character pair and the local vanishing needed on
  the opposite Type II side when its action is not free.
  Section 7 handles the character support when that action is free.

These are conditional inputs to the noncoherence proof. Existence of
the subgroup configuration, the required packet data and the
contradiction from coherence remain separate. Section 8 identifies
the exact applications and open boundaries. No source proof assistant,
unexamined character library or numerical test is used as a theorem.

## 1. Tables, classes and actual characters

**OC-01. One character list.** Fix the ambient order $g\ge 1$.
For all relabeled groups and sections of orders dividing $g$ use the
common field $F_0=\mathbb Q[\zeta_{4g}]$, the lattice
$O=\mathbb Z[\zeta_{4g}]$ and the involution $\bar\zeta=\zeta^{-1}$.
For $L$ one of these groups write
$$
 [f,h]_L=\frac1{|L|}\sum_{x\in L}f(x)\overline{h(x)}.
$$
Use this field pairing, linear on the left. The rational normalized
trace is taken **after** a field identity when an inequality is needed.
Write $L_0(z)=\operatorname{Tr}(z\bar z)/[F_0:\mathbb Q]$.

[Foundations §§1–3](foundations.md) prove existence and recognition of
the complete orthonormal list $\operatorname{Irr}L$ by finite matrices
and class counts. The auxiliary rational field accommodating all
modules may exceed $F_0$. Only the values are needed over $F_0$.
Every irreducible has degree dividing $|L|$, values in $O$, and its
dual has character $\bar\chi(x)=\chi(x^{-1})$. Root changes permute
the list. Group automorphisms fix as many characters as classes.
For odd $|L|$ the sole self-dual irreducible is $1_L$.

The list test tries at most $|L|(4g)^{|L|^2}$ arrays, with deletion
of repetitions. An actual character is a vector of nonnegative
integers on that list, including the zero module. A virtual character
has integer coordinates. A signed irreducible has just one nonzero
coordinate, $+1$ or $-1$. Field coordinates are recovered by pairing
with the individual list entries. This distinguishes an equality of
values from an equality of rational averages.

For an actual character $\chi$ of degree $d$, the condition
$\chi(x)=d$ says exactly that $x$ acts trivially. If the eigenvalues
are $\lambda_s$, the condition gives
$$
 \sum_{s=1}^d L_0(\lambda_s-1)
 =2d-\frac{\operatorname{Tr}(\chi(x)+\overline{\chi(x)})}{[F_0:\mathbb Q]}=0.
$$
Each term is nonnegative and vanishes only for $\lambda_s=1$.
Diagonalizability follows from separability of $X^{4g}-1$. The
criterion need not hold for virtual characters.

**OC-02. Class coefficients.** Write $K_C=\sum_{c\in C}c$ for a
conjugacy class in $L$. The coefficient of a specified element
$z$ of class $T$ in $K_CK_D$ is
$$
 a_{CD}^T
 =\#\{(x,y)\in C\times D:xy=z\}
 =\frac{|C||D|}{|L|}
  \sum_{\chi\in\operatorname{Irr}L}
     \frac{\chi(c)\chi(d)\overline{\chi(z)}}{\chi(1)}
 \quad(c\in C,\ d\in D).
 \tag{1}
$$
Indeed $K_C$ acts by $|C|\chi(c)/\chi(1)$ on the simple block for
$\chi$. In the identity $K_CK_D=\sum_U a_{CD}^U K_U$, multiply
each scalar identity by $\chi(1)\overline{\chi(z)}$ and sum in
$\chi$. Column orthogonality kills all $U\ne T$ and gives
$|T||C_L(z)|=|L|$ for $T$. This proves (1) with the product
$xy=z$ and the inverse on the $z$ factor. Counting pairs, bounded by
$|L|^2$, works before a character list has been constructed.
Thus the recognition test in Foundations §3 is noncircular.

**OC-03. Restriction, induction and quotient maps.** For $J\le L$
restriction evaluates the same function on $J$, and
$$
 (\operatorname{Ind}_J^L f)(x)
   =|J|^{-1}\sum_{\substack{t\in L\\t^{-1}xt\in J}} f(t^{-1}xt).
 \tag{2}
$$
The matrix for induction sends the copy of a $J$-module at the left
coset $tJ$ to that at $uJ$ by $u^{-1}xt\in J$, where $xtJ=uJ$.
Multiplication cancels the intermediate representatives.
The trace counts exactly the fixed cosets. This proves that (2)
carries actual characters to actual characters and multiplies degrees
by $[L:J]$. Changing variables in (2) proves
$[\operatorname{Ind} f,h]_L=[f,\operatorname{Res} h]_J$.
It also gives $h\operatorname{Ind} f=\operatorname{Ind}((h|_J)f)$
and transitivity along nested subgroups. For $P\le L$, grouping
the cosets in $P$-orbits gives
$$
 (\operatorname{Ind}_J^L f)|_P
   =\sum_{t\in P\backslash L/J}
     \operatorname{Ind}_{P\cap tJt^{-1}}^P
           (x\mapsto f(t^{-1}xt)).
 \tag{3}
$$
Here $P\cap tJt^{-1}$ is the stabilizer of $tJ$ and acts on that
copy by $t^{-1}xt$. Equation (3) holds on arbitrary class functions
by the character basis. Pullback by a surjective homomorphism
preserves simplicity and inner products, by equality of images and
equal fiber sizes. Irreducibles factoring through that homomorphism
are exactly those trivial on its kernel, by OC-01. Relabeling
elements through the table inclusion or a subgroup of a subgroup
does not change any of these sums.

If $J$ is normalized by $x$, averaging an actual character over $xJ$
gives the trace of $x$ on the $J$-fixed space, since the averaging
projection commutes with $x$. In particular this average is in $O$
also for virtual characters. This is an integral assertion, stronger
than knowing the average belongs to $F_0$.

**OC-04. Integral restrictions.** If an $F_0$-valued class function
restricts to a virtual character on every $C\times P\le L$ with $P$
a $p$-group and $C$ cyclic of order prime to $p$, then it is virtual.
[Foundations §4](foundations.md#4-elementary-restrictions-suffice)
proves this by expressing every irreducible as an integer sum of
inductions from those subgroups. The ideal calculation takes place
in a ring of size at most $|L|^{4g|L|}$ and includes an explicit lift
from that finite ring. The application to a Dade map still requires
the actual elementary restrictions.

## 2. Clifford theory and the exact induced family

**OC-05. Clifford correspondence.** Let $K\triangleleft M$, take
$\theta\in\operatorname{Irr}K$, and write
$$
 I=I_M(\theta),\qquad {}^t\theta(x)=\theta(t^{-1}xt),
 \qquad f_\theta=\operatorname{Ind}_K^M\theta .
$$
The opposite convention for conjugation merely inverts the list
of elements acting on the characters. All orbit, stabilizer and
injectivity statements below are unchanged.

For an actual $M$-module $V$ write $V_\theta$ for the sum of its
simple $K$-summands of type $\theta$. This space is intrinsic. Any
simple submodule of that type projects to zero on every different
type by the intertwiner test. Thus the spaces give a direct sum and
every $K$-submodule splits across them. The action of $t\in M$ sends
$V_\theta$ onto $V_{{}^t\theta}$. If $V$ is simple and $V_\theta\ne0$,
only one orbit occurs, with constant multiplicity $m_V$. Moreover
$V_\theta$ is simple under $I$. A proper nonzero $I$-submodule
would give a proper nonzero $M$-submodule by summing its distinct
coset translates. The coset decomposition identifies
$V\cong\operatorname{Ind}_I^M V_\theta$.

Conversely, for a simple $I$-module containing $\theta$, the
$\theta$-space is the entire module by invariance. Its induction
to $M$ has one type per left $I$-coset, all distinct. Each
$M$-submodule splits across these types and its component over
$\theta$ is an $I$-submodule. Simplicity there and transitivity
give either zero or the whole module. This proves the correspondence,
including injectivity by recovery of the $\theta$-space.

In particular $f_\theta$ vanishes outside $K$, has degree
$[M:K]\theta(1)$ and restricts to $\sum_{tK}{}^t\theta$. Hence
$$
 [f_\theta,f_\varphi]_M=[I:K]\,[\varphi\in\theta^M],
 \quad
 f_\theta=\sum_{V\text{ over }\theta}m_V\chi_V,\qquad
 \sum_{V\text{ over }\theta}m_V^2=[I:K].
 \tag{4}
$$
Square brackets around a predicate give its indicator. Two such
inductions coincide exactly for equal orbits. Otherwise their
constituents are disjoint. For $I=K$ the induction is irreducible.

For clarity, if $I/K$ is cyclic of order $s$, every multiplicity
in (4) equals 1. Choose $x$ lifting a generator and let $T$ intertwine
a representation $\rho$ of type $\theta$ with conjugation by $x$,
so $T\rho(k)T^{-1}=\rho(xkx^{-1})$. Then
$T^s=c\rho(x^s)$ by scalar endomorphisms. In a finite extension
adjoin a root $b$ of $X^s-c$ and use $T/b$ for $x$. The conjugation
relation and $s$th power relation define an extension on the normal
forms $kx^i$ for $0\le i<s$. The $s$ twists by linear characters
of $I/K$ are distinct since an intertwiner on $K$ is scalar. Each
is simple on $K$. Inducing to $M$ and using (4) exhausts the list.
The extension field costs degree at most $s$, and all resulting
characters are in the original recognized list by Foundations §§1–3.

**OC-06. Lattice and supports.** The full family in the experiment is
$$
 \mathcal F(M,K)=\{f_\theta:1_K\ne\theta\in\operatorname{Irr}K\}.
 \tag{5}
$$
One keeps one entry per $M$-orbit. These functions are orthogonal
and give a free integer basis of their span by (4). In the kernel
and detection variants one first applies the tests of OC-01 on the
specified elements of $K$ and then deletes equal images. This works
even when no invariance of the filter was assumed.

Every element of the span vanishes outside $K$, so that degree zero
is precisely support in $K^\#=K\setminus\{1\}$. If (5) contains an
element $\zeta$ induced from a linear character, the vectors
$f_\theta-\theta(1)\zeta$ for the other distinct entries give an
integer basis of the degree-zero part. Indeed dividing the degree
equation by $[M:K]$ fixes the coefficient of $\zeta$. This avoids
any finite-index ambiguity. Over $F_0$ the degree-zero part spans
all $M$-class functions $h$ supported on $K^\#$ with
$\sum_{x\in K}h(x)=0$. The restriction $h|_K$ has zero principal
coefficient and $\operatorname{Ind}_K^M(h|_K)=[M:K]h$.
The same proof applies to the empty zero space.

After an isometry into virtual characters has been specified on
the basis (5), its values are integer vectors of squared length at
most $[M:K]$ on the list for the ambient group. They have bounded
coordinates. Equality with any proposed linear support map on the
degree-zero part is tested on the displayed differences. These
observations supply an arithmetic domain for the coherence argument.
They do not exclude an isometry.

## 3. The local group and its signed array

The following hypotheses are used for this section and §4.
The group $M$ is solvable of odd order, and
$$
 K=M',\quad M=K\rtimes A,\quad A\text{ cyclic of order }e>1,
 \quad (e,|K|)=1,\qquad
 C_K(a)=B\quad(1\ne a\in A),
 \tag{6}
$$
where $B\le K$ is cyclic of order $b>1$. Put $W=A\times B$,
$W_0=A^\# B^\#$, and index the characters of $A,B$ by
$\alpha_i,\beta_j$, powers of respective generators, with index 0
principal. Inflate $\alpha_i$ to $M$ by $M/K\cong A$. Write
$w_{ij}=\alpha_i\beta_j$ on $W$. These conventions determine
the products and inflations in the source without a choice of lifts.

A **cyclic TI isometry** to a group $L\ge W$ here means an
$F_0$-linear isometry on class functions of $W$ taking virtual
characters to virtual characters, taking $1$ to $1$, and agreeing
with induction on functions supported on $W_0$. This matches
[the four tests](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/TypeIINonfrobeniusCrossedColumnData.lean#L66-L87).
The mixed differences $(\alpha_i-1)(\beta_j-1)$ for $i,j\ne0$
are a basis on $W_0$. They vanish off it, are independent by their
coefficients at the $w_{ij}$ with $i,j\ne0$, and their number is
$|W_0|$. Thus all four tests concern finite matrices on specified
bases.

**OC-07. Coprime transport.** For an action of a group $D$ on a
solvable group $X$ of coprime order, any two complements to $X$ in
$X\rtimes D$ are conjugate by $X$. For a direct proof, take a
nontrivial characteristic elementary abelian subgroup $V$ of
$X\ne1$, using elements killed by one prime in the last nontrivial
derived term. Pass modulo $V$, adjust by a lift of the conjugator
and reduce to complements inside $V\rtimes D$. One is the prescribed
$D$, the other the graph of $c(st)=c(s)+s c(t)$. With
$v=|D|^{-1}\sum_t c(t)$ in $V$, summing this identity gives
$c(s)=v-sv$. Conjugating by $v$ suffices. The descent is a chain of
strictly smaller quotient tables, followed by lifting in reverse.

Consequently, for $a$ acting cyclically and coprimely on $X$, a
fixed coset modulo an invariant normal subgroup $Y$ contains a
fixed element. Indeed if $xY$ is fixed, $x^{-1}\langle a\rangle x$
and $\langle a\rangle$ are complements in $Y\rtimes\langle a\rangle$,
and the correcting element of $Y$ takes the two lifts of $a$ to
one another, since they project to the same generator.

Every $x\in M\setminus K$ is $K$-conjugate into $A^\#B$. Split
$x$ into commuting powers on the primes of $e$ and on their
complement by the Chinese remainder theorem. Projection to $A$
preserves the order of the first part. Within
$K\rtimes\langle a\rangle$, where $a=xK$ under our identification,
the first part is conjugate to $a$ by the complement result.
The second then belongs to $C_K(a)=B$. A transporter in $M$
between two elements of $A^\#B$ fixes their common $A$-part,
by projection and taking powers. It lies in $C_M(a)=W$, so
fixes both parts.

Each $a\in A^\#$ fixes exactly $b$ conjugacy classes of $K$.
For a fixed class some element of $Ka$ centralizes a representative.
Its part on the primes of $e$ still centralizes the representative
and is $K$-conjugate to $a$, so the class meets $B$. If a transporter
in $K$ carries $y\in B$ to $z\in B$, it carries $\langle a\rangle$
to a complement inside $C_K(z)\rtimes\langle a\rangle$. Correct
by $C_K(z)$ to make the transporter centralize $a$. It now lies
in the abelian group $B$ and $y=z$. By OC-01, each such $a$
also fixes exactly $b$ irreducibles of $K$.

**OC-08. Constructing the local isometry.** Regard $\beta_j$ as
a character of $W$ trivial on $A$. Set
$$
 \Omega_j=\operatorname{Ind}_W^M\beta_j,\qquad
 F_{ij}=(\alpha_i-1)\Omega_j.
$$
For $i\ne0$, $F_{ij}$ vanishes on $K$ and has value
$(\alpha_i(a)-1)\beta_j(y)$ at $ay\in A^\#B$ by (2) and OC-07.
Each of these representatives has centralizer $W$ with no
repetition. Therefore for $i,k\ne0$,
$$
 [F_{ij},F_{kl}]_M=(1+[i=k])[j=l]. \tag{7}
$$
Let $\alpha=\alpha_1$. The permutation of $\operatorname{Irr}M$
given by multiplication by $\alpha$ has odd cycles. In each cycle
the coefficients of $F_{1j}$ sum to zero. Norm squared 2 gives
exactly two opposite unit coefficients in a single cycle.
Now $F_{2,j}=F_{1j}+\alpha F_{1j}$ also has norm squared 2
since $e\ge3$. Thus the two positions must be adjacent. Otherwise
there are four distinct positions. The cycle length exceeds 2,
so there is a signed irreducible $\psi_j$ with
$$
 F_{1j}=(\alpha-1)\psi_j,\qquad
 F_{ij}=(\alpha_i-1)\psi_j,\qquad
 \psi_j(ay)=\beta_j(y)\quad(a\ne1).
 \tag{8}
$$
The second equality follows by summing translates of the first,
and the last by cancellation of the nonzero $\alpha(a)-1$.
Every nonzero $i$ gives a nonzero $F_{ij}$, so this cycle has
length $e$. Its augmentation hyperplane is spanned by those
$F_{ij}$. Distinct $j$ give disjoint cycles since the hyperplanes
are mutually orthogonal by (7). Here $\psi_0=1$, as
$F_{1,0}=\alpha-1$ and the adjacent pair has a unique signed
starting point in a cycle longer than 2.

The assignment $\sigma(w_{ij})=\alpha_i\psi_j$ is therefore an
isometry preserving virtual characters and the principal character.
It gives $F_{ij}-F_{i0}$ on mixed differences and hence agrees
with induction there. This proves existence.

For any cyclic TI isometry, in any ambient group, the images of
the $w_{ij}$ are mutually orthogonal signed irreducibles because
they are virtual of squared norm 1. For $i,j\ne0$ the difference
$$
 \operatorname{Ind}_W^L((\alpha_i-1)(\beta_j-1))-1_L
$$
is the sum of the three distinct signed entries at $(i,j),(i,0)$
and $(0,j)$ with the last two signs reversed. Two such sums in
the same row and different columns recover the unique common
signed entry at $(i,0)$ with its sign reversed. The column
calculation recovers the other axis. Both choices are available
as $e,b\ge3$. This proves uniqueness wherever an isometry exists.
In particular all automorphisms of $F_0$ act on its entries by the
corresponding multiplication of the two indices. Conjugating the
map on both sides gives another isometry with the same defining
properties.

## 4. Degrees, induced rows and bridges

**OC-09. All local characters above fixed constituents.** Let
$\delta_j\in\{1,-1\}$ be the unique sign with
$\mu_{0j}=\delta_j\psi_j$ an actual irreducible. Put
$$
 \mu_{ij}=\alpha_i\mu_{0j},\quad
 d_j=\mu_{0j}(1),\quad \theta_j=\mu_{0j}|_K,\quad
 R_j=\sum_i\mu_{ij}.
$$
The signs are well defined also for $j=0$, with
$\delta_0=d_0=1$. By OC-03,
$$
 [\theta_j,\theta_l]_K=\sum_i[\mu_{0j},\alpha_i\mu_{0l}]_M=[j=l],
 \qquad \operatorname{Ind}_K^M\theta_j=R_j.
 \tag{9}
$$
Indeed $\operatorname{Ind}_K^M 1_K=\sum_i\alpha_i$.
Thus the $b$ distinct $\theta_j$ are irreducible and fixed by $A$.
By OC-07 these are all irreducibles fixed by any nonidentity
element of $A$. Every other orbit has length $e$ and induces an
irreducible orthogonal to the entire $\mu$ array by (4).
Complex conjugation, meaning the inverse root change, sends
$\mu_{ij}$ to $\mu_{-i,-j}$ and $R_j$ to $R_{-j}$.

For $j\ne0$ we have $d_j>1$. Otherwise the linear character
$\mu_{0j}$ kills $K=M'$ and cannot have the varying values
$\delta_j\beta_j(y)$ at fixed $a\ne1$ in (8). By OC-01 its degree
is odd. The character $\mu_{0j}|_A-\delta_j 1_A$ vanishes on
$A^\#$, so equals $n_j$ times the regular character of $A$,
where
$$
 d_j-\delta_j=e n_j,\qquad n_j\text{ even},\qquad n_j\ge2.
 \tag{10}
$$
Indeed $n_j$ is an integer by pairing with a nonprincipal
linear character. It is positive by $d_j>1$ and even by oddness
of $d_j,e$.

If $b$ is prime, units modulo $4g$ act transitively on the
nonzero $j$ by the Chinese remainder theorem. With OC-08 they
preserve both the sign and the degree. Thus $d_j=d$,
$\delta_j=\delta$ and $n_j=n$ are independent of $j\ne0$.
Equations (8)–(10) prove the entire
[local constants assertion](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/TypeIIIIVExclusionStatements.lean#L582-L599)
under (6) and this prime hypothesis. The quantifier over **every**
row setup is covered by the uniqueness of $\sigma$, of the
products and inflations, and of the sign of each signed unit.

**OC-10. A member of the full family of degree $e$.**
The group $K$ is nontrivial since it contains $B$, and is solvable,
so $K/K'\ne1$. Its nonprincipal linear characters exist by OC-01
applied to this abelian quotient. Each has free $A$-orbit by
OC-09, since the only fixed linear character is $\theta_0$.
Choose one such induction $\zeta$. It lies in (5), is irreducible
of degree $e$ and is orthogonal to all $\mu_{ij}$. Its dual
$\bar\zeta$ is distinct by oddness and has the same properties.
In particular $|K:K'|\ge 2e+1$. For $b$ prime, the data
$\sigma,\zeta,d,n,\delta$ satisfy exactly
[the uniform bridge hypotheses](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/UniformLocalBridgePuncturedSupportNorm.lean#L124-L136).

For $j\ne0$ the bridge
$$
 B_{ij}=\mu_{ij}-\delta_j\alpha_i-n_j\zeta
 \tag{11}
$$
is integral of degree zero. On $A^\#B$ its value is
$\delta_j\alpha_i(a)(\beta_j(y)-1)$. Thus by OC-07 its support is
contained in $K^\#\cup(W_0)^M$, where an exponent on a set denotes
the union of conjugates. By orthogonality, for $j,l\ne0$,
$$
 [B_{ij},B_{kl}]=[i=k][j=l]+\delta_j\delta_l[i=k]+n_j n_l,
 \qquad
 \sum_i B_{ij}=R_j-\delta_j R_0-e n_j\zeta.
$$
In the uniform case (11) agrees with the
[source definition](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/UniformLocalBridgePuncturedSupportNorm.lean#L92-L100).
The combinations $R_j-d_j\zeta$ and $\zeta-\bar\zeta$ lie
in the degree-zero part of (5), supported on $K^\#$. The row $R_0$
is excluded from (5). Identities involving it must use the support
map on a suitable combination. The putative coherence map has no
specified value on $R_0$.

## 5. The ambient cyclic TI isometry

**OC-11. Existence for the needed orders.** Assume $G$ is perfect
of odd order, $W=A\times B$ with $A,B$ cyclic of coprime
orders $e,b>1$, and one of $e,b$ prime.
Assume every transporter in $G$ returning a member of $W_0$ to
$W_0$ belongs to $W$. This follows from the TI condition on $W_0$
with normalizer $W$. It implies that induction to $G$ of a function
supported on $W_0$ has the same values there and is zero on the
rest of $W$. By adjunction this induction is isometric on that
support. We prove that it extends uniquely to a cyclic TI isometry
$\omega$ on $W$, with
$$
 \eta_{ij}=\omega(w_{ij}),\quad \eta_{00}=1_G,\qquad
 X_{ij}:=\operatorname{Ind}_W^G((\alpha_i-1)(\beta_j-1))
   =\eta_{ij}-\eta_{i0}-\eta_{0j}+1_G
 \quad(i,j\ne0).
 \tag{12}
$$

Interchange the two factors for this proof if needed so $b$ is
prime. The principal coefficient of $X_{ij}$ is 1, and
$[X_{ij},X_{kl}]=(1+[i=k])(1+[j=l])$ for nonzero indices.
Consequently $X_{ij}-1_G$ is a triple of distinct signed
nonprincipal irreducibles, of total signed degree $-1$.

Group the nonzero $i$ by the order $m$ of $\alpha_i$.
Within one such block, the root changes are transitive on pairs
$(i,j)$ by coprimality and the Chinese remainder theorem. No
underlying irreducible can occur with opposite signs in two
triples of this block. Otherwise a root change carrying one
triple to the other gives two entries of opposite signs and
equal unsigned degree inside that triple. They are distinct
since no entry is repeated. The third entry would have degree
$-1$, impossible because perfection rules out nonprincipal
linear characters.

Thus two different triples in the block share exactly one signed
entry if one index agrees, and none if both differ. At any cell,
the entries shared along its row (fixed $j$) and along its column
(fixed $i$) are disjoint. Otherwise two triples differing in
both indices would share an entry. The counts shared in the two
directions are constant by transitivity, both positive, with sum
at most 3. A count of 2 is impossible. In a line in that direction
the corresponding two-element sets would be distinct, pairwise
intersecting, with every element repeated. Given two such sets
$\{x,y\},\{x,z\}$, a family with common entry $x$ cannot repeat
$y$. Otherwise the family contains $\{y,z\}$ and no fourth set.
Three sets are impossible since the line length is either
$\varphi(m)$ or $b-1$, both even by pairing inverses. Thus there is
one common signed entry per row and one per column, with the
remaining entry private to each cell.

If $e$ is composite, use the block of order $e$. It has at least
four columns, since $1,-1,2,-2$ are distinct units modulo odd
composite $e$. Triples in the same row in different blocks have
inner product 1. They must share just one underlying entry and
with equal signs. Sharing all three with one sign different
would change their signed degree. A triple in another block
meeting all columns of the large block in that row must contain
the common row entry. Otherwise its three positions would have
to meet at least four disjoint pairs of remaining entries.
Thus the row entries agree throughout. Entries other than row
entries avoid all row entries, as seen within each block.
A column entry cannot occur in a different block because the
same-row intersection would then contain two entries. Finally
two cells in different blocks and rows could share only their
private entries, contrary to inner product zero. This proves
the decomposition throughout. For prime $e$ there was just one
block.

Use the negatives of the shared entries on the corresponding
axes, the private entries in the interior and $1_G$ at $(0,0)$.
These are mutually orthogonal signed units and (12) holds.
The mixed-difference basis proves the induction condition.
Uniqueness, Galois equivariance and compatibility with transposing
the two factors follow from OC-08. When $G$ is nonabelian simple,
perfection follows because $G'$ is nontrivial and normal.

**OC-12. Restriction and congruences.** For any virtual character
$Z$ of $G$, put $z_{ij}=[Z,\eta_{ij}]_G$ and
$r_{ij}=[Z|_W,w_{ij}]_W$. Pairing with (12) gives
$$
 r_{ij}-z_{ij}=a_i+c_j
 \tag{13}
$$
for integers $a_i,c_j$, since the mixed second differences vanish.
In particular, if $Z=\eta_{kl}$ the right-hand correction vanishes
as a character sum on $W_0$ by the two geometric sums. Thus
$\eta_{kl}(ay)=\alpha_k(a)\beta_l(y)$ on $W_0$. Summing (13)
over $j$ and taking differences in $i$ shows
$$
 [Z|_A,\alpha_i-\alpha_{i'}]_A
   \equiv\sum_j(z_{ij}-z_{i'j}) \pmod b.
 \tag{14}
$$
Interchanging the factors gives the congruence modulo $e$ on $B$.
The modulus is the order of the factor summed out.
For $Z=\eta_{kl}$ the right side of (14) reduces to
$[i=k]-[i'=k]$. This uses integral multiplicities, including
for signed restrictions. If $Z$ vanishes on $W_0$ then
$z_{ij}=z_{i0}+z_{0j}-z_{00}$ by (12). In particular if $z_{00}=0$
and some $z_{0j}\ne0$, every fixed-$i$ line has a nonzero entry,
so $\|Z\|^2\ge e$. Equality forces just one column, constant
$\pm1$, and no constituents off the array. Indeed line $i=0$
then has a single entry, and any nonzero $z_{i0}$ would leave
at least $b-1\ge2$ nonzero entries on that line.

Finally if $x\in G$ has order prime to $e$, then each
$\eta_{i0}(x)$ is an integer. Its eigenvalue sum uses roots of
order dividing $|x|$. Every unit modulo $|x|$ lifts to a unit
modulo $4g$ congruent to 1 modulo $e$ by the Chinese remainder
theorem. Such a change fixes $\eta_{i0}$ by equivariance. Thus
every root change fixes the value. It lies in
$O\cap\mathbb Q=\mathbb Z$ by Foundations §2. Pairing $i$ with
$-i$ now gives
$$
 \sum_i\eta_{i0}(x)\in 1+2\mathbb Z.
$$
This statement concerns the whole signed sum, including the
principal term, even when $e$ is composite.

## 6. The Type II pair when the action is not free

Here the local letters $M,K,A,B$ of (6) refer to the **opposite**
maximal subgroup $N$ in the source. Thus $A$ is its outer factor
$W_2$, of prime order $e$, and $B$ is its inner factor $W_1$,
possibly composite. To obtain the ambient array use the transpose
of §5. We write $H$ for the product of the normal Sylow subgroups
of this $M$ and assume
$$
 K=H\rtimes U,\quad U\ne1\text{ abelian and normalized by }A,
 \qquad B\le H,\quad
 \exists U_0\le U,\quad \exp U_0=\exp U,\quad
 C_H(u)=1\ (u\in U_0^\#).
 \tag{15}
$$
The last condition is understood with the displayed choice of
$U_0$. Normal Sylow subgroups at distinct primes commute since
their commutators lie in both. Thus $H$ is a nilpotent normal
Hall subgroup. In particular its order is coprime to $|U|e$.
Also $C_U(a)=1$ for every $a\in A^\#$ by (6).

**OC-13. Changing the witness.** The stated assumptions follow
for the specified witnessed complement $U$ from the
[Type II definition](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Definitions/LocalTypesIIThroughV.lean#L74-L102)
and [the witnessed configuration](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Definitions/TheWitnessedPConfiguration.lean#L38-L63).
The existential Type II witness may be different. Its outer
order is $[M:M']$, hence the given $e$ is prime as well.
Its complement to $H$ in $K$ is abelian and nontrivial.
The Type II identity equates the Hall core of $K$ and $H$, so
[the equal-exponent clause](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Definitions/TheLocalFrobeniusTypePredicate.lean#L17-L24)
gives the subgroup acting freely on $H^\#$. By OC-07, conjugation
by $H$ transfers these properties to the specified complement
$U$. This does not require the transferred $U_0$ to be invariant
under $A$. The source
[Hall core](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Definitions/NormalSylowHallCore.lean#L17-L29)
is exactly the product used above.

**OC-14. Equal degrees.** Suppose $C_H(u)\ne1$ for some $u\in U^\#$.
Then $U$ is noncyclic. Indeed if cyclic, equality of exponents
would give $U_0=U$. We will construct
$\gamma,\lambda\in\operatorname{Irr}K$ with
$$
 \gamma(1)=\lambda(1)=d,\quad
 H\nleq\ker\gamma,\quad H\nleq\ker\lambda,\quad
 A\text{ fixes }\gamma,\quad
 |\lambda^A|=e .
 \tag{16}
$$

Choose a nontrivial Sylow $r$-factor $P$ of $H$. The quotient
$P/(P'P^r)$ is a nonzero elementary abelian group, since a
nontrivial finite $r$-group has a quotient of order $r$.
For example its center is nontrivial by class counting, and
factoring out a central subgroup of order $r$ repeats the
argument until the last nontrivial quotient. Project $H$ to that
elementary quotient and take a nonzero irreducible quotient $V$
as an $\mathbb F_r[U\rtimes A]$-module by a maximal proper
invariant subspace. All projections are equivariant. Each
$u\in U_0^\#$ acts freely on $V^\#$ by fixed-coset lifting
in OC-07. Also $C_V(A)$ is the image of $C_H(A)=B$ there
because $A$ is cyclic, so has dimension at most 1.

Over a finite extension splitting $X^{|U|}-1$, diagonalize the
commuting matrices of $U$. This can be done one at a time by
the eigenprojections, since $r\nmid |U|$. A field obtained by
successive least-degree monic factors has degree at most $|U|!$
and size at most $r^{|U|!}$. All weights are nontrivial since
$U_0\ne1$ and its nonidentity elements have no fixed vector.
Every nonidentity $a\in A$ has $[U,a]=U$ because
$u\mapsto u^{-1}u^a$ is injective and $U$ abelian. Thus no
nontrivial weight is $a$-invariant. On an orbit of $e$ weight
spaces the $A$-fixed dimension equals the dimension of the
first weight space, by summing the translates of its vectors
and reading the first component. Ranks do not change under
scalar extension. Consequently there is exactly one orbit of
$e$ lines. In particular
$$
 \dim V=e,\qquad \dim C_V(A)=\dim C_{V^*}(A)=1.
 \tag{17}
$$
The last equality follows also by transposing the equation
for a generator. The dual $V^*$ over the prime field is
irreducible by annihilators.

Put $D=C_U(V)$ and $d=|U/D|$. This is $>1$ since $U_0\ne1$.
Choose a nonzero $A$-fixed functional $v$ on $V$ and identify
it with a character of the additive group by a primitive
$r$th root in $F_0$. Its stabilizer in $U$ is exactly $D$.
Indeed an element fixing $v$ fixes its entire orbit, since
$U$ commutes with itself and $A$ fixes $v$. This orbit spans
$V^*$ by irreducibility. The quotient
$K\to V\rtimes(U/D)$ is defined by the equivariant projection
and the quotient action. Induce $v$ there from $V$ and inflate
to $K$. By (4) we obtain an irreducible $\gamma$ of degree $d$.
Its restriction to $V$ in the quotient is a sum of nontrivial
characters, so it detects $H$, and it is fixed by $A$.

* If $D\ne1$, choose a linear character of $U$ nontrivial on $D$.
  It exists by column orthogonality for the abelian group $U$.
  Twist $\gamma$ by its inflation through $K/H$. The result
  $\lambda$ has the same degree and detects $H$. On $D$ its
  values are $d$ times the chosen character. The subgroup $D$
  is $A$-invariant, and $[D,a]=D$ for $a\ne1$ by the same
  injectivity as above. Hence no such $a$ fixes $\lambda$.
* Suppose $D=1$. The $r$th-power field map acts on the weight
  lines of $V^*$ and commutes with the $e$-cycle of $A$.
  A permutation commuting with a full cycle is a power of it,
  determined by the image of one letter. Since $e$ is prime
  the permutation is either transitive or trivial. Transitivity
  makes all the weight kernels equal by powering. Their
  intersection is trivial, so one weight embeds $U$ in a field
  multiplicative group, impossible since $U$ is noncyclic.
  Finite multiplicative subgroups are cyclic by the order and
  polynomial root count in Foundations §2. The remaining case
  fixes every weight. Their eigenvalues lie in $\mathbb F_r$
  as roots of $X^r-X$, and the one-dimensional simultaneous
  eigenspaces have bases over $\mathbb F_r$ by elimination.

  The determinant of $U$ on $V^*$ is trivial since it is
  $A$-invariant and $[U,A]=U$. The diagonal action is faithful,
  and its last entry is determined by the others. Each coordinate
  has odd order dividing $r-1$, so lies in a subgroup of order
  at most $(r-1)/2$. Therefore
  $$
    |U|\le ((r-1)/2)^{e-1} < (r-1)^{e-1}.
  $$
  There are $(r-1)^e$ dual vectors with every coordinate nonzero.
  Their $U$-orbits are free and $A$ permutes those orbits.
  Each invariant orbit contains an $A$-fixed vector by orbit
  counting, as $e$ is prime and $e\nmid |U|$. There are at most
  $r-1$ such nonzero vectors by (17). Thus at most
  $|U|(r-1)<(r-1)^e$ full-support vectors lie on invariant
  orbits. Choose one on a noninvariant orbit. Its induction
  as above gives $\lambda$ of degree $|U|=d$, detecting $H$,
  with orbit length $e$ by (4) and primality of $e$.

This proves (16) with both degree and stabilizer specified. The
determinant condition in this count saves a factor. Merely bounding
$|U|$ by $((r-1)/2)^e$ would not settle all $r$.

**OC-15. The four characters and their support.** By OC-09,
$\gamma=\theta_j$ for a unique $j\ne0$. Write
$\xi=\operatorname{Ind}_K^M\lambda$. Then
$$
 \xi\in\operatorname{Irr}M,\qquad
 [\xi,\mu_{it}]_M=0\quad\text{for all }i,t,\qquad
 \xi(1)=ed=R_j(1).
 \tag{18}
$$
Moreover $\delta_j=1$. Indeed $A$ acts freely on $(U/D)^\#$
since the map $u\mapsto u^{-1}u^a$ is surjective also after
quotienting. Thus $d\equiv1\bmod e$, and (10) forces the sign.
The four functions
$$
 R_j,\quad R_{-j},\quad \xi,\quad \bar\xi
 \tag{19}
$$
are pairwise orthogonal with squared norms $e,e,1,1$.
They all have degree $ed$. Here $j\ne-j$ by oddness of $b$,
and $\xi\ne\bar\xi$ by OC-01. Away from the identity their
supports lie in
$$
 \mathcal B=\{x\in K^\#:C_H(x)\ne1\}
       =\bigcup_{y\in H^\#}C_K(y)^\# .
 \tag{20}
$$
They vanish off $K$ by induction. Every irreducible constituent
of (19) detects $H$, by restriction and normality of $H$ in $M$.
Its $H$-fixed space is therefore zero. When $x\in K$ has
$C_H(x)=1$, its $H$-conjugacy orbit is the entire coset $xH$
by size and normality. Averaging over that coset gives zero by
OC-03, hence the value at $x$ vanishes. Thus every degree-zero
combination of (19) is supported on (20), as required. Also
$\mu_{ij}-\mu_{i,-j}$ has support in
$\mathcal B\cup(W_0)^M$ for each $i$, by (8) and equality of the
two signs and degrees. These support statements precede applying
any Dade isometry.

An optional bridge on this smaller support is also available.
Let $\pi$ be the permutation character of $(U/D)\rtimes A$ on
$U/D$, lifted to $M$ via the natural quotient. It has degree $d$,
value 1 on $A^\#B$ and value zero on $x\in K$ with $C_H(x)=1$.
For the last claim the image of $x$ in $U/D$ cannot be trivial,
since it would act trivially on $V$. To see this, the order of
$x$ is prime to $|H|$ in this case. Any nontrivial primary part
of $x$ on a prime of $H$ would be a power of $x$ lying in the
normal Hall subgroup $H$ and centralizing $x$. Fixed-coset
lifting thus applies to the action of $\langle x\rangle$ on $H$
and gives $C_V(x)=0$. The quotient image is a nonidentity
translation. Consequently $\mu_{ij}-\alpha_i\pi$ is integral of
degree zero and supported in $\mathcal B\cup(W_0)^M$.
Subtracting a multiple of $\xi$ from $\mu_{ij}-\alpha_i$
merely to cancel the degree would leave an unwanted $-1$ on
$K^\#\setminus\mathcal B$.

## 7. The free partner and size bounds

**OC-16. Size inputs.** If (15) holds and every element of
$U^\#$ acts freely on $H^\#$, use the same nonzero quotient
$V$ as in OC-14. Every nonidentity element acts freely on
$V^\#$ by OC-07, also after scalar extension by the rank test.
A single simultaneous weight is then faithful, so $U$ is cyclic.
For each prime $r\mid |U|$ the subgroup of order $r$ is
$A$-invariant. The action of $A$ on it is faithful by (6).
Thus $e\mid r-1$ and $r\ge 2e+1\ge7$. In $K=H\rtimes U$ the
set (20) is now exactly $H^\#$. Indeed for $u\in U^\#$ its
$H$-orbit fills $uH$, so each element outside $H$ also acts
freely. Every element of $H^\#$ centralizes itself.

Return to the first local group in (6), with the original
$e=|W_1|$ and $b=|W_2|$. The witnessed configuration supplies
$B\le K'$, a stronger condition than needed for OC-09. Thus
$$
 h=|K|=|K'|\,|K:K'|\ \ge\ b(2e+1)
 \tag{21}
$$
by OC-10. In particular this inequality and $|U|\ge7$ on the
opposite free partner give the two group size inputs in the
[final numerical comparison](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/TypeThreeFiveFrobeniusPartnerContradiction.lean#L467-L486).
An estimate for a set of ambient elements still requires its own
counting argument.

## 8. Transfer, live applications and findings

### Arithmetic boundary

The input consists of multiplication tables, distinguished subsets
and maps on them. All subgroups, quotients, coset maps, automorphism
and character permutations in §§1–7 are finite lists. Kernels and
centralizers are tested by table entries or power-basis equalities.
The derived subgroup is the closure of the commutator list, obtained
by at most $g$ strict enlargements. In the solvable cases the
derived chain has at most $g$ strict decreases.

For OC-01–06 the construction uses two existential thresholds as
detailed in [Foundations §§1,5](foundations.md). After choosing the
common diagram, matrix operations use elimination with the finite
rational multiplication tables. A typical induction assertion is
that there exist the partial list through index $k$ and traces of
all elimination steps, with the indicated projection, rank and
orthogonality equalities verified. Each step extends the previous
list by one computed entry. No assertion about simplicity over
all extensions or all rational matrices is used as the induction
formula. The alternative bounded construction in
[Fields and modules §§1–3](../fields-modules/README.md) supplies
height bounds and optional realization over the value field. Neither
is required for the existential proof.

For OC-07 the descending quotient chain and the rising list of
correcting elements have at most $g$ entries each. For OC-08–12
one may record partial coefficient arrays in the recognized lists,
with each asserted character, orbit, intersection, sign, mixed
difference and norm verified by finite tests. For OC-13–16 the
module quotient is obtained by subset search. The finite field
size bound in OC-14 bounds every vector, weight and orbit search,
with a trace for factorization and the chosen eigenbases. The
witness in (16) can finally be checked directly in the ordinary
lists for $K,M$, including all kernel and stabilizer tests. These
procedures use bounded tests or existential induction on the
existence of finite calculation traces. The bounds are uniform in
$g$, including nonstandard tables in $I\Sigma_1$.

The applications have no quantifier over an arbitrary infinite
coefficient field. For the induction identities and support maps,
equality on a displayed basis determines the linear statements.
For isometries carrying virtual characters to virtual characters,
the basis vectors have integer image coordinates fixed by their
norms up to a finite search. In particular the assertions about
every setup concern every admissible finite image array. The
formula for the support map itself and its integrality must still
be verified where it is used.

### Claim inventory

The immutable source for all AxiomMath links is
[CFSG revision a41915e0](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/OddOrder/OddOrderTheoremUnconditional.lean#L640-L677).
The [assembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/TypeIIIToVInducedFamilyNoncoherence.lean#L50-L74)
obtains a Type II partner with the factors reversed, forces that
partner to act freely, then contradicts the free case. The table
records applications along this route. It counts mathematical
claims, with no estimate of formal declaration coverage.

| Claims | Source instance | What passes to the next use |
|---|---|---|
| OC-01–03 | [induction definition and degree](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Definitions/NormalInducedCharacterFamily.lean#L34-L55), [products and inflations](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/TypeIIIIVExclusionStatements.lean#L161-L198) | The same conjugation sum, degree convention and product basis, with actual multiplicities. Formula (1) supplies the class counts for list recognition. |
| OC-04 | [integrality clause](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/TypeIIIIVExclusionStatements.lean#L549-L557) | The whole-group test is proved. A separate restriction argument for the specified Dade map is required. |
| OC-05–06 | [image set](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Definitions/NormalInducedCharacterFamily.lean#L98), [full, kernel, detection and coherence predicates](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/TypeIIIIVExclusionStatements.lean#L133-L159) | Orbit representatives, integer basis and support criterion for degree zero. No division of an integral relation by an unchecked index. |
| OC-07–10 | [witness](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Definitions/TheWitnessedPConfiguration.lean#L38-L63), [constants](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/TypeIIIIVExclusionStatements.lean#L582-L606), [choice of bridge data](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/TypeIIIVCoherentCrossedRowData.lean#L143-L208), [bridge values and norms](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/UniformLocalBridgePuncturedSupportNorm.lean#L167-L283) | The witness supplies (6). The prime second factor gives uniform $d,n,\delta$. Equations (9)–(11) give the rows, the actual linear-orbit induction $\zeta$, its family membership, and the punctured support and Gram data. |
| OC-11–12 | [ambient isometry and transposed use](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/TypeIIIToVCoherenceFrobeniusPartner.lean#L109-L153), [crossed row target](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/TypeIIIIVExclusionStatements.lean#L523-L536) | One common signed array, correct axes, mixed values, Galois action, integral restriction congruences and odd principal-axis sum. The supported linear combinations with a signed character outside the array still require coherence. |
| OC-13–14 | [equal-degree pair](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/TypeIIDerivedFrobeniusOrEqualDegreePair.lean#L161-L170), [nonfree premise](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/TypeIINonfrobeniusCrossedColumnData.lean#L89-L100) | In the actual opposite witness (16) gives both detection tests, equality of degrees, invariance of the first character and an injective orbit map for the second. |
| OC-15 | [row witness](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/TypeIINonfrobeniusCrossedColumnData.lean#L260-L286), [four-function vanishing](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/TypeIINonfrobeniusCrossedColumnData.lean#L627-L651), [column use](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/TypeIINonfrobeniusCrossedColumnData.lean#L712-L748) | Equations (18)–(20) give the same four functions, equal degrees and vanishing for every containing support in the source. The ambient signed column is a separate deduction. |
| OC-16 | [free partner comparison](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/TypeThreeFiveFrobeniusPartnerContradiction.lean#L440-L486) | The bounds $\lvert U\rvert\ge7$ and (21) hold before any packet estimate. |

**Counts for this contribution.** Eight reusable deductions or
direct applications are OC-01–07 and OC-13. Eight special arguments
are OC-08–12 and OC-14–16. The latter use the local fixed-point
hypothesis, the signed triple calculation, or the Type II action
on a quotient and its dual. They are proved here with their stated
inputs. The counts are disjoint and include the elementary restriction
test once.

**Unexamined dependencies.** The nine upstream hypotheses in the
[assembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/TypeIIIToVInducedFamilyNoncoherence.lean#L50-L59)
are not established by this contribution. Their roles, rather than
their proofs, have been inspected. They are the two classification
and partner assertions, the three assertions on $\kappa$, support
disjointness and the $\sigma$ core, the second-factor primality
assertion, and the three assertions on signalizer coprimality,
structure and Type II extended support. The displayed applications
consume only their indicated consequences. Once a reversed Type II
witness exists, primality of the second factor also follows directly
from OC-13. Three downstream tasks remain outside this inventory of
ordinary calculations.

1. Verify the actual support maps, including the needed elementary
   restrictions or a direct integral argument, and disjointness.
2. Obtain the supported ambient row and column from the coherence
   hypothesis and contradict the nonfree case.
3. Prove the projection and counting estimates excluding the free
   case.

Those tasks can be discharged by linked arguments in other
workstreams. This paper by itself does not claim noncoherence,
solvability, a release or a completed protocol check.

### Development and checks

* **OC-F1, source family.** Replacing each induction by the induction
  of a degree-zero difference would erase the actual degree-$e$
  member. The source uses an image set of actual inductions.
  OC-06 and OC-10 retain it and form differences only inside
  the degree-zero kernel.
* **OC-F2, signs and composite orders.** Root changes need not be
  transitive on all nonprincipal characters of a composite cyclic
  group. OC-09 uses the prime hypothesis only for uniformity.
  OC-11 splits the other factor by order and uses the largest block
  to join the common entries. The smallest lines of length 2 are
  covered by the repeated-pair argument.
* **OC-F3, Type II bridge.** The support in (20) can be smaller than
  $K^\#$. A degree adjustment alone does not give the required
  support. OC-15 proves vanishing by the full coset orbit and
  supplies the optional permutation-character correction.
* **OC-F4, field sizes.** A bound on extension degree does not bound
  the rational entries in the auxiliary multiplication table.
  [Foundations §1](foundations.md#1-one-field-for-all-the-required-representations)
  separates the two issues. The bounded variant is in Fields and
  modules. The list test does not search over rational tables.

The ordinary foundations are a linked edited extract with provenance
in that file. OC-08 generalizes the twist calculation in the B1
draft fixed-row.md §2, SHA-256
**D2B57B79364D81D79F5F5D7C5BE235F649E484810A6BC52922A112976E669481**.
OC-11–12 adapt that section and paired-characters.md Lemma 4.1,
SHA-256
**98E05F61D622D7312396ADCB4359BE205414CE157F5CFADD91623BDABB965FAF**.
Their required mathematical arguments are supplied here in full.
OC-14–15 give the direct weight and support proof for this
experiment. The checks above are author checks. No computation or
external theorem is being used to settle a missing case.
