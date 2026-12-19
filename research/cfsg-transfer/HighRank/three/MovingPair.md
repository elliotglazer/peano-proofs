# A transvection transfer and two moving planes

Use [ControlledCenter](ControlledCenter.md) in the remaining case (1). Thus
$$
           A=\Omega_1Z(U),\quad |A|=4,\qquad Z=\Omega_1Z(T)=\langle z\rangle ,
$$
and $P$ is a Sylow three of elementary rank three acting transitively on $A^\#$. Put $Y=UPT_1$, so $Y/U=P\rtimes\Sigma$ with $\Sigma$ elementary abelian and faithful on $P$. We retain all the strong embedding and local hypotheses there. For any conjugate label $i$ every member of $A_i^\#$ has centralizer contained in $H_i$ and containing a plane of $P_i$. Thus for different $H$-labels $A_i\cap A_j=1$. No member of $A_i^\#$ may be centralized by a three of $H_j$.

**Theorem.** Let $W$ be elementary abelian, normal in $Y$, with
$$
                 A\le W\le U,\qquad C_P(W)=1,\qquad [W,U]\le A.
                                                                    \tag{1}
$$
For conjugate data at two different $H$-labels suppose
$$
                        W_i\le T_j,\qquad W_j\le T_i .
$$
Then $W_i\le U_j$, $W_j\le U_i$ and $[W_i,W_j]=1$.

This is the moving-plane version of [ClosePair, §2](ClosePair.md). The transfer of the displacement argument needs two facts because $P$ does not fix $A$.

## 1. A transvection in an arbitrary lift

Suppose $B$ is any binary $Y$-module faithful on $P$. Let $a\in T$ be an involution projecting nontrivially to $\Sigma$. If $a$ acts as a transvection on $B$, the nonzero member of $[B,a]$ is centralized by a three of $Y$.

Take an invariant composition series of $B$. On the direct sum of the simple factors $U$ acts trivially by normality and the fixed-vector argument, and $P$ still acts faithfully since the kernel on successive factors is a 2-group by triangularity. Thus $a$ acts nontrivially on the image of $P$, by faithfulness of $\Sigma$. For some $p\in P$ the product $aa^p$ has nontrivial image of odd order on that sum.

For two transvections $1+u f,1+v h$ the product is unipotent if either $f(v)$ or $h(u)$ vanishes, as is seen first on the span of the vectors and then on its trivial quotient. Otherwise both cross entries are one, and their product has order three on the plane $\langle u,v\rangle$ and fixes the complementary common kernel. Consequently $aa^p$ acts on $B$ with order three and moving space a plane containing $[B,a]$.

Here $aa^p\in UP$, and the 2-part of that element acts trivially on $B$. Take its odd part $c$. It lies in a Sylow three $P_1$ of $Y$ and has order three since the action on $P_1$ is faithful. The centralizer $C_{P_1}(c)$ has rank at least two. Indeed either $c$ is central or a central element of order three independent of it is available. This centralizer acts on the moving plane, so its image has order at most three. Its kernel contains a three centralizing the displacement, as required. In particular no lifting assumption on the original transvection is needed beyond $a\in T$.

## 2. Lifting a vector of the first quotient

For $W$ in (1) and $w\in W\setminus A$ put $D=C_P(wA)$. Then $w$ is centralized by a $U$-conjugate of $D$. Indeed $[w,U]$ is a nonzero subspace of $A$ since $C_W(U)=A$. It is $D$-invariant because $w^d$ differs from $w$ by a member of $A$ and $D$ normalizes $U$. If $D$ fixes $A$ pointwise, it fixes $w$ by odd order. Otherwise it acts irreducibly on $A$, so $[w,U]=A$. In this case the $U$-orbit of $w$ is its whole coset modulo $A$, and the coset has a $D$-fixed lift by averaging. This proves the assertion. It proves in particular that the image of a member of another controlled plane in $W/A$ is free for $P$, whenever that member lies in $W$ and the two $H$-labels differ.

## 3. Applying the comparison

First $[A_i,W_j]=1$. For $a\in A_i^\#$ we have $[W_j,a]\le Z_i$ by the action of $T_i$ on $A_i$. If $a\in U_j$ this displacement lies also in $A_j$ and hence vanishes. If $a\notin U_j$, any nonzero displacement contradicts §1 since $Z_i^\#$ has no centralizing three of $Y_j$. In either case $a$ centralizes $W_j$. By the composition-series observation in §1, $C_{T_j}(W_j)\le U_j$. Thus $A_i\le U_j$, and the same holds with $i,j$ reversed.

Write
$$
        S_i=\pi_i(W_j),\qquad k_i=r_2(S_i),\qquad
        V_i=W_i/A_i,\qquad V_{0i}=(W_i\cap U_j)/A_i .
$$
Then $S_i$ acts trivially on $A_i$ and faithfully by conjugation on the image of $P_i$ acting on $V_i$. For the latter, an element centralizing this image also centralizes the image of $P_i$ on $A_i$. The two actions of $P_i$ together are faithful since their common kernel acts on $W_i$ by shears. Now use faithfulness on $P_i$. Consequently the usual weight-orbit bound gives $d_{V_i}(S_i)\ge k_i$, by using a self-centralizing invariant abelian subgroup of the image of $P_i$ as in [LocalPlane, §2](LocalPlane.md).

The groups $W_i,W_j$ normalize each other and their commutator is in their intersection. Thus
$$
   [V_i,S_i,S_i]=0,\quad \operatorname{codim} V_{0i}\le k_j,\qquad
              [V_{0i},S_i]\le (W_i\cap A_j)A_i/A_i.
$$
Every nonzero vector on the right is free for $P_i$ by §2. The estimates of ClosePair, §1 use only the faithful action of $S_i$ on $P_i$ and the free-vector condition, without any requirement of faithfulness on $V_i$. Hence if $[V_{0i},S_i]\ne0$, we have $k_i=1$ and $k_j\ge2$ by the extra two dimensions of displacement there. Otherwise $k_i\le k_j$ by the ordinary weight bound. Reversal gives equality and $[V_{0i},S_i]=0$ at both labels. In particular $d_{V_i}(S_i)=k_i$.

If $k_i>0$, equality in the weight-orbit bound gives a basis of transvections on $V_i$, each acting nontrivially on the image of $P_i$. To check this, each orbit of length $2^b$ on the individual weights costs at least $2^b-1$, and the sum of the $b$ is at least $k_i$. Thus all nontrivial orbits are pairs of multiplicity one, with independent sign switches and no displacement on fixed spaces. Choosing single switches gives the claim. Each displacement line has its nonzero member fixed by a plane of $P_i$. Indeed [KernelLine, §3](KernelLine.md) on the transvection and its odd conjugates gives an orbit of three, so its stabilizer in $P_i$ has index three and meets an elementary triple in a plane.

Lift this basis to generators of $W_j$ modulo $W_j\cap U_i$, and adjoin generators of that intersection. Do the same in the other direction. The commutator of any two opposite generators projects in $V_i$ to zero or to the indicated displacement. If nonidentity, it is centralized by a plane of $H_i$, using §2 for a nonzero projection and control of $A_i$ for a zero projection. Reversal gives a plane of $H_j$ as well. The centralizer of the commutator would then lie in both labels by local containment, impossible by strong embedding. Thus the generators all commute, contrary to $k_i>0$. With both ranks zero the commutator lies in $A_i\cap A_j=1$, as required.

### Boundary checks

* Section 1 is valid for higher central layers too. Only §2 uses $[W,U]\le A$ and the irreducible plane. In particular replacing $A$ by a higher-dimensional moving group would need another lifting argument.
* In §2 the centralizing subgroup need not lie in the particular $P$. It belongs to $H$, which is sufficient in all centralizer and containment applications.
* A single three in §1 suffices because the displacement in §3 is already controlled at the other label. For a general lift of a transvection displacement in the last paragraph we use the stronger plane assertion in the quotient and §2.
