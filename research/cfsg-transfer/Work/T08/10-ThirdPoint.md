# Completing an initial pair of fours

## 1. Result

**Theorem J$^{++}$.** Suppose $G$ is finite nonabelian simple.
Choose a simple quotient type $M$ attaining the maximum simple
quotient order among components of the $X_t$. Suppose the largest
occurring cover over this type is simple. Then **every** $X_t$
has at most one component isomorphic to $M$. Indeed $r_2(M)\ge2$
is automatic by [I.11.1](../../OddOrder/11-conclusion.tex)
and [II.1.8](../../Embedding/01-reduction.tex#L393) applied
to the nonabelian simple $M$.

Use [J §§1–3](07-Multiple.md) and the rank-two clause of
[J$^+$](09-Generation.md). It suffices to check oddness of
$W(F,E)$ in the initial configuration at $t$. We use the idea
of [T16, ThirdPoint](../T16/ThirdPoint.md) of enlarging one
side by the original involution $t$. Here the centralizers
of involutions of $M$ can have nontrivial odd core. We keep
the smaller pure values of [G §2](05-Reciprocal.md) and use
a second fixed-subgroup identity at a mixed point.

Take $F\le P,E\le Q$ fours from the initial pair in J §2.
Put
$$
                  A=F\times\langle t\rangle .
$$
In the original simultaneous lifting these three groups
$F,E,\langle t\rangle$ form a direct product, since the two
components are simple and $t$ is central in its centralizer.
Thus $A$ has rank three and centralizes $E$.
Write $D_{fe}=U_f\cap U_e$ for $f\in F^\#$ and $e\in E^\#$.
At the pure points set
$$
          \theta(f)=\langle D_{fe}:e\in E^\#\rangle,\qquad
          \theta(e)=\langle D_{fe}:f\in F^\#\rangle .
$$
These are $AE$-invariant subgroups of their respective odd
cores. We have (G4) by J §3. In particular
$$
 \begin{gathered}
       [U_f,E]\le\theta(f),\qquad [U_e,F]\le\theta(e),\\
             C_{\theta(y)}(z)\le\theta(z)
                 \quad(y,z\in F^\#\cup E^\#).                \tag{J13}
 \end{gathered}
$$
Each $\theta(f)$ and $\theta(e)$ is contained in $W(F,E)$.
We shall assign to every remaining $x\in A^\#$ an
$AE$-invariant subgroup $\theta(x)\le U_x$ satisfying
$$
       C_{\theta(e)}(x)\le\theta(x),\qquad
       C_{\theta(x)}(e)\le\theta(e)
                          \quad(e\in E^\#).                  \tag{J14}
$$
These suffice for completion, by §5 below.

## 2. Additional projections

Take $x\in tF$. Write $x=t v$ with $v\in F$ and put
$$
  B=F\quad(v=1),\qquad B=\langle v\rangle\quad(v\ne1).
$$
Here $B$ is a subgroup of operators. At $x$ the component
transported from $M_2$ at $t$ is single. This is immediate
at $t$; otherwise all three $f\in F^\#$ give single transport
from $M_2$ by J §2, and $x$ commutes with them and centralizes
$M_2$ in projection. The triangle (P2) would make all three
interchange the same pair if the transport to $x$ were
paired. Denote the component at $x$ by $L_x$. By (P1), $E$
projects into $L_x$ and $F$ into $C_{X_x}(L_x)$. At each
$f\in F^\#$ also $x$ projects into $C_{X_f}(L_f)$, where
$L_f$ is the analogous component.

We claim
$$
 \begin{aligned}
       [C_{U_e}(x),F]&\le U_x ,
                & C_{U_e\cap U_f}(x)&\le U_x ,\\
       [C_{U_x}(f),E]&\le\theta(f),
                & [C_{U_x}(e),B]&\le\theta(e).
 \end{aligned}                                                \tag{J15}
$$
Here and below $f\in F^\#$, $e\in E^\#$ range independently.
For the first line use (G5) at $x$ with the two positions
just described. More explicitly the image of $C_{U_e}(x)$
is normal odd in $C_{X_x}(\pi_x(e))$ by odd lifting. That
centralizer preserves $L_x$ since $\pi_x(e)$ belongs to
it nontrivially. Its odd core centralizes $C_{X_x}(L_x)$,
normal there with trivial odd core by J §3. The odd core
at $\pi_x(f)$ centralizes the subnormal component $L_x$,
so the two odd cores intersect trivially. This proves the
first line, and gives
$$
                      C_{\theta(e)}(x)\le U_x                \tag{J16}
$$
by decomposing under $F$. The displacements are covered by
the first inclusion, and an $F$-fixed element lies in $U_f$
by (J13).

At $f$, the image of $C_{U_x}(f)$ is in the odd core
of the centralizer of $\pi_f(x)$, which centralizes the
subnormal component $L_f$. Thus its $E$-displacements
belong to $U_f$, hence to $\theta(f)$ by repeated coprime
displacement and (J13). The identity used here and below
is $[Y,V]=[[Y,V],V]$ for a 2-group acting on an odd group;
it follows from $Y=[Y,V]C_Y(V)$ and normalization by the
fixed group.

At $e$ let $J_e$ be the selected component containing
$\pi_e(F)$, so $\pi_e(t)$ centralizes $J_e$ by transport.
When $x=t$ the same argument gives the last inclusion in
(J15), using $F$ in place of $E$. When $x=tv$, $v\ne1$,
$C_{J_e}(\pi_e(v))$ is subnormal in $C_{X_e}(\pi_e(x))$
by intersection. The element $\pi_e(v)$ is a central
involution of this subnormal subgroup. It centralizes
the odd core of the ambient centralizer: successive
commutation of that odd core with the involution descends
the subnormal chain to the indicated subgroup and then
to $1$, while coprime displacement makes the commutator
stable after one step. Therefore $[C_{U_x}(e),v]\le U_e$.
Repeat the displacement once more and use (J13) as before.
This proves (J15) without asserting triviality of the odd
core of $C_{J_e}(\pi_e(v))$.

## 3. The mixed points

Put $T=[U_x,B]$. For $x=tv$, $v\ne1$, write $f=v$, so
$T=[U_x,f]=[T,f]$. We prove
$$
                     C_T(f,e)\le\theta(f)\cap\theta(e)
                         \qquad(e\in E^\#).                   \tag{J17}
$$
Apply the fixed-subgroup identity
[(S8)](02-Separation.md), equivalently
[VI.9.1](../../Abelian/09-kernels.tex#L11),
to the four $V=\langle f,e\rangle$ acting on $T$. Since
$[T,V]=T$, it gives
$$
             C_T(V)=\langle C_{[C_T(d),V]}(V):d\in V^\#\rangle.
$$
For $d=f$ the inner displacement lies in $\theta(f)$
by (J15), and for $d=e$ it lies in $\theta(e)$. Their
$V$-fixed elements lie in both values by (J13).

For $d=fe$ let $I=C_T(fe)$, $R=[I,f]$. On $I$ the actions
of $e$ and $f$ coincide, so $[I,V]=R$ and $C_R(V)=C_R(f)$.
Also $I,R$ are $E$-invariant and $R=[R,e]=[R,E]$.
Use (S8) a **second** time, now on $R$ under $E$:
$$
          C_R(E)=\langle C_{[C_R(c),E]}(E):c\in E^\#\rangle .
$$
For $c=e$ the subgroup $C_R(c)$ centralizes $f$, so the
inner displacement lies in $\theta(f)$ by (J15).
For $c\ne e$ we have
$$
        [C_R(c),E]=[C_R(c),e]=[C_R(c),f]\le\theta(c)
$$
by (J15). All the displayed $E$-fixed contributions also
centralize $f$ since $e$ acts there as $f$. By (J13) each
therefore lies in $\theta(f)$ and in $\theta(e)$.
Consequently $C_R(E)\le\theta(f)\cap\theta(e)$.
Decomposing $C_R(f)$ under $E$, its displacements lie in
$\theta(f)$ by (J15) and the fixed part has just been
handled. Since $C_R(f)$ centralizes $e$ it lies also in
$\theta(e)$ by (J13). This settles the third contribution
and proves (J17).

Decompose $C_T(e)$ under $\langle f\rangle$. Its
displacements lie in $\theta(e)$ by (J15), and its
fixed group does by (J17). Thus
$$
                        C_T(e)\le\theta(e).                   \tag{J18}
$$

## 4. The original point

For $x=t$ we have $B=F$ and $T=[U_t,F]$. Again (J18)
holds. To see this, for $f\in F^\#$ write $Y=C_{U_t}(f)$.
The subgroup $[Y,E]$ is normal in $Y$, invariant under
$F$, and lies in $\theta(f)$ by (J15). Moreover
$[C_Y(E),F]$ belongs to $\theta(e)$ for each $e\in E^\#$
by (J15). It centralizes $f$ and hence belongs to
$\theta(f)$ by (J13). Since $Y=[Y,E]C_Y(E)$ this gives
$$
                     [C_{U_t}(f),F]\le\theta(f).
$$
By (S8) under $F$ and then (J13), $C_T(F)$ belongs to
every $\theta(f)$, because each contributing fixed
element in one such value centralizes the other points
of $F$. Now decompose $C_T(e)$ under $F$. Its
displacements are in $\theta(e)$ by (J15), and its
fixed part is there by (J13). This is (J18).

## 5. Balance on the eight

For both kinds of $x\in tF$ define
$$
       D=\langle C_{\theta(e)}(x,B):e\in E^\#\rangle,\qquad
                           \theta(x)=T D .
$$
By (J16) both factors lie in $U_x$, and $T$ is normal
there. All are $AE$-invariant. Decompose $C_{\theta(e)}(x)$
under $B$; the displacements are in $T$ by (J16), and
the fixed group is included in $D$. This is the first
half of (J14).

Choose any $b\in B^\#$. Then $D\le\theta(b)$ by (J13),
hence $C_D(e)\le\theta(e)$ as well. By (J18) we have
$C_T(e)\le\theta(e)$. The fixed group of $e$ in $TD$
is $C_T(e)C_D(e)$ by odd fixed lifting in $D/(D\cap T)$.
This proves the second half of (J14).

For any $a,a'\in A^\#$ the odd subgroup
$C_{\theta(a)}(a')$ is generated by its three fixed
groups for $e\in E^\#$. Each lies in $\theta(e)$ and
therefore in $\theta(a')$ by (J13)–(J14). Accordingly
the values on the entire eight $A$ satisfy the fixed
inclusions of [I.11.3](../../OddOrder/11-conclusion.tex#L64).
Their generated subgroup is odd and contains every
$D_{fe}$ since it contains $\theta(f)$. Thus $W(F,E)$
is odd. This supplies condition 2 of J §2 and proves
the theorem by [J$^+$](09-Generation.md).

All operators above are actual commuting elements in the
simultaneous Sylow subgroup at $t$. The two uses of (S8)
in §3 are on odd subgroups of $U_x$ with four operators;
the application of I.11.3 is on exactly seven values.
The mask constructions and the imported implications
have the bounds of [03-Transfer](03-Transfer.md). In
particular this argument adds no catalogue assumption
on odd sections of a centralizer.
