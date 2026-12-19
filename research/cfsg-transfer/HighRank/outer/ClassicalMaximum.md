# Recognition from a maximal odd classical component

## 1. Statement

Let $G$ be finite nonabelian simple. For each involution $i$ put
$$
 H_i=C_G(i),\quad U_i=O_{2'}(H_i),\quad X_i=H_i/U_i,\quad
 \pi_i:H_i\to X_i .
$$
Assume at least one $X_i$ has a component, and let
$$
           m=\max_{i,M}|M/Z(M)|\qquad(M\text{ a component of }X_i).
$$
Suppose some component attaining $m$ has simple quotient $S(V)$ in one of the four odd classical families of [ClassicalCharts §1](ClassicalCharts.md), in either of its two ranges and with the corresponding proper-section witnesses. In particular one may take

* $4\mid\ell$, $\ell\ge4096$, $\dim V=n\ge256\ell+24$, nonalternating and nonindexed proper simple sections of order at most $2^{\ell/8}$, or
* $B\ge8!$, $n\ge160$, $q\ge(2+(512!)^2+512^{1024}+B!)^8$, with that order bound replaced by $B$.

In addition [SmallFields §6](SmallFields.md) permits $n\ge160$ and **all odd** $q$ if every nonabelian simple section of a proper subgroup is alternating, has an indexed Lie witness or has order at most $2^{740}$. As there the explicit residual tests suffice. The field parameter $q$ is odd, the unitary matrix field has order $q^2$ and formed spaces are nonsingular.

**Theorem.** Then $G\cong S(V\oplus D)$ of the same family and field for some $D$ of dimension one or two, necessarily two in symplectic type. In the formed families use a perpendicular sum with $D$ nonsingular. In the ambient group some involution $t$ acts as the projective sign on $D$ and some component of $X_t$ has simple quotient $S(V)$.

In particular neither normality nor the rank-one centralizer at the initially given component is a hypothesis. The involution selected in the proof can differ from the initial one. There is no requirement on ties for the maximum at other simple types.

## 2. Selection on a single type

Put $S=S(V)$. By [ClassicalLift §1](../lifting/ClassicalLift.md), [LongField §1](../lifting/LongField.md) or [SmallFields §6](SmallFields.md) the last derived subgroup of the preimage of **every** component of type $S$ is quasisimple and centralizes $U_i$. It is subnormal in $H_i$ and maps onto the component. Conversely an actual component of $H_i$ of this type centralizes the odd core, projects to a component and equals this lift by perfectness and odd-order solvability. The next step uses the unconditional action theorem in [FixedAction §8](FixedAction.md).

We detail the selection to specify exactly how much of [Selection §§1–2](../lifting/Selection.md) and [Components §§3–4](../../B5/Components.md) is needed. Only comparisons with $S$ enter. Among pairs $(a,K)$ with $K$ an actual component of $H_a$ over $S$, maximize $|K|$, then the rank $d$ of an elementary abelian $A\le C_G(K)$ containing $a$. Put $s=r_2(K)$. We have $s\ge2$ by the disjoint involution lifts in [ClassicalCharts §2](ClassicalCharts.md). Those constructions in a quasisimple cover use only the simple coordinates, without any normality in $X_a$.

Call an involution $b\in C_G(K)$ good if $K$ is a component of $H_b$. Given a good $a'$ commuting with $b\ne a'$, restriction makes $K$ a component of $H_{a'}\cap H_b$. The intersection maps onto $C_{X_b}(\pi_b(a'))$ by odd-fiber lifting. Thus $\pi_b(K)$ projects to a component modulo its odd core, since the original $K$ is quasisimple and has odd kernel in the full composite map. FixedAction §8 places $\pi_b(K)$ in the layer of $X_b$. On a single supporting component the simple projection has order at least $m$, hence is full by maximality. On a pair interchanged by $a'$ it is the full diagonal. Thus every supporting component is of type $S$. They all lift as just proved. Consequently $K$ is in their actual product, since the quotient after adjoining $U_b$ is solvable. The fixed-group argument of Components §3.2 gives either goodness of $b$ or
$$
                K=\{xx^{a'}:x\in L\}
$$
for actual components $L,L^{a'}$ of $H_b$. These are precisely the components of $H_b$ not centralized by $K$. The surjection $L\to K$ is an isomorphism by the first maximization, and $L\cap L^{a'}$ has odd order since otherwise $a'$ would fix an involution in that central intersection, killed by the map.

For $b\in A^\#$ a failure of goodness forces $A$ to act on this pair with kernel $A_0$ of index two containing $b$, since $a$ interchanges them and $b$ is central in $H_b$. The kernel centralizes both factors by projecting the pointwise fixed diagonal and using perfectness to remove central displacements. Also $A_0\cap L^{a}=1$ since its elements are fixed by $a$. In $C_G(L)$ we now have $A_0$ times an elementary group of rank $s$ in $L^a$, containing $b$ and of rank $d-1+s>d$, impossible.

Goodness propagates to every involution of $C_G(K)$ by Components §§4.2–4.3. For clarity, if $d\le s$ the same argument with just $b$ and the rank-$s$ group excludes the pair whenever $b$ commutes with a good involution. Use a central involution in a Sylow group containing $a$. For $d>s$ an involution centralizing a good four is good since three interchanges of the same intrinsic pair cannot multiply to the identity. In a Sylow group $P\ge A$ of $C_G(K)$ take the normal four $F$ of Components §4.3. Then $T=C_P(F)$ has index at most two, $T\cap A$ contains a good four and so all involutions of $F$, then of $T$, are good. For an involution $v$ outside $T$ the fixed coset calculation there gives $|C_T(v)|\ge4$ with a central involution $z\in F\cap Z(P)$. Either $v$ centralizes a good four or $z$ is a square in $C_T(v)$, preventing the interchange at $v$ by $z$. Sylow conjugacy gives the claim. We have proved universality, meaning $K$ is a component of the centralizer of every involution centralizing it.

## 3. A short block test

Here is a separate sufficient condition for a universal quasisimple $K$ in a nonabelian simple group to have no distinct commuting conjugate. It uses the attachment argument of [Blocks §§1,4](../../B5/Blocks.md) and a variation of [CommutingMates §4](CommutingMates.md) allowing arbitrary intersections of the centers. The conditions are

1. every automorphism of $K$ of order dividing two fixes a four pointwise,
2. for every four acting on $K$ the fixed groups of its three involutions generate $K$,
3. there are noncentral involutions $a,c,b_0\in K$, with $a,c$ commuting and $ac$ noncentral, such that no automorphism of $K$ carries $a$ to $b_0$.

In particular the four $\langle a,c\rangle$ consists off the identity of noncentral involutions.

Assume there are commuting conjugates. Equality or commutation on the conjugates is an equivalence relation since two commuting with a third are components at an involution of that third and so are equal or commute. Call the classes blocks $i$, their products $D_i$, their stabilizers $N_i$, and their members factors. All blocks have the same size $k\ge2$ and there are at least two blocks by simplicity. Each $D_i/Z(D_i)$ has the direct simple coordinates of its factors. An involution centralizing a factor attaches to its unique block, by the same component comparison, and its centralizer stabilizes that block. In particular every factor involution attaches to its own block by centralizing a second factor. A noncentral involution of one factor belongs to no other factor there. Thus its centralizer stabilizes that individual factor as well.

**No factor $A$ of $i$ is contained in $N_j$ for $j\ne i$.** Otherwise choose a noncentral involution $x\in A$ acting with a nonempty proper orbit on the factors of $j$. For $k>2$ any such involution works. For $k=2$ use the kernel on the two factors in the four of condition 3. The product of the orbit contains an involution $v$ fixed by $x$, by parity. It centralizes a spare factor and attaches to $j$. It normalizes $A$ by centralizing $x$, and cannot centralize $A$ by unique attachment. Then $[A,v]\le A\cap D_j$ is noncentral in $A$, since central displacements on a perfect group vanish. As $A$ normalizes $D_j$, quasisimplicity gives $A\le D_j$. In particular $A$ normalizes a single factor $B$ there. Repeating with $v\in B$ fixed by $x$ gives $A\le B$, impossible by equal orders and distinct blocks.

**Every noncentral factor involution fixes only its own block.** For $x\in A$ as above, suppose it fixes $j\ne i$. If it normalizes a factor $B$ there, choose a four $F\le C_B(x)$ by condition 1. It normalizes $A$. For each $v\in F^\#$, $C_A(v)\le N_j$ by attachment. Condition 2 forces $A\le N_j$, just excluded. If instead $x$ interchanges $B$ and $B^x$, then for every noncentral involution $v\in B$,
$$
                         xx^v=v^xv
$$
is an involution because $B^x,B$ commute and their intersection is central. Thus $x^v$ centralizes $x$ and normalizes $A$. By the preceding fixed-factor argument this forces $i^v=i$, since $x^v$ is a noncentral factor involution of $i^v$. Noncentral involutions generate $B$ by quasisimplicity. This gives $B\le N_i$, again impossible.

**The two involution classes give a contradiction.** Take $a,c$ in the factor $A$ at $i$, and take $b$ in a factor $B$ at $j\ne i$, obtained from $b_0\in A$ by a conjugation carrying $A$ onto $B$. The elements $a,b$ are not conjugate in $G$. A conjugation would transport their attached blocks and the unique factors containing them, hence induce the forbidden automorphism in condition 3 after reversing the chosen identification.

For noncentral factor involutions $x\in A,b\in B$ with $|xb|=2d$, put $w=(xb)^d$. This involution centralizes $x,b$ and fixes both blocks. The reflections $xw,bw$ are each conjugate to one of $x,b$ by the elementary dihedral calculation. They fix $i,j$ respectively and are therefore noncentral factor involutions at those respective blocks. Also $xw$ cannot belong to $A$, since otherwise $w$ would be a factor involution at $i$, forcing $b$ to fix $i$. Likewise $bw$ belongs to a different factor from $B$. If $k>2$ the element $w=x(xw)$ centralizes a spare factor, again forcing $b$ to fix $i$. Apply this with $x=a$, possible since involutions with odd-order product are conjugate. Hence $k=2$, and
$$
                      w=aa'=bb'
$$
with $a',b'$ noncentral involutions in the other factors at the two blocks.

Now $c$ centralizes $w$ and $cw=(ca)a'$ is noncentral on both coordinates of $D_i$. It is not conjugate to $bw=b'$ since a conjugate would be a noncentral factor involution, whose only fixed block would have to be $i$, whereas its support there would have size one. Consequently $cb$ has even order, since an odd product would conjugate $c$ to $b$ inside $C_G(w)$. Its midpoint $u$ has $u=cc'=bb''$ by the preceding argument, with $b''$ in the same other factor as $b'$. As $w$ centralizes $c,b$, it centralizes $u$. Also $u\ne w$ by the two-coordinate support of $cw$. Thus $wu=b'b''$ is a factor involution at $j$ centralized by $c$. This forces $c$ to fix $j$, the final contradiction. No uniqueness of the fixed block of a **central** factor involution was required.

## 4. Verifying the conditions

For condition 1, if the induced automorphism on $S$ is trivial then so is the automorphism on $K$ by perfectness. Otherwise use the fixed-group list of [TypeAFactors §3](TypeAFactors.md). There is a natural fixed special block on a space of dimension at least $n/2$ over an odd parameter. Its special image is perfect and the terminal derived subgroup in its preimage in $K$ maps onto it with central kernel. The automorphism fixes this subgroup pointwise since it acts trivially modulo that kernel. The subgroup is quasisimple and contains a four by the disjoint support-eight signs of ClassicalCharts §2, constructed in its own natural coordinates. This works for a dual or quadratic restriction equally, since only the abstract central extension of the special image is needed.

Condition 2 is [FixedGeneration §1](FixedGeneration.md) for arbitrary covers. For condition 3 take $a,c$ over two disjoint eight-spaces and $b_0$ over a sixteen-space. The lifts commute by ClassicalCharts §2. The simple coordinates of all four involutions $a,c,ac,b_0$ are nontrivial. The unordered eigenspace dimensions of $a$ and $b_0$ are different since $n\ge160$. The natural automorphism descriptions cited in FixedGeneration preserve these unordered dimensions, also under a semilinear change, inverse transpose or multiplication of a representative by a scalar. Thus the three conditions hold.

## 5. From standardness to the charts

Write $C=C_G(K)$ and $N=N_G(K)$. By universality, an involution in $C\cap C^g$ makes $K,K^g$ components of the same centralizer, so they coincide by §3. Thus $N=N_G(C)$ since $C$ is even, and the intersection has odd order outside $N$. The centralizer of any involution in $C$ lies in $N$.

If $r_2(C)\ge2$ apply [Four §§1–4](../standard/Four.md). Its four crossing would give $F\le C\cap N_G(K^g)$ for $g\notin N$, with $F$ a four. Each $C_{K^g}(v)$ for $v\in F^\#$ lies in $N$, whence $K^g\le N$ by condition 2. Since $C$ is normal in $N$, $[K^g,v]\le K^g\cap C$. Each $v$ acts nontrivially on $K^g$ by the odd intersection, so this is noncentral in $K^g$ by perfectness. Quasisimplicity now gives $K^g\le C$, impossible. In the other alternative of Four all central involutions of $K$ form a single $N$-orbit of odd size greater than one. This contradicts [Separation §§2–3](Separation.md) since outside split dimension eight every odd-order automorphism fixes these central involutions. Thus $r_2(C)=1$.

Take $t=a$ from the **selection in §2**, without requiring $t$ to be one of the signs used in §4. Then $H_t\le N$ and $M_t=\pi_t(K)$ is normal in $X_t$. For $h\in H_t$ inducing an element centralizing $M_t$ we have
$$
                         [K,h]\le K\cap U_t\le Z(K).
$$
These displacements are trivial. Thus $C_{X_t}(M_t)=\pi_t(C\cap H_t)$ has rank one by lifting a Sylow subgroup through the odd kernel and using the surviving involution $t$. The order bound on all support-sixteen centralizers is automatic from $m$. This proves every input of ClassicalCharts §1 and hence the theorem by [ClassicalRecognition](ClassicalRecognition.md).

## 6. Bounds and dependency boundary

For $g=|G|$ each search for components, supports in a central product, conjugacy, fixed subgroups and a maximal elementary group uses at most $2^g$ subgroup masks per variable, chains of at most $g$ strict steps and at most $g^g$ possible maps on any section. There are at most $g$ conjugates of one chosen factor. The involution products in §3 have orders at most $g$. Pull simple witnesses back through the proper centralizers before applying the given proper-section hypothesis. The bounds of the cited lift and recognition steps and [I.1](../../OddOrder/01-arithmetic.tex) apply. No induction on whether a given row has a witness and no lifting at other simple types tied for the maximum is used.

The conclusion concerns the maximal quotient criterion. A component below larger simple quotients need not satisfy the selection comparison or the dimension bound at the transported signs. The small dimension ranges outside §1 are separate problems.
