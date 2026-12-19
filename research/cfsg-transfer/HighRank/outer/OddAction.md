# A nilpotence test for an action on an odd group

## 1. Statement and reduction

Let $D$ be a finite perfect group acting on a finite group $Y$ of odd order, and let $t$ act on $Y$ with $t^2=1$, commuting with the action of $D$. We prove
$$
                 [C_Y(t),D]=1
             \quad\Longrightarrow\quad [Y,D]\text{ is nilpotent}.       \tag{1}
$$
There is no coprimality assumption on $D$ and $Y$. The result also applies modulo any invariant subgroup $Z\le Z(Y)$ if $[C_Y(t),D]\le Z$, by lifting fixed points through the odd kernel and using central extension of nilpotent groups. In particular the conclusion is about the original commutator group in this variant. We use Part I for odd solvability and finite linear algebra.

Write $A=[Y,D]$. We have $[A,D]=A$. Indeed $[A,D]$ is normal in $A$ by the displacement identity and is $D$-invariant. For $x\in Y$ and $d\in D$ the displacement $b_d=x^{-1}x^d$ belongs to $A$. Modulo $[A,D]$ the rule $b_{de}=b_e b_d^e$ gives an antihomomorphism into the solvable group $A/[A,D]$, so all displacements vanish there. This argument applies to any odd group with a perfect actor.

Induct on $|Y|$. We may assume $Y=[Y,D]\ne1$. Let $M$ be a minimal nontrivial normal subgroup of $Y$ invariant under $t$ and $D$. Then $M$ is elementary abelian of some odd characteristic $r$. The action on $Y/M$ satisfies the same fixed-point condition by parity on each fixed fiber. Hence $Y/M$ is nilpotent. If $M\le Z(Y)$ we are done. Otherwise let $V$ be the image of $Y$ on $M$ by conjugation. Then $V$ is a nontrivial nilpotent group, $V=[V,D]$, and $[C_V(t),D]=1$ by another fixed lift. Its order is prime to $r$. Indeed the characteristic Sylow $r$-subgroup of $V$ has nonzero fixed subspace on $M$ by orbit counting. The subspace is invariant under $Y,t,D$, hence is all of $M$. Faithfulness of $V$ gives the assertion.

For the rest of the argument $V$ acts faithfully on the $r$-space $M$, $D$ and $t$ normalize $V$ in this linear action, $D$ and $t$ commute, and
$$
                       [C_M(t),D]=[C_V(t),D]=1.                  \tag{2}
$$
We may extend scalars to split roots of unity of order dividing $|V|$. Fixed spaces of specified operators commute with this extension since they are kernels of linear systems. We use operator notation with vectors on the right of matrices.

## 2. A minimal moving subgroup

Every abelian $D,t$-invariant subgroup $E$ of $V$ is centralized by $D$. To see this, decompose $M$ into simultaneous weight spaces for $E$. If $t$ exchanges two weights, then for each vector $u$ in one weight space the vector $u+tu$ is fixed by $D$. The direct weight decomposition implies that $D$ preserves the pair. By perfectness it preserves both weights singly. A weight fixed by $t$ is trivial on the subgroup inverted by $t$, and on $C_E(t)$ the actor $D$ acts trivially by (2). Since $E$ is the product of these two sign subgroups, every occurring weight is $D$-invariant. Faithfulness proves the claim.

Some Sylow $p$-subgroup of $V$ has nontrivial $D$-action since $[V,D]=V$. It is characteristic since $V$ is nilpotent. Inside it choose a $D,t$-invariant subgroup $A$ minimal with nontrivial $D$-action. Then
$$
       A=[A,D],\qquad A\text{ is nonabelian of class two and exponent }p.
                                                                    \tag{3}
$$
For the first assertion use the displacement observation of §1 and minimality. Noncommutativity follows from the abelian test. The characteristic Frattini subgroup $\Phi(A)$ is proper so $D$ fixes it pointwise. If $c\in\Phi(A)$ then $c^{a^d}=c^a$ for $a\in A,d\in D$. Hence $[A,D]$ centralizes $\Phi(A)$. In particular $A'\le Z(A)$ and all $p$-th powers are central. All commutators have order dividing $p$ since $[a,b]^p=[a^p,b]=1$. As $p$ is odd, the power map $a\mapsto a^p$ is now a homomorphism into the $D$-fixed group $\Phi(A)$, so is trivial by $[A,D]=A$.

The automorphism $t$ inverts $A/A'$. Indeed the fixed summand there lifts to $C_A(t)$, fixed pointwise by $D$ by (2). So the projection onto it vanishes on $[A,D]$. It follows that $t$ fixes $A'$ pointwise by commutation. Set
$$
                          U=A/Z(A).
$$
This nonzero elementary abelian $p$-group is an irreducible $D$-module. For a proper invariant subspace, its preimage is stable also under $t$ acting as a scalar on $U$, so $D$ centralizes the preimage by minimality. For $x$ in that preimage and $a\in A$ we have $[x,a^d]=[x,a]$ since $D$ fixes $A'$. Thus $x$ centralizes $[A,D]=A$ and the subspace is zero.

Choose an occurring nontrivial weight $\lambda$ of $A'$ on $M$, possible by faithfulness. Its weight space $W$ is invariant under $A,t,D$ since $A'$ is central in $A$ and fixed pointwise by the operators. On $U$ use the alternating form
$$
                   \langle \bar a,\bar b\rangle=\lambda([a,b])
                            \quad\text{in }\mu_p\simeq\mathbf F_p.
                                                                    \tag{4}
$$
It is nonzero since commutators generate $A'$. Its radical is $D$-invariant, hence zero by irreducibility. In particular $D$ acts on $U$ by symplectic matrices. If $p=3$ the dimension of $U$ is at least four. In dimension two the image would lie in $\mathrm{SL}_2(3)$, a solvable group since the action on four projective points has scalar kernel. This contradicts $U=[U,D]\ne0$.

## 3. The paired eigenvalues

Choose $x\in A$ and $d\in D$ with $\bar x$ and $\overline{x^d}$ independent in $U$. Otherwise every $d$ acts by a scalar, impossible by perfectness and $U=[U,D]$. Choose the representative $x$ inverted by $t$. This is possible since $t$ inverts $U$, so $a^{-1}a^t$ represents $-2\bar a$ and is inverted. Write $y=x^d$, also inverted. In the linear action on $W$, use $x,y$ for the resulting operators. As $D$ fixes $C_W(t)$ pointwise and both $x+x^{-1}$ and $y+y^{-1}$ preserve that space, conjugation by $d$ gives
$$
                (x+x^{-1})w=(y+y^{-1})w
                              \qquad(w\in C_W(t)).                \tag{5}
$$

If $\langle\bar x,\bar y\rangle=0$ then $x,y$ commute on $W$. All pairs of $p$-th roots occur as simultaneous eigenvalues there. In fact conjugating any occurring pair by $A$ multiplies it by arbitrary prescribed $p$-th roots independently, by (4) and linear independence of the two vectors. Choose $u\ne0$ with pair $(1,\zeta)$, where $\zeta$ is a primitive $p$-th root. The weights of $u,tu$ are distinct, so $u+tu$ gives a nonzero fixed vector. Equation (5) would imply $2=\zeta+\zeta^{-1}$, impossible.

Otherwise choose the primitive root $\zeta$ so that $y$ shifts the $x$-eigenspace of eigenvalue $\zeta^b$ into that of $\zeta^{b+1}$. This follows from their nontrivial scalar commutator on $W$. Every eigenspace occurs. The involution $t$ sends index $b$ to $-b$.

* If $p\ge5$, take $0\ne u$ of index $1$. In (5) at $w=u+tu$ the left side has support only at indices $1,-1$. The right side has nonzero component $yu$ at index $2$, since the other indices are $0,0,-2$. These indices give a contradiction already at $p=5$.
* If $p=3$, choose a nonzero vector in the perpendicular complement of $\langle\bar x,\bar y\rangle$ in $U$, possible by the dimension test in §2. Take a representative $z$ inverted by $t$. Its operator commutes with $x,y$ on $W$ by (4). It has an eigenvalue $\alpha\ne1$ there since its commutator pairing is nonzero with some vector of $U$. The $\alpha$-eigenspace is sent by $t$ to the distinct $\alpha^{-1}$-eigenspace. For every vector $u$ of the former, use $w=u+tu$ in (5) and project onto the former eigenspace. This proves the operator equality on that whole eigenspace. Take $u$ there nonzero of a single $x$-index $b$. On the right the two nonzero summands have distinct indices $b+1,b-1$ and on the left only $b$ can occur. This too is impossible.

These contradictions dispose of $V\ne1$ and prove (1).

## 4. Scope and transfer

One cannot replace nilpotence by abelianness. For example take $p=5$, $Y=\mathbf F_p^2\times\mathbf F_p$ with law $(a,c)(b,e)=(a+b,c+e+\det(a,b)/2)$, $D=\mathrm{SL}_2(p)$ acting on the first coordinate and $t=-I$. The elementary upper and lower unipotents generate $D$ and are commutators with a diagonal element of square different from $1$, so $D$ is perfect. Its action fixes $C_Y(t)=Z(Y)$ pointwise and generates all of $Y$ by displacements and commutation.

With tables for $Y,D$ of size at most $n$, the induction and the minimal subgroup choice range over masks on at most $n$ elements. All the linear tests occur first in a prime field on an elementary section of $Y$. A splitting field for the relevant roots can use degree at most $|V|$ over that prime field, by the exponent of the multiplicative units modulo $|V|$ or the order of $r$ there. Thus the field has at most $n^n$ elements. Eigenvectors, kernels and the form (4) are finite systems in these tables. Induction decreases $|Y|$, and the subgroups, images and extension fields at each call obey the same initial bounds.

## 5. A change from actual to defective components

Let $X$ be finite, $t$ an automorphism of order dividing two, and $J$ an **actual component** of $C_X(t)$. Put $U=O(X)$. Then $J$ centralizes $C_U(t)$ by normality and oddness. Thus
$$
                        [J,U]\le F(U).                            \tag{6}
$$
Indeed (1) gives nilpotence and $[J,U]$ is normal in $U$. The group of operators is the abstract perfect group $J$ acting by conjugation, so it commutes with $t$ as required.

Here is the consequence for every supporting component, without any size test. By [LocalTransfer §§1–2](LocalTransfer.md) the image of $J$ in $X/U$ lies in its layer. To see applicability, $J$ maps onto a component modulo the odd core of $C_X(t)$ and is its canonical lift, since $J$ centralizes that core. For each component $L$ of $X/U$ on which the image has noncentral projection, let $K$ be the canonical lift of $L$ in $X$. Then
$$
                         [K,U]=[K,O(K)]\le F(U).                 \tag{7}
$$
In fact the kernel of the conjugation action of $X$ on $U/F(U)$ is normal and contains $J$ by (6). Its image modulo $U$ must contain $L$, since otherwise it centralizes $L$ by the component dichotomy. Therefore $K$ lies in this kernel times $U$, hence in the kernel by perfectness and odd solvability. The equality is the displacement identity of [LocalTransfer (8)](LocalTransfer.md), valid for any canonical lift.

This gives two different conclusions according to the odd action.

* At a commuting involution pair $a,b$ take $X=C_G(b)$ and $t$ induced by $a$. If an actual component of the intersection fails to continue into the actual layer of $X$, the full odd obstruction at each supporting component is nilpotent. In particular a supporting lift with nonnilpotent obstruction rules out actuality already at the intersection.
* If the initial perfect subgroup centralizes $U$ itself, the same kernel argument on $U$ gives quasisimple lifts on the full support. Merely centralizing $C_U(t)$ in (6) is weaker. For $X=V\rtimes A_5$ with $V$ the augmentation module over $\mathbf F_7$ on five letters, take $t$ to invert $V$ and centralize $A_5$. Then $C_X(t)=A_5$ is simple, yet $[A_5,U]=V\ne1$.

A useful variant takes a canonical lift $J$ at $C_X(t)$ with $[J,C_U(t)]\le Z(U)$. The same results follow by the central quotient version of (1), since $Z(U)$ is invariant. The hypotheses in §5 concern the group $C_U(t)$; no claim that it is the entire odd core of $C_X(t)$ is needed.
