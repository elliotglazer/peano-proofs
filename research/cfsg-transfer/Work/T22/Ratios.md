# 22.11. A restriction on the field action in the common central plane

Keep [22.8](OneMore.md) and use its $i$th label. Write $B=\rho_{a_i}(B_0)$ as there, and $K=\rho_{a_i}(J_i)\le B\cap Z(D)$. Keep $V,L,F=C_V(L)$ of that proof. This note concerns the case $r_2(K)=2$ and rules out an exceptional tensor candidate from the primitive calculations.

**Lemma 22.11.** We have $p=5$. There is a three-cycle $h$ on the nonzero vectors of $K$, linear over $\mathbf F_2$, and an invertible binary linear map $C_*$ of $E/C_E(K)$, such that the displacement maps
$$
          M_z:E/C_E(K)\to [E,K],\qquad w+C_E(K)\longmapsto[w,z]
$$
satisfy
$$
                     M_{hz}= M_z C_* \qquad(z\in K).                \tag{1}
$$
Products of maps here act rightmost first.

## 1. The two images

The rank bound and injectivity of [22.8 §§4–5](OneMore.md) give $r_2(J_i)=2$ and $m=2$, so $p=5$. By the computation of [22.9 §4](Rotations.md), which uses only this rank and the sign action on $D_i$, there is a three-cycle $h$ on $K^\#$ with
$$
                          \rho_{a_i^2}(v)=h\rho_{a_i}(v)
                          \qquad(v\in J_i).                         \tag{2}
$$
Indeed on $D_i$ the operator $g$ from transport by $a_i^{-1}$ has order five, and $g+g^{-1}$ preserves $J_i$ and satisfies $h^2+h+1=0$ there before transport. Here and below $D_i$ refers to the moving subgroup of $C$ in 22.8, distinct from $D$.

Put $A_0=[E,K]$. Since $K$ is central in $D$, $U$ preserves $A_0$. The equality of fixed-space gains gives $V=F+\sum_j E^{a_j}$ as in 22.9 §4. The group $J_i$ fixes $F$ and all other summands, hence
$$
                  [V,J_i]=[E^{a_i},J_i]=A_0^{a_i}.
$$
By (2), $[E^{a_i^2},J_i]=A_0^{a_i^2}$ as well. The inclusion of the latter in the preceding space is equality by dimension, so $a_i$ preserves $A_0$ and $[V,J_i]=A_0$.

Moreover $a_i$ centralizes $A_0$. Indeed $L$ centralizes $[V,J_i]$ by quadraticity. The lift in $T_1$ of the dual sign $s_i$ acts on $A_0$ by a member of $U$, since its operator on $V$ differs by such a member from an element of $L$. It inverts $a_i$, so the action of $a_i$ has square in the action of $U$ on $A_0$, since $a_i$ normalizes $U$. This proves the assertion by odd order.

Both maps
$$
             q_j:E/C_E(K)\to V/C_V(J_i),\qquad
                  w+C_E(K)\longmapsto w^{a_i^j}+C_V(J_i)
                      \quad(j=1,2)
$$
are isomorphisms. Indeed the projection of $J_i$ is $K$ on both labels, and $q_1$ is onto by $V=F+\sum_j E^{a_j}$. Thus $q_2$ is onto by dimension. For $v\in J_i$, $z=\rho_{a_i}(v)$, the difference by $v$ on $V/C_V(J_i)$ with target $A_0$ induces $M_z$ via $q_1$ and $M_{hz}$ via $q_2$, since $a_i$ centralizes $A_0$. This proves (1) with $C_*=q_1^{-1}q_2$.

## 2. Two natural binary planes over the field of four elements

Suppose that on $E$ the plane $K$ has the action of diagonal translations $u(a)\otimes u(a)$ on the tensor of two natural planes over $\mathbf F_4$, restricted to binary scalars. Write $e_1,e_2$ for each basis, with $u(a)$ adding $a e_1$ to $e_2$. Use
$$
 w=e_1\otimes e_1,\quad y=e_1\otimes e_2+e_2\otimes e_1,\quad
 x=e_1\otimes e_2,\quad t=e_2\otimes e_2 .
$$
Then $C_E(K)=[E,K]=\langle w,y\rangle_{\mathbf F_4}$, and with quotient basis $x,t$ and target basis $w,y$ the displacement for parameter $a$ is
$$
                       M_a=\begin{pmatrix}a&a^2\\0&a\end{pmatrix}.
$$
Any binary three-cycle on this parameter plane is multiplication by a fixed nonidentity $\omega\in\mathbf F_4^\times$. Thus (1) forces the binary map $C_*$ to equal the field-linear matrix
$$
               M_a^{-1}M_{\omega a}
                     =\begin{pmatrix}\omega&a(\omega^2+\omega)\\
                                        0&\omega\end{pmatrix}
                  \qquad(0\ne a\in\mathbf F_4).
$$
The top right entry varies with $a$ since $\omega^2+\omega=1$. This is impossible.

If the two translation coordinates differ by a field twist, giving parameters $a,a^2$, the common fixed space is just the $\mathbf F_4$-line on $w$. Indeed a fixed vector has zero coefficient at $t$, and its two mixed coefficients must give a linear relation between $a$ and $a^2$ for every $a$, hence must vanish. Thus $d_E(K)=6$, excluding this action whenever $b+1<6$, in particular at $b=3$. Independent nonzero scalar factors on the two coordinates can be absorbed by the choice of bases. The extra computations here concern only the field $\mathbf F_4$, the same degree-four relation as in 22.9, and binary linear maps on spaces of dimension bounded by $|G|$.
