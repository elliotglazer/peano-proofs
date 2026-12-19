# Two continuations at the binary incidence

We prove the missing binary case of (265) in [MS-eight-pairs](MS-eight-pairs.md). In the notation there, for **every** active pair $b,a$ we have
$$
                    X_b\le\widehat R_a=R_a X_a .                   \tag{268}
$$
This proves HZV for the distance-eight argument. In particular it allows one to generate $\widehat R_a$ by $X_a$ and the active neighbors even if all nonzero scalars are one.

## 1. A fixed vertex and two continuations

Use the path of [MS-linear-mirrors §§3–4](MS-linear-mirrors.md) of length nine in steps, with
$$
                  a=3,\quad b=4,\quad c=5,\quad
                           e=6,\quad f=7,\quad g=8 .
$$
Letters denote vertices here. We keep $0,\ldots,b$ fixed and allow the rest of the path to vary. At $b$ the group $X_0$ acts on $U_b$ by a full root with fixed plane $P_b^-$ and a displacement line $L$. This follows from the action of $T_b^-$ in (258) and the critical-pair commutator calculation. More explicitly its projected order is $q$ since $X_0\cap Q_b$ is the fixed group of $X_b$ on $X_0$ and $X_b$ acts in the additive radical at $0$. Each nontrivial projection of this radical has the same fixed plane. In the opposite action nonidentity elements therefore have the common displacement line determined by the order $q$ and $F$-linearity of the commutator space.

Choose $P_b^+$ to be a plane avoiding $L$. Every such plane is moved by $X_0$, hence available by (246) for the reversed window. In particular we can realize two choices with distinct intersection lines
$$
                          P_b^-\cap P_b^+.                         \tag{269}
$$
Indeed the intersections range over all the lines of $P_b^-$ other than $L$. Extend each choice by (246) to length nine with (248). We use (261) throughout. All neighboring pairs on these paths are active by (233), so
$$
                      P_i^+=H_{i+1}=P_{i+2}^-                     \tag{270}
$$
whenever the subscripts occur.

In each continuation $X_g$ acts on $U_b$ with fixed plane $P_b^+$ and displacement line
$$
                [X_b,X_g]=P_e^-\cap P_e^+\not\le P_b^-.             \tag{271}
$$
The equality follows from the two endpoint displacement bounds, (270), and distinctness of the planes at $e$ by (248). The line $P_b^-\cap P_b^+$ is $[X_2,X_e]$ by the same argument at $b$. As $X_2$ moves $P_e^+$ by (248), this last line is not contained in $P_e^+$. This proves the noncontainment in (271), which is movement in the reverse direction.

## 2. The subgroup $B_a$ modulo the fixed points of $L_a$

We first show, for any $q$,
$$
             B_a\le Q_e,\qquad B_a\le X_a Q_f,\qquad
             B_a\le U_a D_a,\qquad B_a\cap D_a\le Q_f .            \tag{272}
$$
By (250) and (251),
$$
         |W_a:W_a\cap Q_e|=q,\qquad
            [W_a\cap Q_e,X_f]\le X_a .
$$
On $W_a/X_a$, a sum of fixed vectors and one dual column by (252), the fixed index of $X_f$ is exactly $q$ because it acts through a full root. Thus $W_a\cap Q_e$ is exactly the preimage of that fixed space. This proves the first inclusion as $B_a/X_a$ is fixed.

For $v\in B_a$, $[v,X_f]\le X_a$ since $M_a=L_aQ_a$ and (259) holds. Also $v\in Q_e\le T_f^-$, so
$$
              [v,X_f]\le P_f^-\cap X_a=P_c^+\cap X_a
                           \le P_c^+\cap P_c^- .
$$
Indeed $X_1$ centralizes $X_a$ and has fixed plane $P_c^-$ on $U_c$. The two planes are distinct by (248). Their intersection is the line $[X_a,X_f]$ by criticality and (270). The image of $v$ at $f$ belongs to the subgroup of the additive radical with this displacement bound. That subgroup has order $q$ and is filled by $X_a$, proving $v\in X_a Q_f$.

Choose $u\in X_a$ such that $v'=vu^{-1}$ lies in $Q_f\cap B_a$. Then $v'$ centralizes $X_f$. Its displacements by $L_a$ lie in $U_a$ by projection onto $Z_a$ and perfection, whereas its displacements by $Q_a$ lie in $Z_a$ by (259). Thus the first displacements define a cocycle on $\mathrm{SL}(U_a)$, vanishing on the image of $X_f$. In detail, $L_a\cap Q_a$ acts trivially on $v'$ by the two containments and $U_a\cap Z_a=1$. Writing an element of $X_f$ as a product from $L_aQ_a$, the two displacement components must vanish separately. Since this image contains a transvection, [MS-linear-edge §1](MS-linear-edge.md) shows that the cocycle is a coboundary. Therefore $v'$ lies in $U_aD_a$. So does $v$ because $Z_a\le D_a$.

Finally for $d\in B_a\cap D_a$, $[d,X_f]\le Z_a$ since $d$ centralizes $L_a$ and (259) applies. The second inclusion in (272) gives $[d,X_f]\le [X_a,X_f]\le U_a$. This forces $[d,X_f]=1$, hence $d\in Q_f$ as $d\in T_f^-$.

## 3. A relative centralizer

Only $q=2$ remains by (265). Suppose $X_b\not\le\widehat R_a$. Fix $x\in X_b$ and write
$$
                  x=w d u,\qquad
                  w\in R_a,\quad d\in D_a\cap B_a,\quad u\in U_a .
$$
This uses the decomposition after (265) and (272). By that decomposition $[d,Q_a]\le H_a$, and hence $[d,M_a]\le H_a$. In particular
$$
                       [d,Q_b]\le H_a=P_b^-
$$
since $Q_b\le T_{ab}\le M_a$. Also $d\in Q_b$ by distance. Define the subgroup
$$
                Y=\{y\in Q_b:[y,Q_b]\le U_b\} .
$$
This is the preimage of the center of $Q_b/U_b$, normal in $M_b$, and contains $d$. For each of the continuations chosen above, $d\in Q_f$ by (272). Hence
$$
                   [d,X_g]\le Y\cap P_g^-=Y\cap P_e^+ .            \tag{273}
$$
Here the first condition uses $X_g\le M_b$ and the second $d\in T_g^-$. We claim $Y\cap P_e^+\le P_e^-$.

Assume $v\in Y\cap P_e^+$ is outside $P_e^-$. Its image in $W_c/B_c$ is nonzero by (264) at $e,c$, since $U_e\cap K_{ce}=P_e^-$. This image lies on the dual line annihilating $P_c^+$. The image of $Q_b$ at $c$ is the full additive radical with plane $P_c^-$ by (261), so its fixed line on the dual annihilates $P_c^-$. These planes are distinct by (248). Thus $[v,Q_b]$ has a nonzero image in $W_c/B_c$.

On the other hand
$$
                       [v,Q_b]\le X_b\cap \widehat R_c .
$$
The first inclusion uses $v\in Y$ and the second uses $v\in X_e\le W_c$ and $Q_b\le M_c$, with (259). By the mirror at $b$, our assumption implies $X_b\not\le\widehat R_c$. Since $K_{bc}\le X_c$ and $|X_b:K_{bc}|=2$, this forces $X_b\cap\widehat R_c=K_{bc}\le B_c$. This contradicts the nonzero image and proves the claim. The index two here is precisely the exceptional binary step.

## 4. The two lines

It follows from (271) and (273) that $[d,X_g]\le U_b$. Consequently $X_g$ normalizes $[d,Q_b]$, since $X_g\le M_b$ normalizes $Q_b$ and changes $d$ by elements centralizing $Q_b$. By (271) any $X_g$-invariant subgroup contained in $P_b^-$ must lie in $P_b^+$. Indeed a vector outside $P_b^+$ gives a nonzero displacement on the line of (271), whose intersection with $P_b^-$ is zero. Thus
$$
                         [d,Q_b]\le P_b^-\cap P_b^+ .
$$
The two available lines in (269) intersect trivially. The element $d$ is unchanged between the two tests, and (272) applies to the fixed group $B_a\cap D_a$ for **each** continuation. Therefore $d$ centralizes $Q_b$. As $d\in Q_b$ has square one, $d\in X_b\cap B_a=K_{ab}$ by (264). This yields $x\in\widehat R_a$ for every $x\in X_b$, contradicting the assumption.

This proves (268) for the displayed ordered pair. By incidence transitivity and uniqueness of the active group at a fixed incidence from [MS-eight-pairs §2](MS-eight-pairs.md), it holds for every active pair. In particular (255) gives
$$
                  \widehat R_a=\langle X_b^{M_a}\rangle
                             \quad\text{for each active }b,a .      \tag{274}
$$
For this last equality use also $X_a\le\langle X_b^{M_a}\rangle$ from the common central group of the incidence.

## 5. Source comparison and checks

The target HZV is in [S45IV](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/MS93/S45IV.lean). In the pinned source the argument splits between the nonbinary case and S45Q2a. The comparison used the following files.

| File | Git blob |
| --- | --- |
| S45T | cd7d530fb9adc3c211e808dd36463ef6f5168675 |
| S45A | 6596968a51dcb894675ec132f4f50cebce3cc697 |
| S45RG | c07a4aae192458e7ee324ed1b06903ca715cf7cc |
| S45GQ | 78991bfc6912a1e09cb9006f5a7445552a68d291 |
| S45JA | d092b3a58f3e3a206cae309cc23eb925e4c3962e |
| S45JK | 2102abda1e334ae2bc8d685b4139ae6da284020a |
| S45J | 6e97b77357c502a3b40cfcdd89c14c4525e24139 |
| S45IV | 4728dff41dc2409ad9f53c32e8c9df6c5fc45d27 |

* The short windows are sufficient because the full-root and fixed-index bounds (250)–(251) were proved together. In (272) the first needed instance has $i=2$ in (250). A path of length nine in steps provides both $i=2$ and $i=3$.
* The direction of the mirror in §3 is material. The mirror fixes $b$ while transporting $a$ to $c$ or conversely. It fixes the subgroup $X_b$ setwise. No transposition of $X_b$ and $X_a$ in $M_b$ is asserted.
* In §4 the movement in (248) points from the lower to the higher index. The reverse movement used there is derived in (271) from two different displacement lines. Neither choice of continuation changes $b$, the incidence towards $a$, or the group being tested.
* The cocycle test only uses vanishing at one transvection after varying the representative by a member of $X_a$. A blanket assertion that all binary natural cocycles split would be unnecessary.
* All the new searches are for subspaces of a three-dimensional space, finite group representatives and two paths of length nine. No arithmetic test beyond these bounded constructions is needed.

Local SHA-256 inputs follow.

```
MS-eight-pairs.md CC0AA9C3E46FD7ABBD96DF9CEC8C9491F5CF6AEAAE86A8953AD550AE927F778F
MS-linear-eight.md 2BEBFAD185CBBE6F30FEDFA296926A033752B8A975074719029F7630B866491C
MS-linear-mirrors.md 23F8E5B4DFF5676C257E71CDB29C0851861385834C5C72BE59E3546D46DB4210
MS-linear-edge.md 054F43180E6156B27854FB83A5D7668FE5EE9B8A8100FA0B17BD89F43E084648
```
