# The center and Frattini image in the long linear alternative

Use [MS-eight-residual](MS-eight-residual.md), including (285) and (289). In the notation there, put
$$
              F_0=V\cap Z,\qquad X_0=V\cap X=U\times F_0.
$$
Indeed $U=[X,L]\le V$. Also $H=[R,Q]\le R\cap Z\le F_0$ by normality of $R$. The index $|F_0:H|$ is left open in this note.

## 1. Centralizers

We first record
$$
                [V,C]\le UH,\qquad
                 Z(V)=X_0,\qquad C_V(L)=F_0 .                      \tag{290}
$$
The three-subgroups identity gives $[V,C]\le A$, using $[C,L]\le A$, $[C,Q]\le C$ and $[A,Q]=H$. Work modulo $X$. The commutator with a given $c\in C$ now defines an $L$-map
$$
                 V/(V\cap J)\longrightarrow A/X .
$$
Indeed $[J,C]=1$, $[A,Q]\le X$, and conjugation by $L$ changes $c$ by members of $A$. There is no such nonzero map from two natural columns to a dual one. As in §2 of MS-eight-residual, an invariant bilinear pairing of two natural columns is zero by elementary additions. Thus $[V,C]\le X$. For fixed $c$, the projection to $Z/H$ is an invariant homomorphism on $V$ for the same reason, since $[A,V]\le H$. It vanishes by $[V,L]=V$, proving the first assertion.

As $R\le V$ and $X$ is central in $Q$, the center of $V$ lies in $I=C_Q(A)$ and hence in $V\cap J$ by (285). It centralizes $J=(V\cap J)X$, so lies in $J\cap C=A$. The commutator with $V$ separates every nonzero class in $A/X$ by (275), since $Q=VI$ and $I$ centralizes $A$. Hence $Z(V)\le X$. The reverse inclusion of $X_0$ is immediate. Finally $C_V(L)\le X$ because $Q/I$, $J/A$ and $A/X$ have no fixed vectors and $V\cap I\le J$. This proves (290).

## 2. Frattini upper bound

Since $[J,Q]\le X$ is elementary abelian and central in $Q$, conjugation by a square or commutator from $Q$ acts trivially on $J$. Thus $\Phi(V)\le C$ by the finite Frattini formula. By (275), $\Phi(V)\le I$ and hence $\Phi(V)\le J$ by (285). Therefore
$$
                 UH\le V'\le\Phi(V)\le A .                         \tag{291}
$$
For the first inclusion, $U=[J,J]$ from §1 of MS-eight-residual, and $J=(V\cap J)X$. Also $H=[R,Q]=[R,V]$ since $Q=VI$ and $I$ centralizes $R$.

## 3. A displacement from distance three

We show
$$
                             V'\not\le X .                          \tag{292}
$$
Use the length-nine path with $a=3,b=4,c=5$. A critical pair $0,4$ acts at $b$ by a full root. By (248), $X_0$ moves $P_b^{bc}$. The subgroup $X_6$ projects onto the line annihilating $P_b^{bc}$ on the dual column it generates in $J_b/A_b$, by (283)–(284) at $b$. To see the applicability with $b$ as the central vertex, note that $4,5,6,7,8$ is a straight critical path and $6,5,4,3,2$ is another. The first steps are active, and the incident planes at $5$ differ by (248). The proof of (284) only needs these windows, using $2,3,4,5,6$ in the test of nontriviality. By (289) the group $J_b$ does not depend on the chosen active neighbor.

Consequently there exist $z\in X_6$, $y\in X_0$ such that
$$
                          [z,y]\notin A_b .
$$
Both elements belong to $Q=Q_3$ by distance. We must compare this with a commutator inside $V$.

For either $s=1$ or $s=5$, let $t$ be the vertex between $a$ and $s$. We have $A_t\le J$, so $C$ centralizes $X_t$ and $X_s\le A_t$. Hence $C\le Q_t$ and then $C\le Q_s$ by taking centralizers inside the corresponding incidence groups. It follows that
$$
                     [A_s,C]\le H_s\le X_t\le A .
$$
In particular for $w=z$ or $w=y$ this gives $[w,C]\le A$, since $X_6\le A_5$ and $X_0\le A_1$. Write $w=v_w c_w$ with $v_w\in V$, $c_w\in C$ by (285). Now (290) gives $[c_w,C]\le A$. This last commutator is fixed pointwise by $L$. Indeed $[C,L]\le A$ and $A\le Z(C)$, since $A\le J\cap C$. It follows that $[c_w,C]\le X$ since $A/X$ is a nontrivial simple module. Modulo $X$, therefore, $[z,y]$ equals $[v_z,v_y]$ by (290). As $X\le A_b$, this proves (292).

## 4. The exact remaining central question

By (291)–(292) and simplicity,
$$
            V' X=\Phi(V)X=A,\qquad
            C_V(\Phi(V))=V\cap I=V\cap J .                         \tag{293}
$$
In particular $R=[A,L]\le V'$, because $[R,L]=R$ by perfection and $[X,L]=U\le R$. Also $V\cap A=\Phi(V)X_0$. The natural and dual layers now have the exact descriptions
$$
 \begin{split}
             [Z(V),L]&=U,\qquad Z(V)=U\times F_0,\\
               (V\cap A)/X_0&\simeq U^\vee,\\
              C_V(\Phi(V))/(V\cap A)&\simeq (U^\vee)^{\oplus2},\\
                V/C_V(\Phi(V))&\simeq U^{\oplus2}.
 \end{split}                                                       \tag{294}
$$
In the third line we used $J=(V\cap J)X$. If $F_0=H$, then (291) and (293) give
$$
                       \Phi(V)=V'=V\cap A=R ,
$$
and (294), (290) and $|H|=q^2$ give all the layer and center assertions of MS93Case13 in the original coordinates. The assertion QjInfo for $Z(V)$ then follows by the plane radical argument in [MS-linear-finish](MS-linear-finish.md) using (258). The extra fixed factor of the center does not change the fixed index on $U$.

The remaining condition is **exactly** $V\cap Z=H$. It cannot be removed by quotienting by a fixed central subgroup without an additional argument, since the conclusion is about the actual centralizer in $V$. The fixed central ambiguity does not affect the preceding upper bound, noncentrality in (292), or the identifications in (294).

## 5. Comparison and checks

The target and corresponding auxiliary arguments are in the pinned [MS93 directory](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/MS93). Compared files include the following.

| File | Git blob |
| --- | --- |
| SkConcl | e6693ca16d6f6ae6b06664de2b0bf87f637b2b0e |
| S45C14 | 363b05aae4013ca8073288b98bf1ae863f2ff9ba |
| S45B12 | 9c457298da81637b6ed4b01435c3be4932352317 |
| S45Phi4 | c4ff896e89c5677223a63be7ffdb736d64db0b9d |
| S45RB | 0f163c494cc7634fc494ae06f87b70546aa4b265 |
| S45RC | 291be75496b489e486bfceb32b86b2b068ee6a1b |
| S45RD | 05aee603695f47e82d86c401273e6afaf903a847 |
| S45RE | 8c64631cc395cdaf6a569b841c64665f526010df |

* The first part of (290) proves its first containment in two stages. In the second stage the error from $[C,L]$ is only known to give a commutator in $H$. Thus the argument must project to $Z/H$ rather than $Z$.
* The top images of $z$ and $y$ in §3 are not assumed to be lifted in $V$ at the chosen endpoints. The correction by $C$ is explicit. This shortens the comparison with S45RE and avoids an assumption about splitting of a fixed central layer.
* Here $0,6$ are six steps apart, not a critical pair. Their commutator is detected by action on a middle quotient at $4$. All vertices used are on the nine-step path or the short path choices used to prove (284).
* No conclusion about $F_0/H$ is used to justify (290)–(294). The order of $H$ and the absence of any further fixed layer are separate issues. The finite Frattini formula is the ordinary maximal-subgroup calculation in Volume I, Chapter 2.

Local inputs by SHA-256 follow.

```
MS-eight-layers.md 6826EB1928D774F42A6576D337BDB01ACDD224096CB51A12B6401D1B6B62C3FC
MS-eight-residual.md E92FF272D9EA616E98D8B58C93356E7E458608ED6082AAA88FC98871BF601D79
MS-eight-pairs.md CC0AA9C3E46FD7ABBD96DF9CEC8C9491F5CF6AEAAE86A8953AD550AE927F778F
MS-eight-binary.md F28A864664296B9C265F516754CD2A808E689E35606BB64761BBDC294026760D
MS-linear-eight.md 2BEBFAD185CBBE6F30FEDFA296926A033752B8A975074719029F7630B866491C
MS-linear-mirrors.md 23F8E5B4DFF5676C257E71CDB29C0851861385834C5C72BE59E3546D46DB4210
MS-linear-finish.md 1501D8C23317A97E7A40A48AD49783E62B030EE4CE71144A64AD50149E8F15A0
```
