# The first vertex and the full centralizer

In [A four and the two small indices](section.tex), the bound for fixed recognition can be obtained even **before** proving that the first vertex is the full centralizer. Here are the order and kernel arguments. All source names below are in `Quasithin/EmptyFaithful` at `a41915e0ff87cecea74bdae2913db9b498a39c90`. The fixed amalgam facts and ordinary recognition implications are those of [Models M2–M5](Models.md).

## Common Sylow and the two quotients

Write $Z=\langle z\rangle=\Omega_1 Z(T)$, $C=C_G(z)$, $L=Y\vee T$, $P=O_2(H)$ and $Q=O_2(C)$. Use `S1422Setting` 42–81, 139–161 and [S1422Elim 16–57](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/EmptyFaithful/S1422Elim.lean#L16-L57). The same $T$ is Sylow in $H,L,C$ and $H\le C$. The quotient $L/O_2(L)$ has order six. Thus
$$
 |P||H/P|_2=|T|=2|O_2(L)|,\qquad
 Z\le Q\le P,\qquad [C:H]\ \text{odd}.
$$
Indeed $Q\le T\le H$ and $H$ normalizes $Q$. In the Tits row the right side is $2^{11}$ and $|P|=2^9$, excluding the dihedral quotient of order ten. Since the full twisted row gives $Sz(2)$ directly, both quotients $H/P$ are $Sz(2)$ of order twenty (`S1422Sz` 186–239). In the other four rows both quotients are $S_3$ (`S1422Basic` 153–161), so the first radicals have the second radicals' orders $32,16,32,64$. In the last row distinguish the additional epimorphism to the dihedral group of order twelve, with kernel of order $32$, from reduction by $P$ of order $64$. Both give $|H|=384$ (`S1421F112` 18–38, `S1422LocAutM12` 167–176).

Characteristic two at $C$ already bounds $|C|\le |Q|\cdot |Q|!\le1024\cdot1024!$ by conjugation on $Q$. This suffices for the simple ambient bound of [Models §1](Models.md) with no recognition circularity. For the sharper table bounds we verify $H=C$ below. The fixed pair data in [S1422LocFinal 12–22](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/EmptyFaithful/S1422LocFinal.lean#L12-L22) are used on the actual vertex maps and their common edge.

To recover the fixed inputs of [Models M5](Models.md), it suffices to use the following elementary observation. An odd-order automorphism of a two-group fixing every factor of an invariant series pointwise fixes the group. Inductively, each displacement in the preceding subgroup is fixed, hence killed by an odd power. Thus $C_C(Q/Z)\le Q$, since this normal subgroup has no nonidentity odd-order element by characteristic two. In particular $[P,P]\le Z$ implies $P=Q$ (`S1422LocBasic` 225–253).

## The two twisted rows

Use [S1422LocTitsDefs 11–32](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/EmptyFaithful/S1422LocTitsDefs.lean#L11-L32). Put $E=C_P(P/Z)$ and $F=C_P(E)$. Then $E$ is elementary and $E\le Q$ by the preceding kernel argument. The alternatives at lines 20–22 for the $H$-invariant subgroup $Q$ identify $E$ with either $C_Q(Q/Z)$ or the set of elements of $Q$ squaring to one. Thus $C$ normalizes $E$.

Put $D=C_Q(E)$. An odd-order element of $C$ fixing $E$ pointwise acts trivially on $D/E$ since $E\le D\le F$ and $[F:E]\le2$. It acts trivially on $Q/D$ by commutation against $E$ into $Z$. Thus it centralizes $Q$ and is trivial. The same holds if it fixes just $E/Z$ pointwise, since it fixes $Z$. The kernel on $E/Z$ is therefore contained in $Q$, and contains $P$ by definition of $E$. Hence $Q=P$.

Now commutation pairs $E/Z$ and $P/F$ perfectly into $Z$, by lines 13–19. In particular these are dual binary four-spaces and the action of $C$ on $P/F$ has kernel $P$. In the fifteen nonzero vectors, the cosets admitting an involutory lift form a nonempty $C$-invariant set transitive under $H$. Its size divides twenty and is a multiple of five by the fixed-point-free five-element at lines 23–26. This set or its complement has size five and spans the space, since the order of two modulo five is four. Thus $C/P$ embeds in $S_5$. The odd index $[C:H]$ divides six. Index three would give $A_5$, impossible as $H/P$ has an element of order four. This proves $C=H$ and gives a short specialization of `S1422LocTits` 264–489.

## The four rows of index three

For $P=C_4*Q_8$ we have $P'=Z$, so $Q=P$. Its center has order four, its central quotient order four. Automorphisms fixing both pointwise have at most four choices, since lifts of two generators can change only by central elements of square one. Thus $|\mathrm{Aut}(P)|\le4\cdot2\cdot6$ and $|C|\le4\cdot48=192$. Now $|H|=96$ and $[C:H]$ is odd (`S1422LocG22p` 60–115).

For the $G_2(2)$ and $M_{12}$ rows take $U=P\simeq Q_8*Q_8$ from `S1422LocG2M12` 11–24, so $U=Q$ as $P'=Z$. In the automorphism row use [S1422LocAutDefs 53–66](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/EmptyFaithful/S1422LocAutDefs.lean#L53-L66). Here $Z(P)=Z$ and $F=Z_2(P)\le Q$ has order eight. If $Q=F$, acting on the four $Z$-cosets has kernel contained in $Q$, giving $|C|\le8\cdot24<384$. If $|Q|=16$ and all involutions lie in $F$, use the four $Z$-cosets in $Q-F$. They are invariant as a set, since $F$ consists exactly of the elements squaring to one. Their union generates $Q$, so the kernel is again contained in $Q$. This gives $|C|\le16\cdot24=384=|H|$. The remaining possibility gives $U=\Omega_1(P)\le Q$, where $\Omega_1$ denotes the subgroup generated by involutions. Then $U=\Omega_1(Q)\simeq Q_8*Q_8$ and $[Q:U]\le2$.

In all cases reaching $U$, it is $C$-invariant. There is an elementary eight $E\le U$ normalized by $L$ and containing the marked four $V$, using $V\le P$ and the fixed pair data above. Then $N_G(E)\le M$ by uniqueness over $L$. Any odd-order element of $N_C(E)$ fixes the flag $Z<V<E$, hence fixes $E$ pointwise. Since $Z=Z(U)$ and $E/Z$ is maximal isotropic for the commutator form, $C_U(E)=E$ and the pairing forces trivial action on $U/E$. It therefore centralizes $Q$ and is trivial. Thus $N_C(E)=T$. There are at most six elementary eights in $U$. Each contains $Z$, and its image in the two quaternion central quotients is the graph of an isomorphism of two fours, since a nonidentity element on either axis has lifts of order four. Consequently $3[C:H]=[C:T]\le6$ and oddness gives $C=H$ (`S1422LocOdd` 287–332).

## The two field-four centralizers

In [Local §2](Local.md), `SzSurvLocDefs` 15–24 and `SzSurvLocQ2` 98–109 give $Q=O_2(K_1)\simeq Q_8*D_8$ and $S=T$. Here $C/Q$ acts faithfully on the five singular lines of $Q/Z$ by [S1421QA17Embed 79–128](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/EmptyFaithful/S1421QA17Embed.lean#L79-L128). In the $A_5$ alternative $T\le K_1$, so $[C:K_1]$ is odd and divides two since $K_1/Q$ has order sixty. Thus $C=K_1$ has order $1920$.

In the $S_5$ alternative put $X=K_1\vee T$. Initially the quotient of order $120$ is $X/O_2(X)$. Since $Q\le O_2(X)$,
$$
  3840\le |X|\le |C|\le 32\cdot120.
$$
Thus $X=C$, $O_2(X)=Q$ and the perfect normal $K_1$ maps onto $A_5$ (`S1421QA17Surv11` 17–124). Hence $[T:T\cap K_1]=2$. The given vertex containing $X$ still has Sylow $T$. Its image contains a Sylow of $\mathrm{Aut}(J_2)$, so the image of $T$ is Sylow there by equality of two-parts. This is the marked input for the outer-involution exclusion (`SzSurvLocJ2` 79–153). The exceptional centralizer has order $3840$ without any need to identify the whole vertex with $C$.
