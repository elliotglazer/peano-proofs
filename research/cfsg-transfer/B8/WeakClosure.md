# Restrictions on the weakly closed width-four case

This argument uses [Width](Width.md), [Tori](Tori.md) and [Fusion §§1, 3–4](Fusion.md). It does **not** assume the weak-core-local condition. The distinct hypothesis studied here is
$$
                               z^G\cap Q=\{z\}.                            \tag{1}
$$
This is the weak-closure test in the [width-four recognition split](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/M3aba7dc4b8a8/Definitions.lean) once the generalized Fitting group of $M$ is identified with $Q$. The proposition on characteristic $p$ in v2 §5 applied at $p=2$ gives both the absence of components and triviality of the normal odd core. Hence the generalized Fitting group is $Q$. The statements below use just (1) with $Q=O_2(M)$.

**Paper theorem.** Under (1), none of the following images $\Gamma=M/Q$ is possible in the table of Tori §4.

* Either row with a unique common plane.
* The whole family, equivalently $\Gamma\ge\Omega_8^+(2)$.

In the singleton row an involution arising from §1 below must permute the four planes as a double transposition. These restrictions are obtained before attempting any abstract simple-group recognition.

## 1. A pair with product outside the class

Let $G$ be nonabelian simple and assume (1). By [B3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/ZStar.md) some distinct commuting pair of conjugates of $z$ exists. There is such a pair whose product is **not** conjugate to $z$. Otherwise closure under products of distinct commuting conjugates, together with (1), would force (3) in Fusion §3 at every such pair. Then the nonzero functional is automatic from $q(w)=1$ in both directions, and Fusion §4 gives a contradiction without any 3-rank assumption.

Conjugate the pair to $z,t$, and write $Q_s=O_2(C_G(s))$ for $s\in z^G$. Put
$$
 C=C_G(z,t),\qquad A=C_Q(t),\qquad B'=C_{Q_t}(z),\qquad K=A\cap B'.
$$
Both $A,B'$ are normal in $C$. The action $\tau=tQ$ on $V=Q/\langle z\rangle$ is nontrivial by (1). Use $N=\tau-1$, $F=\ker N$, $W=\operatorname{im} N$, $r=\dim W$. The functional of Fusion §1 is zero, since otherwise $t$ is conjugate to $tz$. Hence $W$ is totally singular, $F=W^\perp$, and $A$ is the entire inverse image of $F$ in $Q$. The form $d(Nx,Ny)=(Nx,y)$ is nonsingular alternating on $W$ by Fusion §2, so $r=2$ or 4. Furthermore
$$
           |A|=2^{9-r},\qquad C/A=C_\Gamma(\tau)=P                     \tag{2}
$$
where the equality means the natural image. Indeed the index-at-most-two argument in Fusion §1 is now surjective since $t$ and $tz$ cannot be conjugate. The same conclusions hold for the reversed pair with rank $r'$ and order $|B'|=2^{9-r'}$.

We have $K=Q\cap Q_t$, since any element of the latter intersection centralizes $z,t$. It is elementary abelian because squares belong to the two different centers. Neither $z$ nor $t$ belongs to $K$ by (1) and its conjugate. As $[K,A]\le K\cap\langle z\rangle=1$, we have $K\le Z(A)$, and the same holds in $B'$. Consequently the image of $K$ in $V$ is isomorphic to $K$ and lies in $W=F^\perp$. In particular
$$
       |K|\le2^{\min(r,r')},\qquad B'/K\ \text{maps onto a normal
       2-subgroup of }P\text{ of the same order containing }\tau.          \tag{3}
$$

## 2. The fixed-axis obstruction

Suppose that $P$ has a nontrivial normal odd subgroup $D$ fixing $W$ pointwise. It centralizes the normal 2-subgroup $B'/K$ of (3) by trivial intersection. Choose a lift of an element of odd prime order from $D$ to $C$ of the same order, by the Sylow theorem applied to its cyclic group's inverse image. It centralizes $K$ by the injection into $W$ and acts trivially on $B'/K$. An odd-order automorphism of $B'$ with these properties is trivial. Indeed on each coset it acts by translation by an element of the central elementary group $K$, with order at most two.

But an odd-order element of $C$ centralizing $B'$ is trivial. In $C_G(t)/Q_t$ its action fixes the whole space $F'$ coming from the reversed pair, since $B'$ is its full inverse image. The space $F'$ has perpendicular $W'\le F'$, so an isometry fixing $F'$ pointwise acts trivially on the quotient by $F'$ and has square one. Its odd-order image is trivial, and the kernel $Q_t$ is a 2-group. This contradiction proves the obstruction.

In either row of [Tori §4](Tori.md) with a unique common plane, the coordinate rotation group of order three on that plane is normal in $\Gamma$. The action of $\tau$ on that plane is trivial by total singularity of $W$, so this group lies in $P$ and fixes $W$. In the singleton row the product of rotations on **all** fixed planes of $\tau$ likewise forms a normal subgroup of $P$ fixing $W$, since a commuting permutation preserves the set of fixed planes. Thus (1) eliminates both common-plane rows and leaves only double transpositions in the singleton row.

## 3. In the whole family the rank cannot be two

Assume from now on $\Omega_8^+(2)\le\Gamma\le O_8^+(2)$. If $r=2$, split
$$
                          V=W\oplus L\oplus W^\vee
$$
using a totally singular dual space and the nonsingular plus four-space $L$ perpendicular to their sum. The group $P$ is exactly the stabilizer of $W$ in $\Gamma$. Indeed $N$ is determined by $W$ and $d$ via $d(Nx,w)=(x,w)$, and on a binary two-space there is a unique nonsingular alternating form.

Consider the action on $W$ and $F/W=L$. It contains $\mathrm{GL}(W)\times\Omega(L)$, since the contragredient block extension of an element of $\mathrm{GL}(W)$ has even rank after subtraction of the identity. Here $\Omega(L)$ means the even-rank kernel on the plus four-space, using the parity homomorphism of the ambient eight-space. It contains the independent rotations and the swap of the two anisotropic planes. The image is either that direct product or $\mathrm{GL}(W)\times O(L)$. Neither has a nontrivial normal 2-subgroup. In the first factor a normal 2-subgroup would centralize the normal $C_3$ and in the second it would centralize the normal $C_3^2$ from the unique plane decomposition. In each case the centralizer is precisely the odd group itself.

The kernel $R$ of this action has a map to $\operatorname{Hom}(L,W)$ by restricting $g-1$ to $L$. This is an additive homomorphism, with the natural left and right actions by the two factors under conjugation. Its kernel fixes $F$ pointwise. Such an isometry sends dual basis vectors to themselves plus elements of $W$ with symmetric coefficient matrix and zero diagonal by preservation of the polar form and norm. There are only two choices, $1,\tau$.

The action of $\mathrm{GL}(W)\times\Omega(L)$ on $\operatorname{Hom}(L,W)$ is irreducible over $\mathbf F_2$. The two elementary row additions and subtraction of the identity isolate each row into the other position. The swap then gives both positions. Thus any invariant subspace is formed from two arbitrary rows in one common invariant subspace of $L^*$. On $L$ independent rotations isolate each anisotropic plane and the swap interchanges them, proving irreducibility there and on its dual.

By (3) the image of $B'$ is normal in $P$, so it lies in $R$. It contains $\tau$, hence has order two or $2^{1+8}$ by irreducibility. On the other hand
$$
                     8=2^5/2^2\le |B'/K|\le2^7 .
$$
This is impossible. The same argument applies to the reversed pair. Thus $r=r'=4$.

## 4. A forced elementary group of rank eleven

Now $F=W$, $A$ is elementary of rank five, and the analogous conclusion holds for $B'$. The stabilizer of $W$ in $\Gamma$ induces $\mathrm{GL}(W)$ by contragredient extension, and $P$ induces the whole symplectic group of $d$. It is transitive on nonzero vectors by the transvection argument of Tori §4. The image of $K$ in $W$ is invariant, hence zero or all of $W$.

Suppose it is all. Then $A=K\times\langle z\rangle$. For $w=N(x\langle z\rangle)$ put $c(w)=t^{-1}t^x\in A$, independent of the choice of $x\in Q$ since the kernel of the map to $W$ is $A=C_Q(t)$. This element maps to $w$. The identity
$$
             c(u+v)=c(u)c(v)z^{d(u,v)}
$$
follows by writing $t^{xy}=(t^x)^y$ and pairing $u$ with $y\langle z\rangle$ when $N(y\langle z\rangle)=v$. Writing $c(w)=k(w)z^{f(w)}$ using the unique lift in $K$ gives a quadratic refinement $f$ of $d$, invariant under the entire induced symplectic group by (2). Such a refinement cannot be constant on the nonzero vectors in dimension four. Evaluate its polar identity on two different nonzero vectors pairing to zero and on two pairing to one. This contradiction gives $K=1$.

We have $[A,B']\le K=1$, so $AB'$ is elementary of rank ten. Put $J=C_G(A)\le M$. Its kernel on $V$ is $C_Q(A)=A$ since $W^\perp=W$. The image fixes $W$ pointwise. Relative to $W\oplus W^\vee$ the full pointwise stabilizer consists of the upper block shears with symmetric four-by-four matrix of zero diagonal. Such matrices form the six-space $\Lambda^2 W$ with the natural congruence action of $\mathrm{GL}(W)$. Indeed an isometry fixing $W$ acts trivially on the quotient, and the polar and norm equations give exactly those symmetry and diagonal conditions.

The image $D$ of $B'$ is a hyperplane in this six-space, invariant under the induced $\operatorname{Sp}(W,d)$ by normality in $C$. Its annihilator is spanned by an alternating form on $W$ invariant under this same group. That nonzero form is nonsingular since its radical is invariant under a transitive action on nonzero vectors. Under the action of $N_M(A)$, which realizes all of $\mathrm{GL}(W)$, the conjugates of $D$ are therefore all the hyperplanes annihilated by nonsingular alternating forms. The group $N_M(A)$ normalizes $J$.

Any two vectors of $\Lambda^2 W$ lie in one such hyperplane. In the dual space of alternating matrices the two annihilation constraints leave dimension at least four. The singular matrices there satisfy
$$
                 s_{12}s_{34}+s_{13}s_{24}+s_{14}s_{23}=0
$$
by expansion of the determinant, the square of the displayed polynomial. Its polar form is nonsingular, so a subspace of zeros has dimension at most three. This proves the assertion.

It follows that the image of $J$ is the full six-space. Moreover the inverse image in $J$ of $D$ is exactly $AB'$, since its kernel is $A$. For any two elements of $J$, their images lie in a common conjugate of $D$, so the two elements belong to a common conjugate of the elementary group $AB'$. Thus
$$
                   J=C_G(A)\cong C_2^{11},\qquad J=C_G(B').              \tag{4}
$$
The second equality follows by the reversed argument and $B'\le J$ with $J$ abelian. In particular both $N_M(A)$ and $Q_t$ normalize $J$. For the latter assertion $Q_t$ normalizes $B'$ since $B'$ contains the derived subgroup $\langle t\rangle$ of $Q_t$.

## 5. The orbit that cannot divide the index

Let $\mathcal O=z^{N_G(J)}\subseteq J$. We count over the projection $J\to\Lambda^2 W$ of §4. The alternating matrices have counts $1,35,28$ of ranks $0,2,4$ respectively. For example view the displayed quadratic as the dot product of two triples. Exactly $7\cdot4=28$ pairs have value one. The $\mathrm{GL}(W)$ action is transitive at each rank by the symplectic basis construction including the radical. Thus each fiber within a rank contributes equally. The zero fiber is $A$, contributing only $z$ by (1).

The rank-four contribution is exactly $28\cdot16$. To see that it occurs, choose $y\in Q_t$ with $b=z^{-1}z^y$ noncentral in $Q_t$. This is possible by the rank-four reversed action. Then $b\in B'$ by the zero functional in the reversed pair and $F'=W'$. By (4), $z^y=zb$ is in the orbit, and $z(z^y)=b$ is outside $z^G$ by (1) at $t$. Thus $z,z^y$ is another pair of the kind studied in §§1–3. Its action has rank four, so $zb$ projects to rank four. Its orbit under $Q\le N_M(A)$ has size 16 by (2). The other 16 elements of this fiber are the translates of that orbit by $z$, since $b$ is not conjugate to $z$. None is in $\mathcal O$, proving the exact count.

Over a rank-two projection the action of $Q$ within its fiber has orbits of size four or eight. Indeed the image of the centralizer of a lift in $Q$ under $Q\to V$ is the kernel of its sign functional on a six-space, of dimension six or five. Hence every such fiber contributes $4m$ for one common $0\le m\le8$. In total
$$
                         |\mathcal O|=449+140m .
$$
But $N_G(J)/C_G(J)$ acts faithfully on the elementary eleven-space, and the stabilizer of $z$ there contains the image of $N_M(A)$, inducing $\mathrm{GL}_4(2)$ on $A/\langle z\rangle$. The odd orbit size must divide the odd part of $|\mathrm{GL}_{11}(2)|/|\mathrm{GL}_4(2)|$, namely
$$
                  \prod_{i=5}^{11}(2^i-1)=67680026672805855 .
$$
The remainders on division by $449+140m$ in order are $195,434,405,121,524,1059,15,1030,717$. This contradiction excludes the whole family under (1).

## 6. Boundary

The proof concerns weak closure of the central involution in $Q$, independently of the weak core at 3. It does not exclude the weakly closed singleton or either possibility in the row with unitary dimension four. Nor does it identify a simple group when (1) fails. The fixed calculations consist of spaces of dimension at most eleven, the 64 binary alternating matrices in §4 and the nine divisions above. All group operations, conjugate pairs, centralizers and orbit tests are bounded by the original finite table. The only external non-elementary argument used here is the B3 isolated-involution result. See [fusion_checks.py](fusion_checks.py) for fixed checks.
