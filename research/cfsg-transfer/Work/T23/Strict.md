# T23.S. Strict displacement with an elementary image of rank at most two

Use [Mixed §§1–2](Mixed.md), including (1) and (3), with
$R=O_2(X)$, $E=\langle Z^X\rangle\le U$, $R=C_T(E)$ and
$3\nmid |C_G(E)|$. The quotient $T/U=\Sigma$ has elementary rank two.
In this note use $D_0=UR/R$, so as not to confuse it with $H/K$.

**Claim S.** Assume $d_E(B)>r_2(B)$ for all nontrivial elementary
$B\le T/R$, and use the primitive classification for fixed codimension
at most rank plus two in [ExcessRows](../../HighRank/three/ExcessRows.md).
Then neither action in (3) of Mixed is possible.

The reduction below checks which parts of
[TwoLayers](../../HighRank/three/TwoLayers.md),
[MovingLayers](../../HighRank/three/MovingLayers.md),
[Excess](../../HighRank/three/Excess.md) and
[MovingExclusion](../../HighRank/three/MovingExclusion.md)
are valid for this quotient. All sign choices in the proof are for
elementary groups acting on $P$, even if $T/U$ itself has exponent
greater than two. The argument uses the two-level separation of
[Seven](../../HighRank/three/Seven.md).

## 1. The two central layers

Put $W=\langle E^P\rangle$, $W^+=WA$.
For any two translates $E^a,E^b$, $a,b\in P$, each lies in $U$
and normalizes the other. If their mutual actions were nontrivial
the fixed codimension in each would exceed the rank of the image
on it, equal to the fixed codimension in the other, by strictness
in the transported $T/R$. Thus $W,W^+$ are elementary. Both are
normal in $Y=UPT_1$, since $U$ preserves all translates and $T_1$
normalizes $P,E$. The group $P$ acts faithfully on $W$. On the sum
of simple $Y$-factors this remains true since the kernel there acts
triangularly, and $U$ acts trivially there since it is a normal
2-group. Faithfulness of the $\Sigma$-action on $P$ now gives
$C_T(W)\le U\cap R$.

Put $E_0=0$, $E_{i+1}=\{e\in E:[e,U]\le E_i\}$ and
$I=C_{D_0}(E_2)$. The following two conditions cannot both hold.
* Every involution of $I$ is central in $D_0$.
* $[F,D_0]\le\Phi(F)$ for every $F\triangleleft D_0$ contained in $I$.

Indeed put $V_*=\{w\in W^+:[w,U]\le A\}$. It is normal in $Y$.
Under the second condition $P$ acts faithfully on $V_*$. Otherwise
take $1\ne x\in C_P(V_*)$ and the first $E_i$ containing an $e$
moved by $x$, with $i\ge3$. Such an index exists by the fixed-vector
argument for the successive quotients and $3\nmid|C_G(E)|$.
Then $B=[U,x]$ centralizes $E_{i-1}$ and its image $F$ in $D_0$
lies in $I$. The map $\bar b\mapsto[e,b]$ from $F$ to $E_{i-1}$
is a homomorphism since $B$ centralizes the range. It is
$U$-equivariant since $[e,U]\le E_{i-1}$. Therefore the second
condition puts its image in $A$. Hence $e^{-1}e^x$ has differences
in $A$ under $B$ and commutes with $C_U(x)$, since $x$ fixes
$E_{i-1}$. As $U=B C_U(x)$ it belongs to $V_*$ and is fixed by
$x$, impossible by odd order.

Use the closest noncommuting pair of [Natural §1](Natural.md)
with $W^+$. Its transport only needs $C_T(W^+)\le U$ and
$C_T(E)=R$, and produces $W_i^+\le T_j$, $W_j^+\le T_i$. If
$W_j^+\le U_i$ then
$$
       d_{W_i^+}(W_j^+)>d_{W_j^+}(W_i^+).                            \tag{S1}
$$
To see this, take the successive kernels of the action on the
spaces $E_i^a$, $a\in P_i$. Each drop of positive rank $b$
increases the fixed space on $W_i^+$ by at least the displacement
on that $E_i^a$, which exceeds $b$. The kernel on all such spaces
also fixes $A_i$, and hence is the full kernel. The sum of the
drops is the effective rank, giving (S1). In particular the two
containments in the opposite $U$'s are impossible and $H_i\ne H_j$,
since equality of labels would imply both by $U_i=T_i\cap K_i$.

Apply (N1) to $V_{*i},V_{*j}$ with $A_i,A_j$ as centres in the
fixed case, and its version in Mixed §3 in the moving case. They
lie in each other's $U$ and commute. By the first condition a member
$v\in V_{*i}$ acts on each $E_j^p$ through a central element of
the corresponding $D_0$, since $(E_{j,2})^p\le V_{*j}$.
Thus its action on $W_j^+$ commutes with the action of $U_j$ and
any nonzero $[v,W_j^+]$ contains a nonzero member of $A_j$.

Choose generators of $V_{*i}$ from $A_i$ and lifts of binary weight
pairs, including the trivial space, for an elementary triple of $P_i$
invariant under $S_i=\pi_i(W_j^+)$ by [Code §1](../../HighRank/three/Code.md).
This action on $V_{*i}/A_i$ is quadratic since the first commutators
lie in both $V_{*i}$ and the abelian $W_j^+$. Thus each orbit on
individual weights has length at most two, by the four distinct
components of an alleged nonzero double switch. The projected
displacement of a generator is therefore centralized by a nonzero
member of the triple, using at most two ternary equations.
A member of $A_j$ in that displacement would be centralized by
a three of $H_i$, by oddness in the fixed case or the lifting of
a coset stabilizer in Mixed §3 in the moving case. This contradicts
control at $A_j$ and strong embedding. Thus $[V_{*i},W_j^+]=1$,
forcing $W_j^+\le U_i$ by faithfulness on $V_{*i}$ and the
simple-factor argument. Reversal contradicts (S1).
We have proved the assertion about the two conditions. In particular
$D_0$ is nonabelian and $I$ cannot be cyclic.

## 2. Producing the small displacement

Use $W$ alone from now on. Put hats on images in its binary
automorphism group. The map $\widehat T\to\Sigma$ has kernel
$\widehat U$ since $C_T(W)\le U$. The corresponding action maps
$\rho_a:\widehat U\to D_0$ at $E^a$ are jointly injective, where
we identify the individual spaces with $E$ by transport.
By (S1)'s kernel argument every nontrivial elementary subgroup of
$\widehat U$ has strictly positive excess, the difference between
fixed codimension on $W$ and rank.

There is a nontrivial elementary subgroup in $\widehat R$ of
nonpositive excess. In fact all maximum elementary subgroups of
$T$ lie in $R$ by comparison with the subgroup obtained by adjoining
$E$ to the intersection with $R$. If all lay in $U$ as well,
their join would be normalized by $X$ and $P$, contrary to
containment. One leaving $U$ projects nontrivially and comparison
with $W$ times its centralizer of $W$ gives the required inequality.

Choose $L\le\widehat R$ elementary of minimum excess, then largest
order. Put $B=L\cap\widehat U$, $S=\pi(L)$, $k=r_2(S)>0$ and
$N=C_P(\widehat U)$. We first check $[N,S]=1$ in the action on $P$.
The action of $N$ on $A$ is faithful since for $p\in N$ fixing $A$
the space $[W,p]$ is $U$-invariant and cannot have a nonzero $U$-fixed
vector by coprime splitting. Thus $N=1$ in the fixed case, and
$|N|\le3$ in the moving case, where $A\le W$. In the latter case
if $p$ generates a nontrivial $N$ it is fixed-point-free on $W$ by
the same $U$-fixed-vector test and $C_A(p)=0$. If some $l\in L$
inverted $p$, then $B$ fixes $E^p$ and $l$ fixes no nonzero member
there, since $l$ fixes $E$ and $1+p+p^2=0$ on $W$. This would give
$d_W(L)\ge d_W(B)+\dim E>r_2(B)+k$. Here $\dim E\ge4$ by strictness
at one involution and $k\le2$.

In fact $B\ne1$. If a conjugate $L^u$, $u\in\widehat U$, centralizes
$L$, then it equals $L$ by the minimum excess and maximum order
choice, using
$$
 d_W(LL^u)+d_W(L\cap L^u)\le d_W(L)+d_W(L^u).
$$
Indeed the two fixed spaces sum into that for the intersection.
If $B=1$, the first term of the upper central series of $\widehat T$
whose intersection with $\widehat U$ is moved by $L$ gives a moved
$u$ with $[u,L]$ centralized by $L$. Then $L^u$ commutes with $L$,
so $[u,L]\le B=1$, impossible. Thus $L$ would centralize $\widehat U$.
But $P/N$ embeds in its outer automorphism group by oddness. Each
lift in $T_1$ of a member of $S$ differs from its operator in $L$
by an inner action there. Hence $S$ would fix $P/N$ and $N$, so
fix $P$ by coprime action, a contradiction.

Starting the kernel comparison for $B$ now gives some nontrivial
elementary subgroup $B_0\le D_0$ of rank $b$ with
$$
                 b<d_E(B_0)\le b+k\le b+2.                          \tag{S2}
$$
This uses only Excess §§1–2. Its §3 would in particular require
that an elementary image of full rank surject onto $\Sigma$, which
need not hold here. In ExcessRows set the upper allowance to two.
The proof uses just (S2), not the sharper allowance one at rank
two. In its last paragraph keep both primes five and seven and
both ranks at five. We get the following alternatives.

* $X/R=J\rtimes(T/R)$ with $J$ a 5- or 7-group and $T/R$ acting
  faithfully irreducibly on its Frattini plane.
* $X/R=\operatorname{PGL}_2(7)$ with $T/R$ dihedral of order sixteen.

In either case $D_0$ has elementary rank at most two. Thus
$r_2(B)\le2k$, $d_W(L)\le3k$ by counting at least one unit of
excess per nonzero kernel drop.

## 3. Detection at the centre and the last dihedral case

We spell out why the power structure of $\Sigma$ imposes no extra
premise on the separation calculations. Put
$C=\Omega_1 Z(\widehat U)$. We have
$$
                             C_S(C)=1 .                              \tag{S3}
$$
For $K_0=C_S(C)$ the subgroup $P_1=[P,K_0]$ fixes $C$, hence
$Z(\widehat U)$ by oddness. If $P_1$ fixes the $i$th upper central
term of $\widehat U$, on the next term the kernel of the map to
$D_0/Z(D_0)$ via $\rho_1$ is $P_1$-invariant, since it is tested
by commutators lying in the fixed term. Lifts of $K_0$ in $T_1$
act on that quotient by members of $\widehat U$, as $K_0\le\pi(R)$
and $R$ centralizes $E$. Therefore $P_1=[P_1,K_0]$ acts trivially,
being odd and acting through a 2-group. By normality in $P$, all
projections of the resulting differences are central, so the
differences are central by joint injectivity and vanish by
coprime action. This induction gives $P_1\le N$. Since $S$ fixes
$N$, coprime action yields $P_1=1$. This proves (S3) by faithfulness
on $P$.

In both rows $D_0$ has a unique central involution $z_0$. In the
solvable row every central involution of the nonabelian $D_0$
must act by $-1$ on the odd Frattini plane, since otherwise it
splits the plane into two invariant axes.
Apply [CentralCosts §§2–4](../../HighRank/three/CentralCosts.md)
using (S3). In detail, the functionals $\beta_a$ on $C$ defined by
$\rho_a(c)=z_0^{\beta_a(c)}$ span the dual by joint injectivity.
Choose sign elements $a_i\in P$ for $S$ with independent signs
and $\beta_{a_i}\ne\beta_1$. To see that this gives $k$ signs,
refine an $S$-invariant central series by sign lines and lift these
by fixing the positive kernel then taking an inverted difference.
An operator positive on all lifts moving $\beta_1$ fixes its whole
orbit, by taking each successive cyclic transversal first if it fixes
$\beta_1$ and last otherwise. Hence it fixes $C$, and is trivial
by (S3). For any chosen $i$, $\beta_{a_i}$ is independent of
$\beta_{a_i^{-1}}$ together with the $\beta_{a_j}$, $j\ne i$,
by switching each of the other signs and using odd order to distinguish
opposite functionals. Thus a member of $C$ detects the central
involution on just $E^{a_i}$ among those spaces. Applying it to
the difference under the corresponding switch in $L$ proves
$d_W(L)\ge k\,d_E(z_0)$, as in CentralCosts §3.

In the solvable case $d_E(z_0)\ge4$ by CentralCosts §4. Its
odd prime-power kernel is the $J$ of the primitive reduction, with
action kernel on $E$ contained in $\Phi(J)$. On a nonabelian
constituent of dimension $h$ an inverted element outside a maximal
subgroup cycles $p$ blocks and moves at least $(p-1)h/p$ dimensions.
There are at least $\operatorname{ord}_p(2)$ scalar conjugates by a
central scalar of order $p$. Pairing inverse weights costs at least
$(p-1)\operatorname{ord}_p(2)/2\ge8$. In the abelian-image case
$z_0$ acts by inversion, and two independent character orbits under
squaring and inversion each cost at least two. This contradicts $3k$.

For the dihedral case write $T/R=\langle r,b\rangle$ with $r$
of order eight and $b$ a reflection, $z_0=r^4$. The normal
nonabelian $D_0$ is all of $T/R$. Otherwise it is dihedral of order
eight and $I$ of §1 is a proper subgroup normal in $T/R$, hence
cyclic since a reflection in $D_0$ generates $D_0$ under this
normalizer. Here $E_2>E_1$ by the fixed-vector argument and $I<D_0$
by definition. This contradicts §1.

Now $\pi(R)=\Sigma$. The two-level separation of Seven §§2–3
uses the elementary $S$ throughout. With
$$
 J_*=\{x\in\widehat U:\rho_a(x)\in\langle r^2\rangle\ \forall a\in P\},
 \quad C'=J_*^2,\quad S_0=C_S(C'),\quad u=r_2(S_0),\quad m=k-u,
$$
put $P_2=[P,S_0]$, $W_2=\langle E^a:a\in P_2\rangle$,
$h=r_2(C_B(W_2))$, $t=r_2(B)-h$ and
$e=r_2(\rho_1(B)\langle z_0\rangle/\langle z_0\rangle)$.
Here $e=0$ for $L\le\widehat R$. In the fixed case (S3)
holds for *all* $S\le\Sigma$, using $N=1$ and $\pi(R)=\Sigma$,
so the following bounds hold also for arbitrary elementary
$L\le\widehat T$ of nonpositive excess, $k>0$, $e\in\{0,1\}$.
The condition $k>0$ follows from the kernel argument of §1.

Write $d=d_E(z_0)$. The estimates of Seven (4)–(7) give
$$
 k+t+h\ \ge d_W(L)\ \ge
 \max\{4m+ud,\ \max(ud+d_{C_E(z_0)}(L),\,2t-e)+3h/2\}.            \tag{S4}
$$
For specificity, $J_*$ is abelian of exponent at most four by
joint injectivity. Its projection is $\langle r^2\rangle$ since it
contains $\widehat U'$. The condition
$\rho_1([x,y]^2)=1$ for all $y\in\widehat U$ detects the kernel
of the projection modulo $\langle r^2\rangle$, and these tested
squares lie in $C'$. Hence this kernel is invariant under $P_2$.
As $S_0$ acts through inner operators, $P_2=[P_2,S_0]$ acts
trivially modulo the kernel. Transport and coprime action then give
$[\widehat U,P_2]=[\widehat U,P_2,P_2]\le[J_*,P_2]\le C$.
This is Seven (3), so only the first noncentral kernel drop on
$W_2$ can cost one less than twice its rank. Later drops are
central. The remaining kernel on $W_2$ costs at least three for
every two dimensions. For the first term of (S4) select $m$ sign
elements detecting $C'$ and $u$ in $P_2$ detecting $C$ on $S_0$,
as in §3 of Seven, using $P=P_2 C_P(S_0)$. The first signs vanish
on $S_0$ since identification of opposite functionals on $C'$ would
contradict their choice. After the central separation above,
the last $u$ vectors in the chosen complements vanish. On the first
$m$ terms lift separating members of $C'$ to square roots in $J_*$.
These detect the $r^2$-displacement, at least four since
$(r-1)^4=z_0-1$ has rank at least two. This explains the first
term without requiring square roots of any element of $T/U$.

In the moving-plane case use just $L\le\widehat R$.
If $d\ge3$, (S4) and $t+h\le2k$ force $m=0$, $d=3$, $h=0$ and
$t=2k$, contrary to the bound $2t$. Thus $d=2$.
Now $h/2\le m-|t-u|$ and $t+h\le k+m$, while
$t+h\ge k+2m$. Therefore $m=h=0$, $u=t=k$ and $d_W(L)=2k$.

The sum of the transported central fixed spaces
$F_*=\sum_a C_{E^a}(z_0)$ is fixed pointwise by $L$ in this
equality. Indeed adding any element of $F_*$ to the central
separation test leaves all detecting differences unchanged since
$F_*$ is $L$-invariant and fixed by $C$. In particular $A\le F_*$
by $A=\langle Z^P\rangle$, so $S$ fixes $A$ and $P_2=[P,S]$
does too. The planes $M_a=[E^a,z_0]$ are in $F_*$ with
$[M_a,U]\le A$, so $P_2$ fixes their sum modulo $A$ and pointwise
by oddness. In equality the selected $E^{a_i}$, $a_i\in P_2$,
together with $C_W(L)$ span $W$. Hence $[W,B]\le M_1$ by centrality
on those spaces. Every projection of $B$ is central. Otherwise a
reflection on some $E^a$ would have displacement $M_1$ by strictness,
as would its conjugate by a rotation of order eight since $U$
preserves $M_1$. These involutions would commute, which they do
not. Thus every nontrivial projection gives $M_a=M_1$.
For $p\in C_P(S)$ the same central separation at $a_i p$ gives
$d_{W_2^p}(L)\ge2k$. If $B$ fixed $W_2^p$, its own positive
displacement would add to this, impossible. Consequently some
$a\in P_2$ gives $M_{ap}=M_1$, so $M_1^p=M_1$. Since
$P=P_2 C_P(S)$ this makes $M_1$ invariant under $P$. But
$M_1\cap A=Z$ by $D_0=T/R$ and nonzero $U$-fixed vectors on
$M_1$, contrary to transitivity on $A^\#$.

## 4. Returning in the fixed case

For $[A,P]=1$ we use Seven §§4–6 on *all* the elementary $L$ just
specified, not just those in $\widehat R$. We record the equality
test and its use to make clear where the distinction enters.
For $d\ge3$ the preceding comparison now allows only $d=3$,
$k=e=1$, $t=2$, $h=m=0$. This would give a four-group of
displacement at most three. Its inner involutions have displacement
three by conjugacy to $z_0$. Outside involutions invert a translation
of order seven and thus cost at least three by inverse pairs and
squaring. Its common fixed space is therefore that of $z_0$ and
the same holds for its conjugate by $r$, forcing commuting
reflections, impossible.

For $d=2$, $d_{C_E(z_0)}(L)\ge e$ by the strict displacement for
the four generated by $z_0$ and a reflection. Thus
$h/2\le m-|t-u-e|$ and $t+h\le k+m+e$. Comparison with the first
term gives $m\le e$. If $m=e=1$ then $h=2$, $t=u+1$ and
$d_{C_E(z_0)}(L)=1$. The action of $L$ on $E$ centralizes the
reflection from $\rho_1(B)$ so lies in its four-group. The difference
line on $C_E(z_0)$ is fixed by $r^2$ since this operator commutes
with the reflection modulo $z_0$. Thus the square-root separation
allows one extra vector of $C_E(z_0)$ modulo that common fixed
space, since its differences are killed by $J_*$. This improves
the first term by one, impossible. Consequently
$$
 m=h=0,\quad u=k,\quad t=k+e,\quad d_W(L)=2k+e=r_2(L).
$$

Seven §5 now gives, for $B_c=\{x\in B:\rho_1(x)\in\langle z_0\rangle\}$
and $M_1=[E,z_0]$,
$$
  [M_1,P]=1,\quad r_2(B_c)=k,\quad d_W(B_c)=2k,\quad
          [W,B_c]\le M_1,\quad [C_W(B_c),L]\le M_1.                  \tag{S5}
$$
Here the extra dimension $e=1$ can occur. In this case the fixed-space
sum $F_*$ above has codimension of fixed points exactly one, for
both $L$ and $B$, already witnessed on $C_E(z_0)$. Thus
$[M_*,L]\le A$ for the sum $M_*$ of the transported planes, since
the displacements from $B$ on these planes lie in $A$ and the
common displacement line is obtained on $E$. Therefore $P_2$
fixes $M_*$ as before. For the projection argument use $B_c$
in place of $B$ and add $C_E(z_0)$ to the spanning spaces.
This gives $P$-invariance of $M_1$ as in §3, hence fixation since
$P$ fixes $M_1\cap A\ne0$. We have $d_W(B_c)\ge2k$ by the central
drops on $W_2$. Equality follows from $e=0$ or the extra dimension
fixed by $B_c$ on $C_E(z_0)$ for $e=1$. In the latter case the
difference line of the reflection $b_0$ on $C_E(z_0)$ lies in $M_1$.
Indeed this line and its $r$-translate contain the displacement of
$r^2\in\langle b_0,b_0^r\rangle$ on $C_E(z_0)$. The latter contains
$M_1$ since $(r^2-1)^2=z_0-1$ and $r^2$ fixes $M_1$. This proves
the last assertion of (S5), by $C_W(B_c)=C_W(L)+C_E(z_0)$.

Choose nearest noncommuting transports of $W$ as in §1. Each end
group acts on the other with fixed codimension the rank of the
reverse action. Hence both actions have equality by nonnegative
excess. Their $H$-labels are distinct by strictness inside $\widehat U$.
By (S5) the two planes $M_i,M_j$ are fixed by their respective
$P_i,P_j$ and so disjoint off zero. Pull $B_{c,i}$ back to
$N_i\le W_j$ and likewise $B_{c,j}$ to $N_j\le W_i$.
Then $[N_i,N_j]\le M_i\cap M_j=0$, and thus
$$
           2k_i\le k_j+e_j,\qquad 2k_j\le k_i+e_i .
$$
All four integers must be one. Equality gives $N_j=C_{W_i}(N_i)$,
so (S5) puts $[N_j,W_j]$ in $M_i$ as well as in $M_j$, a contradiction
to displacement two at $j$. This completes Claim S.
