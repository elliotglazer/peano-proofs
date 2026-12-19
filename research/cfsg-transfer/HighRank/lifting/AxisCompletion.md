# Rank-three completion on two kinds of eight

## 1. Hypotheses and conclusion

Use [Lines §1](Lines.md) and fix an odd prime $p$. Let $P_i$
be conjugacy-transported $p$-subgroups of $O_i$, so each
is normal in $H_i$. Allow arbitrary odd cores. At every
ordered inner pair $i,j$ assume
$$
                   C_{P_i}(j)\cap O_j\le P_j .           \tag{1}
$$
This is automatic if $P_j$ is a normal Sylow $p$-subgroup
of $O_j$, in particular for a primary group of a nilpotent
odd core. We prove
$$
                       C_{P_i}(j)\le P_j.               \tag{2}
$$
in either of the following cases.

* The inner-line images of $C_{P_i}(j)$ in $X_j=H_j/O_j$
  are supported in a single specified special linear factor.
* Both sides receive nontrivial projections on inner lines,
  and (1) also holds for diagonal pairs.

In particular **no nontrivial Sylow subgroup of $O_i$
can be normal in $O_i$**. This rules out nonidentity
nilpotent odd cores. The deduction from (2) is in §6.

For clarity the restriction is on the **actual projected
subgroups**, and imposes no exclusion of $p$ from the
ambient field extension or the other projective group's
order. By [InnerSocle §2](InnerSocle.md) these projected
subgroups have no field part. Indeed $C_{P_i}(j)$ is
normal in $D=C_G(\langle i,j\rangle)$ and is a $p$-group.
If its field image were nontrivial one could take an
element of field order $p$ and use exactly the torus
centralization contradiction there. The determinant is
trivial by odd order and the two projective coordinates
are in the corresponding cyclic preserving tori. If
one coordinate is trivial, the element belongs to the
other special linear factor since the central involution
is common. Thus the hypotheses on the projection hold
in particular whenever $p$ divides at most one of the
two numbers $q-\epsilon,r-\eta$. If neither is divisible,
(2) follows from (1) directly.

Assume (2) false. Let $\mathcal I$ be the nonempty set
of sides receiving nontrivial projection at an inner
pair. By conjugacy and transport this set is the same
for every ordered inner pair. Each such size $s$ satisfies
$p\mid s-\sigma$, $\sigma=\pm1$ with
$\sigma\equiv s\bmod4$, so $s>5$. In what follows,
projection means the paired projective action, and we
specify a side when taking a single coordinate.

If $|\mathcal I|=2$, we have in addition
$$
          C_{P_i}(j)\le P_j\quad\text{on diagonal pairs}.
                                                        \tag{2a}
$$
In fact $p$ divides neither $q+\epsilon$ nor $r+\eta$.
These are the orders of the preserving special linear
tori at a diagonal pair, also normal in the respective
centralizer as the fixed groups on normal factors.
The normal $p$-group $C_{P_i}(j)$ centralizes both
tori at $j$ by coprimeness. A field action of positive
exponent $d<f$ at $s=p_0^f$ would force $s+\sigma$
to divide $p_0^d\pm1$ by the eigenvalues of a generator,
impossible since $p_0^d+1\le s/3+1<s-1$. The linear
odd action lies in the preserving tori and is therefore
trivial. Use (1) on this diagonal pair to obtain (2a).

## 2. A class of overgroups of one subgroup

Fix an inner line $E$. For $|\mathcal I|=1$ take
an all-inner eight $A$ through $E$. For $|\mathcal I|=2$
take a mixed eight $A$ through $E$ with distinguished
point $d\in E^\#$, so the only inner lines are those
through $d$. Both choices always exist by
[04-planes §2](../quaternion/04-planes.md). For
$h\in E^\#$ put
$$
       R_h=C_{P_h}(E),\qquad
       S=\prod_{h\in E^\#}R_h,\qquad T_h=P_h S .
$$
The product $S$ is a $p$-group since all its factors
are normal in $C_G(E)$. Each $T_h$ is a $p$-group since
$S\le H_h$ normalizes $P_h$. These groups are $A$-invariant.
For distinct $h,k\in E^\#$ we have
$$
                        C_{T_h}(k)=S                     \tag{3}
$$
by writing a product and using $C_{P_h}(k)=R_h\le S$.
The image of $S$ in $X_h$ is supported on $\mathcal I$
and has nontrivial projection into each preserving
torus there for the action of $E$. If $v\in A\setminus E$,
it inverts those tori since the image of $A$ on each
side is a four, and a distinct commuting involution
exchanges the two eigenlines. This holds whether the
involution is inner or diagonal. We have
$$
                C_{T_h}(v)\le P_h.                      \tag{4}
$$
Indeed
$$
        C_{T_h}(v)=C_{P_h}(v)\prod_{k\in E^\#} C_{R_k}(v).
                                                        \tag{5}
$$
To see this, in each successive product the set of
factorizations of a fixed element has odd size, so
one factorization is fixed. Each $C_{R_k}(v)$ has
trivial image at $h$ by inversion on odd tori and
the central kernel of order two. Hence it belongs
to $P_h$ by (1) if $k\ne h$, and directly if $k=h$.
This avoids any need to identify $S\cap O_h$.

Consider the finite collection $\mathcal Q$ of
$A$-invariant $p$-subgroups $Q$ of $G$ such that
$$
           S\le Q,\qquad C_Q(h)\le T_h\quad(h\in E^\#).
                                                               \tag{6}
$$
It contains $S$ and each $T_h$ by (3). It is closed
under intersections. We will prove it has just one
maximal member. This is impossible. Indeed a unique
maximal member contains $W_E=\langle P_h:h\in E^\#\rangle$.
Now take **an all-inner eight** $A_0$ through $E$ in
both cases. The group $W_E$ is normalized by $A_0$
since each $P_h$ is normal in $H_h$. For distinct
$h,k\in E^\#$ and $v\in A_0\setminus E$, the group
$C_{W_E}(v)$ contains $C_{P_h}(v)$ and $C_{P_k}(v)$.
On any side in $\mathcal I$ these supply nontrivial
odd semisimple elements in the two tori for the
distinct projected involutions $h,k$. The projection
of $C_{W_E}(v)$ intersected with that inner projective
group is odd and normalized by the four induced by
$A_0$ there. This contradicts
[Lines §2](Lines.md).

## 3. A single projecting contributor

For arbitrary $U\in\mathcal Q$ put $N=N_G(U)$. We
have $A\le N$. Put $Y_h=T_h\cap N$ for $h\in E^\#$.
For each $v\in A\setminus E$ at most one of the three
groups $C_{Y_h}(v)$ can project nontrivially at $v$.
When $|\mathcal I|=2$, this is immediate from (4)
and (2a), since for $h\ne d$ the line $\langle h,v\rangle$
is diagonal. Only $d$ can contribute.

Suppose now that $|\mathcal I|=1$. The line $E$
is intrinsic to $U$ and
$A$. It is the only line $F$ in $A$ for which $C_U(F)$
has nontrivial specified projection at **all three**
points of $F$. For $E$ this follows from $S\le U$.
Every different $F$ meets $E$ at some point $h$,
and (4) and (6) give $C_U(F)\le P_h$, disproving
that property. Thus
$$
                         N\cap N_G(A)\le N_G(E).        \tag{7}
$$

For $v\in A\setminus E$ the groups $C_{Y_h}(v)$
are subgroups of $C_{P_h}(v)$ by (4),
so their images are supported on the specified side.
If two had nontrivial projection, their generated
group in that projective factor, normalized by the
four induced by $A$, would be even by Lines §2.
In an invariant Sylow 2-subgroup there is a central
involution fixed by the four, by the odd Sylow count
and then the odd count of central involutions. It
belongs to the four, since that four is its own
centralizer in the projective group by Lines §4.

Thus in $X_v$ the subgroup generated by the three
images contains a root of order four on this one
side inducing a nonidentity member of the four.
The preimage in $\langle C_{Y_h}(v):h\in E^\#\rangle$
lies in $N\cap H_v$. Its action modulo $O_v$ on $A$
fixes $v$ and adds $v$ to two of the points of $E$,
by anticommutation of different quaternion axes.
This gives the same action on $A$ by an element of
$N$. Indeed $A$ and its conjugate lie in
$A(O_v\cap N)$ since $A\le N$ and the actions agree
modulo $O_v$. They are Sylow there. An adjustment
in $O_v\cap N$ restores $A$ with the specified action.
It moves $E$, contradicting (7).

## 4. Seven subgroups inside the normalizer

For each $v\in A\setminus E$ set
$$
         Y_v=(P_v\cap N)
                  \langle C_{Y_h}(v):h\in E^\#\rangle .
$$
This is an $A$-invariant $p$-subgroup of $N\cap H_v$.
Indeed the first factor is normal in $N\cap H_v$.
By (4), (1) and where necessary (2a), each $C_{Y_h}(v)$ with trivial
projection is inside that first factor. Section 3
leaves at most one other group, itself a $p$-group.
The three $Y_h$ on $E$ are also $A$-invariant
$p$-subgroups inside their respective centralizers.

We claim
$$
                C_{Y_a}(b)\le Y_b\qquad(a,b\in A^\#). \tag{8}
$$
Equality of the points is immediate. For two different
points of $E$ this is (3), and from $h\in E^\#$ to
$v\in A\setminus E$ it holds by definition. Check
first that
$$
                C_{P_v\cap N}(h)\le Y_h.              \tag{9}
$$
This follows from (2a) for diagonal pairs, which can
occur only in the two-side construction. For an inner
pair work on each side of $\mathcal I$ at $h$. On that
side the group projects into the preserving torus for
$v$. It also normalizes $C_U(h)$ since its elements
lie in $N\cap H_h$. The latter group has nontrivial
projection in the torus for $E$ by (6) and $S\le U$.
The normalizer of a nontrivial odd subgroup of that
torus preserves the unordered eigenline pair. Its odd
linear elements preserve the two lines individually.
The two preserving tori for $v$ and $E$ have trivial
intersection on odd elements since a nonidentity odd
member would determine their common eigenline pair,
and hence the same involution. Thus the projection of
$C_{P_v\cap N}(h)$ at $h$ is trivial on each side
of $\mathcal I$. The others are trivial by definition,
so (1) gives (9).

If $C_{Y_h}(v)$ is the only possibly nontrivially
projecting group in $Y_v$, write
$Y_v=(P_v\cap N)C_{Y_h}(v)$. The second factor is
fixed by $h$, so (9) gives $C_{Y_v}(h)\le Y_h$.
Otherwise the unique nontrivial projection is from
$C_{Y_k}(v)$ for $k\in E^\#-\{h\}$. The involution
$h$ inverts the projected preserving tori on each
side, so $C_{Y_v}(h)$
is contained in the kernel $P_v\cap N$. To see this
last assertion use the product with $C_{Y_k}(v)$ and
(1) for its kernel at $v$. Again apply (9).

Finally for distinct $v,w$ outside $E$ the point
$h=vw$ belongs to $E^\#$. Since $Y_v$ centralizes $v$,
$$
          C_{Y_v}(w)=C_{Y_v}(h)
                  \le C_{Y_h}(w)\le Y_w .
$$
This proves (8) for all pairs. In particular no normality
of the seven values in their full point centralizers
is being assumed here.

## 5. The maximal intersection

Apply [OddSpan §§1–7](../../B4/OddSpan.md) inside $N$
with the given eight $A$ and the seven groups just
constructed. The assumptions there are odd order,
containment in the respective point centralizers,
$A$-invariance, and (8). Solubility of bounded odd groups
is Part I. Thus $W=\langle Y_a:a\in A^\#\rangle$ is
odd with $C_W(a)=Y_a$. It is a $p$-group by the order
formula for a four acting on an odd group in OddSpan
§2, since the three fixed groups are $p$-groups.
As $S\le U\le N$, we have $S\le Y_h$ for $h\in E^\#$,
and $C_W(h)=Y_h\le T_h$. Hence $W\in\mathcal Q$.

Every member of $\mathcal Q$ contained in $N$ lies in
$W$. Indeed it is generated by its three fixed groups
under $E$, by four generation, and these are contained
in the respective $Y_h$ by (6).

If distinct maximal members $Q,Q'$ existed, choose
them with $|U|=|Q\cap Q'|$ largest, and apply the
construction just proved at $U$. Both $N_Q(U)$ and
$N_{Q'}(U)$ are in $\mathcal Q$ since they are
$A$-invariant, contain $U$, and satisfy (6).
Both properly contain $U$ by the $p$-group normalizer
condition. They lie in $W$. A maximal member through
$W$ thus meets each of $Q,Q'$ in order greater than
$|U|$, forcing it to be both, a contradiction. This
proves the uniqueness contradicted in §2.

## 6. Scope for primary groups

For $P_i$ normal Sylow in $O_i$ no additional condition
is needed, since (1) holds for both types of pair. With (2)
proved, [Lines §5](Lines.md) applies to the transported
family $P_i$ and gives diagonal balance into $O_j$, and
hence into $P_j$ by the normal Sylow hypothesis. Now
Lines §§3 and 6 give $P_i=1$, just as in
[Nilpotent §2](Nilpotent.md). In particular the argument
excludes all nontrivial nilpotent odd cores, including
$r=3$, regardless of the field group and before either
factor lifts. It includes $p=3$ and allows a prime of
one torus to be the field characteristic on the other
side. Only the proof of (2a) requires divisibility of
both inner torus orders, forced by the two projections.

The normalizers used are those of actual finite
subgroups, and the maximal intersections range over
the masks of the original group. Completion is invoked
only for the seven explicitly checked subgroups. Its
induction bounds are those in OddSpan §8.
