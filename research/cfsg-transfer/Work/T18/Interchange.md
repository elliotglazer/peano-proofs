# A fusion obstruction after the canonical-pair theorem

Use [Theorem C](Canonical.md) and put $\chi=\chi_z:T\to\mathbb F_2$ for the interchange of the two nonsingular members of $U$. More generally $\chi_y$ is the character of $C_G(y)$ interchanging the two assigned elements of $U_y$, for each $y\in z^G$. These characters are conjugate according to their labels. On $T$ the kernel is $S=C_T(U)$.

The following is an additional necessary condition for a counterexample. A subgroup $R<T$ would have to satisfy, with $W=N_T(R)$ and $N=N_G(R)$,
$$
 \begin{gathered}
   R=O_2(N),\qquad W\in\operatorname{Syl}_2(N),\qquad R<W<T,\\
   \chi|R\ne0,\qquad N\ \text{does not preserve }\chi|R,\\
   \langle V^C\rangle\le R,\qquad
   \langle V^N\rangle\ \text{elementary abelian},\\
   J(W)=J(R),\qquad \langle U^N\rangle\le\Omega_1 Z(J(R)).
                                                        \tag{24}
 \end{gathered}
$$
Here $J$ uses largest elementary abelian subgroups as in [Independent](Independent.md). The last line uses (R1) for primitive quotients on the smaller Sylow subgroup $W$, with hypotheses checked in §4. The rest of this argument uses no new primitive input.

## 1. Largest failure of invariance

If $\chi$ were preserved by every conjugation of a subgroup of $T$ into $T$, transfer from $T$ would be nonzero. Indeed for $x\in T$ each coset orbit of length $d$ contributes the value at a conjugate of $x^d$ in $T$, equal to $d\chi(x)$. The total is $[G:T]\chi(x)=\chi(x)$ by odd index. This contradicts perfectness.

Choose a largest subgroup order witnessing failure of invariance. At order $|T|$ there is no failure, since $N_G(T)$ preserves $Z$ and hence $U$. For any failing transport $R_1\to R_2$ at the chosen order choose one common fully normalized conjugate $R\le T$, meaning that $W=N_T(R)$ is Sylow in $N_G(R)$. Such a choice follows by conjugating a Sylow subgroup of $N_G(R_1)$ into $T$. Each $R_i$ can be taken to $R$ carrying $N_T(R_i)$ into $W$, by a further Sylow adjustment in $N_G(R)$. Both transports preserve the character, since each normalizer is strictly larger than $R_i$. Thus $N=N_G(R)$ fails to preserve $\chi|R$, which must be nonzero. We have $R<W$. Moreover every $W\le H\le N$ which fails to preserve $\chi|R$ satisfies
$$
                          O_2(H)=R,\qquad
  W\cap\ker(H\curvearrowright\{(\chi|R)^h:h\in H\})=R .
                                                         \tag{25}
$$
For the first equality $O_2(H)\le W$ and if larger than $R$ all conjugations there would preserve the character. For the second, let $K$ be the indicated kernel, containing $R$. Then $H=K N_H(K\cap W)$ by Sylow conjugacy, since $K$ is normal in $H$. If $K\cap W>R$, the normalizer preserves the character on this larger subgroup and hence on $R$. This is impossible since $K$ itself preserves it. In particular (25) applies to $H=N$.

As $Z$ centralizes $R$, it lies in $W$. If $Z\nleq R$, the normal subgroup $C_N(R)$ centralizes every character of $R$ and its intersection with $W$ is larger than $R\cap C_N(R)$. More directly $Z$ itself acts trivially on all those characters, contradicting (25). Thus $z\in Z(R)$.

## 2. Simultaneous interchange at different central involutions

For $y\in\mathcal E=z^N$ put $\lambda_y=\chi_y|R$. They are all nonzero. Each assigned element $u$ of the pair at $y$ normalizes $R$ and operates by the shear
$$
                         r\longmapsto r y^{\lambda_y(r)}.
                                                         \tag{26}
$$
We claim $\lambda_y(y')=0$ for every $y,y'\in\mathcal E$. We first rule out a one-sided interchange. If $\lambda_y(y')=1$ and $\lambda_{y'}(y)=0$, every assigned element $v$ at $y'$ centralizes $y$. Hence $[u,v]\in\langle y\rangle\le Z(R)$. But the two shears (26) do not commute. At an $r$ with $\lambda_{y'}(r)=1$ their two composites differ by $y$. This is impossible.

By conjugating it remains to exclude $\lambda_z(y)=1$. Then $y$ is an involution interchanging the two coordinate planes on $V$, fixing pointwise the graph $D$ of an isomorphism between them. Its three nonzero vectors include $z$. There exists an odd-order element in $C_G(y)$ cycling these vectors. In fact the preimage in $M$ of the normal group of two independent rotations has an odd number of Sylow $3$-subgroups, so some such subgroup is normalized by $y$. It surjects onto the two rotations. On those rotations the interchange fixes a diagonal group of order three, which acts transitively on $D^\#$. An element of this diagonal group lifts to an element fixed by $y$ by odd size of the fiber. Thus the linear form $\chi_y|D$ is constant on the nonzero vectors and must vanish. In particular $\lambda_y(z)=0$, contradicting the one-sided exclusion.

It follows that the four-groups $U_y$ centralize one another. For distinct $y,y'$ their commutators lie both in $\langle y\rangle$ and in $\langle y'\rangle$, and each individual group is abelian. Since they normalize $R$, they generate a normal elementary abelian subgroup of $N$, hence lie in $R$ by (25). We have used reciprocity only on this orbit with all $\lambda_y$ nonzero.

## 3. Abelian subgroups normalized by $R$

Every abelian subgroup $D\le T$ normalized by $R$ lies in $R$. Indeed for $v\in N_D(R)$ and $y\in\mathcal E$ there are two possibilities. If $y\in D$, then $v$ centralizes it and preserves $\lambda_y$. Otherwise
$$
             [[v,R],U_y]\le D\cap\langle y\rangle=1
$$
since $[v,R]\le D\cap R$ and $U_y\le R$. Thus $v$ again preserves $\lambda_y$. By (25), $N_D(R)\le R$, so the normalizer condition on $R$ in $RD$ gives $D\le R$.

In particular $\langle V^C\rangle\le R$ by Theorem C. All the $N$-translates of $V$ are normal in $R$. They commute. In fact, for two such translates $V,V^n$ the initial dimension comparison in [Pairs, §2](Pairs.md) gives equality if they act nontrivially on each other. The image on $V$ lies in $\Delta$ since $V^n\le R\le T$, and the image in the other direction satisfies the conjugate condition. Thus the commutator group, if nontrivial, is an individual fixed line or the full sign-fixed plane in each system. An individual fixed line is not normal in $R$ since the interchange character there is nonzero. Hence $U=U^n$, which implies commutation by Pairs, (9). This proves the assertion by transport.

Finally $W<T$. Otherwise $N$ is a full local through $T$, so lies in $C$ or $M$. Both groups extend $\chi$, by the interchange of the pair in the first case and interchange of the coordinate planes in the second. Thus $N$ could not change $\chi|R$.

## 4. The Thompson subgroup of $W$

Choose $H$ minimal between $W$ and $N$ failing to preserve $\chi|R$. The stabilizer of that character in $H$ is the unique maximal subgroup containing $W$, and its core meets $W$ in $R$ by (25). The group $W$ is Sylow in $H$, $O_2(H)=R$, odd elementary ranks in $H$ are at most two since $H\le N$ is inside a full local, and its nonabelian simple sections are sections of a proper subgroup of $G$. Thus [T17, Primitive, §1 and (R1)](../T17/Primitive.md) applies to this primitive quotient with the same indexed witnesses. In particular each moving irreducible factor costs at least $a=\log_2|A:A\cap R|$ in fixed codimension for any elementary $A\le W$. The proof of (R1) uses the Sylow subgroup of the primitive input here, with no requirement that it be Sylow in $G$.

Set
$$
                  D=\langle U_y:y\in z^H\rangle,\qquad
                  E=\langle y:y\in z^H\rangle\le Z(R).
$$
Then $[D,R]\le E$ and $E$ has a moving factor. Otherwise $O^2(H)$ fixes $E$ by the flag argument and $H=WO^2(H)$ would fix $z$, impossible.

Take an elementary abelian subgroup $A$ of largest order in $W$, $B_*=A\cap R$, and put $b=\log_2|B_*:C_{B_*}(D)|$. Since $C_H(D)$ centralizes the labels and hence stabilizes each character, (25) gives $C_A(D)=C_{B_*}(D)$. Comparing with $C_A(D)D$ gives
$$
               d_D(A)\le a+b,\qquad
               d_D(A)\ge d_D(B_*)+d_E(A)\ge b+a.
$$
The middle bound uses $E\le C_D(B_*)$. For the last bound use the displacements of $B_*$ on $D$. They are spanned as a space of functions on $B_*$ by the simple tensors $y\otimes\lambda_y|B_*$. Their forms span dimension $b$, so their rank is at least $b$ by [Moving, §2](Moving.md).

Suppose $a>0$. Equality holds throughout. A nonzero form $\lambda_y|B_*$ determines its vector $y$ by equality of the tensor bound, so $A$ stabilizes each such $y$ because it centralizes $B_*$. Equality of the middle bound gives
$$
                           C_D(B_*)=E+C_D(A).
$$
For every other $y$ an assigned element $u$ at $y$ belongs to the left side, hence $A$ fixes $u$ modulo $E$. For $g\in A$ the commutation functions on $R$ of $u,u^g$ are therefore equal since $E\le Z(R)$. Their nonzero images are $\langle y\rangle,\langle y^g\rangle$, so $y^g=y$. Now $A$ centralizes all of $E$, contrary to $d_E(A)\ge a$. Hence $a=0$ and $J(W)=J(R)$.

For each $y\in z^N$ choose $n\in N$ transporting $z$ to $y$. The group $V^n$ is elementary and normal in $R$. For a largest elementary $A\le R$ compare $A$ with $C_A(V^n)V^n$. The fixed-codimension bound in Pairs, §2 forces equality and the image of $A$ to have only individual signs or their products in the transported coordinates. In particular $A$ fixes $U_y$ pointwise and contains it by maximality. This proves the last assertion of (24).

## 5. Remaining obstacle and bounds

The larger local $N_G(J(W))$ contains $N$ and $N_T(W)>W$. Thus it also carries a failure of character invariance on the subgroup $R$. Its normal $2$-core lies in $R$. Indeed if that core $Q$ is not contained in $R$, the normalizer of $R$ in $QR$ is larger than $R$, but $N_Q(R)$ is a normal $2$-subgroup of $N_G(R)$ and so lies in $R$. This is a reduction only. The subgroup $R$ need not be normal in the larger local, and applying the primitive cost argument there without such a check would not be justified.

Each choice of a subgroup or character uses a mask or binary function on at most $|G|$ elements. Conjugation, Sylow adjustment, the kernel on the character orbit, transfer and the tensor test are bounded by finite table or binary-matrix calculations as in Moving. Largest failure is selected over the subgroup masks with the conjugating element in the same table. Thus the auxiliary fusion reduction is uniform in $I\Sigma_1$ with the primitive input specified above.
