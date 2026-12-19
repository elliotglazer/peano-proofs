# When a plane centralizes the whole binary center

Use the same strong elementary quotient and Sylow hypotheses as [LocalPlane](LocalPlane.md), but now assume
$$
                      r_3(C_P(A))\ge2 .
$$
We prove that the only possible case here is
$$
             |A|=4,\qquad |Z|=2,\qquad
             \text{image of } P\rtimes\Sigma\text{ on }A
                                    \text{ equal to }S_3.             \tag{1}
$$
We then give additional constraints on that case. All statements are for arbitrary class of $U$. As usual $Q=O_2(H)$, $V=\Omega_1Z(Q)$ and $A=\Omega_1 Z(U)=C_V(U)$.

## 1. A reversed transvection moves into the original center

For this step only take $x\in H$ an involution with $d_V(x)\le1$. For every $z\in Z$,
$$
                               z^x\in A .                             \tag{2}
$$
Indeed the proof of [TransferLine, §1](TransferLine.md) through the triangularity argument gives that the action on $V$ of $x$ and of all its $K$-conjugates agree modulo the normal 2-subgroup of the image of $K$. This normal subgroup lies in the image of $U$ and fixes $A$ pointwise. Some $K$-conjugate belongs to $UPT_1$ by conjugating into $T$ in $H$ and using $H=K(UPT_1)$. This conjugate preserves $A$, proving (2). This argument works for every member of $A$ and does not require a $P$-fixed vector.

## 2. Excluding higher dimension

By [LocalPlane, §4](LocalPlane.md) and [Seven](Seven.md) we have $C_A(P)=0$. In particular $\dim A\ge2$. All nonzero elements of $A$ have centralizers contained in $H$ by the plane hypothesis. Thus $A\cap A^h=0$ for $h\notin H$, since otherwise the two labels share a three. Also $N_G(Z)\le H$ by the plane hypothesis, so $T$ is Sylow at two in $G$.

Assume $\dim A\ge3$. Choose $1\ne z\in Z$. As in LocalPlane, §4 take a sign on the top of $P/C_P(A)$, some $y=z^g\in T$ negative there with $C_T(y)$ Sylow in $C_H(y)$, and a $v\in A$ moved by $y$ fixed by the preimage of the sign kernel. Since $A\triangleleft UPT_1$ and $A\le Q$, conjugation by $H$ takes $z$ only into $Q$, so $g\notin H$.

The element $z$ lies in $C_G(y)\le H^g$ and, after adjusting $g$ on the left by $C_H(z)$, in $T^g$. Its fixed space in $A^g$ has dimension at least two by $\dim A\ge3$. Take $c$ there independent of $y$. Thus $c\in C_G(z)\le H$, and $c$ commutes with $y$. Conjugate $c$ into $C_T(y)$ by $C_H(y)\le H^g$. The elements $c,yc$ both still have centralizers contained in $H^g$. One fixes $v$, so $v\in H^g$. Then $0\ne[v,y]\in A\cap V^g$ shows $V^g\le H$. Since $V^g$ is normal in $C_H(y)$, $V^g\le C_T(y)$. Hence $d_{V^g}(v)=1$ by the sign kernel fixing $v$ and the choice of $y$. Now (2) in the adjusted label gives $[v,y]\in A^g$, contradicting $A\cap A^g=0$.

Thus $|A|=4$. The three-group $P$ acts nontrivially and $\Sigma$ acts nontrivially on its image since $[P,\Sigma]=P$. This gives (1).

## 3. Commuting members of the involution class

Suppose (1) holds. Write $\alpha$ for the transposition sign of $T$ on $A$, a sign of $\Sigma$, and $Z=\langle z\rangle$. The three nonzero members of $A$ are $H$-conjugate. For $y=z^g\in T$ of negative sign at $\alpha$ arrange $C_T(y)$ Sylow in $C_H(y)$ as before. With the same Sylow adjustment $z\in T^g$, the element $z$ has negative sign at the transported $\alpha$. Indeed if $z$ fixed the entire $A^g$, a $c$ independent of $y$ would again be available in §2, with the same contradiction.

The two planes $A,A^g$ now supply involutions $v,w$ inducing the two elementary shears on $D=\langle z,y\rangle$ with displacement lines $\langle z\rangle,\langle y\rangle$. They induce the full symmetric group on $D^\#$. Consequently the projections of $y$ in $H/KP$ and $z$ in the transported quotient of $H^g$ agree, in all signs. To check this, take an element of $N_G(D)$ interchanging $z,y$. It agrees with $g$ on $z$ and hence differs on the left by a member of $C_G(z)\le H$. Both transport the projection identically since its target is abelian.

The subgroup $S=C_T(y)$ is Sylow in $C_G(D)$ since this centralizer lies in $H$. It is also possible to arrange $S=C_{T^g}(z)$ preserving the active signs and the two labels. Namely $C_G(D)$ lies in both labels. Choose $T^g$ containing $S$ by conjugation in $C_{H^g}(y)$. The preceding argument again gives the negative sign at $z$, so the shears are available at the new choice. Now $v,w$ normalize $S$, since $y^v=yz$, $z^w=zy$, and $y,z$ are central in their respective central Sylow groups $T^g,T$. They satisfy
$$
                   [S,v]=\langle z\rangle,\quad
                   [S,w]=\langle y\rangle .
$$
An appropriate power $u$ of $vw$ of odd order and inducing a three-cycle on $D^\#$ therefore gives
$$
                S=D\times C_S(u) .                                  \tag{3}
$$
Indeed $u$ centralizes $S/D$, acts without fixed points on $D^\#$ and $D\le Z(S)$. Apply coprime fixed lifting. The complementary subgroup is centralized by $v,w$, since they invert $u$, centralize $S/D$ and preserve the complement. The common centralizer of $v,w$ in $S$ is exactly this complement. In particular $z$ has a direct complement in $C_U(y)$, as is seen by intersecting (3) with $U$ or using the projection afforded by $w$. For the latter use $\langle z\rangle\le C_U(y)\le S$ and the projection $[\,\cdot\,,w]$ with $[z,w]=y$.

### Scope

In §2 it is enough that a second controlled element $c$ with controlled $yc$ in the indicated fixed space exists. The proof does not put a member moving $y$ inside $T^g$, where $y$ is central. In §3 the center factor $D$ of $S$ is elementary and central even if $S$ is nonabelian. The shears used in (3) are on $S$ itself.
