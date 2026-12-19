# The uniform orientation of the split roots is impossible

## 1. Interface to propagation

Assume the semidihedral hypotheses of [sd-local §1](sd-local.md),
with $\Gamma=1$, split sign, $q=p^f\equiv3\bmod4$ and $f>1$.
Write $E=\{1,i,j,l\}$, $K=O_{2'}(C_G(E))$ and suppose
\[
            K\cap O_a=A\quad(a\in E^\#),\qquad A
               \text{ a }p\text{-group},\qquad K=A\rtimes T ,
               \qquad |T|=k=(q-1)/2 .
\]
Here $T$ is cyclic, $F=ET$, and the projective image of
$\langle E,T\rangle$ at each $a$ is the full split torus.
The two root groups at $a$ are the groups of translations fixing
one or the other coordinate point after placing its eigenline pair
at $0,\infty$. Use superscripts $+,-$ for their two labels,
chosen as in [the propagation argument](rep-propagation.md).
The proof below needs only that the two labels at any one $a$
give distinct root groups.

For each $a$ let $P_a$ be the unique $E$-invariant Sylow
$p$-subgroup of $O_a$. Indeed $A=C_{O_a}(E)$ is a $p$-group;
an invariant Sylow subgroup through $A$ exists by oddness, and
any two invariant Sylow subgroups are conjugate by $A$, hence
equal. This also proves that **every** $E$-invariant $p$-subgroup
of $O_a$ lies in $P_a$, even if not initially chosen through
$A$. In particular $N_G(E)$ permutes the $P_a$ according to
its permutation of the involutions.

Lift each of the two root groups to the corresponding $p$-subgroup
of $Y_a$, using the unique Sylow $p$-subgroup above the projective
root group in the extension with kernel of order two. Its preimage
in $H_a$ has odd order. By the same odd argument it has a unique
$E$-invariant Sylow $p$-subgroup, denoted by $P_a^\pm$. In fact
the $E$-fixed group of this preimage is $A$ since a noncentral
involution of $E$ inverts root parameters. We have
$P_a\le P_a^\pm$, and these subgroups are normalized by $F$
by uniqueness. Any $E$-invariant $p$-subgroup in the preimage is
contained in $P_a^\pm$.

Put
\[
                T_0=T^{p-1},\qquad
                |T_0|=(q-1)/(p-1)>1 .
\]
Indeed $f$ is odd, and $\gcd(k,p-1)=(p-1)/2$. For a maximal
$F$-invariant $p$-subgroup $X$ of $G$ containing $A$, define its
label at $a$ using the projective image of $C_X(a)$. The label
is $0$ for trivial image and $+$ or $-$ for the corresponding
full root group. These are the possibilities by
[sd-transport §2](sd-transport.md), since the full split torus
acts transitively on the nonzero parameters in a root group.

Here are the precise propagation inputs used in this note.

1. The maximal groups extending any one of $P_a^+$ have label
   $+$ at all three involutions, and those extending any one of
   $P_a^-$ have label $-$ at all three.
2. If two maximal groups intersect in a group containing $A$
   and having a nonzero root projection at some involution,
   their subgroups $[X,T_0]$ are equal inside $G$.

We will derive a contradiction assuming failure of
\[
                         \pi_i(C_{H_i}(P_i))\ge L_i.              \tag{1}
\]
Thus the two inputs need be established only under this failure.
They are exactly the uniform branch and the commutator conclusion
of [the propagation argument](rep-propagation.md).
No normality assertion for $ZJ$ in a defining-characteristic
double cover is required here.

## 2. Two common subgroups

For each $a$ choose maximal $F$-invariant $p$-subgroups
$X_a^\pm$ of $G$ extending $P_a^\pm$. By input 1,
$C_{X_b^+}(a)$ has positive projective image and is contained in
$P_a^+$ for every $b$, by the uniqueness proved in §1. It contains
$A$ and lies in $X_b^+\cap X_a^+$. Input 2 therefore gives a
single group
\[
                 B_+=[X_a^+,T_0]\quad(a\in E^\#).
\]
The same argument gives $B_-=[X_a^-,T_0]$ independent of $a$.
Each $B_\pm$ is an $F$-invariant $p$-group normal in all three
corresponding $X_a^\pm$. Normality follows from
$[uv,t]=[u,t]^v[v,t]$. In particular
\[
                   J=\langle P_a:a\in E^\#\rangle
                      \ \le\ N_G(B_+)\cap N_G(B_-).              \tag{2}
\]
This uses only common containment of the $P_a$ in the two
preimages of each sign.

The image of $C_{B_+}(a)$ is the full positive root group.
Indeed it contains the image of $[P_a^+,T_0]$. A nontrivial
element of $T_0$ multiplies root parameters by a nonidentity scalar
because the torus is projective and $T$ maps injectively. Its
difference from the identity is onto the additive field.
Containment in the positive root group follows from $B_+\le X_a^+$.
Likewise $C_{B_-}(a)$ has full negative root image.

Consequently $C_{N_G(B_\pm)}(a)$ projects into the corresponding
point stabilizer, since it normalizes $C_{B_\pm}(a)$. The two
stabilizers intersect in the split torus. By (2), $C_J(a)$
projects there for every $a$. In particular $B_+\nleq J$.

## 3. A common normal $p$-subgroup and its normalizer

Let $D=O_p(J)$. The group $J$ is normalized by $N_G(E)$ by
uniqueness of the $P_a$, and so is $D$. Also
\[
                       B_+\cap J\le D
\]
by (2). This intersection contains $[P_a,T_0]$ for every $a$.
Indeed $T_0$ normalizes $P_a$, and $P_a\le X_a^+$.
If $[P_i,T_0]=1$ then $C_{H_i}(P_i)$ has nontrivial projective
image since it contains $T_0$. This image is normal in the full
projective group since $N_{H_i}(P_i)$ maps onto $Y_i$ by Sylow
conjugacy. It contains the special projective group by simplicity
and the trivial centralizer of that group. Since $i$ itself
centralizes $P_i$ this proves (1). Hence under failure of (1) we
have $D\ne1$.

Now $DB_+$ is a $p$-group by (2), strictly larger than $D$ since
$B_+\nleq J$. Put
\[
                          W=N_{DB_+}(D)>D .
\]
It is $F$-invariant. Its intersection with $J$ is exactly $D$,
since $DB_+\cap J=D(B_+\cap J)=D$. The three groups $C_W(a)$
generate $W$ by the sign decomposition on abelian factors and
fixed-coset lifting. Hence some $C_W(a)$ is not contained in $D$.
If it were contained in $O_a$ it would lie in $P_a\le J$ by
uniqueness, a contradiction. Thus $C_{N_G(D)}(a)$ projects
nontrivially at $p$.

But $N_G(D)$ contains $N_G(E)$. Its centralizer of $a$ therefore
projects onto a subgroup containing the full torus and its
eigenline swap, by the normalizer lift at the first torus. Such
a subgroup containing a nontrivial $p$-element contains the special
projective group by [B3.23 §2](SemidihedralLocalPrimes.md).
One can also use that $W\le DB_+\le N_G(B_+)$, so the nonzero
image is in the positive root group. Conjugating by the torus
and the swap then gives both full root groups directly. It follows
that $N_G(D)$ covers at $a$. The permutation action of $N_G(E)$
gives coverage at a second involution. This contradicts
[the two-cover exclusion](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-cover.md), since
$D\ne1$ is normal in its proper normalizer. This excludes the
uniform branch.

All the choices here are over subgroups or sections of the given
table. The proof only uses a complement of the specified order
in $K$, Sylow conjugacy, the sign-group operations, and the finite
projective line and root calculations. The assertion for prime
$q=p$ does not require propagation and already follows at $r=p$
from [LG-09](../Transfer/LocalGroups.md).
