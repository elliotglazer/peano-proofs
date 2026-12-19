# The fixed center for the long linear case with $q>2$

Continue [MS-eight-frattini](MS-eight-frattini.md), writing $F_0=V\cap Z$, $H=[R,Q]$, $A=R X$, $I=C_Q(A)$ and $J=J_a(b)$ for an active pair $a,b$. We prove
$$
                       F_0=H \quad\text{if }q>2 .                  \tag{295}
$$
Thus the distance-eight branch gives MS93Case13 at every nonbinary field in its scope.

## 1. Fixed functionals

For $q>2$ a binary cocycle on $\mathrm{SL}_3(F)$ with values in the natural or dual column is a coboundary. To see this, translate the origin of the associated affine action so that the odd-order diagonal torus fixes it, by averaging its orbit. Every elementary transvection $1+t e_{ij}$ commutes with the diagonal having entries $s,s,s^{-2}$ in positions $i,j,k$ for $s\ne0,1$. This diagonal fixes only the zero vector in either module. The transvection must therefore fix the new origin. The elementary matrices generate the group.

Consequently for a binary module $D$ with a fixed submodule $D_0$, if $D/D_0$ has a filtration by natural and dual columns, every functional on $D_0$ extends to an invariant functional on $D$. Extend across one column at a time. The failure of an arbitrary functional extension to be invariant is a cocycle with values in the dual of that column, so can be removed by the preceding argument. If $[D,\mathrm{SL}_3(F)]=D$ then this forces $D_0=0$.

Apply this to $R/UH$. It is binary and $\mathrm{SL}(U)$ acts because $[R,Q]=H$. The fixed kernel $(R\cap X)/UH$ has quotient $A/X=U^\vee$. As $[R,L]=R$, we obtain, at every vertex,
$$
                            R\cap X=UH .                           \tag{296}
$$

## 2. A subgroup fixed by the incidence normalizer

Consider
$$
                          D=[A_b,Q_a]H_a\le X_a .
$$
The inclusion follows from (280). We have $D\le R_b$ since $Q_a\le T_{ab}$ and
$$
             [A_b,T_{ab}]\le R_b [X_b,T_{ab}]
                             =R_b P_b^{ba}=R_b ,
$$
using $P_b^{ba}\le U_b\le R_b$ and $H_a=P_b^{ba}$. Moreover $D$ projects onto $X_a/K_{ab}$. Indeed on $A_b/X_b$ the image of $Q_a$ is the full additive radical in dual action, with displacement exactly the image of $X_a$ by (264). The intersection $X_a\cap X_b$ equals $K_{ab}$.

The group $D$ is invariant under $N_{M_a}(T_{ab})$. On $J/A$ the image of $A_b$ is the full fixed space of $T_{ab}$ by the calculation of (286). Thus the normalizer preserves $A_b A$. Since $[A,Q_a]=H_a$ and all these commutators are central in $Q_a$, we have $D=[A_b A,Q_a]$, proving the asserted invariance.

The image of the normalizer on $U_a$ is the plane stabilizer. On $U_a/P_a^{ab}$ it gives all nonzero scalars. Hence $D$ contains $U_a$. Indeed the displacements of $D$ by this normalizer lie in $D\cap U_a$ and cover the quotient line, by choosing a scalar different from one. A vector outside the plane generates the whole plane by displacements under the additive radical, giving all of $U_a$.

We now have $U_aH_a\le D\le X_a\cap R_b$. Separate the component in $Z_a\cap Z_b$ by
$$
                   X_a=U_a\oplus H_a\oplus (Z_a\cap Z_b),
$$
which follows from (262). Since $R_b\cap X_b=U_bH_b$ by (296), this last summand has zero intersection with $R_b$. In fact $H_b=P_a^{ab}$ and $P_a^{ab}\cap Z_a=1$. Thus $D=U_aH_a$. Taking conjugates at $a$ gives
$$
                               [J,Q]\le UH .                        \tag{297}
$$

## 3. The last fixed layer

By (291) we have $V'\le A$. Its image modulo $R$ comes from an invariant bilinear pairing
$$
           (V/(V\cap J))\times (V/(V\cap J))\longrightarrow A/R
$$
by (297), since $A/R$ is fixed. The two arguments are each a sum of two natural columns by (275), (285). As in the proof of (287) no such nonzero pairing exists. Therefore $V'\le R$, so $V'=R$ by (293). Also $V/R$ is abelian, and its squares lie in the fixed group $A/R$ by (291). This gives a homomorphism fixed by $L$, necessarily zero by $[V,L]=V$. Thus $\Phi(V)=R$. Finally $[V,Q]\le R$ by $Q=VC$ and (290).

It follows that $V/R$ is a binary $\mathrm{SL}(U)$-module. Its submodule $(V\cap A)/R$ is fixed, and the remaining successive quotients are the two dual columns and the two natural columns of (294). The fixed-functional argument of §1 shows that $(V\cap A)/R=1$. Therefore $V\cap X=R\cap X=UH$, proving (295).

## 4. Source and tests

By (290), (291) and (293)–(295), the center is $U\times H$, the fixed subgroup is $H$ of order $q^2$, and $\Phi(V)=R$ has the required dual quotient over the center. The other two layers are (294) and QjInfo follows from (258) as in [MS-linear-finish §5](MS-linear-finish.md). These are the assertions of [MS93Case13](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/MS93/SkConcl.lean). Compared files in that pinned directory include

| File | Git blob |
| --- | --- |
| SkConcl | e6693ca16d6f6ae6b06664de2b0bf87f637b2b0e |
| Burnside/C134BigProof | 60ee54708dfa0b41dee0dc33769ae9118788b206 |
| Burnside/C1bMain | 73624222413ccbc93a4f2288671b2bf32d1f0da6 |
| Burnside/RigMain | 5b349bb148963377b3140b21542f0008b819d0ab |
| S45RF | ce165e2d65a47f0a76b70bf595e3fba07dadbd17 |

* The argument in §1 applies at $q=4$ even though the particular diagonal centralizing a transvection can itself be central. Its fixed vectors still vanish. The field condition also enters §2 separately, to ensure nontrivial displacements on the quotient line.
* In §2 the incidence normalizer preserves $A_b A$ by a calculation **modulo $A$**. We do not need it to normalize the chosen subgroup $A_b$ itself.
* Before using fixed functionals on $V/R$ it is necessary to eliminate the squares and the action of $Q$. Both are proved in §3. The elementary-addition pairing test applies to binary maps, with no prior scalar linearity.
* The arguments are finite torus averages, finite-module extensions, and subgroup operations already available in the preceding notes. This proof excludes no binary example and is used only when $q>2$.

Local SHA-256 inputs follow.

```
MS-eight-frattini.md 70B9BDF451DD5134AD9A77C04324EE5E535FFECC5C5A3F4154D53A3993BC4E89
MS-eight-residual.md E92FF272D9EA616E98D8B58C93356E7E458608ED6082AAA88FC98871BF601D79
MS-eight-layers.md 6826EB1928D774F42A6576D337BDB01ACDD224096CB51A12B6401D1B6B62C3FC
MS-eight-pairs.md CC0AA9C3E46FD7ABBD96DF9CEC8C9491F5CF6AEAAE86A8953AD550AE927F778F
MS-linear-eight.md 2BEBFAD185CBBE6F30FEDFA296926A033752B8A975074719029F7630B866491C
MS-linear-finish.md 1501D8C23317A97E7A40A48AD49783E62B030EE4CE71144A64AD50149E8F15A0
```
