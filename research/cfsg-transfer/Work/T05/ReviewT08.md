# Independent check of disjoint strong closure

I checked [Theorem S and its proof, §§1–8](../T08/02-Separation.md),
file SHA-256
`a395e6b60ff4a569baf3b103890661cb64a9ad0f656a2c1bd70ddf39394bdae2`.
This records the argument in the version read. The references checked
at their uses were [III.1, products and isolation](../../RankTwo/01-isolation.tex#L721),
[I.11.3](../../OddOrder/11-conclusion.tex#L64) and the proof of
[the fixed-commutator lemma](../../HighRank/lifting/WeakBalance.md)
in its first two sections. This review does not cover the other
theorems of T08. The proof below uses their notation.

## Reduction and connectedness

The local instance at every proper $H$ uses the intersections with one
common Sylow subgroup. All involutions of $D\cap H$ and $E\cap H$ are
then obtained by conjugation within $H$. When $X$ is proper and
$T=\langle E\cap X\rangle$ is nontrivial, the quotient by $T$ loses
no required information. Indeed $T\le B$, hence disjointness remains
after taking images, and $[X,Y]$ lies both in $X$ and in the preimage
of the odd core. Their intersection has central Sylow $T$ and is
normal in $G$, so its characteristic odd complement vanishes.
When $T=1$, the isolation argument gives commutators in
$X\cap O(X\langle y\rangle)\le O(X)$. The same test works for the
minimal normal subgroup. In the diagonal central case $z=ab$,
the uniqueness of the two factors forces $a^G\cap P=\{a\}$.
Since $P\le C_G(a)$, conjugating any commuting conjugate into $P$
inside $C_G(a)$ proves isolation. These checks also show that the
induction never needs the stronger assertion for the whole normal
closures of $A,B$.

For the graph step, $xw$ in the dihedral group for two members of
$D$ is conjugate to one of the two reflections. This places $w$ in
$D$. For a mixed pair the even half-order is impossible, since it
places $w$ in both sets. In the odd half-order case the three products
$wc$ in the proposed disconnected configuration commute. Two distinct
ones multiply to a nonidentity member of both sets, a contradiction.
The case of commuting $x,y$ has $yw=x$ already.

## Local odd subgroups and completion

A fixed element of $X_x$ under the indicated involution lifts to a
fixed coset representative, by odd cardinality of the fibre. The
commuting normal images $J,L$ in $X_x$ may have nontrivial intersection.
The reasoning for (S4)–(S6) only uses that an odd normal subgroup
inside either image vanishes, that $C_{X_x}(J)$ is normal, and that
inversion and centralization on an odd element force identity.
In particular no direct product assertion about $J,L$ is needed.

For (S8), in the noncentral minimal normal case averaging over the
four takes the sum of the commutator subspaces onto the sum of their
fixed subspaces. In the central case the transfer test puts the
fixed central part in $P'$ for an invariant Sylow $p$-subgroup.
On successive lower central factors only equal signs contribute to
a fixed commutator. For the trivial sign, commutators of fixed lifts
are already in the claimed product by the quotient induction and
centrality. For equal nontrivial signs, both lifts can be taken in
the displacement subgroup for their common kernel, by applying
the difference operator to lifts of the $(-2)^{-1}$ multiples.
The resulting commutator has a fixed representative in that
subgroup intersected with the appropriate term of the lower
central series, again by parity. This verifies the part of the
lemma responsible for central fixed commutators.

In (S10) the two odd cores at the target are the ones for $f,b$,
since $a$ is central at that target and $v=ab$. Thus (S5)'s
intersection argument applies to those fixed terms. This gives
(S11) even if $D_{ab}$ and $[U_v,a]$ intersect. At (S13) the
fixed factor is in both relevant kernels by (S12) applied twice.
All fifteen values are invariant under the same elementary group
of rank four. Corollary I.11.3 applies either as stated there on
eights or directly on the four-dimensional group.

## Changing the two fours

Modulo $D_{xy}$ the displacement subgroup $[R,A_0]$ centralizes
$B_0$. Indeed $[R,A_0]\le R$ gives the bound $[R,B_0]\le U_y$
on its commutators, and $[R,A_0]\le U_x$ gives the $U_x$ bound
since $B_0$ normalizes $U_x$. Lifting fixed points gives the
claimed product for $R$. In $A_0R$, the $B_0^g$-invariant Sylow
subgroup is an $R$-conjugate of $A_0$, and the commutator with
$B_0^g$ lies in its trivial intersection with $R$. This permits
both one-four changes with the original pair $x,y$ fixed.

In propagation put $t=yy^{x'}$. It has odd order. The orbit of $y$
under $\langle t\rangle$ is $x'$-stable, since $t^{x'}=t^{-1}$ and
$y^{x'}=yt=y^{t^j}$ for $2j\equiv1\bmod |t|$. A fixed conjugate
therefore exists. The conjugating element belongs to $W$ and fixes
$x$, so the completion is unchanged. Finally the mixed value at
$w=x(xw)$ kills $[U_w,x]$, while the local induction puts $x^y$
in $xU_w$. An involution there is $x$ since the two factors commute
and the kernel is odd.

I found no blocking gap in this argument. The checks establish the
scope of the written proof, without any machine formalization or
assertion for generators beyond involutions. The proof in T05 keeps
the separate mixed-involution argument to make its dependencies
independent of T08.

## Follow-up

I rechecked the use of I.11.3 and the displacement and orbit steps
in §§5–7 of the revised source with SHA-256
`700846e46410e0e962b8de3006a4733ddc78fc5e7b6769851ac4178dea2660ad`.
These passages now give direct rank-four completion and the two
calculations above. The earlier review remains tied to its original
hash.
