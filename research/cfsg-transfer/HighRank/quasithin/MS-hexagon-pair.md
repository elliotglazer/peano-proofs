# Why the split hexagon needs the binary field

**Claim.** Under PUHyp the simple quotient $D_0$ cannot be $G_2(q)$ for $q=2^k\ge4$. The key calculation retains the two fixed kernels independently. We do not require them to be identified by transport.

## 1. The lifted action

Use $M,T,L,Q,X,U$ of [MS-offenders](MS-offenders.md), so $U=[Z_0,L]$. For root elements write $A(t),B(t),C(t),D(t),E(t),L(t)$ as in [MS-hexagon-six](MS-hexagon-six.md), with argument included to distinguish the last from the perfect group $L$. The root torus will be denoted $\mathcal T$. Its field is $K=\mathbb F_q$.

Apply (313) to $X$. By (389)–(390) and (397)–(400) on this binary module it has exactly one nontrivial binary simple $L$-factor, the six-space $W$ over $K$ with the displayed root action. As in (369), $U\ne1$ and $[U,L]=U$ force
$$
      [X,L]=U,\qquad U/F_0\simeq W,\qquad F_0=C_U(L).
$$
Indeed $U$ must contain the nontrivial factor. Its quotient out of $X$ is then fixed by perfection, and a maximal proper submodule of $U$ is similarly fixed. The action of $L$ here factors through $LQ/Q$ since $Q$ centralizes $X$.

Choose the canonical torus splitting
$$
                          U=F_0\oplus [U,\mathcal T].
$$
The second summand maps isomorphically onto $W$ because the torus has odd order and $W$ has no trivial torus weight. Use the basis $a,c,d,\bar a,\bar c,\bar d$ of (399)–(400) on this summand. The torus splitting is preserved by the long subgroup $J$ of (388). For example the long root $B$ centralizes $\ker B$ in the torus and all six weights are nontrivial there. The assertion for all long roots follows by their Weyl conjugacy, since torus normalizers preserve the splitting. Hence $E(e),L(l)$ have no correction into $F_0$.

For $D(t)$ only the $d,\bar d$ coordinates can have such a correction, by the same restriction to $\ker D$. The remaining weights are nontrivial on that kernel by $D=2A+B$ and the exponents of $A,C$. The $d$ coordinate also has no correction. Here is a direct check. For $t\ne0$ the displacement of $D(t)$ on $W$ contains the entire line $Kd$ by (400). Every preimage displacement on $U$ is fixed by the involution $D(t)$ since its displacement squares to zero, and it fixes $F_0$. Thus the entire preimage of this line is fixed. On the coordinate $z\bar d$ the correction is
$$
                             \lambda(tz)                           \tag{402}
$$
for some additive map $\lambda:K\to F_0$. In fact the value at $t=1$ is additive in $z$, and conjugation by the torus scales the parameter by the inverse of the scaling on $\bar d$. The character $D$ has all values in $K^\times$. This proves (402), including the trivial value at zero.

## 2. The two input coordinates of a commutator

Take a critical pair for $U$, with ends $0,1$ and $S_i=\pi_i U_{1-i}$ as in (312). Choose the end at which $|S_i|$ is larger or equal. Then $S_i$ offends on $U_i$ and acts quadratically there. By (401) after conjugation it is $D E L$ in root notation, with order $q^3$ and fixed codimension $3k$ on $W_i$. Thus $d_{U_i}(S_i)\ge3k$, forcing the opposite $S_{1-i}$ to have order at least $q^3$. The sizes are equal, so the same conclusion (401) holds at both ends and the fixed codimension on each $U_i$ is exactly $3k$.

Use the resulting coordinate choices independently. On $W_i$ the common fixed space of $S_i$ is the span of $a,c,d$ by (400) and the long letters. Its full preimage is
$$
            A_i=C_{U_i}(U_{1-i})=U_i\cap Q_{1-i}.
$$
The assertion follows by the codimension equality and (310). The commutator is biadditive on $U_0/A_0$ and $U_1/A_1$, with values in $R=[U_0,U_1]\le U_0\cap U_1$. These are binary vector groups by (312), and commutation has the same value in either order since those values have order dividing two.

For coordinates at one end write the input in $U_i/A_i$ as $(v,z)$ where
$$
      x\bar a+y\bar c+z\bar d\quad\text{gives}\quad v=(y,x).
$$
Write the other input, via its bijection with $S_i$, as $(w,t)$ where $w=(e,l)$ and the root word is $D(t)E(e)L(l)$. These are additive coordinates since the root factors commute. In the three output coordinates $a,c,d$ and the additional fixed part, the commutator is
$$
     P_\lambda((v,z),(w,t))=
              \big(t v+z w,\ \det(v,w)+z t^2,\ \lambda(zt)\big).
                                                                    \tag{403}
$$
Indeed on $\bar a,\bar c,\bar d$ the three moving coordinates are $ty+ze,\ tx+zl,\ xe+yl+zt^2$ by (400) and the long actions. Equation (402) is the only extra term. The output chart on $R$ is injective since $R$ lies in this preimage of the three-space. We need no information on the size of $F_0$.

The two ends give formulas $P_\lambda,P_{\lambda'}$ with the two inputs reversed. More precisely there are binary linear isomorphisms $D_1,D_2$ of $K^2\oplus K$ and an additive isomorphism $\Psi$ between the spans of the two sets of outputs such that
$$
      \Psi P_\lambda((v,z),(w,t))
              =P_{\lambda'}(D_1(w,t),D_2(v,z)).                   \tag{404}
$$
In both formulas the output span is the image of the same actual commutator group $R$. No compatibility of these coordinates over $K$ is assumed.

## 3. The singular inputs recover the field

We prove that (404) is impossible for $q>2$. For a nonzero first input with $z=0$ the map on the second has binary rank $2k$. The same holds for a nonzero second input with $t=0$. If $z\ne0$, projection to the first three output coordinates is a bijection on varying $(w,t)$. Indeed a zero first component gives $w=t v/z$, and then the second component is $z t^2$. If $t\ne0$ the analogous test varying $(v,z)$ gives first $v=z w/t$ and then the second component $z t^2$. Thus the rank in both nonsingular cases is $3k$. Consequently the two isomorphisms in (404) must preserve the subspace of last coordinate zero. Write
$$
   D_1(w,t)=(A w+a(t),p(t)),\qquad
   D_2(v,z)=(B v+b(z),r(z)),
$$
where $A,B$ are invertible additive maps on $K^2$, $p,r$ are invertible additive maps on $K$, and the remaining maps are additive.

Values of (403) with both inputs singular span the line $(0,K,0)$. Values with at least one input singular span $(K^2,K,0)$. Indeed taking $(v,0),(0,1)$ gives $(v,0,0)$, and determinants give the rest. These are intrinsic additive subspaces preserved by $\Psi$ in the two coordinate systems. Hence on the latter subspace write
$$
                  \Psi(u,y,0)=(P u,\ h(u)+H(y),0)
$$
with $P,H$ additive isomorphisms. Taking two singular inputs gives
$$
                     H(\det(v,w))=\det(Aw,Bv).                    \tag{405}
$$
Thus $A$ takes each field line $Kv$ onto $KBv$, and $Bv$ is proportional to $Av$ for every $v\ne0$. The factors of proportionality agree by addition on independent vectors, and hence also on proportional vectors by an intermediate independent one. It follows that $B$ is a scalar multiple of $A$. For a nonzero vector define $\sigma_v(u)$ by $A(uv)=\sigma_v(u)Av$. Again comparison at a sum of independent vectors gives a common $\sigma$. It is additive and multiplicative by evaluating scalar sums and products, hence is a field automorphism. Thus $A,B$ are semilinear for the same $\sigma$, and by (405)
$$
                            H(y)=h_0 y^\sigma,\qquad h_0\ne0 .
$$

Taking $(v,0),(0,t)$ in (404) yields
$$
                       P(tv)=p(t)Bv,\qquad
                       h(tv)=\det(a(t),Bv).
$$
Substitution of $t=1$ and replacement of $v$ there by $tv$ give
$$
                  p(t)=p_0 t^\sigma,\qquad a(t)=t^\sigma a_0
$$
by nondegeneracy of the determinant, with $p_0=p(1)\ne0$ and $a_0=a(1)$. The other mixed inputs likewise give $r(z)=r_0 z^\sigma$ and $b(z)=z^\sigma b_0$, with $r_0\ne0$.

## 4. A degree-two contradiction

Set $v=w=0$ and $zt=1$ in (404). For each $t\in K^\times$ the left input to $\Psi$ is $(0,t,\lambda(1))$. Comparing two such outputs proves that its second coordinate after $\Psi$ is $h_0 t^\sigma$ plus a constant independent of $t$. This comparison only uses differences in the subspace $(0,K,0)$, so makes no assumption about the two fixed kernels. The second coordinate on the right is
$$
                  \det(a_0,b_0)+p_0 r_0^2/t^\sigma .
$$
Thus a quadratic with nonzero leading and constant coefficients has all $q-1$ nonzero elements as roots, impossible for $q\ge4$. This proves the claim.

## 5. Source comparison and checks

* At $q=4$ there are three distinct nonzero elements, already enough for the last test. At $q=2$ it gives no contradiction.
* In (403) we keep the central correction even when it is nonzero. Its dependence on the product $zt$ suffices. In particular (404) has not been derived by identifying the two kernels or by assuming that their images in $R$ agree.
* At the start of §2 only one end was known to give an offender. The second uses equality of the rank and size forced by (401) on the first end. The entire computation uses critical pairs at the original first distance, with no later assumption concerning that distance.
* The projected coordinates in (404) are binary isomorphisms, which permits semilinearity to be recovered in (405). Neither surjectivity on individual field labels alone nor two unrelated choices of terminal matrices would suffice.
* The proof gives the exclusion used in S32 under the actual hypotheses of this row. It does not prove the more general abstract statement about arbitrary G₂ models in the pinned development. In particular the small derived case is still separate.

The pairing calculation was compared with the following [pinned MS93 files](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/MS93). S32G2V uses a characterization by values missed by single commutators. Here (403)–(405) avoid that characterization.

| File | Git blob |
| --- | --- |
| S32Main | f240b341e407547a15dfbeaa6d645851a6a49e42 |
| S32G2L | 902bc22259c441ea68e5dac7509a5841d5fc5584 |
| S32G2V | a2b6619a53bc6979648e4fa612776d39bc5e7468 |

Every space involved in (403)–(405) is a binary subquotient of one of the finite group tables, or the indicated sum of three finite field coordinates and a fixed kernel. The maps are obtained by finite linear algebra. Local SHA-256 inputs follow.


```
MS-hexagon-six.md A8DEB7270F7DF3722E7B6A834961F87B42AAEBDB373CC8F5AD1490169F93228F
MS-hexagon.md CBA4D1C1E9A819376F5A50ED84CB560B0D3A5CBB3608C6DCD936A7715B56B779
MS-hexagon-elementary.md 501A1EE7C2E33059C29984A9E603C45885BDA72787F00ABF8420F7014228EA35
MS-offenders.md A6DF3EA16BD090A77A380F4BB58B1F33DFB935B19B1550323872A379929F7BB6
MS-unique-offender.md B29B806084261967C97DB300FE6C2F26929215C1F272F759701D85FC935CB190
```
