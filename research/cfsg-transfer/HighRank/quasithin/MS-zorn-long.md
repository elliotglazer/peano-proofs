# From three possible offenders to one at an incidence

**Claim.** For PUHyp with simple quotient $\mathrm{PSU}_3(3)$ the critical distance is two. Hence the original, possibly nonminimal triple satisfies MS93Case10 by (415).

Use (411)–(413) of [MS-zorn-offenders](MS-zorn-offenders.md). Suppose $d=2n$ with $n\ge2$, counting one step between $M$-vertices across an incidence. Write $W_i=U_i/F_i$ for the binary six-space, where $F_i=C_{U_i}(L_i)$, and
$$
                Y_a=\langle X_i:i=a\text{ or one step from }a\rangle .
$$
Thus $Y_a$ is the group denoted by $W_a$ in [MS-unique-offender](MS-unique-offender.md). For a critical pair put $S_a=\pi_a X_b$ and $R_{ab}=[X_a,X_b]$. We do not assume $S_a$ is determined by the first incidence.

## 1. Rotation on a smaller subspace

For an incidence $\rho$ at $a$ put
$$
               A_{a\rho}=\{u\in U_a:[u,T_\rho]\le F_a\}.
$$
Its image in $W_a$ is nonzero by the 2-group fixed-space test and is proper since $T_\rho/Q_a$ contains an offender by transport of a critical path. Thus $A_{a\rho}$ is $T_\rho$-stable and not normal in $M_a$. By (413),
$$
                        F_a\le A_{a\rho}\le R_{ab}                 \tag{416}
$$
for **every** critical pair through $\rho$ at $a$. This replaces the premature assertion of uniqueness of $S_a$.

The rotation (328) holds unchanged, since its proof in MS-unique-offender §2 uses only that the centralizer of the projected group at the last end lies in that group, given by (411), and nonnormality of the subgroups specified there. As consequences,
$$
      n=2,\qquad M_i\text{ normalizes } A_{a\rho},\qquad
                    [L_i,A_{a\rho}]=1                            \tag{417}
$$
whenever $i$ is the first neighbor on a critical path from $a$ through $\rho$.

Here are details of the replacement in that proof. For a critical path $a,i,\dots,b$, write $b^-$ for the penultimate vertex. The product $X_a X_i$ is not normal in $M_i$, by transporting the first incidence to the next one on the path. Suppose $A_{a\rho}$ is not normal in $M_i$. Use a member $k$ of the incidence group taking $i$ to $a$. In (328) put $\delta=ka$ and use the subgroup $\ {}^k A_{a\rho}$ for its second nonnormality test. Then $gka,b^-$ are critical by that rotation and $X_b$ fails to normalize $\ {}^{gk} A_{a\rho}$. But the path from $gka$ begins with the transported incidence $gk\rho$, so (416) puts that transported subgroup in $X_{b^-}\le Q_b$, a contradiction. This proves normalization. Its centralizer in $M_i$ contains $Q_a X_b$ since $A_{a\rho}\le X_a\cap X_b$. This product is in $T_\rho$, of order greater than $|Q_a|=|Q_i|$ by criticality. Thus the centralizer is normal in $M_i$ and contains a 2-element projecting nontrivially at $i$. Its normal closure contains $L_i$ as in (322), proving centralization.

As in MS-unique-offender §3, applying (328) successively $n-1$ times, with a permitted adjacent choice and $A_{a\rho}$ at each current initial incidence, gives a critical path ending in $a,i$. Reversal shows that $X_a X_i$ is also not normal in $M_a$. We may therefore use the specified first neighbor as the adjacent choice in a rotation. If $n\ge3$ rotate at $a$ moving $i$ to $x=gi$, using $A_{a\rho}$ for the second test. This gives a critical path $x,a,\dots,b^-$ and $X_b$ does not normalize $\ {}^g A_{a\rho}$. Rotate once more at $x$, moving $a$ by $h\in M_x$. The new first vertex $ha$ is critical with the second predecessor $b^{--}$ of $b$, starting through $hg\rho$. Hence
$$
             {}^{hg} A_{a\rho}\le X_{b^{--}}\le Q_b .
$$
The left side equals $\ {}^g A_{a\rho}$ by the normalization already proved, a contradiction. Thus $n=2$. In particular if $a,i,b$ is critical, (328) with specified adjacent vertex $i$ supplies a critical path $i,a,c$ by reversal after a shift. This is needed in both orientations below.

## 2. A preliminary index of at most 32

Fix a critical path $a,i,b$. Write $Y=Y_a$, $Q=Q_a$, $X=X_a$ and $M=M_a$. Then $Y\le Q$ by (326). The group $Y\cap Q_i$ centralizes $X_a$ and belongs to the incidence group towards $b$. By (411) its projection at $b$ centralizes $\pi_b X_a$ and hence lies in that projected group. Thus
$$
                    [Y\cap Q_i,X_b]\le [X_a,X_b]\le X .
$$
The group $Y$ lies in the incidence group at $a,i$. Each generator $X_j$ of $Y$ either projects trivially at $i$ or is critical with $i$ and projects to an offender of (411). All the projections lie in the same 2-subgroup at $i$, hence in a common Sylow group there. By the order-32 calculation in (411),
$$
                  |Y/X:C_{Y/X}(X_b)|\le |Y:Y\cap Q_i|\le32 .
                                                                    \tag{418}
$$
This uses precisely the join of the possible offenders, without any uniqueness assumption.

Use a series of $M$-invariant subgroups from $X$ to $Y$ through $[Y,Q]X$, with successive factors minimal for this invariance. All are elementary abelian and centralized by $Q$, by the characteristic center killed by two and the nonzero fixed space of a normal 2-group. More explicitly each minimal normal section is a 2-group, so its subgroup of central elements killed by two gives the whole section. The $Q$-fixed vectors form a nonzero $M$-invariant subgroup. Thus the factors are simple binary modules of $P=M/Q=Z$.

Every factor with nontrivial $L_a$ action costs at least three in the logarithm of the fixed index in (418). Indeed the actual $X_b$ projects onto $S_a$ there, and on the six-space this bound is (411). On any other nontrivial factor an inner involution of $S_a$ already has rank at least six by (408), or by scalar extension to that list. Fixed indices multiply as lower bounds by projecting fixed subgroups. Thus at most one such factor occurs.

There is one in $Y/[Y,Q]X$. To see this, put $J=J_\rho$, generated by the $X$-groups at the chosen incidence $\rho$ through $a,i$. It is elementary abelian by distance, contains $X$, and is normalized by $T_\rho$. Its $L_a$-conjugates generate $Y$, as in (329). If the upper section had no such factor, $L_a$ would act trivially on it by perfection. Indeed this section is elementary abelian since $Y'\le[Y,Q]$ and $Y$ is generated by involutions. We would have $Y=J[Y,Q]$. But $J$ is normal in $Q$, and the equality $Y/J=[Y/J,Q/J]$ in the 2-group $Q/J$ forces $Y=J$ by the lower central series. This is impossible since $Y'\ne1$, by transporting a critical pair with its middle vertex at $a$.

It follows that $L_a$ acts trivially on $[Y,Q]X/X$. For this possibly nonabelian quotient use that automorphisms trivial on every factor of the given normal series form a 2-group. This follows by induction on its length: after restricting to the penultimate subgroup, the kernel fixes that subgroup pointwise and the quotient elementwise, and its errors on each element lie in the fixed subgroup. Evaluation of all these errors embeds it in a direct power of that 2-group. Therefore perfection suffices here too.

Now $[J,Q]X\le J$ is normalized by $T_\rho$ and also by $L_a$, since its image modulo $X$ is fixed. It is normal in $M$ and so contains all $[Y,Q]$. The latter is therefore centralized by $J$ and hence by all $Y$, by normality and generation. The three-subgroups identity gives
$$
                         [[Y,Q],Y]=[Y',Q]=1.                      \tag{419}
$$

## 3. Getting the actual offender at the incidence

Apply (419) at $i$. We have $R_{ab}\le Y_i'\le Q_i$ and $Q_i$ centralizes $R_{ab}$. Thus $R_{ab}\le X_i$ since it is elementary abelian. By (413) its projection in $W_a$ equals $C_{W_a}(S_a)$. The pointwise stabilizer test (411) at $a$ now gives
$$
                     \pi_a Q_i=S_a
$$
since $X_b\le Q_i$ supplies the reverse inclusion. The group $T_\rho$ normalizes $Q_i$, hence normalizes $S_a$ in the quotient at $a$ and normalizes $R_{ab}=[X_a,S_a]$.

In fact $T_\rho$ acts trivially on $R_{ab}/F_a$. Otherwise there is a $y\in[R_{ab},T_\rho]$ outside $F_a$ which is fixed modulo $F_a$, by taking a nonzero fixed vector of the image of this commutator in $R_{ab}/F_a$. Now $y\in A_{a\rho}$, so $L_i$ centralizes it by (417). But $y\in[X_i,M_i]\le U_i$ by (413), giving $y\in F_i$. The reverse critical path $i,a,c$ from §1 gives $[F_i,L_a]=1$ by (416)–(417). Hence $y\in U_a\cap C(L_a)=F_a$, impossible. Applying (411) once again gives
$$
                        T_\rho/Q_a=S_a,\qquad |S_a|=8.           \tag{420}
$$
In particular for this first incidence the projected offender is now unique, even as the first neighbor varies.

## 4. The sharp paired index

We can finally apply all hypotheses of MS-unique-offender §1. The first is (420), the second is (411), and the third holds since the projection of $R_{ab}$ on $W_a$ is a proper nonzero subspace. By (329) the elementary group $Y_a'$ is central in $Y_a$ and fixed by $L_a$. Choose a nonzero invariant functional on it and let $B$ be the nonsingular paired quotient of $Y_a$ as in (327). Then $[B,L_a]\ne0$ and
$$
                 d_B(X_b)\le\log_2|Y_a:Y_a\cap Q_i|\le3 .         \tag{421}
$$
On an $M_a$-composition series the same rank test as in §2 gives exactly one nontrivial factor for $L_a$, the six-space. Thus equality holds throughout (421).

We spell out the use of the sharp-index argument of [MS-six-long §§2–4](MS-six-long.md). The common fixed subspace $C_B(X_b)$ is precisely the image of $Y_a\cap Q_i$, with the kernel of $Y_a\to B$ contained in that subgroup. Its perpendicular $[B,X_b]$ has dimension three and is $Q_a$-stable since $Q_a\le T_\rho$ normalizes $Q_i$. On the unique active layer the displacement by $X_b$ has dimension three by (411). The displacements of the upper term of this layer therefore fill $[B,X_b]$ and project isomorphically onto the displacement on the layer. Thus $Q_a$ centralizes $[B,X_b]$ and all its $M_a$-translates. Their span contains $H=[B,L_a]$ by normal generation. Now $H$ has just one nontrivial simple $L_a$-factor, and $[H,L_a]=H$. Its fixed kernel has quotient the six-space. The action on $H$ factors through $P$ by the centralization just proved. Thus (410) applies.

If $H$ were the seven-space, (411) would give $\dim[H,X_b]=4$ although $\dim[B,X_b]=3$. Therefore $H$ is the six-space, with
$$
                         B=H\perp C_B(L_a)
$$
since its perpendicular is the fixed subspace and $H$ has no fixed vectors. Each $X_b$ as above fixes the second summand pointwise since the first already supplies all of its displacement. For the projection $\psi:Y_a\to H$ the index equality gives $\ker\psi\le Q_i$ at every $i$ which is the middle vertex on a critical path out of $a$.

Choose two neighboring vertices $i,j$ of $a$ for which the chosen functional on $Y_a'$ is nonzero on $[X_i,X_j]$, possible by centrality and generation. Then $i,a,j$ is critical. Rotation gives a critical path out of $a$ with middle $i$. Hence $\ker\psi$ centralizes $D=\langle X_i^{M_a}\rangle$ by the preceding kernel statement on all translates. Also $\psi(X_i)\ne0$, since otherwise $X_i$ is orthogonal under the functional to $[Y_a,L_a]$ and commutes with $J_\rho$, which together generate $Y_a$. Thus $D$ maps onto $H$ by simplicity. Therefore $[Y_a,D]=D'$ and the full commutator on $D$ descends to an $L_a$-equivariant alternating map from $H\times H$ into the fixed group $Y_a'$. Its image spans at most a line by absolute simplicity of the six-space and uniqueness of its invariant pairing. This contradicts $[X_j,X_i]\le [Y_a,D]$ of order at least eight by (413). The claim follows.

## 5. Source comparisons and bounds

The early argument using $A_{a\rho}$ and the centrality test in §3 are related to the corresponding steps in the [pinned MS93 files](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/MS93). The preliminary bound (418) uses 32 in place of first obtaining 8. The sharp index 8 is obtained only after (420). The final paired-quotient argument avoids an independent hypothesis on stabilizer displacements on an arbitrary six-space.

| File | Git blob |
| --- | --- |
| S38G2Ms23 | 3b6fa2d16a18d13292095df469b803673b26477f |
| S38G2Step | 050a7d7e843ed5dc013d39a3a0416d6c0864e4ab |
| S38G2Rigid | 0abe470429adc58c45444a6ceaac2eeb2367409f |
| S38G2End | 932d669e92733a026d2823a1a60b0e822b190644 |
| S38G2Main | 5045343a972ec0a10385bfb353a434bfa0d55915 |

* The first rotations in (417) require containment (416) rather than a prescribed value of the whole commutator. The rotation itself does use the full projected centralizer test. It is the later pointwise stabilizer test that upgrades the result to (420).
* The two uses of $Q$-centrality are separate. Equation (419) is on a subgroup of the actual 2-group and gives $R_{ab}\le X_i$. The equality in (421) is used to obtain centrality on a moving **quotient** of a paired space.
* A group acting trivially on the layers of the possibly nonabelian $[Y,Q]X/X$ has been treated by a subgroup induction in §2. All these inductions have length at most the logarithm to base two of the original 2-group order. Path operations are the bounded shifts of (328). The matrix inputs are recorded in MS-zorn and MS-zorn-offenders.

Local SHA-256 inputs follow.


```
MS-zorn.md 75187229634B46D117E8486316F9510B6F48461BCBD5200798A7AFF01529912D
MS-zorn-factors.md A80D0C4EEBD209840D7843E0FCA9DFFB1C468604182AC071830B62C3B0F4BE60
MS-zorn-offenders.md 23598501E106B57125065309C34D11E62EE4FA3B0AF5A18EC40427E74EB830A5
MS-unique-offender.md B29B806084261967C97DB300FE6C2F26929215C1F272F759701D85FC935CB190
MS-six-long.md 5C4F43EC39F3BC77D372CF86CDB4A26D9DA09D867F0BD78035562F49A95E8D68
MS-offenders.md A6DF3EA16BD090A77A380F4BB58B1F33DFB935B19B1550323872A379929F7BB6
```
