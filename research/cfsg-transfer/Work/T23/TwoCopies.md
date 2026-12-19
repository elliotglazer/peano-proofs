# The module at a double equality

Keep the hypotheses of [F2](Sharp.md), with
$k=k_i=d_i$, $L_i=\operatorname{SL}_2(2^k)$.
We use $W,\widehat U_i,O$ from [F](Factor.md),
$C=\Omega_1 Z(\widehat U_i)$ and $B=\widehat F_0$.
The groups acting on $W$ may be replaced by their images.

**Lemma F3.** Write $N=[\widehat U_i,\widehat O]$ and
$W_0=C_W(N)$. Then $N\le C$ is a natural module of
dimension $2k$ for $L_i$, $O$ centralizes $W_0$,
$[W,N]\le W_0$, and as an $O$-module
$$
                           W/W_0\simeq N^*\oplus N^* .               \tag{F5}
$$
The map from $E$ into this quotient has image in a pair
of natural fixed lines for the upper translations.
Writing $H_0$ for the image of $N$ on $E$, we have
$$
  1\ne H_0\le\Omega_1 Z(D_2),\qquad
      \dim E/(E\cap W_0)=2r_2(H_0),\qquad r_2(H_0)\le k.             \tag{F6}
$$

## 1. The central natural module

The action on $C$ by $Y^+$ factors through the product of
$L_i$ with an elementary 2-group as in F2 §2. By F2 we
have $B=[C,\widehat F]$ of dimension $k$.
Every element of $F$ projecting nontrivially has rank at
least $k$ on $C$ by the inverted torus test. Thus its
displacement equals $B$, and $B$ is fixed by $F$ by the
same argument with squares of the differences.
To apply [P, §2](Projection.md) we need common fixed
codimension $k$, which here is obtained on the **dual**
$C^*$. Indeed the common fixed space on the dual is
the annihilator of $B$. Use the proof there with the
commuting twist and the one simple factor only.
It gives trivial action of the twist on $C^*$, hence on $C$,
and the quotient of $C^*$ by the simple group's fixed
space is natural. Dualizing, $[C,O]$ is a natural module,
using the invariant trace of the two-dimensional determinant
to identify its dual. Write $N_1=[C,O]$. Since the twist
is trivial, $B$ is the upper fixed line of $N_1$.

We have $N_1\le N$, and conversely $[\widehat U_i,\widehat F]\le B$
by F2. Conjugation by $Y^+$ preserves $N_1$, since both
$C$ and $O$ are normal. The normal closure of $F$ contains
$O$, proving $N\le N_1$. Thus $N=N_1$. For a lift $w$ of
the opposite interchange in $Y_i$ this gives $N=B+B^w$.

## 2. The two evaluations

The space $W_0$ is $Y^+$-invariant, and $F$ fixes it by
(F4) because $B\le N$. Thus $O$ fixes it too.
Also $E$ is centralized by $B$, and $B^w$ acts quadratically
on $W$ by conjugating (F4). By commutation in $N$ we have
$[E,N,N]=1$. Conjugating by $Y_i$ gives $[W,N]\le W_0$.

Now the commutator map embeds $W/W_0$ as an $O$-submodule
of $\operatorname{Hom}(N,W_0)$, a sum of copies of $N^*$.
As $N^*$ is simple, this is semisimple. The total number of
nontrivial simple $O$-factors of $W$ is two by F, and $W_0$
is fixed. Thus (F5) holds. The group $F$ acts trivially on
$W_0$, and acts on $N$ by the upper translations. Hence
the action on (F5) is given by the same translations on the
dual modules, identifying the copies by two evaluations
from $W_0^*$. Explicitly choose a coordinate evaluation
nonzero on the submodule, then a second nonzero on the
kernel of the first. This gives an isomorphism by dimension.
As $E$ is fixed by $F$, its image is in the indicated fixed
lines. It generates the quotient under $O$ by the spanning
property of $E$, so is nonzero.

Finally $N$ projects on $E$ through $B^w$ alone. Its image
is central in $D_2$ by F2 and nontrivial by (F5) and the
preceding paragraph. By the last paragraph of F §3 applied
to $E^{w^{-1}}$ the cost there of $B$ is exactly twice the
projected rank. This is (F6). The only dimension bounds
used in the two evaluations are those of the original
binary subgroups and their duals.

