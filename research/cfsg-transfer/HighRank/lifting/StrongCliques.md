# Blocks of mutually commuting factors

## 1. The hypotheses and the individual points

Let a finite group $G$ act transitively on a set of indices,
with an invariant partition into at least two blocks of size
$m\ge2$. For each index $i$ let $N_i$ be its stabilizer.
Suppose we have an equivariant family $Q_i\le N_i$ with
the following properties.

* Each $Q_i$ is perfect with center of odd order. It has a
  four, and its Sylow 2-subgroups are not dihedral, where
  dihedral includes the four-group.
* Distinct $Q_i$ have odd intersection. Within one block
  the $Q_i$ commute pairwise, and each fixes every index
  of that block.
* For every involution $a\in Q_i$ one has $C_G(a)\le N_i$.
  Across different blocks $Q_i\cap N_j$ has no four.

**Theorem.** No such action exists.

Call the involutions belonging to some $Q_i$ members.
The index of a member is unique. A member of $Q_i$
cannot fix any point $k$ of a different block. Indeed,
suppose it does, and put
$$
             A=Q_i,\quad K=Q_k,\quad
             U_A=A\cap N_k,\quad U_K=K\cap N_i .
$$
The first intersection is even by supposition. An involution
of it acts on $K$ and fixes one of its involutions by parity.
That fixed involution belongs to $U_K$. Both intersections
are normal in $N_i\cap N_k$ by equivariance. Intersecting
with a common Sylow 2-subgroup there gives Sylow subgroups
$P_A,P_K$ of the two intersections which commute because
their intersection is trivial. Extend $P_AP_K$ to a Sylow
2-subgroup of $K P_A$ and intersect with $K$ to get $S$.
Then
$$
          C_S(a)=P_K\quad (a\in P_A^\#),\qquad P_K<S.        \tag{1}
$$
Indeed, centralizing $a$ implies fixing $i$ by the involution
power of $a$, and the reverse inclusion holds by commutation.
The inequality holds by the four condition. The same
assertions hold in the opposite direction.

These are precisely the hypotheses used from (3) through
the end of [CommutingMates §3](../outer/CommutingMates.md).
To specify the substitution, the displacement there for
$wP_K$ fixed in $N_S(P_K)/P_K$ injects $P_A$ into $Z(P_K)$
by (1), so symmetry gives cyclic groups of equal order
and surjective displacements, since neither has a four.
That argument for order at least four gives a dihedral or
generalized quaternion $S$, and its order-two argument
gives a dihedral $S$. This contradicts our Sylow conditions.
No other index enters that calculation. In particular two
members from different blocks cannot commute.

In the product of all $Q_i$ in a block $\Delta$, each
projection to $Q_i/Z(Q_i)$ is well defined. In fact the
kernel of multiplication from their direct product is
contained in the product of the centers by commutation.
Consequently products with one involution or identity
in each coordinate have unique such expressions within
the block. Equality modulo the odd center suffices for
equality of two such entries by squaring. The **support**
of an expression consists of the nonidentity positions.
An expression supported on at least two positions is not
a member, since it commutes with its entries and thus
could only be a member in its own block.

## 2. Members cannot preserve another block

Suppose $x\in Q_i$ a member in $\Delta$ preserves a
different block $\Gamma$. By §1 it interchanges some
indices $k,l$ there. For every involution $a\in Q_k$,
$$
                          x x^a=a^x a
$$
is a nonidentity involution by the two commuting coordinates
in $\Gamma$. Hence $x$ and $x^a$ commute, so $i^a$ belongs
to $\Delta$ by §1. Thus every such $a$ preserves $\Delta$.
Take a four $U\le Q_k$. It acts freely on the points of
$\Delta$ by §1. Multiplying the displayed identities over
$a\in U^\#$ gives the identity on the right since $U$ and
$U^x$ commute and each has product one over its three
involutions. The left is a product in four distinct
positions of $\Delta$ with nontrivial entries, impossible.
It follows also that
$$
    Q_k\cap\operatorname{Stab}_G(\Delta)\text{ is odd}
                   \quad (k\notin\Delta).                    \tag{2}
$$

## 3. Products with two entries

Call an expression with support of size two a pair product.
We first show that no involution is a pair product in two
blocks. We use the following dihedral observation. If
members $a,y$ in different blocks have product of order
$2d$, write $v=(ay)^d$. Then
$$
                         v=a a'=y y',                         \tag{3}
$$
where $a'=av$ and $y'=yv$ are members by dihedral
conjugacy. Each commutes with the corresponding original
entry, hence belongs to its block. Each has a different
index from the original entry, since otherwise $v$ itself
would be a member commuting with the one in the other
block. Thus (3) supplies two pair expressions.

Suppose $w=x x'=y y'$ is a pair product at $\Delta$
and at $\Gamma\ne\Delta$, respectively. Write $y\in Q_k$.
Choose a four of each $Q_i$ in $\Delta$, choosing those
at the two positions of $w$ through $x$ and $x'$.
Such a choice is possible through any involution, using
a central involution of a Sylow 2-subgroup containing it,
and the rank condition if it is itself central there.
The chosen fours give $3m$ distinct members $a$ commuting
with $w$. For $a=x,x'$ put $v_a=w$. For every other choice
$aw$ is supported on two or three positions and cannot
be a member, whereas $yw$ is one. Thus $ay$ has even
order, since odd order would conjugate $a$ to $y$
in $C_G(w)$. For this $a$ use the midpoint $v_a$ of (3).
For all $3m$ choices we have pair expressions
$$
                  v_a=a a'=y y'_a,\qquad
                  y'_a\in Q_{l(a)},\quad l(a)\in\Gamma-\{k\}.
$$
If $l(a)=l(c)$ then $v_a v_c=y'_a y'_c$ lies in
$Q_{l(a)}$ and preserves $\Delta$, so has odd order by
(2). On projecting at the positions of $\Delta$, the
supports of $v_a,v_c$ must therefore coincide, since
an unmatched entry projects to an involution. Moreover,
distinct choices $a,c$ in the same position are impossible
for this $l(a)$, since their product is an involution in
the chosen four and has nontrivial projection there.
Each $l(a)$ thus accounts for at most two choices. This
contradicts $3m>2(m-1)$.

It follows from (3) that **members in different blocks
always have product of odd order**.

## 4. A pair product fixes exactly one block

Let $w=x x'$ be a pair product in $\Delta$. No member
$b$ in another block $\Gamma$ can centralize $w$. Otherwise
the odd product $xb$ conjugates $x$ to $b$ inside $C_G(w)$,
making $wb$ a member. It commutes with $b$ and so belongs
to $\Gamma$. Then $w=b(wb)$ is a member or a pair product
there, both impossible. This also shows that $C_G(w)$
preserves $\Delta$ and the unordered pair of positions
of $w$, by applying it to $x,x'$ and using uniqueness
of the expression.

Suppose $w$ preserves another block $\Gamma$. It cannot fix
any index there, by parity on the involutions in that
coordinate. Thus it interchanges some $k,l$ there.
The group
$$
                   \{d d^w:d\in Q_k\}\le C_G(w)
$$
is perfect as a homomorphic image of $Q_k$, since the two
coordinates commute. It fixes the two positions of $w$
individually by perfectness. For any involution $d$ in
$Q_k$, the pair product $d d^w$ would therefore centralize
a member in $\Delta$ by parity, a contradiction.

## 5. The last midpoint

Take a pair product $w$ in $\Delta$ and a member $b$ in a
different block $\Gamma$. Their product has even order
$2d$ by nonconjugacy. The midpoint $v=(wb)^d$ preserves
both blocks by the centralizer properties. If $bv$ is a
member, it belongs to $\Gamma$ by commutation with $b$.
Then $v=b(bv)$ is a member or a pair product there, contrary
to §§2 and 4. We may therefore assume $d$ odd, with
$wv$ conjugate to $b$ and $bv$ conjugate to $w$ by the
dihedral calculation.

The member $t=wv$ lies in $\Delta$ since it commutes with
$w$. If its position is one of the two positions of $w$,
it commutes with that entry since it commutes with $w$
and with the other entry. Thus $v=tw$ is a member or
pair product there, again impossible.

There remains the possibility of a third position. Choose
a member $a\ne t$ in a four through $t$ in that position.
Then $a,b$ commute with $v$ and have odd product, so they
are conjugate in $C_G(v)$. Thus $av$ is conjugate to
$bv$, a pair product. Yet $av=(at)w$ has three nontrivial
positions in $\Delta$. It cannot be a pair product there
by uniqueness, or elsewhere because it centralizes a
member of $\Delta$, contrary to §4. This proves the theorem.

The sets and actions in [StrongGeneration](StrongGeneration.md)
are given on lists of size at most $|G|$, and the products
used above have at most $|G|$ positions. Part I supplies
the Sylow calculations, finite parity counts and subgroup
searches. The comparison $3m>2(m-1)$ requires only the
explicit fibers in §3.
