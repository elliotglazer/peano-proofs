# A pair of elementary groups at minimum distance

Use [(1)–(6)](01-four.md). In this note assume **$U_C$ abelian**. Hence for any escaping $H$ the group $U=U_H$ is elementary abelian. Use $A=YT$, $N=T\cap D\triangleleft A$, $P=O_2(H)$, $F=U/Z$ as before.

## 1. A pair with commuting shorter translates

Take the bipartite coset graph of $A,H$ inside $K=\langle A,H\rangle$. The two vertex types are the right cosets $Ag,Hg$. Join $Ag$ to $Hg$ for each $g\in K$. The edges correspond to right cosets of $T$, since $A\cap H=T$ by $[A:T]=3$ and $A\nleq C$. The graph is connected by generation. Label $Ag$ by $(A^g,N^g,V^g)$ and $Hg$ by $(H^g,P^g,U^g,Z^g)$. These are well defined by normality. At each $H$-vertex the incident $V$ labels generate its $U$ label. Hence that $U$ centralizes each incident $V$ and belongs to the corresponding $N$, since $U$ belongs to the incident edge group by $U\le P$. At an $A$-vertex its $N$ is contained in every incident edge group by normality in $A$.

If all the $U$ labels commute then they generate a nontrivial normal elementary 2-subgroup of $K$, contrary to the common-normal-subgroup test of [§1](01-four.md). Thus take a shortest path between two $H$-vertices with noncommuting $U$ labels. Write the endpoint labels as $(H,P,U,Z)$ and $(H',P',U',Z')$, by translating. Then
$$
 U\le H',\quad U'\le H,\quad Z\ne Z',\quad
                   1\ne[U,U']\le U\cap U'.              \tag{12}
$$
Indeed $U$ belongs to the next $H$-vertex group by the incident $N$ observation. If the vertex is intermediate, $U$ commutes with its elementary label by minimality, so belongs to its $P$ label by (5). Thus $U$ belongs to all incident edge groups there, and to the corresponding $N$ labels by centralization. This propagates up to the final edge. The same argument in reverse gives the second inclusion. Both groups normalize one another. Equality of the lines would put the transporter from the first endpoint to the second in $C$, whence both $U$ and $U'$ would lie in the abelian $U_C$, impossible.

## 2. Small displacements at a specified local action

Put $U_0=U\cap P'$ and $U'_0=U'\cap P$. Define
$$
 r=\dim U'/U'_0,\qquad r'=\dim U/U_0.
$$
By reversing the path if necessary and translating back, assume $r\ge r'$. Then
$$
 [U,U'_0]\le Z,\qquad [U_0,U']\le Z',\qquad [U_0,U'_0]=1
$$
by (2) and (12). Hence $r>0$. The subgroup $J=U'P/P$ is elementary abelian of rank $r$ in $H/P$, and can be taken in $T/P$ by choosing the initial edge label to be $T$. Its displacements on $F=U/Z$ satisfy
$$
 [F,J,J]=0,\qquad
 \dim F/C_F(J)\le r+r'\le 2r,\qquad
 \operatorname{rank}(j-1)\le r'+1\le r+1\quad(j\in J).
 \tag{13}
$$
Quadraticity follows from $[U,U']\le U'$. On the image of $U_0$ all displacements belong to the image of $Z'\cap U$, of dimension at most one. Each of the $r$ generators there has kernel of codimension at most one, and this whole subspace has codimension at most $r'$ in $F$. This proves the stated bounds.

A further restriction in (13) is that $J$ fixes the specified vector $u=vZ$ and the whole initial $V$ pointwise upstairs. Indeed $U'$ belongs to the $N$ of the initial $A$-vertex in the reverse propagation, which may be taken to be $N$ itself. The action on $F$ remains faithful by (5).

## 3. The active refinement

Write $J(T)$ for the join of the largest elementary abelian subgroups of $T$. If $J(T)\nleq N$ then
$$
        C_{U_H/Z}(T)=V/Z\qquad\text{for every escaping } H .
        \tag{14}
$$
In fact take $w\in U_H$ with $[w,T]\le Z$. Then $w\in N$ as $U_H$ is abelian. Suppose $[w,N]=Z$. The conjugate $b=w^c$ has $[b,N]=Z^c$ since $N\triangleleft A$. Choose a largest elementary $A_0\le T$ moving $V$ and $a\in A_0\setminus N$. Then $A_1=(A_0\cap N)V$ is elementary of the same size since $A_0\cap V=Z$. Also $[A_1,a]\le Z\le Z(N)$. The involutions $b,b^a\in N$ have distinct central commutator images $Z^c,Z^{ca}$ on $N$, and commute. They have equal centralizers in $A_1$, since $A_1$ is $a$-stable and $[A_1,a]\le Z(N)$. They cannot centralize $A_1$, since then $b\in A_1$ by maximality and $b^a$ differs from $b$ by a central element of $N$. Thus this common centralizer has index two in $A_1$. Neither involution nor their product belongs to $A_1$, since their values on any element outside that kernel give the two distinct lines. Adjoining both to the kernel gives an elementary group twice the largest order. This proves $[w,N]=1$.

On $\Omega_1 Z(N)$ the involutory action of $T/N$ has fixed space $Z$ of dimension one. The displacement squares to zero and hence the space has dimension at most two. It contains $V$, so $w\in V$. This proves (14).

If instead $J(T)\le N$, then $J(T)\not\le P$ for every escaping $H$. Indeed simultaneous containment would give $J(T)=J(N)=J(P)$ by equality of the largest collections, contrary to [§1](01-four.md).

## 4. Verification scope

The graph is finite with at most $2|G|$ vertices. Breadth-first distances use at most this many rounds of enlarging a marked set. All propagation is induction on the path length and all label, rank and commutator tests are the finite operations in [§6](01-four.md). The argument gives an actual subgroup in the specified action of $H/P$. It does not assert a bound for the rank of every elementary subgroup of a section of a 2-local.
