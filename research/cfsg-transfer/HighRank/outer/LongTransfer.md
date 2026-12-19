# Transfer from the enlarged rotation group

Use [ThreeTori](ThreeTori.md) and only the unrestricted first section of [43](../projective/43-parity.md). We prove that the enlargement $D>T$ in ThreeTori (11) is impossible. This proof allows all the field and determinant lifts of [32](../projective/32-field.md). In particular it does not assume that chosen lifts of the two outer generators commute.

## 1. The two-groups

Keep the letters $V=\langle c,z\rangle$, $d=cz$, $m=(r-\eta)_2\ge8$ and $T,T^+,D,W,W^*$. Choose
$$
              g\in D-T,\qquad g^2=v_c v_d v_z .
$$
The order of $D$ is $m^3$. It is a product of three cyclic groups of order $m$, since $g,v_c,v_d$ generate it and have orders dividing $m$. We shall use
$$
        V=\langle c,d,z\rangle,\qquad
        T=\{x\in D:x^{m/2}\in V\},\qquad
        D/T^+\simeq C_4 .                                     \tag{1}
$$
In fact $g^{m/2}$ is the additional involution $(v_c v_d v_z)^{m/4}$, outside $V$ by ThreeTori (8). The order-four quotient in (1) has unique involution coset $T-T^+$.

Write $P=W\langle h_z\rangle$, the subgroup of $W^*$ fixing $z$. It is Sylow in $W^*$ since $W^*/W$ is the full symmetric group on the three nonidentity points. By [43 §1](../projective/43-parity.md) it lifts isomorphically through the odd kernel to a Sylow subgroup in $G$. We use the same letters in that subgroup. All statements at $X_z=C_G(z)/O(C_G(z))$ can equally be checked by projection from this lifted subgroup, which remains injective there.

Recall that $W/D$ acts on the three $v_a$ by common odd powers up to individual signs. Write $E$ for the four of even sign changes. We need the more precise assertion
$$
 \begin{split}
      & W=D\, C_W(t),\\
      &\ker\!\left(W/D\longrightarrow
               (\mathbf Z/m\mathbf Z)^\times/\{\pm1\}\right)=E .   \tag{2}
 \end{split}
$$
Indeed $s_z=t v_c$ lies in the reflection coset in $T_z\triangleleft W$, so $[s_z,W]\le A_z$. Also $[v_c,W]\le\langle v_c^2\rangle\le A_z$. Hence $[t,W]\le A_z$. The displacement subgroup $[T,t]=\langle v_c^2,v_d^2\rangle$ has index two in $A_z$. The displacement of $g$ supplies the other coset by ThreeTori §7. Since $D$ is abelian, its displacements form the full $A_z$, proving the first assertion.

For the second, take the two-part $f_0$ of the pure field image at $t$, that is, the field image with trivial determinant label. It contains the involutory field change. The Sylow subgroup at $t$ centralizing $V$ has order $4m f_0$. To verify this directly, its projective inner part is the dihedral group of order $2m$, the central kernel has order two and the pure field subgroup preserves the two field nonlabels separately. The remaining determinant coset, if present, interchanges them by [33 §2](../projective/33-fours.md). These counts give the full two-part of $C_G(V,t)$ since the chosen standard Sylow subgroup at $t$ normalizes $V$ and contains the indicated subgroup with index at most two, with the interchange realized when this index is two. Odd-kernel matching therefore gives $|C_W(t)|=4m f_0$. We have $|C_D(t)|=2m$ from (7) and §7 of ThreeTori. More explicitly $C_T(t)=\langle v_z,c\rangle$, and $gT$ has no fixed point since $[g,t]\notin[T,t]$. Thus
$$
                 |W/D|=2f_0\le m .
$$
The signed field generator of the pure subgroup acts on $v_z=tp$ by a power of order $f_0/2$ modulo $m$ and the signs, by [32 §2](../projective/32-field.md). Indeed its adjusted exponent is $1\bmod 4$ and has order $f_0$ modulo $2m$ with involutory power $1+m$. This proves (2) by the four even signs already present. The quotient by these signs is cyclic, of order at most $m/4$.

## 2. A determinant homomorphism

The image of $P$ at $X_z$ acts on the two components with product $K_z$, because its members preserve $V$. Use the actions on their projective quotients, identifying the coordinates by an interchange. Define
$$
                     \lambda:P\longrightarrow C_2              \tag{3}
$$
as the sum of the two determinant labels. This is a homomorphism since the field group preserves square parity and the interchange preserves the sum. It is independent of the identification used for the second coordinate: changing that identification conjugates the permutation action on the product by a change of basis in that coordinate, and the sum is a homomorphism on the whole wreath product.

On $D$, the kernel of $\lambda$ is exactly $T$. Indeed in each of the three charts the projective image of $D$ is the full product of the two cyclic rotation groups of order $m$, by the kernel order $m$ of ThreeTori §§4–6. The subgroup $T$ gives precisely the pairs of like parity, by (6) there and transport of $T$ to the third chart. We also have $\lambda(t)=0$ since $t=s_z v_c^{-1}$ with $s_z$ in the special linear product, and $\lambda(h_z)=0$ since this is an individual inner lift.

We will need the following local test.

**Lemma.** If $x\in P-W$ has order two, then $\lambda(x)=0$.

Suppose instead that the two determinant labels are unequal. An interchange is impossible since the square would have nontrivial determinant on each component. One individual action is therefore an involution of odd determinant. It is projective linear: an involution with nontrivial field part has the quadratic field action and can be represented by a semilinear matrix whose square is scalar. That scalar is fixed by the field action by commuting with the matrix. Rescale by a norm preimage to make the square one. Its fixed vectors contain a basis, since $v+Fv$ and $\alpha(v-Fv)$ are fixed for a semilinear involution $F$ and a nonzero $\alpha$ negated by the field change. Thus the action is conjugate to the pure field involution, of trivial determinant label.

Write $x=h_z w$ with $w\in W$. Both $x,w$ preserve each of the two components at $z$. On the individual axis just considered, $x$ acts by a sign, since a linear projectivity normalizing that torus preserves its eigenline pair. The lift to the perfect special group is unique, so the same sign holds on the full axis of order $m$. The action of $h_z$ on the axes is also by signs. On the other hand $w$ acts on $v_c,v_d$ by the same power, since it preserves each of the two cyclic axes of $A_z$ in ThreeTori (13). Hence this power is $1$ or $-1$ modulo $m$. By (2) the image of $w$ is an even sign change. Its two equal signs at $c,d$ imply $w\in D\langle t\rangle$.

Now $h_z$ centralizes $D/T^+$, since $[D,h_z]\le A_z$. To check this inclusion in $X_z$, the commutator with the individual lift lies in its component and centralizes the two-primary rotations there, so belongs to the torus. In the common odd quotient only the two-part remains. Also $[D,t]\le A_z$ by §1. The elements $h_z,t$ have squares in $T^+$ and $[h_z,t]\in A_z$ by ThreeTori §7. Thus if $x=h_z t^\delta u$ with $u\in D$, its square is $u^2$ modulo $T^+$. The equation $x^2=1$ implies $u\in T$ by (1), contrary to $\lambda(x)\ne0$. This proves the lemma.

## 3. Abelian subgroups with two large cyclic factors

Suppose
$$
      B\le P,\qquad B\simeq C_m\times C_m\times C_s,
                 \qquad 2\le s\mid m.                          \tag{4}
$$
We prove two facts.

1. If $s=m$ then $B=D$.
2. For any $s$ as in (4), $\lambda$ vanishes on all elements of $B$ of order less than $m$.

Put $R=BD/D$, $R_0=R\cap(W/D)$. The key inequality, since $B\cap D\le C_D(R)$, is
$$
                       2m^2\le |B|\le |C_D(R)|\,|R| .         \tag{5}
$$
Always $|R|\le m$. This is immediate from (2) when $R=R_0$. Otherwise the element outside $W/D$ interchanges two signs, so $|R_0\cap E|\le2$ by abelianness of $R$. The cyclic projection in (2) gives $|R_0|\le m/2$.

No nonidentity member of $E$ belongs to $R$. Otherwise $|C_D(R)|\le 2m$ by $C_D(t)$ in §1 and transport of the even signs by $W^*$. Equality throughout (5) would force $|R|=m$ and $C_D(R)$ the entire indicated fixed group, containing $V$. Thus $R\le W/D$ since every member outside moves $V$. We would have $R=W/D$ and hence all even signs fix $C_D(R)$, whereas their simultaneous fixed group is $V$ by (7) of ThreeTori and the individual fixed-group calculations. This is impossible, including at $m=8$.

Suppose $R_0\ne1$. By (2) it is cyclic of order $h$ with $2\le h\le m/4$. A generator $b$ gives the powers
$$
                        (\pm u,\pm u,\pm u)
$$
on $v_c,v_d,v_z$, with $u\equiv1\bmod4$ of order $h$ modulo $m$. We have $(u-1)_2=m/h$ and $(u+1)_2=2$, by repeated squaring.

First suppose a negative sign occurs. No element of $D-T$ is fixed by $b$, since its square has three odd exponents and the displacement at a negative coordinate has two-part two. This is incompatible with being zero or $m/2$ modulo $m$, since $m\ge8$. The fixed group on $T$ has order at most $2(m/h)^2$. Indeed in the three cyclic coordinates of (8) in ThreeTori, fixedness means all displacements are zero or all are the half-turn. There are at most twice the product of the three separate kernel sizes before dividing by the central relation of order two. A negative coordinate gives size two, a positive one $m/h\ge4$. Thus (5) would require
$$
                     2m^2\le 2(m/h)^2\,2h .
$$
This forces $h=2$ and $|R|=2h$. There is then an element outside $W/D$ moving $V$, so the bound for the fixed group decreases strictly, since $V\le C_D(b)$. This is a contradiction.

Now suppose all three signs are positive. Again $C_D(b)\le T$. One direct check, including the subtle case $h=2$, uses the component tori in the chart at $c$. Lift $W$ through (2) of ThreeTori to a Sylow two-subgroup there. In the two projective coordinates the elements of $D-T$ have opposite rotation parities. At least one projects to a rotation of order $m$. The action of $b$ preserves both axes and raises each individual special linear rotation to the power $u$. The same exponent acts on its projective overtorus of order $m$: in a diagonal basis the semilinear action on both cyclic groups is the field exponent with the sign from the eigenline permutation. In the nonsplit case with odd field degree there is only a sign at two. Thus a projection of order $m$ cannot be fixed. 

The fixed subgroup of $T$ for this scalar action has order at most $(m/h)^3$ and exponent at most $m/h$. In fact the exponents of its representatives are all $0$ modulo $h$ or all $h/2$ modulo $h$, and the resulting triple of half-turns vanishes. If $R=R_0$, the homomorphism from the two cyclic factors of order $m$ in (4) to a cyclic group has a kernel element of order $m$. For example offset the image of one generator by an appropriate multiple of the other having largest image order. This contradicts the exponent bound for $B\cap D$. If $|R|=2h$, an element of $R-R_0$ moves $c$ to $d$ and consequently fixes no nonidentity element of $\langle v_c^h\rangle$, a cyclic subgroup of order $m/h$ in $C_D(b)$. Its fixed group there has index at least $m/h$. We obtain
$$
                  |B|\le (m/h)^2\,2h<2m^2,
$$
again impossible. This proves $R_0=1$.

If $R=1$ both assertions follow immediately from (1), since every element outside $T$ in $D$ has order $m$. Otherwise $R$ has order two and interchanges $c,d$. Its displacement on $\langle v_c\rangle$ is injective, so $|C_D(R)|\le m^2$. Equality is forced by (5), and $B$ has order $2m^2$, hence $s=2$. The displacement map on $D$ then has cyclic image of order $m$ and kernel $B\cap D$, since the image on $\langle v_c\rangle$ already has this order. It follows that $B\cap D\simeq C_m^2$ by splitting off that cyclic factor of $D$. In particular there is an involution of $B$ outside $D$ by comparing the numbers of elements of square one. It belongs to $P-W$, so the lemma of §2 gives value zero on it. Every element in $B$ of order less than $m$ is the product of its possible factor in this involution and a member of $B\cap D$ of order less than $m$. This proves both claims.

## 4. Preservation of the marked four

We now show that
$$
                            N_G(D)\le N_G(V).                   \tag{6}
$$
First, in $W$ we have $C_W(A_z)=D$. Indeed an element in that centralizer has equal trivial exponents on $v_c,v_d$ by comparison on the directions in (13) of ThreeTori. By (2) its remaining exponent is also trivial. In $X_z$ the centralizer of the product $K_z$ centralizes $V$ (the other two points occur inside the same product), so it maps in the chart (2) of ThreeTori into $C_W(A_z)=D$ with odd kernel. Its Sylow subgroups at two are abelian. In particular there is no third component of $X_z$ isomorphic to either of the two selected components, which have nonabelian Sylow subgroups by the special linear matrices of ThreeTori §1. Hence $K_z$ is normal in $X_z$.

In this chart, the image of $D$ in $X_z$ meets $K_z$ in the full rotation subgroup $A_z$ of order $m^2/2$. To see this, $D$ contains the two rotations and centralizes them. In $K_z$ their common centralizer is the product of their individual tori, giving the claimed intersection. All statements on the chosen two-subgroups lift exactly through odd kernels, as in ThreeTori §4. Consequently every member of $N_G(D)\cap H_z$ preserves $V=\Omega_1(A_z)$ by projection and injectivity on $D$.

The entire symmetric action on $V^\#$ is realized by $N_G(D)\cap N_G(V)$. Indeed $D$ is normal in $W^*$, so lifts of its transporters can be adjusted by the normal odd kernel to preserve the chosen copy of $D$, without changing their action on $V$. It follows that the stabilizer of any one of the three points in $N_G(D)$ preserves $V$. Now $V$ and any translate under $N_G(D)$ lie in $\Omega_1(D)$ of dimension three, so meet nontrivially. Adjusting the source point of a common member to its target by the symmetric action gives (6).

## 5. Transfer

Use transfer of (3) from $P$ to $G$ and evaluate it at $g$ from §1. Split the right cosets of $P$ into orbits for right multiplication by $D$. On an orbit through $Px$ put
$$
                           I=D\cap x^{-1}Px .
$$
Every cycle of $g$ on this orbit has length $l=|gI|$ in the abelian quotient $D/I$. Its contribution is $\lambda(x g^l x^{-1})$ in additive notation, independently of the coset chosen in the orbit, by commutation in $D$. The orbit contributes zero if it has more than one cycle, since their count is a power of two. If $l=m$ it also contributes zero.

In the remaining case $D/I$ is cyclic of order $l<m$ generated by $gI$. Thus $I$ is a product of two groups of order $m$ and a cyclic group of order $m/l$: take $g$ as one of the three basis generators and offset the others by powers of $g$ to put them in the kernel. For $l>1$, apply §3 to $xIx^{-1}\le P$ and its member $xg^lx^{-1}$, whose order is less than $m$. Its contribution is again zero.

Only orbits of length one remain. For those orbits $xDx^{-1}\le P$, so by §3 this subgroup equals $D$. Equations (1) and (6) give $xgx^{-1}\in D-T$, contributing one by §2. There are an odd number of these orbits since $[G:P]$ is odd. Transfer gives a nontrivial homomorphism $G\to C_2$, contrary to simplicity.

The subgroup and coset arguments use only the initial table and the groups in the cited chart construction. The three-generator basis change, counts and field signs use powers bounded by $2m$ and products of at most three cyclic orders bounded by $m$. The transfer calculation is the cycle definition in [I.2](../../OddOrder/02-solvable.tex), with no search for a fusion system or a classification of Sylow subgroups beyond the indicated local inputs.
