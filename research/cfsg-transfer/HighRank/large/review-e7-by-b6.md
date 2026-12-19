# Independent read of the width-28 quotient, 2026-12-18

I read the three notes below after the width-28 point count, including the power of two and parity checks. No unresolved implication found in these steps under their local inputs. This review concerns the group $\Gamma_x$ on its 56-space. It does not identify the ambient simple group or independently prove the integral carrier theorem.

## 1. Versions

SHA-256 of the three notes in the order used:

```
Cayley.md B2778CB5497781DFB73316C3A8CDC9FD5BF4D62893D35BAEB99B3B7D880424C6
CubicOrbit.md EAD1B34FD3D207B6546FAE372EC8E4865B8AF8171E41E02B9B6A012E4E8CBFB4
Freudenthal.md F90662CE50D463254D4FFEDEA735F02AE86959AF61D3CE97B590F69FBF549321
Width28Point.md 98CF54FCA6F2F7185E4231395BC062614E81F2D2BEC916F28010EBFEA4BDF1C5
```

## 2. Cubic and its stabilizer

* By SharedCentralizer's $(m,k,w)=(12,16,28)$ row the full kernel on $W$ is $N$. Centralizing all point additions fixes their common center $v$ and every parameter in the ten-space, leaving an addition at $v$. Once removed, centralizing $K$ in the extraspecial $N$ gives precisely $K$ since the quotient of $K$ by $\langle t\rangle$ is maximal isotropic of dimension 16. I get $|H_t|=2^{33+10-27}|\Omega(J)|$. The simple group premise used later is the explicit width-28 clause of Socle.
* The complementary pairing switches parities on the five remaining bits. With the sixth bit held absent on the kernel of deletion, the two parity summands of $Z$ are paired, and no change of sign or field is needed. In (2) the change of section in $J$ changes the first coordinate by $\langle u,l(p)\rangle$ and retains the spin displacement. In (3) the mixed terms vanish on each monomial input since two distinct one-bit changes are at distance two, while complementary pairing after one more change needs distance four.
* The reduction of a function of $p$ of degree two on $Q=1$ uses a complete pair **outside** the two freely varied pairs. The cubic reduction on $Q=0$ uses two complete pairs outside the position under test. There are enough pairs in both applications. The first coefficient correction is linear in the spin input and vanishes on basis spinors by Width28Point. For singular $p$ the $t$-plane can be split off by adding $t$ to the remaining vectors, so the rank-eight spin block exhausts the remaining rank. Consequently $C_r\xi\in\operatorname{im}C_p$ at every $r\perp p$. Multiplying by a commuting invertible $C_r$ gives $C_p\xi=0$, and (3) now kills the residual value on this fiber.
* At $p\ne0$ singular, clearing the spin coordinate leaves ranks $8+2$ or $8+10$ as $x=0$ or 1. At $p=0,\xi\ne0$ the bound $2(10-\dim L_\xi)$ forces a pure spinor. The contraction count is therefore at most $1+4590+527\cdot256=139503$, matching the conjugacy count. For the stabilizer kernel, substitution of $X(p)=C_c C_p X(c)$ at a polar pair $p,q\perp c$ gives $C_c X(c)=0$. This establishes the upper bound before assuming any extra matrix elements.
* In matching the 45 triples I obtain the complementary 3-set for the insertion-minus-deletion root and the original 3-set for a spin-pair lift to $t$. Reflected triples are distinct since the difference of two members of a triple has squared length four. Thus the cancellation is a formal polynomial identity, strong enough to differentiate even though binary polynomials in general cannot be differentiated as functions. This was essential to the next note.

## 3. Orbit counts and rank-three residue

The two ranks above ten give contraction ranks $16+2$ and $16+10$. The numbers with $x=1$ at ranks one and three are respectively
$$
         2296+527\cdot120=65536,\qquad
         496\cdot32896+527\cdot120\cdot256=32505856 .
$$
Subtracting from $2^{26}$ gives $34537472$ at rank two. The reverse evaluations are $65536$, $272\cdot256=69632$ and $2296+255\cdot120+272\cdot136=69888$. Distinctness recovers all three ranks at the reverse chart without transposing an arbitrary cubic structure by assumption.

The tangent ten-space has exactly 527 nonzero class residues by Movement (4) and the orthogonal quotient. The 527 and 496 counts there rule out rank two in this space. A putative rank-three lift $z$ gives an invariant $P$ without coordinate vectors. The three eight-spaces in the stabilizer test are distinguishable by their dimensions fixed by the two families of plane shears, respectively $(4,4),(1,4),(4,1)$. The direct sum is already semisimple on the tested subgroup, so no claim of semisimplicity for arbitrary modular restrictions is needed. In the remaining three-space the permutations of the triple force $t+j$ if $P\ne0$. The interchange of $j,k$ is obtained by **reversing their pair and reversing one additional pair at the same time**. Exchanging two hyperbolic pairs as blocks would not yield the required transposition. I sent this optional wording clarification to the author. The product of the two stated symmetries changes $j$ by $r$ and preserves the dual functional since it fixes $j+k$. This contradicts the three-space restriction. The implication $P=0\Rightarrow X_v=X_z$ uses only the incident case of Lift (1), before its all-linear hypothesis could intervene.

I get the three coefficients of $r$ as $8431,118544,-126976$, of sum $-1$. In the empty rank-three case the upper margin at $a=31$ is $2^{28}-279007-31\cdot8431\cdot1024=522785$, less than the next step. In the full rank-three case $16\cdot8431\cdot1024-2^{27}-279007=3636769>0$. Dividing the incidence relation by $\gcd(139503,2079)=21$ gives modulus 99. The congruences for the point count are $25+74a$ and $28+25d$ respectively, hence $a=1$ in the first range and none in the second. These checks use the displayed integers alone.

## 4. Reverse chart and root list

Tensor (2) with opposite complementary singular spaces gives a map $c$ with the polarization of the formal gradient. Its linear discrepancy is killed by the stabilizer of a weight vector, first on $t$, then on the spin space using invertibility at a norm-one parameter, then on the ten-space by the even isometries. Opposites supplies disjointness before any ambient recognition. Rank-one $t$ gives $u+t$ by the first chart, hence also $t$ by the second point additions. The rank-one count and the three reverse evaluations above now give the second cubic, including its lower-degree values. There is no assumption that the two independently chosen lists coincide.

A triple has one completion for each pair, so the indicated gradient at its sum is the corresponding triple sum in the dual. This gives a move between the two endpoints. Point additions fill all four orbits and the generated subgroup contains all point groups, hence is normal and equals the given simple quotient. The path $v,e_k,d_i,u$ uses the triple relation for its middle edge. Each nontrivial suborbit contains an adjacent pair, which suffices for primitivity.

Finally $r_{P_6^-}$ pairs by $-1$ with the last chain difference, by zero with the old extra node since $\tfrac12-\tfrac12=0$, and by zero with the other differences. I obtain 72 old and 54 added roots. The pairings of $r_b$ with $m_c$ for $c\ne b$ are zero or $-1$ according to the old pair test, and $(r_b,m_b)=1$. Hence the arrows from $-\omega$ and $-m_b$ and the arrows from each triple give exactly (1) at the individual coordinate parameters. Only the carrier and arrow statements of E7Closure §1 enter this comparison. Its width-16 recognition does not enter.

Additional SHA-256 values for the interfaces consulted:

```
Shared.md CCC716C8B3C2BDEDD37A114A0BFF827866002E4D23887F385ACECE072417711E
SharedCentralizer.md A9AB43DCC31B88A4F5B0E0CCFBC5BC9C05B6625C1584D23B89FF4054DEF7BA0B
Lift.md 834FE00E82209B792C4664D2EF86C51452CE163EAABFC1D57E8B6A602CCDB6B0
E6Matrices.md 45D19EB51C94DCCE3BF2CCB1C3FC66ED9B6A347D754F53004F2D3D1E03538316
E7Closure.md F256DFAC89D405B4AC0445648EE0EE53A7384368ADE7D86622DF925C71E7F456
Tensor.md D1235ADEF861C13082F1A0695BF2B76F9968B3E88B56B2CBBA7EFE51DFDCD272
TenOrbit.md 97B1869835E96628FED80F0FA7BC9EAE7B3F99F6BFDB69DA76A34BF14791EE58
Movement.md 4F44B5E8CA85D0508CE4B52EF98A51BE3AEA64B3188B2A48388674F28CFD5B91
Socle.md B8ADD02F12C845A1A3C67353DB7ABFE19532AC3180656E17C133F76410CB43A3
Opposites.md 20D3A13D8146C4742283C7C11F1AABD79500E000F069178D387352A88DBD8D2A
Clifford.md DD554594AAECAC03798982A117AE5343AD077E5287055F8080BD1DB89CF17B8E
```

## 5. Addendum on CubicFusion

Subsequent independent read on the same date, CubicFusion.md SHA-256 DA8D9E03DBF8E56439D7B9778E6C51BD57BA5E15221A4251FD8961E1C1ABDA2C. The involution calculations and connectivity deduction pass under the stated Sylow, core and triangular-cell inputs.

* Maximizing the length in the group's conjugacy class puts every positive simple image either at the same simple root or on the negative side. For a distinct positive image the two crossings really increase length, since the inverse label equals the label and reflecting a positive root distinct from the selected simple root preserves positivity. Outside the fixed subsystem each negative image has a negative coefficient outside that subsystem by invertibility on the quotient of the root space. The collection of the triangular tail therefore works. Moving any remaining subsystem tail to its opposite forces an additive positive increase of length. This argument uses the trivial torus and the exact Weyl representatives.
* Minimizing within a Weyl conjugacy class reverses the two crossings. A descent gives a reversed root, and the stabilizer of the highest root is recovered by degree-zero descent. In the seven orthogonal axes, a half-coordinate weight has one entry from each pair with an odd number of difference axes, because those correspond exactly to pairs with one selected index. Together with the three lines through the first axis these are the seven lines. Each line has eight sign patterns and contributes either zero or four to the rank.
* In the first module test a single selected negative sign produces exactly the all-positive output in the difference, and the three independent all-positive outputs from different lines are pairwise adjacent. Their span is pure by the tangent criterion. In the second test the nine ordered pairs of first two factors form a connected graph under changing both, including when two entries were equal. Constant singleton fibers would contradict the existence of a nonzero solution in the second factor at fixed first and third. In the third test the seven-line blocking set contains a line by the complement count. The opposite decomposition uses the **nonzero** fiber classification and the fact that its rank-one base vector is itself pure before invoking adjacency.
* The lifted fixed spaces in the two mixed products can each lose one dimension. The resulting codimension-two allowance is strictly smaller than the pure three-space and is sufficient. At full rank the sign functional on the entire fixed space really is the norm, since every vector is now a difference. The singular kernels both have dimension 27 and agree by inclusion. The residual hyperbolic plane has one nonsingular line, forcing equality of the full fixed spaces. The pointwise-stabilizer test then excludes a distinct involution with that kernel.
* In the final component argument once all intersections of distinct component stabilizers have odd order, an involution in one stabilizer has its entire centralizer there. Indeed any element taking the component to another would place the involution in both stabilizers. This confirms the even-product obstruction used to reach the nonclass singular lifts.
