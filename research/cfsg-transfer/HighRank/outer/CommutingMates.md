# Commuting active lifts when four-groups generate

## 1. Hypotheses and statement

Use [FixedFour §1](../lifting/FixedFour.md) for a single active component of a selected type at a nonidentity maximum. Write $K_i$ for its conjugates, $I_i=O(K_i)$, $M_i=K_i/I_i$ quasisimple, $N_i=N_G(K_i)$ and $C_i=C_G(K_i)$. The group $G$ is finite nonabelian simple. We prove that no two distinct $K_i$ commute under the following two extra assumptions on $M=M_i$.

* $M$ has a four and has no dihedral Sylow $2$-subgroup, where dihedral includes order four.
* For every four-group acting on $M$, the fixed subgroups of its three involutions generate $M$.

In particular these conditions hold for every cover in [FixedGeneration §1](FixedGeneration.md) with $2$-group center, including at the odd parameters there. We justify the first condition in §5. No condition on fixed subgroups of individual automorphisms of $M$ is required. We also allow $Z(M)$ even when $Z(K_i)$ is odd.

The input of FixedFour used here is precisely
$$
 \begin{split}
 &C_i\cap C_j\ \text{has odd order for }i\ne j,\qquad
 C_G(x)\le N_i\quad (x\text{ an involution in }C_i),\\
 &C_i\cap N_j\ \text{contains a four},\ i\ne j
           \quad\Longrightarrow\quad [K_i,K_j]=1.                  \tag{1}
 \end{split}
$$
The last line follows by our generation hypothesis and FixedFour (2). We adapt [Crossings §§1–3,7,9](../../B5/Crossings.md); the changes below are needed since the kernels $I_i$ may be noncentral.

## 2. Paired indices

Assume two distinct conjugates commute. Since each contains an involution, by (1) each has exactly one commuting mate. The indices split equivariantly into pairs. Write a pair as $A,B$ for the two actual subgroups, using the same convention for another pair $K,L$. The two members have identical normalizers, since preserving one individually preserves its unique mate. Denote this common normalizer by $N_{AB}^\circ$ and the stabilizer of the unordered pair by $N_{AB}$. There is more than one pair since the action of a simple group on just two indices would be trivial.

An involution in a member, say $A$, belongs to $C_G(B)$. Hence its centralizer lies in $N_{AB}^\circ$. The groups $A,B$ have odd intersection, and neither contains a central involution. Indeed a central involution would centralize both members. Also members of different pairs have odd intersection by the same attachment test applied to their mates. Finally
$$
                 A\cap N_{KL}^\circ\quad\text{contains no four}   \tag{2}
$$
for distinct pairs, by (1) applied to $B,K$. These observations hold in every order.

## 3. An involution preserving an outside member

Suppose an involution of $A$ normalizes $K$, hence also $L$. Put
$$
      U_A=A\cap N_{KL}^\circ,\quad U_B=B\cap N_{KL}^\circ,
      \quad U_K=K\cap N_{AB}^\circ,\quad U_L=L\cap N_{AB}^\circ .
$$
All four are even. The given involution fixes an involution of $K$ and of $L$ by parity on the set of involutions, and these normalize $A,B$ by §2. Applying the same observation to one of them supplies the other member at $A,B$. The four subgroups are normal in the common group $N_{AB}^\circ\cap N_{KL}^\circ$. Intersect with a single Sylow $2$-subgroup there to obtain Sylow groups $P_A,P_B,P_K,P_L$ of these four groups. They commute pairwise since the original factors commute within each pair and the intersections across pairs have odd order.

Choose $S$ Sylow at two of $K$ containing $P_K$ and normalized by $P_A$, by extending $P_K P_A$ in $K P_A$. We have
$$
                   C_S(a)=P_K\qquad (a\in P_A^\#).                  \tag{3}
$$
Indeed such a centralizer fixes an involution power in $A$ and hence normalizes both members individually. Conversely $P_K$ commutes with $P_A$. Each $P$ is proper in the corresponding Sylow subgroup by (2) and the rank assumption, since $K$ and its quotient $M$ have isomorphic Sylow $2$-subgroups.

Choose a nonidentity involution coset $wP_K$ in $N_S(P_K)/P_K$ fixed by $P_A$ by parity. Then
$$
                       a\longmapsto w^{-1}w^a
$$
embeds $P_A$ in $Z(P_K)$. The values lie in $P_K$ by the coset condition and centralize it since $P_A$ centralizes $P_K$ and $w$ normalizes it. The acting group fixes every value, giving the homomorphism into the abelian target. Injectivity follows from (3). Reversing the roles supplies the reverse bound. Thus $P_A,P_K$ are abelian of the same order and cyclic by (2). Every such displacement map is onto.

Write $P=P_K$. If $|P|\ge4$, the choice above cannot be made in $C_S(P)/P$: since $w^2\in P$, the equality $(w p)^2=w^2$ follows for every $p\in P$ from surjectivity, forcing $w$ to invert $P$. Consequently $C_S(P)=P$. The quotient $N_S(P)/P$ embeds in the abelian automorphism group of $P$ and is centralized by $P_A$. Now for every $w\in N_S(P)-P$ the same displacement map is onto. If $w^2\notin P$, the map for $w^2$ must also be onto, but it factors through $p\mapsto p^w p$ on $P$, which kills the unique involution. Thus $w^2\in P$ and every such $w$ inverts $P$. It follows that $D=N_S(P)$ has index two over $P$, and is dihedral or generalized quaternion, since $w^2$ is fixed by inversion.

If $P$ is characteristic in $D$, normalizer growth gives $S=D$. Otherwise $D$ is quaternion of order eight, since the elements outside $P$ have order at most four and dihedral groups of order at least eight have a unique cyclic subgroup of index two. The three cyclic subgroups of index two in this quaternion group are permuted by $P_A$, which fixes $P$ and interchanges the other two by displacement onto $P$. If $N_S(D)>D$, its induced $2$-group on those three subgroups moves $P$ by definition of $D$. Yet it is normalized by the transposition fixing $P$, impossible. Again $S=D$. The quaternion possibility is excluded by rank and the dihedral one by hypothesis.

For $|P|=2$, an involution $a\in P_A$ has fixed group of order two in $S$. We include the short argument of Crossings §7. Choose an abelian subgroup $W$ of largest order among those in $S$ normal in $S\langle a\rangle$. It is self-centralizing in $S$, since otherwise $C_S(W)/W$ would contain a subgroup of order two central in the acting $2$-group modulo $W$, supplying a larger one. The fixed subgroup of $a$ in $W$ has order two by parity and (3). Write $W$ additively. If noncyclic, the map $w\mapsto w+w^a$ on $W[2]$ has kernel of order two and image in the fixed subgroup of order two. Hence $W[2]$ is a four and the image contains the fixed involution $z$. If $2W\ne0$ it also contains $z$ by parity. Take $2w=z$, adjusting $w$ by $W[2]$ to give $w+w^a=z$. This forces $w^a=w$, impossible. Thus $W$ is a four and $S$ embeds modulo it in $\operatorname{Aut}(W)$, giving a four or a dihedral group of order eight.

If $W$ is cyclic, $S/W$ embeds in $\operatorname{Aut}(W)$ so $a$ acts trivially on $S/W$. Writing $s^a=s c$ for $c\in W$ in multiplicative notation, the value of $c$ modulo $\{w^{-1}w^a:w\in W\}$ distinguishes the cosets of $W$. Indeed adjust representatives to make the differences equal and take their quotient, fixed by $a$ and hence in $W$. The index of that difference group in $W$ is two. Thus $[S:W]=2$, and for an involution $s$ outside $W$, which exists by rank, the difference $c$ generates $W$. Since $sc$ is an involution, $s$ inverts $W$. Again $S$ is dihedral. This finishes the contradiction in every case of (3).

## 4. Interchange and the last pair argument

Two commuting member involutions from different pairs are already impossible, since either involution normalizes the other member by §2 and then §3 applies. An involution $x\in A$ cannot interchange a different pair $K,L$ either. For every involution $a\in K$,
$$
                  x x^a=a^x a
$$
is a nonidentity involution since $a^x\in L$ and $a\in K$. Thus $x,x^a$ commute and must belong to the same pair. Hence $a$ preserves the pair $A,B$, and by §3 would have to interchange it. This cannot hold for all three involutions of a four in $K$.

Every member involution now fixes exactly its own unordered pair. We give the rest of the argument to specify the dependence on the kernels. Products $w=x y$ of involutions from the two members of a pair will be called full products. Their two entries are unique: any two expressions differ coordinatewise by a central element of odd order from the intersection of the members, trivial by squaring. Such a product cannot be a member involution, since it fixes the given pair and belongs to neither member. Any member involution fixing a pair belongs to one of its two members.

If member involutions $a\in A,b\in K$ at different pairs have product of order $2d$, the involution $w=(ab)^d$ fixes both pairs. The elements $aw,bw$ are member involutions by dihedral conjugation. They belong to the respective pairs. Thus $w$ is a full product in each, with entries $a$ and $b$ respectively: two commuting involutions from one member alone would give a member involution fixing both pairs. Choose a different involution $c\in A$ commuting with $a$, using a central involution in a Sylow subgroup containing $a$, and another involution there by rank if $a$ itself is central there. Then $c$ commutes with $w$ and $cw$ is full whereas $bw$ is a member involution. Hence $c,b$ are not conjugate in $C_G(w)$ and $cb$ has even order. Its midpoint involution $v$ is again full in both pairs, with entries $c$ and $b$. It commutes with $w$, so $v w$ belongs to $L$ by the shared entry $b$. It is a nonidentity involution by the different entries $c,a$, yet fixes $A,B$, a contradiction. This proves odd products across different pairs.

No full product can be full at two pairs. Otherwise take the same $c,b$ and conjugate them in $C_G(w)$ using their odd product. If a member involution $b$ at another pair centralizes $w=xy$, the odd product $x b$ then gives that $w b$ is a member involution by conjugation in $C_G(w)$. Since it commutes with $b$ it is at that other pair. This would make $w$ either a member involution or full there, impossible. Thus $C_G(w)$ preserves the pair of $w$, by considering its action on the factor involution $x$.

In fact $w$ fixes only its own pair. If it fixes a different pair it cannot preserve one member, by parity on involutions there. If it interchanges the members $K,L$ then $\{kk^w:k\in K\}$ is a perfect group in $C_G(w)$ since $K$ is perfect and commutes with $L$. Hence this group preserves each of $A,B$ individually. For an involution $b\in K$, the full product $bb^w$ at the second pair preserves $A$ and so centralizes a member involution there, already impossible.

Finally take a full product $w$ and a member involution $b$ at another pair. Their product has even order by nonconjugacy. Its midpoint involution $v$ fixes both pairs by the centralizer conclusions. At least one of $bv,wv$ is conjugate to $b$ by the dihedral calculation. If $bv$ is a member involution then it belongs at the pair of $b$ and $v=b(bv)$ is a member involution or full product there. If $wv$ is a member involution then it belongs at the pair of $w$. Since it commutes with $w$, multiplication by the entry of $w$ in its own member again gives that $v$ is a member involution or full product at that pair. To check the multiplication, the other entry commutes with the entire member so this entry commutes with $wv$. Both alternatives contradict the two fixed pairs of $v$.

## 5. The odd classical application

In the ranges of [FixedGeneration](FixedGeneration.md) the simple group $S$ contains a quaternion eight. In the linear and unitary cases use a determinant-one group on a nondegenerate coordinate pair (a hyperbolic pair for the unitary case), with a spare coordinate ensuring projective faithfulness. For symplectic groups use one hyperbolic pair. On the orthogonal groups use the two-index operation and its opposite on two hyperbolic pairs, acting naturally and contragrediently with a remaining coordinate fixed. Each gives an actual $\operatorname{SL}_2(q)$, with quaternion eight by [FourAxes §1](FourAxes.md) or a subgroup of its generalized quaternion Sylow group. Thus neither $S$ nor any central extension can have a dihedral Sylow group, since subgroups and quotients of dihedral $2$-groups are cyclic or dihedral.

A central extension $M$ with nontrivial $2$-group center also has a noncentral involution by the quaternion calculation **Q** in [Noncentral §1](../../B5/Noncentral.md). Explicitly, for lifts $r,s$ of the standard quaternion pair one has $r^s=r^{-1}c$ and $s^2=r^2d$ with $c,d$ central. Thus $r^4=c^2$ and $r^2c^{-1}$ is a noncentral involution. Together with a central involution this gives a four. If $M$ is centerless use [II.1](../../Embedding/01-reduction.tex) for the four in a nonabelian simple group.

It follows that at a single active maximum with such a quotient, **no** four in $C_i$ normalizes another conjugate. Under $r_2(C_i)\ge2$, [Four §6](../standard/Four.md) and [Separation](Separation.md) leave precisely its no-four crossing with trivial action on the opposite quasisimple quotient, to which [Cross](../lifting/Cross.md) applies under its stated hypotheses. This conclusion is separate from recognition at centralizer rank one.

All uses of odd order, Sylow theory, coprime fixed points and displacements use Part I. The order of each group here is bounded by the ambient order $n$, member and pair lists by $n$, subgroup searches by $2^n$ masks and transfer powers and normalizer chains by $n$. The quotient matrix coordinates and field sizes have the bounds of FixedGeneration and FourAxes.
