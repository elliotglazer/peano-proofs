# Exclusion of both elementary-eight maxima

## 1. Claim

In the domain of [PROJECT](PROJECT.md) neither a
tag 2 simple group on row 14 nor the simple input of
tag 3 at index 5 can have maximum simple quotient order
among components at involutions. This includes ties.

The general group-theoretic inputs are
[T08 J](../T08/07-Multiple.md) with
[its block argument](../T08/08-Blocks.md),
[T08 C](../T08/04-Singleton.md), and
[T08 G](../T08/05-Reciprocal.md) with
[T08 H](../T08/06-Pairs.md). The proof below specifies
all their local hypotheses. It uses no result of these
notes that requires an actual quasisimple subgroup of
the original centralizer.

## 2. Selection and rank

Choose the indicated simple type $S$. By
[Elementary §2](Elementary.md) every perfect cover of
$S$ has odd centre. Thus every component over it in
any $X_t$ is simple, since such a centre in an
odd-core-free group is a 2-group. The rank is three
and centralizers of a four of inner involutions generate
$S$, by Elementary §§1–2. Hence J applies, and each
$X_t$ contains at most one such component. Wherever
one occurs it is normal and its projected centralizer
has rank at least two by Elementary §§3–4. Theorem C
at this simple cover gives a large crossing $a,b,F$.
Throughout the proof use the notation and comparison
of [Reciprocal §1](Reciprocal.md).

For index 5 this contradicts [Theorem R](Reciprocal.md).
For completeness the following argument also covers
that index without the extra finite four scans in R.

## 3. The internal four

All involutions of $\operatorname{Aut}(S)$ are inner.
Write $t=\alpha_b(a)$, and let $u$ be a second member
of $V=\alpha_b(F)^\#$. Then by Elementary §1
$$
          C_S(t)=\langle t\rangle\times L,\qquad
          L=\operatorname{PSL}_2(q)\ \text{or } A_5 .
$$
Here $L$ is simple. For the projective group one can
use the doubly transitive action on the projective line.
A nonidentity normal subgroup is transitive by
primitivity and faithfulness. Thus all conjugates of
the normal abelian translation group of a point
stabilizer have the same image modulo this subgroup.
They generate $L$, by upper and lower elimination, so
the quotient is abelian, hence trivial by perfectness.
The involution $u$ acts nontrivially on $L$ since
$u\notin\langle t\rangle$ and $Z(L)=1$.

Consequently the displacements by $u$ on $L$ and
their $L$-conjugates generate $L$. By (6) of Reciprocal
we get $L\le \alpha_b(R_a\cap K_b)$, with odd kernel.
This lifts a four of $L$ to an internal four in
$R_a\cap K_b$. Replace $a$ by a member of this new
four and $F$ by that four. The comparison (1) of
Crossings makes it a large crossing, and now $F\le K_b$.
It generates on $S_b$ by Elementary §2.

With the new labels $t,u,L$ the same displacement
argument shows that the normal closure of $\alpha_b(F)$
in $C_{S_b}(t)$ is the entire centralizer. Also
$$
             C_{\operatorname{Aut}(S_b)}(C_{S_b}(t))
                              =\langle t\rangle .             \tag{11}
$$
For index 5 this is immediate by trivial outer group.
For the half $G_2$ input, use [OddRee §§2–3](../../HighRank/outer/OddRee.md).
The automorphism is a field power followed by conjugation,
and fixes (19) of that note pointwise. Its monomial
comparison uses only these fixed elements: on the two
nonzero single-digit exponents the shift must preserve
$\{0,a_0+1\}$ modulo $2a_0+1$, with $q=3^{2a_0+1}$,
$a_0\ge1$. Hence the shift is trivial and the
automorphism is inner. This proves (11).

## 4. Reciprocity

At the new $a,b$ the group $P$ of Reciprocal §4 is
the whole $C_{S_b}(t)$, since $M_b=S_b$. Its odd core
is trivial. The argument of that section gives
$\alpha_b(C_{K_a}(b))$ centralizing the normal closure
of $\alpha_b(F)$ there. Now (11) gives the required
2-group directly, with no outer-order-two bound.
Also $\beta=\alpha_a(b)$ is automatically inner.
Thus (8) holds.

In $C_{S_a}(\beta)=\langle\beta\rangle\times L'$
the odd-generated group $L'$ contains a four and
adjoining $\beta$ extends it to an elementary eight.
Every such four generates in the sense of Reciprocal §5.
The two lifts there first give the opposite four,
then the eight using an internal point of the four.
The argument uses the same centralizer calculation at
that point, since all involutions are conjugate.
This gives (G1) and (G2) with ranks two and three,
contradicting G and H.

The variable projective-line calculation uses $q+1$
points and elimination in two dimensions, with $q$
bounded by the group table from the additive subgroup.
All other arithmetic operations have the bounds of
Elementary, OddRee and Reciprocal. In particular the
argument supplies an exclusion uniformly in $I\Sigma_1$
relative to the general selection and pair theorems above.
