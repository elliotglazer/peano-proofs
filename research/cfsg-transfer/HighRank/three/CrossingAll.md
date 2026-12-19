# Crossing is impossible in arbitrary class

Keep the strong elementary hypotheses of [Derived](Derived.md), with no assumption on $U'$ or the class of $U$. Write $Z=\Omega_1 Z(T)\le A=\Omega_1 Z(U)$. Call an involution controlled if its entire centralizer in $G$ lies in $H$.

Assume $N_G(T)\le H$, and take any escaping $X$ through $T$ as in [Primitive, §4](Primitive.md) with
$$
       R=O_2(X),\qquad M=X\cap H,\qquad E=\langle Z^X\rangle
                                             \le\Omega_1 Z(R).
$$
Assume $C_G(Z)\le H$, so the action kernel of $E$ lies in the core of $M$ and $C_T(E)=R$.

**Theorem.** Each of the following conditions implies $E\le U$.

* $C_A(P)\ne1$.
* Every nonidentity member of $Z$ is controlled.

Both imply the centralizer condition on $Z$. The second also gives $N_G(T)\le H$ by choosing the controlled set $Z$ if it is normalized by a plane of $P$, as happens whenever $r_3(C_P(A))\ge2$. The proof only assumes the existence of $X$ with the stated inputs, so it can also be applied in alternative constructions supplying them.

Suppose $e\in E\setminus U$ and write $s=\pi(e)\in\Sigma$. We use $e$ for the actual operator and $s$ for the sign operator on the lifted $P$ via $T_1$.

## 1. A moved sign induces a transvection

Suppose $s$ acts nontrivially on $\bar P=P/C_P(A)$. As in [PlaneKernel, §1](PlaneKernel.md) choose $a\in P$ of simultaneous sign, inverted by $s$ and with nontrivial image in $\bar P$. This uses the top sign lift with the kernel fixed, followed by a difference. Put $D=[A,a]$. The involution $e$ interchanges nontrivial opposite weights of $a$ on $D$. Thus $D_0=[D,e]=C_D(e)$, and $D=D_0\oplus D_0^a$. The positive kernel in $E$ of the sign on $a$ fixes $D_0\le E$ and commutes with the action of $a$ on $A$, so fixes $D$. Therefore $DR/R$ is nontrivial elementary and has displacement one on $E$.

Apply Primitive, §§1–3 and [CentralStrict, §1](CentralStrict.md) from its use of an offender only. The latter conclusion follows from strong embedding and the kernel condition here. We obtain $X/R=\operatorname{SL}_2(2^n)$, $n$ odd, and the offender must be the full translations of displacement $n$. Thus $n=1$, and
$$
     X/R=S_3,\qquad E=C_E(X)\oplus E_0,\qquad
            E_0\text{ a natural plane},\qquad |Z:C_E(X)|=2.
$$
In particular $[A,e]=[E,T]=\langle l\rangle$ has order two and belongs to $Z$. The transvection on $A$ acts nontrivially on $\bar P$, so the $P$-orbit of $l$ consists of the three nonzero vectors of a plane by the transvection calculation in [KernelLine, §3](KernelLine.md). This calculation uses only the transvection and odd products on $A$. Thus $P$ moves $l$, and a plane of $P$ centralizes $l$.

If $C_A(P)\ne1$, take $1\ne z\in C_A(P)\cap Z$ by the fixed-vector argument. The whole plane $\langle z,l\rangle$ is centralized by a plane of $P$ and hence all three nonidentity members are controlled. This contradicts $|Z:C_E(X)|=2$ since $X$ escapes.

Suppose instead every nonidentity member of $Z$ is controlled. Then $C_E(X)=1$ and $Z=\langle l\rangle$. As $U'\ne1$ by [Lifts, §3](Lifts.md) and $U'$ is normal in $T$, it meets $Z$ nontrivially, so $l\in U'$. But $[U,e]\le[E,T]\le Z(U)$, hence $e$ centralizes $U'$. We also have $[P,s]\le C_P(U/Z(U))$. Indeed the action of a lift of $s$ in $T_1$ on $U/Z(U)$ is inner, since it differs from $e$ by an element of $U$. The inner automorphisms form a normal 2-group. An inner automorphism normalizing the odd image of $P$ centralizes that image. This proves the inclusion, and $[P,s]$ therefore centralizes $U'$ since central factors do not change commutators. Yet on $A$ this subgroup contains in its image the products of the transvection with its $P$-conjugates, some of which cycle the three nonzero vectors of the plane of $l$. This is impossible.

## 2. Producing the class-two subgroup without a class bound

Now $s$ centralizes $\bar P$. Choose an order-three sign vector $a$ inverted by $s$ from the order-three layer of an invariant self-centralizing abelian normal subgroup of $P$, as in [Crossing, §2](Crossing.md). Such $a$ centralizes $A$ by inversion and thus fixes $Z(U)$ pointwise. Put
$$
                  L=[U,a],\qquad D=L\cap E .
$$
Here $L$ is nontrivial by $C_G(U)\le U$, is normal in $T$ and satisfies $L=[L,a]$. The subgroup $D$ is elementary abelian and normal in $U$. In fact
$$
                               L=D D^a .                            \tag{1}
$$
Consider the binary quotient $V_0=L/(\Phi(L)[L,U])$. The action of $a$ on it has no fixed vector by coprime decomposition. Since $U$ acts trivially there, $e$ inverts the action of $a$. The displacement of $e$ on $V_0$ is contained in the image of $D$ by $[L,e]\le L\cap E$. That displacement and its $a$-translate span $V_0$, since on scalar extension the two spaces are the graphs of the opposite-weight exchanges and their translates by two different eigenvalues. Equivalently the sum of the two displacements is $a$-invariant by $1+a+a^2=0$, and on the quotient $e$ is trivial so $a$ is its own inverse.

Both $D$ and $D^a$ are normal in $U$. If $DD^a<L$, the nonzero group $L/DD^a$ has nonzero binary Frattini quotient on which $U$ acts. Its coinvariants are nonzero, by the fixed-vector argument on the dual. This contradicts the spanning just proved on $V_0$. Thus (1) follows without initially assuming that $e$ inverts the action of $a$ on $L/\Phi(L)$.

As the two factors are abelian and mutually normalizing, $L'\le D\cap D^a\le Z(L)$ is elementary and $L/L'$ is elementary. On this last quotient, $1+a+a^2=0$. Moreover
$$
                      [L',a]=1,\qquad Z(L)=L'.                     \tag{2}
$$
For the first equality, if $x,y\in D$, then modulo $L'$ the element $x^{a^2}$ equals $x x^a$, and likewise for $y$. Their commutation implies $[x,y^a]=[x^a,y]$ since the commutators have order at most two. But $[x,y^a]^a=[x^a,y^{a^2}]=[x^a,y]$. These commutators generate $L'$. For the second equality the fixed subgroup of $a$ on $Z(L)$ is already contained in $L'$ by the fixed-point-free action on $L/L'$. If $[Z(L),a]\ne1$, this moving abelian 2-group is normalized by $C_U(a)$. It has a nonidentity involution fixed there and hence central in $U=L C_U(a)$. This contradicts the fixed action of $a$ on $Z(U)$.

## 3. The operator on the new subgroup

The product $L C_U(a)$ is not assumed to have commuting factors. On $V_1=L/Z(L)$ the operator of any $u\in U$ nevertheless commutes with the action of $a$. Indeed $u$ is a product of an element of $L$ acting trivially there and an element of $C_U(a)$. Hence each element of $E$ acts by inverting or centralizing the action of $a$ according to its sign. We can repeat [Crossing, §§3–4](Crossing.md) with these precise changes.

For a negative $x\in E$ we have $[V_1,x]=C_{V_1}(x)$ of dimension $d=\frac12\dim V_1$, totally singular by $[L,x]\le D$. Since $a$ fixes $Z(L)$, the pairing cancellation on opposite weights in Crossing gives that $x$ centralizes $Z(L)$. The negative elements generate $E$, hence $Z(L)\le R$. Now $D$ projects exactly onto $[V_1,e]$, since $e$ centralizes $D$ and the reverse inclusion follows by commutation with $L$. This fixed subspace and its $a$-translate span $V_1$ and are totally singular. Each positive member of $E$ fixes both pointwise by its action on $a$.

If $b$ is a positive member of $E$, write $b=l c t$ with $l\in L$, $c\in C_U(a)$ and $t\in T_1$ centralizing $a$. The element $ct$ acts trivially on $V_1$ since $b$ does. Its displacements on $L$ are therefore a homomorphism into $Z(L)$, invariant under $a$ by (2). Since $L=[L,a]$, it centralizes $L$. Hence $b$ acts on $L$ as an inner automorphism. The corresponding vector in $V_1$ is perpendicular to the image of $D$, and belongs to that image because it equals its own perpendicular by the two totally singular summands and zero radical. Thus the positive kernel of $E$ has image on $L$ of order at most $2^d$.

As in Crossing, $L\cap R$ projects onto exactly the image of $D$ in $V_1$. It follows that $LR/R$ is elementary of rank $d$, normal in $T/R$, and has displacement on $E$ at most $d+1$. The map $E\to\Sigma$ is nonzero and fixed by $M$, and one of its coordinates is moved by $X$ since it vanishes on $Z$ which generates $E$ under $X$. Thus [Hyperplane](Hyperplane.md) excludes $d\ge3$. The alternating form $[v,w^a]$ on the image of $D$ with values in $Z(L)$ spans $Z(L)$ as in Crossing, §4. It excludes $d=1$ and forces $|Z(L)|=2$ for $d=2$. At $d=2$ each member of $L$ has displacement at most one on the positive kernel by the inner action, hence at most two on $E$, excluded by Crossing, §1. This completes the proof.

### Checks

* In the production of (1) the action is first computed modulo $[L,U]$. The action on $L/Z(L)$ is verified separately only after the class bound on $L$ is proved.
* Normality of $D$ in $U$ is automatic for $D=L\cap E$. There is no assumption that the subgroup $[L,e]$ alone is normal in $U$.
* No assumption that $C_U(a)$ centralizes $L$ is needed. In the final estimate the combined positive operator $ct$ is shown to centralize $L$ using its trivial action on $V_1$.
