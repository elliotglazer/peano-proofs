# The normal closure of an abelian strongly closed subgroup

## 1. Statement

Let $G$ be **any** finite group, $P$ a Sylow 2-subgroup,
and $A\le P$ abelian and strongly closed in $P$ with
respect to $G$. This means that $a\in A$, $a^g\in P$
imply $a^g\in A$. Set
$$
 K=\langle A^G\rangle,\qquad X=K/O(K),\qquad
 S=(K\cap P)O(K)/O(K),\qquad A_* = A O(K)/O(K).
$$
Then $G=K N_G(A)$, $K=\langle A^K\rangle$ and
$$
 \begin{split}
 X&=Z(X)J_1\cdots J_k,\qquad O_2(X)=Z(X),\\
 A_*&= Z(X)\Omega_1(S),\\
 \Omega_1(S)&=\{s\in S:s^2=1\}\le Z(S)
     \quad\text{if no nonsimple Suzuki cover occurs}.
 \end{split}                                                     \tag{1}
$$
In all cases $\{s\in S:s^2=1\}$ is itself elementary abelian
and equals $\Omega_1(S)$. The product in (1) is central, with
commuting quasisimple components $J_i$. Their simple quotients
are among

* the simple groups with abelian Sylow 2-subgroup specified in
  [AbelianGuide](AbelianGuide.md),
* the Suzuki groups and the three-dimensional projective unitary
  groups in even characteristic as in Part II.

Each $J_i$ is simple with the sole possible exception of a
cover of $\mathrm{Sz}(8)$ by an elementary central group
of order two or four. For this exception we give the exact
origin of the kernel below. This assertion bounds the
kernel without needing to identify the individual extensions.
The statement allows $k=0$ and $A=1$. A subgroup $A_*$ of
higher exponent can occur through $Z(X)$.

The simple input is the reduction in
[StrongFinal §5](StrongFinal.md). That reduction and the
proper-section steps leading to it do not use the present
normal-closure assertion.

## 2. Local form before taking the normal closure

The following assertion is useful even when the ambient
group is larger than $K$. For any subgroup $H$ containing
$A$, write $Y=H/O(H)$, $D=O_2(Y)$, $T$ a Sylow
2-subgroup through the image of $A$, still denoted by $A$.
Here and in what follows identify the image of $A$ in a
quotient by an odd group with $A$ itself.

The subgroup $A$ is strongly closed in $T$. This follows
by matching Sylow subgroups over the odd kernel as in
[StrongLocal §1](StrongLocal.md). It is also strongly
closed in every 2-subgroup through it, since in a Sylow
subgroup of $G$ containing $A$ the transported copy of
$A$ is necessarily $A$. Let $J$ run over the components
of $Y$, with Sylow subgroup $Q=T\cap J$ and center
$Z=Z(J)$, a 2-group. Then
$$
 \begin{split}
 A&=(A\cap D)\prod_{[J,A]\ne1}(A\cap J),\\
 Y&=\left(\prod_{[J,A]\ne1}J\right)N_Y(A).
 \end{split}                                                     \tag{2}
$$
Here $A\cap D$ is normal in $Y$, and for each moving
component in this product $A\cap J$ is exactly the
subgroup of elements of square one in $Q$. The possible
moving components are those of (1). No assertion about
the type of a component centralized by $A$ is needed.

To check (2), first $A$ normalizes every component. If
$a\in A$ moves $J$, the displacements $x^{-1}x^a$ for
$x\in Q$ belong to $A$ by strong closure. On the simple
coordinates the displacements for a noncentral $x$ have
support precisely $J,J^a$, so $a$ must interchange them
since it centralizes all the displacements. Projecting
to $J/Z$ gives an abelian $Q/Z$, and one can now use
exactly the first argument of StrongLocal §2. Namely
III.1 moves a Sylow involution to a different Sylow
involution and the abelian Sylow normalizer realizes
this fusion. Acting on a lift of that displacement
by this normalizer inside $J$ changes only one of the
two coordinates while keeping the result in $T$, hence
in $A$, a contradiction.

Suppose $J$ is moving. The image $V$ of $A\cap J$ in
$J/Z$ is nontrivial. Otherwise $[A,Q]\le A\cap J\le Z$,
so every action centralizes $Q/Z$. Choose a member $a$
whose action has order exactly two on $J/Z$ by taking
a power of a nontrivial action. In $(J/Z)\rtimes C_2$
with this action the external involution is central in
a Sylow subgroup and noncentral in the group, whose
odd core is trivial. A distinct conjugate there by III.1
gives a nonidentity displacement in $Q/Z$ lifting to
a displacement of $a$ in $Q$. Even when $a$ has order
greater than two this displacement belongs to $A$ by
strong closure, the required contradiction.

Now $V$ is abelian and strongly closed in $Q/Z$: an image
lying there lifts in $Q$, so use strong closure of $A$
in $T$. By the simple result $J/Z$ is on the list in
§1, and $V$ is its full subgroup of Sylow elements
of square one. Every $a\in A$ centralizes $V$ and
acts trivially on $(Q/Z)/V$ by $[Q,A]\le A\cap J$.
When $Q/Z$ is abelian, the pointwise centralizer test
of [AbelianSlots §2](AbelianSlots.md) gives inner action
by $V$. For the two root models, [SuzukiLines §1](SuzukiLines.md)
and [UnitaryLines §1](UnitaryLines.md) show that $a$
acts by an inner element $u\in Q/Z$. Indeed in the
unitary case the scalar and reflection actions on
$(Q/Z)/V$ are faithful together. To see $u\in V$,
take $h\in J$ lifting an element of the scalar torus
at $Q/Z$. The commutator of $a$ with $h$ belongs to
$Q$, since its image is the commutator of $u$ with
the torus element. Strong closure puts it in $A\cap J$.
Thus $uV$ is fixed by the full scalar torus on $(Q/Z)/V$,
so is trivial. Automorphisms of $J$ trivial modulo $Z$
are trivial by perfectness.

Correcting each $a$ by members of $A\cap J$ therefore
centralizes the component product. The rest of (2)
is the proof of StrongLocal (2), which works here
verbatim. In particular $A\cap D$ is normal by strong
closure, and the kernel of the action on $A\cap D$
and $D/(A\cap D)$ in the centralizer of all components
is a 2-group.

## 3. Central kernels

When $Q/Z$ is abelian, $Q=(A\cap J)Z$ is abelian, so
transfer detects $Z$ and perfectness gives $Z=1$.
Otherwise lift an odd scalar generator to $h\in N_J(Q)$.
It normalizes $A\cap J$ by strong closure, acts trivially
on $Z$, and is transitive on $V^\#$. Put
$$
                     V_0=[A\cap J,h].
$$
Even for abelian $A$ of higher exponent $V_0$ maps
isomorphically to $V$ by coprime decomposition of the
abelian group $A\cap J$. Thus $V_0$ is elementary abelian.
The values of $[Q,V_0]$ are central in $J$ and belong to
$A$ by strong closure. Put $Z_0=[Q,V_0]$. The calculation
of StrongLocal §3 applies to $Q/V_0Z$ paired with $V_0$.
It shows $Z_0=1$ except possibly for $\mathrm{Sz}(8)$,
where $Z_0$ is elementary of order at most four by the
three-term commutator identity.

In fact $Z=Z_0$. In $J/Z_0$ the image of $V_0$ is central
in the Sylow subgroup and invariant under the indicated
torus. The invariant bilinear form argument and transfer
of [FixedLines §2](FixedLines.md) now kill $Z/Z_0$.
The center after dividing by $Z_0$ is exactly $Z/Z_0$
since $J/Z$ is simple centerless. Hence $Z\le A$ and
$A\cap J=V_0 Z$ is elementary. It consists exactly of
the elements of square one in $Q$, since every such
element maps into $V$. If $Z=1$ it also lies in $Z(Q)$.

## 4. The generated subgroup

Every $A^g$ belongs to $K$, so can be taken into $P\cap K$
by an element of $K$. There it equals $A$ by strong closure
and order. This gives both $G=K N_G(A)$ and $K=\langle A^K\rangle$.
Apply (2) with $H=K$. The product of the moving components
is normal: by the second equality of (2) it suffices to
check $N_X(A_*)$, which permutes precisely these components.
Thus $X$ is generated by $A_*$ inside the normal product
of $A_*\cap O_2(X)$ and the moving components. Equality
follows, and the first factor is central since it is
abelian and centralizes every component.

All centers of these components belong to $A_*\cap O_2(X)$
by §3. Modulo this subgroup the product is a direct product
of centerless simple groups, with no nonidentity normal
2-subgroup. Hence $O_2(X)=Z(X)=A_*\cap O_2(X)$. The image
of every element of square one of $S$ in that direct product
is supplied by the product of the $A_*\cap J_i$, so the
element lies in $A_*$. Conversely (2) and §3 show
$A_*=Z(X)\Omega_1(S)$. This proves all claims in (1).

For example, if $O(G)=1$, $O_2(G)=1$ and $A\ne1$,
then $O(K)=1$ and $O_2(K)=1$ by characteristicity.
Consequently $K$ is a direct product of actual simple
normal factors of $K$, permuted by $G$, and $A$ is
the full subgroup of elements of square one in its
Sylow subgroup. In particular such a $G$ with no
components of the indicated simple types admits no
nontrivial strongly closed abelian 2-subgroup.

All arguments after the simple result are on group and
quotient tables of the input group except for the
semidirect product by an involution of order twice a
section order. The extension-kernel comparison uses
only an abelian group with an odd-order scalar action,
the root weights already computed in StrongLocal and
the same odd-power transfer. There is no induction on
the number or size of the simple factors in (1).
