# Excluding the single natural block by transfer

Use the notation and conclusions of [Natural.md](Natural.md), including $R=UV$, $B=Z(R)$, $Z=Z(L)$, $q=2^n>2$, $S/R$ cyclic, $[T:S]=2$ and $T/R$ abelian. We give an alternative to the fusion and transfer part of [the source linear analysis](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/QuasithinUnique/Constrained/Lin2/Statements.lean).

**Theorem.** The single natural block cannot occur. Combined with [Double.md](Double.md) and [Blocks.md](Blocks.md), this excludes every block in the stated production hypothesis. Producing a block for nonsolvable $J$ remains a separate problem.

## 1. The unique maximal local normalizes $R$

In both shapes we have $N_G(R)\le M$ by uniqueness through $T$. Use $\Theta\le L$ lifting the diagonal torus as in Natural.md. It and $\Theta^x$ normalize $R$, hence belong to $M$. They both preserve $U,V$ individually because they have odd order. Put $A=O_2(M)$. This group is nontrivial and $C_M(A)\le A$. We prove
$$
                   R\le A,\qquad M=N_G(R).                  \tag{24}
$$
The second assertion follows from the first because $U,V$ are the two elementary subgroups of largest order in $T$, so their join is characteristic in any subgroup of $T$ containing $R$.

Use coordinates $b,t$ on $R/B$ for $U/B,V/B$ respectively. The kernel of the action of $T$ on $R/B$ is $R$, since elements outside $S$ interchange the coordinates and $S/R$ has faithful field component. Hence $Z(T)\le B$, and $A\cap Z(T)\ne1$ by parity.

For $Z=1$ the torus $\Theta$ is transitive on $B-\{1\}$. For $|Z|=q$ use the two axes $Z^x,Z$ of $B$. In this case $\Theta,\Theta^x$ induce the two independent scalar groups on those axes. The first assertion follows from the diagonal action of $L$, the second by the semilinear formulas in Natural.md, §5. Thus all vectors with both coordinates nonzero are conjugate in $M$, and they span $B$ since $q>2$. Every nonidentity member of $Z(T)$ is of this mixed kind because $x$ interchanges the axes. Consequently $B\le A$ in both shapes.

Write $K=A\cap R$. If $K=B$, then $[A,R]\le B$ gives $A\le R$, whence $A=B$, impossible since $R$ centralizes $B$. Thus $K/B\ne1$. If $K/B$ meets either coordinate nontrivially it contains the whole coordinate by the torus action, and then both by $x$, giving (24). For $|Z|=q$ the action contains both independent scalings on $R/B$. In fact a torus product inducing $(\lambda,\mu)$ on the axes of $B$ sends
$$
                   (b,t)\mapsto (\mu^2 b/\lambda,\,(\lambda/\mu)^2 t)
$$
by the two commutator formulas. These scalings run over all pairs. Subtracting vectors with just one coordinate scaled shows that $K/B$ meets a coordinate.

### The exceptional diagonal possibility for $Z=1$

It remains to consider $Z=1$ and $K/B$ meeting neither coordinate nontrivially. The action of $\Theta$ on $R/B$ is $(b,t)\mapsto(\lambda^{-1}b,\lambda^2 t)$, using the action on $U$ and the commutator $bt$. Thus $K/B$ is the graph of an additive bijection $g:F\to F$ satisfying $g(b)=c b^{-2}$ for $b\ne0$, where $c\ne0$. Additivity on $1,b$ with $b\notin\{0,1\}$ forces $b^2+b+1=0$, by squaring or clearing denominators. Hence $q=4$ and $g(b)=cb$. In particular $K$ is abelian of order $q^2$ and squaring induces an isomorphism $K/B\to B$, by the formula $cb^2$.

We claim $K$ is characteristic in $A$ and $[A:K]\le2$. For any $a\in A$ all displacements on $R/B$ land in the graph, since $[A,R]\le K$. A member of $A\cap S$ has displacements on each coordinate separately, hence trivial action and belongs to $R$. This proves the index bound. If $a\in A-K$, it interchanges the coordinates by $b\mapsto cb$ and $t\mapsto c^{-1}t$, again because each displacement lies in the graph. Therefore $a$ fixes $B$ pointwise by the commutator formula. For a lift $u\in U$ of $b$, the element $k=u u^a$ belongs to $K$, and
$$
                        [k,a]=cb^2+d b\quad\text{in }B
$$
for a fixed $d\in F$. Indeed $k^a=u^a u^{a^2}$, where $a^2\in R$, and the displacement of $u$ by $a^2$ is $db$ with $d$ its second coordinate. Commuting $u^a$ past $u$ contributes $cb^2$.

Since $K$ is abelian, $C_K(a)$ is the same for all $a\in A-K$. It is therefore invariant under $\Theta$. The displayed polynomial is nonzero for some $b$, so transitivity on the nonzero elements of $K/B$ gives $C_K(a)=B$. An abelian subgroup of $A$ outside $K$ now has order at most $2q<q^2$. Thus $K$ is characteristic also when $A>K$.

It follows that $M$ normalizes $B=K^2$. The subgroup $C_M(B)$ acts trivially on each of $B$, $K/B$ and $A/K$, by the square isomorphism and the index bound. Every odd-order element in it centralizes $A$. Indeed an automorphism of odd order fixing a normal subgroup pointwise and the quotient pointwise is trivial on a 2-group, by iterating the displacement of each element. Apply this first to $K$ and then to $A$. Thus $C_M(B)$ is a 2-group by characteristic two of $M$. It is normal in $M$ and contains $R$, contrary to $K<R$. This proves (24) without any small-field exception.

## 2. Two families with trivial intersections

Call a subgroup $D$ a TI subgroup if $D\cap D^g\ne1$ implies $D=D^g$. We will use the following consequences of (24).

**When $Z=1$**, every involution in $R$ is conjugate into $B$ since the involutions are in $U$ or $V$ and $L$ is transitive on $U-\{1\}$. For every $1\ne b\in B$,
$$
                            C_G(b)\le M.
$$
Indeed a nonidentity member of $Z(T)$ has centralizer a 2-local through $T$ and all these $b$ are conjugate to it under $\Theta\le M$. Now $R\triangleleft C_G(b)$, since $R$ centralizes $B$ and $M$ normalizes $R$. Thus $R\le O_2(C_G(b))$, and the core lies in a conjugate of $T$ containing $R$. The two largest elementary subgroups in that core are exactly $U,V$ by Natural.md, since the ambient Sylow subgroup has just two of that size. Thus $R$ and then $B$ are recovered from $b$ alone, by joining those subgroups and taking the center. In particular $B$ is TI.

**When $|Z|=q$**, call a member of $B$ mixed if both coordinates are nonzero, and pure if exactly one is nonzero. Every involution of $R$ is conjugate into $B$. Indeed $L$ is transitive on the nonzero vectors of $U/Z$, and $x$ interchanges $U,V$. Each mixed $\delta$ is $M$-conjugate into $Z(T)$ by §1. Hence
$$
            C_G(\delta)\le M,\qquad R\le O_2(C_G(\delta)).
                                                               \tag{25}
$$

Choose $1\ne z_0\in Z$ fixed by $S$ by parity. Then $C_G(z_0)$ contains $J$ since $L$ centralizes $Z$. It escapes $M$ and is a 2-local of characteristic two. Its Sylow subgroup is $S$ by maximal witness order in [B6.md](B6.md), Theorem 1, since it contains the witness $S$. Its 2-core is normal in $J$ and lies in $S$, hence is contained in $P=U$. If contained in $Z$ it would be centralized by $L$, impossible by characteristic two. Since $U/Z$ is irreducible and $[U,L]=U$, the core is all of $U$. The group $\Theta^x$ normalizes $U$ and acts transitively on $Z-\{1\}$. Thus
$$
                  O_2(C_G(z))=U\quad(1\ne z\in Z).            \tag{26}
$$

Inside $U$ this equality singles out exactly $Z-\{1\}$. Indeed any $u\in U-Z$ can be conjugated by $L$ to a mixed element or to a nonzero element of $Z^x$. In the first case its centralizer core is larger than $U$ in order by (25), and in the second the core after this conjugation is $V\ne U$ by (26). Since $L$ normalizes $U$, neither case has core $U$. Hence $N_G(U)\le N_G(Z)$. Conversely (26) gives the reverse inclusion and proves that $Z$ is TI. The common normalizer has Sylow subgroup $S$ by (5) of [Unique.md](Unique.md), and $R$ centralizes $Z$.

## 3. Conjugate subgroups inside $T$

We claim that every conjugate of $B$ contained in $T$ lies in $R$.

In the case $|Z|=q$, it suffices to prove this for a conjugate $D$ of $Z$ in $T$, since $B=Z Z^x$. As $T/R$ is cyclic, $|D\cap R|\ge q/2>1$. Each member of $D$ other than the identity has centralizer core of order $|U|$ by (26), so cannot be conjugate to a mixed element by (25). A nonidentity element of $D\cap R$ lies in a conjugate of $Z$ **contained in $R$**. Indeed in $U$ we can use $L$ to move it into one of the two axes in $B$, both contained in $U$, and in $V$ we first apply $x$. All the resulting conjugate axes lie in the original $U$ or $V$ on transporting back. The TI property forces $D$ to equal that conjugate.

In the case $Z=1$, the action of $T$ on $B$ is cyclic. It is a 2-subgroup of the scalar and field maps by Natural.md, §§4–5, hence embeds in the cyclic field group. If $D$ is a conjugate of $B$ in $T$, then $|C_D(B)|\ge q/2>1$. A nonidentity element of $C_D(B)$ shows $B\le N_G(D)$ by the TI property of $D$. Hence $[D,B]\le D\cap B$ since $B\triangleleft T$. If $D\ne B$ this gives $D\le C_T(B)$. We have $[C_T(B):R]\le2$ since $C_S(B)=R$. If $D$ contained an involution $y$ outside $R$, it would therefore interchange $U,V$ and centralize $B$. For any such involution,
$$
                             C_R(y)=B.                       \tag{27}
$$
Indeed a fixed projection on $R/B$ has the form $u u^y B$ for some $u\in U$, since the coordinates are interchanged. Its indicated lift is inverted by $y$, and for $u\notin B$ its square is nontrivial. Multiplication by a central element does not change this obstruction. Now $|D\cap R|\ge q/2>1$ and $D\cap R\le C_R(y)=B$ contradict TI. This proves the claim.

## 4. Involutions cannot leave $R$ under fusion in $T$

Suppose $y\in T-R$ is an involution conjugate to one in $R$. We first show, apart from (27), that there is an element
$$
           1\ne b_0\in C_R(y)'\cap B,\qquad C_G(b_0)\le M.   \tag{28}
$$

For an involution $y\in S-R$ the field component is a nonidentity involution $\tau$ of $F$, so $n$ is even. On each of $U/B,V/B$ and on $B$ for $Z=1$, its action is $\tau$ up to scalar. For $|Z|=q$ the same holds separately on the axes of $B$. These statements follow from the action on $U/Z$ for the first coordinate and the conjugation action on translations for the second. On the axes apply the commutator formulas to $(b,t)$ and its transform. On an additive copy of $F$ a map $a\mapsto c\tau(a)$ of order two fixes exactly $\sqrt q$ elements. A nonzero fixed vector exists by parity and its fixed-field multiples give exactly the solutions. Thus the image of the map $1+y$ equals the fixed subgroup on every such copy, by counting. In particular every fixed projection on $R/B$ has a fixed lift. Its initial lift has displacement in $B$ fixed by $y$ and this can be canceled by the map $1+y$ on $B$. Take fixed lifts with a nonzero first coordinate only and a nonzero second coordinate only. Their commutator is nonzero, and mixed if $|Z|=q$, proving (28) by §2.

For $y\in T-S$ the coordinates of $R/B$ are interchanged. If $Z=1$ and $y$ centralizes $B$ this is (27), the exception. Otherwise for $Z=1$ the action on $B$ has nonidentity field component $\tau$ of order two by Natural.md, §4. For $|Z|=q$ it interchanges the two axes. In either case $1+y$ maps $B$ onto its fixed subgroup, by counting in the first case and the interchange in the second. Thus again every fixed projection has a fixed lift.

These fixed projections have the form $(b,c\sigma(b))$ with $c\ne0$ and a nonidentity field automorphism $\sigma$. For $Z=1$ this is $\sigma=\tau$. For $|Z|=q$ it follows from Natural.md, §5 applied with $y$ as the outside element. The exponent $h$ of $\sigma$ satisfies $2h-1\equiv0\bmod n$ since $y^2=1$, so $\sigma\ne1$. Taking $b=1$ and then some $b'$ moved by $\sigma$, the first coordinate of the commutator of fixed lifts is $c(\sigma(b')+b')\ne0$. If there are two axes the commutator is mixed because it is fixed by their interchange. This proves (28).

Choose $D$ containing $y$ as follows. When $Z=1$, take the conjugate of $B$ containing $y$ obtained from §2. When $|Z|=q$ take the corresponding conjugate of $B$ if $y$ is conjugate to a mixed element, and of $Z$ otherwise. In each case $C_G(y)$ normalizes $D$, by (24)–(26) and TI as applicable. Its 2-subgroups act on $D$ through abelian groups. Indeed for $B$ use $N_G(B)$ with Sylow $T$ and $T/R$ abelian, and for $Z$ use $N_G(Z)$ with Sylow $S$ and $S/R$ cyclic. Thus in (28), $b_0$ centralizes $D$, giving $D\le M$.

In the exception (27), $B\le C_G(y)$ acts on $D$ through a cyclic 2-group by the argument of §3 for the action on $B$. Hence some $1\ne b_0\in B$ centralizes $D$, again giving $D\le M$. In every case we can now conjugate $D$ into $T$ **inside $M$**. It then lies in $R$ by §3. Since $M$ normalizes $R$, this contradicts $y\in D-R$. We have proved
$$
     i\in R,\quad i^2=1,\quad i^g\in T
                     \quad\Longrightarrow\quad i^g\in R.      \tag{29}
$$

## 5. Involutions outside $R$

If $S>R$, take $w\in S$ with $wR$ of order two. The field component is an involution. The fixed-field calculation of §4 applies to the actions on $R/B$ and on $B$ since $w^2\in R$. In both spaces the image of $1+w$ equals the fixed group. As $w^2 B$ is fixed on $R/B$, one can multiply $w$ by a member of $R$ to make its square belong to $B$. Now multiply by a member of $B$ to make its square one. This produces an involution outside $R$.

For $S=R$ put $Y=R\langle\Theta,\Theta^x\rangle$. Then $R$ is a normal Sylow subgroup of $Y$, since $Y\le N_G(U)$, and $x$ normalizes $Y$ by $x^2\in R$. There is a complement $D$ to $R$ in $Y$, unique up to conjugacy by $R$. Here is a direct verification. For an extension of an odd group $W$ by a normal elementary abelian 2-group $E$, take a section $s$ and let
$$
                  s(a)s(b)=f(a,b)s(ab),\qquad f(a,b)\in E .
$$
Associativity gives $f(a,b)+f(ab,c)=a f(b,c)+f(a,bc)$. Summing over $c\in W$ gives $f(a,b)=d(a)+a d(b)+d(ab)$ where $d(a)=\sum_c f(a,c)$. Replacing $s(a)$ by $d(a)s(a)$ gives a homomorphic section. Two such sections differ by a cocycle, which is a coboundary by the odd affine orbit sum in Natural.md, §2. Thus they are conjugate by $E$. Apply this first to $Y/B$ with kernel $R/B$ and then to the inverse image of a complement there with kernel $B$. For conjugacy, first arrange equal images in $Y/B$ and then conjugate by $B$.

We have $C_R(D)=1$ when $Z=1$, since an element lifting the image of a generator of $\Theta$ in $Y/R$ acts without nonzero fixed vectors on $R/B$ and $B$. Its three scalars are $\lambda^{-1},\lambda^2,\lambda$ with $\lambda$ of order $q-1>1$. For $|Z|=q$ the same conclusion holds using the two independent scalar groups on both layers from §1. By conjugacy of complements we can choose $r\in R$ with $xr$ normalizing $D$. Then $(xr)^2\in N_R(D)=C_R(D)=1$, giving the required involution also when $S=R$.

## 6. Transfer, including the noncyclic quotient

Apply the transfer formula of [Unique.md](Unique.md) with $f:T\to T/R$ the quotient map. The target is abelian and $G$ is perfect, so transfer is trivial. For an involution $i\in T-R$, the two-cycles of the permutation of the right cosets cancel. The odd number of fixed cosets all contribute nonidentity elements of order two by (29). If $T/R$ is cyclic, this is already impossible.

Suppose $T/R$ is noncyclic. By Natural.md, $Z=1$, $n$ is even and $T/R$ is the product of a nontrivial cyclic $S/R$ and a group of order two. There are three nonidentity cosets of order two. One is in $S/R$ and has nonidentity field action on $B$. Of the other two, one has the same field component and the other acts trivially on $B$. Indeed the field component on $B$ is a homomorphism with cyclic image and injective restriction to $S/R$. Trivial field component means trivial action here, since the remaining scalars have odd order. Call the last coset the linear interchange coset.

An odd number of nonzero contributions in the elementary four can have product one only if **each** of the three nonzero elements occurs an odd number of times. We show this impossible by counting the fixed cosets contributing each element. For any of the three cosets $wR$ which contains an involution $y$, write $m(w)$ for the number of involutions in that coset. The answer is
$$
             m(w)=
             \begin{cases}
                  q^2 &\text{for the linear interchange},\\
                  q^{3/2}&\text{for either other coset}.
             \end{cases}                                      \tag{30}
$$
Moreover the involutions in each such coset form one $R$-conjugacy class.

For the linear interchange use (27), so the class size is $|R|/q=q^2$. For $r y$ to be an involution its projection $r B$ must be fixed by $y$. There are only $q$ such projections, with $q$ lifts each, giving equality. For either other coset the fixed projections on $R/B$ number $q$, by the field calculation or the interchange. Each has exactly $\sqrt q$ fixed lifts by §4. Thus $|C_R(y)|=q^{3/2}$ and the class has size $q^{3/2}$. Conversely for a fixed projection, the equation $(r y)^2=1$ on its lifts has at most $\sqrt q$ solutions, since changing $r$ by an element of $B$ changes the square by the image under $1+y$ with kernel of that size. This proves (30) and transitivity.

If all three elements occur as contributions, the conjugacy class of $i$ therefore covers all involutions in each of the three cosets. The number of fixed right cosets contributing $wR$ is
$$
                        \frac{|C_G(i)|\,m(w)}{|T|} .
$$
Indeed count $g\in G$ with $g i g^{-1}\in wR$ and divide by $|T|$, since $wR$ is invariant under $T$. The count for the linear interchange is $\sqrt q$ times either other count. As $\sqrt q$ is even, all three counts cannot be odd. This is the final contradiction.

The proof uses finite group actions, quotients, bounded sums over sections of finite maps, and coset counts. The integer ratio in the last step can equally be checked by cross multiplication. All inductions needed for these arguments are bounded in terms of $|G|$, with the coding convention of [B6.md](B6.md), §5.
