# Passing to the perfect residual at distance eight

Use [MS-eight-layers](MS-eight-layers.md) and fix an ordered active pair $a,b$. For this note put
$$
  Q=Q_a,\quad L=L_a,\quad M=M_a,\quad V=[Q,L],\quad U=U_a,\quad
  X=X_a,\quad Z=Z_a,\quad R=R_a,\quad H=H_a,
$$
$$
  A=R X,\qquad I=C_Q(A),\qquad J=J_a(b),\qquad C=C_Q(J).
$$
Thus (275) and (276) give $Q/I=U^{\oplus2}$, $J/A=(U^\vee)^{\oplus2}$, $A/X=U^\vee$, and $[J,Q]\le X$. The equality signs denoting modules use the given projection at $a$. We prove
$$
  I=JC,\quad J\cap C=A,\quad [C,L]\le A,\qquad
      V\cap I\le J,\quad Q=VC,\quad J=(V\cap J)X .                 \tag{285}
$$
The proof controls a possible extension by fixed vectors at $q=2$ using lifts of transvection fixed spaces.

## 1. Alternating maps

The commutator gives an additive map on $I$,
$$
              i\longmapsto f_i,\qquad
                   f_i:J/A\longrightarrow X,\quad yA\mapsto[i,y].
$$
Indeed $[J,Q]\le X\le Z(Q)$ and $[I,A]=1$. Its kernel is $C$ since $A\le J$. We claim
$$
      f_i:J/A\longrightarrow U,\qquad
      f_i(\lambda,0), f_i(0,\lambda)\in\ker\lambda
                                 \quad(\lambda\in U^\vee).        \tag{286}
$$
For $i\in I$ one has $i\in Q_b$ since $i\in T_{ab}$ centralizes $X_b\le A$. Thus $[i,A_b]\le H_b=P_a^{ab}$. The image of $A_b$ in $J/A$ is the full fixed space of the additive radical at this plane. Indeed it has order $q^2$ by (277), is fixed since $[A_b,T_{ab}]\le X_b X_a$, and on two dual columns the fixed space has this order. It consists of all pairs from the annihilator line of $P_a^{ab}$. Apply this argument at each transport of $b$ about $a$ to obtain (286).

A binary linear map $f:U^\vee\to U$ with $\lambda(f(\lambda))=0$ for all $\lambda$ is $F$-linear and alternating in the sense of the pairing on $U^\vee$. In fact polarizing gives $\mu(f(\lambda))=\lambda(f(\mu))$. Replacing $\lambda$ by $t\lambda$ and varying $\mu$ proves scalar linearity. The space of these maps has dimension three over $F$, by choosing the three entries strictly above the diagonal in an alternating matrix. Thus $|I:C|\le q^6$.

We have $[J,J]=U$. The inclusion is (286), and the commutator is nonzero by the critical pair $1,5$ in §4 of MS-eight-layers, whose two $X$-groups belong to $J$. Normality under $M$ and irreducibility give equality. Furthermore $J/A$ is a direct sum of the two simple modules $Y/A$ and $Y'/A$ from (284) and its second branch. Each of $Y,Y'$ is abelian, by (281) and $[A,J]=1$. Hence the cross commutator is nonzero. It has zero radical in each variable on the quotient by $A$, since each radical is an invariant subspace of the respective simple module. A vector in the joint radical must have its two components in these two radicals separately. Thus $J\cap C=A$. The image of $J$ under (286) already has order $q^6$, proving $I=JC$.

## 2. The fixed part of $I$

Take the path with $a=3,b=4,c=5$ used in the layer proof. Set $J_c=J_c(b)$. Since $C\le I\le Q_b$ and $X_c\le A_b\le J$, we have $C\le C_{T_{bc}}(X_c)=Q_c$. Also $J_c\le T_{ab}$ by (278) applied in reverse. Therefore
$$
                 [C,J_c]\le C\cap X_c\le C\cap J=A .
$$
Here $[J_c,Q_c]\le X_c$ by (280), and $C$ is normal in $M$. The group $J_c$ projects onto the full additive radical at $a$ by (278), so normal closure gives $[C,L]\le A$. In particular $[I,L]\le J$.

We have $[V,I]\le J$ by the three-subgroups identity, since $[I,L,Q]$ and $[I,Q,L]$ lie in $J$. Work temporarily modulo $J$, using bars for images. Then $[\bar V,\bar I]=1$, and $\bar V\cap\bar I$ is fixed by $L$. Since $Q/I$ is elementary abelian, the commutator on $\bar V$ is a bilinear map on $V/(V\cap I)\simeq U^{\oplus2}$ to this fixed central subgroup. It is zero. In fact there is no invariant bilinear pairing of two copies of $U$ with values in a trivial group. For $x,y\in U$, choose $z$ outside their span. A determinant-one addition sending $z$ to $z+x$ and fixing $x,y$ forces the pairing on $x,y$ to vanish. Apply this to each pair of summands. Thus $\bar V$ is abelian. Its squares are then an invariant homomorphic image in $\bar I$ and vanish by $[V,L]=V$. For this last equality use perfection and the three-subgroups argument on $Q,L,L$, with $V$ and $[V,L]$ both normal in $M$. As $Q=VI$ by (275), we have
$$
         [V,Q]\le J,\qquad \bar V\ \text{is a binary }M/Q
             \text{-module with fixed kernel over }U^{\oplus2}.     \tag{287}
$$

## 3. Two-dimensional images in the outer quotient

We show that every vector in the fixed space of $\pi_a T_{ab}$ on $Q/I$ lifts to a fixed vector of the same group on $\bar V$. Put $P=P_a^{ab}$. For the two choices of $c$ after $b$ in (269), put
$$
              \ell=H_a\cap H_c=P_b^{ba}\cap P_b^{bc}.
$$
This is an actual line in $U_b$. The two subgroups $\ell$ have order $q$ and meet trivially. By (266), $[A_c,A]\le\ell$. In the coordinates of (275), let $S_\ell\le S$ be the maps on the first coordinate line with image in $\ell$. They form an $F$-subspace by precomposition. Since every nonzero member of $S$ is injective, $|S_\ell|\le q$ by evaluation at one nonzero argument. For the injectivity use the identification of this line with $X_b/K_{ab}$ in (264). Each restriction is the displacement on $X_b$ by an element of $T_{ab}$, whose nontrivial action on $U_b$ has fixed plane $P_b^{ba}$.

The image of $A_c$ in $Q/I$ is contained in the triples of maps from $S_\ell$ vanishing in the first coordinate. Indeed $A_c$ centralizes $X_b$ as $X_b\le A_c$, and the first coordinate line comes from $X_b$. We prove that this image has order $q^2$, so it is the full such subgroup, which can be written $P\otimes_F S_\ell$. The key equality is
$$
                           A_c\cap I=X_b X_c .                     \tag{288}
$$
The inclusion from right to left follows by $X_b\le A$ and $X_c\le A_b\le J$. We can work modulo $X_b X_c$. The quotient $A_c/X_b X_c$ is the space of covectors on $P_c^{cb}=H_b$, by restricting the dual coordinates of $A_c/X_c$ and using (264). Take a nonzero such covector $\lambda$.

We detail the rotations showing that a representative of $\lambda$ cannot centralize $A$. Start with a straight critical path $a,b,c,d,e$ supplied by the chosen continuation. Write $L_0=[X_a,X_e]\le P_a^{ab}=H_b$. In the plane $H_b$ choose a line $L_1$ in the $U_a$ coordinates, distinct from $L_0$, on which $\lambda$ is not identically zero. This is possible even at two. The kernel of $\lambda$ has order $q$, so at most one line of order $q$ is contained in it, regardless of whether the two fields on $H_b$ agree. By (246) choose a preceding vertex $t$ by rotation at $a$, so $P_a^{at}\cap P_a^{ab}=L_1$. Such a plane can be obtained by adjoining a vector outside $P_a^{ab}$ and is moved by $X_e$ since it avoids $L_0$. Extend backwards once more by (246), obtaining $s,t,a,b,c$ straight and critical. Thus $[X_s,X_c]=L_1$ by (270) and the plane intersection at $a$.

Now choose a plane of $U_c$ whose annihilator has representative restricting to $\lambda$ on $H_b$. It is moved by $X_s$, since it does not contain $L_1$. Apply (246) at $c$ to obtain $t,a,b,c,d'$ straight and critical with precisely this plane towards $d'$. By (264) the image of $X_{d'}$ in $A_c/X_b X_c$ contains $\lambda$. Its elements representing that nonzero covector are outside $K_{cd'}$ and cannot centralize $X_t$ by criticality. But $X_t\le A$. This proves (288) because $X_b X_c$ centralizes $A$.

By (277) at $c,b$, (288) gives image order $q^2$, as claimed. In particular both $S_\ell$ are lines over $F$ and their sum is $S$ since their intersection is zero. The two images of $A_c$ therefore span $P\otimes_F S$, exactly the fixed space of $\pi_a T_{ab}$ on $Q/I$.

## 4. Lifting fixed vectors and removing the kernel

For $y\in A_c$ write $y=v i$ with $v\in V$, $i\in I$. For $l\in L\cap T_{ab}$ write $l=v' u$ where $v'\in V$ and $u\in Q_b$. Indeed $T_{ab}=Q Q_b$ by (261), $Q=VI$ and $I\le Q_b$. Then $[y,l]\le J$ since $[Q,V]\le J$ by (287) and $[A_c,Q_b]\le X_b\le J$ by (280). As $[I,L]\le J$, we have $[v,l]\le J$. Thus every vector in the two images of §3 has a lift to $\bar V$ fixed by the full radical, since $L\cap T_{ab}$ maps onto it. The same holds for their span.

For clarity, consider an extension of binary $\mathrm{SL}(U)$-modules
$$
                0\longrightarrow D\longrightarrow B
                    \longrightarrow U^{\oplus2}\longrightarrow0
$$
with $D$ fixed. Suppose the fixed vectors of one transvection $t$ on the quotient all lift to $t$-fixed vectors. Then every binary functional on $D$ extends to an invariant functional on $B$. Indeed extend it arbitrarily to $\chi\in B^\vee$. The cocycle $g\mapsto g\chi-\chi$ takes values in $(U^\vee)^{\oplus2}$. At $t$ its value annihilates the full fixed space on the quotient by the lifting assumption. This annihilator equals the image of $t-1$ on the dual by elementary rank duality. Adjusting $\chi$ by a quotient functional makes the cocycle vanish at $t$. The cocycle calculation of [MS-linear-edge §1](MS-linear-edge.md), after inverse transpose and in each coordinate, makes it a coboundary. One further adjustment gives the invariant extension.

Apply this to $B=\bar V$, $D=\bar V\cap\bar I$. Any nonidentity member of the additive radical is a transvection with the same fixed space on $U^{\oplus2}$ as the entire radical. Hence the hypothesis has just been verified. Perfection gives $[V,L]=V$ and thus no nonzero invariant functional, forcing $D=0$. We conclude $V\cap I\le J$.

Finally the module $J/A$ is entirely displaced by $L$ by (276), and $A=R X$ with $R\le V$. Hence $J=(V\cap J)X$. As $X\le C$, $Q=VI=VJC=VC$, proving (285). This also proves
$$
       J=(V\cap I) X\quad\text{and}\quad C=C_Q(J)
              \text{ are independent of the active }b .             \tag{289}
$$
Indeed $J\le I$ and both $V$ and $I$ were defined at $a$ alone.

## 5. Review and dependencies

This is an alternative to computing a top group by generating several orbits at depth three. The comparison concerns the conclusions about the middle, centralizer and top groups in the following [pinned files](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/MS93). It is not an invocation of the full assertions in S45Inputs.

| File | Git blob |
| --- | --- |
| S45M3 | 866492d4c62ac1fcdbe3628169399576128557b3 |
| S45Cen | ba2ca8e9a88d7d9fb29cfc6b8d5f597897c01b2d |
| S45Phi3 | ce849f93ef201f9a361e0f6eb9a79e3ab3668f85 |
| S45Inputs | 9cc2196b432c6c342b5dddc082c46d7744e8bf1f |

* At (286) it is essential to allow all active transports in a **single** orbit of $b$, and to know that the image of $A_b$ has order $q^2$. This identifies a full pair of annihilator lines, without discarding one coordinate.
* The linear structure on $S$ in (275) uses the field at $a$. In §3 the kernel of $\lambda$ and the lines of $U_a$ may be given by different vector space structures. Only their orders are compared before the new critical pair has been produced.
* The group $I/J$ need not be assumed abelian. In (287) the bilinear map takes values in the central subgroup of $\bar V$ given by $\bar V\cap\bar I$. In the lifting argument the representative $v'$ in $l=v'u$ belongs to $V$, since a general representative in $Q$ need not commute with $y$ modulo $J$.
* The argument at two rules out a nonsplit extension by proving a lifting assertion, not by appealing to a general vanishing theorem. The construction takes two prescribed continuations and at most three additional shifts for each covector test. All homomorphisms, cocycles, spans and group products have finite domains explicitly bounded by the groups and path lengths in use.

Local SHA-256 inputs follow.

```
MS-eight-layers.md 6826EB1928D774F42A6576D337BDB01ACDD224096CB51A12B6401D1B6B62C3FC
MS-eight-binary.md F28A864664296B9C265F516754CD2A808E689E35606BB64761BBDC294026760D
MS-eight-pairs.md CC0AA9C3E46FD7ABBD96DF9CEC8C9491F5CF6AEAAE86A8953AD550AE927F778F
MS-linear-eight.md 2BEBFAD185CBBE6F30FEDFA296926A033752B8A975074719029F7630B866491C
MS-linear-mirrors.md 23F8E5B4DFF5676C257E71CDB29C0851861385834C5C72BE59E3546D46DB4210
MS-linear-edge.md 054F43180E6156B27854FB83A5D7668FE5EE9B8A8100FA0B17BD89F43E084648
```
