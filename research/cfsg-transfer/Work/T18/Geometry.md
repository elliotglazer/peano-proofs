# The endpoint graph and its group

Continue [Flags, §5](Flags.md). We prove that in the case $V\nleq Q$ the natural quotient of the minimal escaping subgroup has to be $\mathrm{GL}_3(2)$ extended by the duality automorphism, and that an extraspecial subgroup of order $128$ lies in $Q$. The proof does not assume a classification of primitive groups or of geometries.

## 1. The neighborhoods span hyperplanes

Let $\mathcal Y$ be the set of endpoint vectors in $D_L=L/Z$ and use the simple connected graph from Flags with edges $\mathcal X$. It is transitive on ordered edges since $T$ interchanges the endpoints of the initial edge. Its valency $h$ is at least two. Write $S_y$ for the neighbors of $y$ and $U_y$ for their binary span, of common dimension $d$. Every edge involution acts by
$$
 r(y,a):v\longmapsto v+\beta(v,y)a+\beta(v,a)y,\qquad a\in S_y .
$$
The span $\langle y,U_y\rangle$ is totally isotropic by orthogonality of meeting edges (Flags, §3). Hence the products of these involutions for fixed $y$ include $r(y,a)$ for **every** $a\in U_y$, by addition in the second variable. In particular all these transformations belong to the faithful action of $R$. We have $h<2^d$, and every vertex pairs nontrivially with some vertex, by transitivity and nontriviality of (3) in Flags.

The number of edges $[H:I]$ is odd. Thus $4\nmid h$ by counting ordered edges. Moreover $h\ne2$. A finite connected simple graph of valency two is a cycle. Its automorphisms fixing two adjacent vertices pointwise are trivial by continuing around the cycle. But the involution at their edge fixes them and acts nontrivially on $D_L$, which the vertices span.

Fix vertices $y,p$ with $\beta(y,p)=1$. The pairing rule of Flags gives $U_p\le y^\perp$ and $U_y\le p^\perp$. In particular $y\notin U_p$ since $p\perp U_p$. If $a\in S_y$, then $r(p,v)$ for $v\in U_p\cap a^\perp$ fixes $a$ and takes $y$ to $y+v$. Therefore
$$
 y+(U_p\cap a^\perp)\ \subseteq\ S_a .
$$
The size bound $h<2^d$ forces $a$ to pair nontrivially with $U_p$. Taking spans and using dimensions gives
$$
       h\ge 2^{d-1},\qquad U_a=\langle y,U_p\cap a^\perp\rangle.       \tag{4}
$$
The hyperplanes $U_p\cap a^\perp$ cannot all coincide for $a\in S_y$. Otherwise all $a$ in $S_y$ have the same nonzero value under the linear map $U_y\to U_p^\vee$ given by $\beta$. Its fiber has size at most $2^{d-1}$, so $h=2^{d-1}$, incompatible with $h>2$ and $4\nmid h$. Since two different hyperplanes span the whole space, (4) yields
$$
             B_y:=\langle U_a:a\in S_y\rangle=\langle y,U_p\rangle
                  \quad\text{whenever }\ \beta(y,p)=1 .             \tag{5}
$$
This is a totally isotropic $(d+1)$-space. It need not be identified with the initial hyperplane $B$ of $V$.

## 2. The two halves

For a fixed neighbor $a$ of $y$, more than half the vertices of $S_a$ lie in $y+(U_p\cap a^\perp)$ by $h<2^d$. For each such vertex $z'$ the pairing with $p$ is one and $B_{z'}=\langle z',U_p\rangle=B_y$ by (5). Repeating the argument starting with any other neighbor of $a$, possibly using a different nonorthogonal vertex, gives a second subset of size more than half. They intersect. Hence $B_y$ agrees at the two ends of every path of length two.

An odd cycle would now make all the $B_y$ equal by connectivity. This would put all vertices in one isotropic space, impossible. The graph is therefore bipartite. Write $B_0,B_1$ for the two common spans. Each is spanned by the vertices in its own part by the definition of $B_y$ and $y\in B_y$. For $y$ in part $i$, we have
$$
                  U_y=B_{1-i}\cap y^\perp
$$
by dimension and nonzero pairing. If $\beta(y,p)=1$, the entire coset $p+U_y$ consists of vertices of the other part by $r(y,v)$ for $v\in U_y$. It is the set of all vectors there pairing to one with $y$.

There is no nonzero $v\in B_{1-i}$ orthogonal to $B_i$. Such a $v$ would be in the radical of $D_L$ and would belong to $U_y$. Then $r(y,v)\ne1$ by its action on $p$, yet fixes the radical pointwise and induces the identity modulo it. Inside $R$ the kernel of these two actions is a normal subgroup of $\bar H=H/Q$, elementary abelian by faithfulness and addition of displacements into the radical. This is impossible since $O_2(\bar H)=1$. We get the perfect pairing
$$
       D_L=B_0\oplus B_1,\qquad B_1=B_0^\vee,\qquad n=\dim B_0=d+1 .
$$
In particular all nonzero vectors on each side occur as vertices.

## 3. Identification and minimality

The elements $r(y,v)$ include the elementary matrices on $B_0$ paired with their inverse transposes on $B_1$. Indeed choose $y$ a basis vector of $B_0$ and $v$ any different dual basis vector. These matrices generate $\mathrm{GL}_n(2)$ by row reduction, since swaps are products of three additions. All generators of $R$ act in this group. Consequently $R$ acts as the full group, and all incident pairs (a point and a nonzero functional vanishing on it) occur as edges by transitivity of the linear group on such pairs.

We have $\bar H=R\bar T$ where $\bar T=T/Q$. In fact the normal subgroup $R$ moves the initial edge by transitivity, and $I$ is the only maximal over $T$ by minimality of $H$. The action kernel on $D_L$ intersects $R$ trivially, so embeds in the $2$-group $\bar H/R$ and is trivial by $O_2(\bar H)=1$. Every element preserves the pairing and preserves or interchanges the two halves. Those preserving both already lie in $R$, and $\bar T$ interchanges the halves. Thus
$$
                 \bar H=\mathrm{GL}_n(2)\rtimes C_2
$$
with the extra element acting by inverse transpose in paired bases, equivalently by interchanging the bases of the two halves.

Here $n\ge3$ since $h>2$. Suppose $n\ge4$. Use a Sylow subgroup of the displayed group consisting of the upper unitriangular matrices and duality followed by reversal of basis order. It is Sylow by counting ordered bases, and all Sylow subgroups are conjugate. The complete standard flag is sent by this duality to itself when subspaces are identified with their annihilators in the dual space and dimensions are reversed. The subgroup of linear transformations preserving the standard subspaces of dimensions $1,n-1$, extended by this duality, is proper and contains the Sylow subgroup. The analogous subgroup for dimensions $2,n-2$ is also proper, including for $n=4$ with one dimension repeated. Together they generate the whole group. Each elementary matrix immediately below the diagonal fails to preserve at most one standard subspace, so is in at least one of these subgroups. With upper triangular matrices these generate the linear group by adjacent swaps. This contradicts uniqueness of the maximal overgroup of the Sylow subgroup.

We have proved $n=3$, the endpoint graph is the incidence graph of the binary projective plane, and
$$
             |\bar T|=16,\qquad |\mathcal X|=21,\qquad
             |\mathcal Y|=14 .
$$
The commutator form on $L/Z$ is nondegenerate so $Z(L)=Z$. Since $L/Z$ is elementary and $[L,L]=Z$, $L$ is extraspecial of order $128$. Its square form on $L/Z$ vanishes on either half since every nonzero vector there is an endpoint with an involution lift. Thus the form is $(y,f)\mapsto f(y)$, of plus type, with the fourteen nonzero pure vectors as endpoints and the twenty-one nonzero mixed singular vectors as marks.

## 4. Bounds

The graph, all its paths needed for connectivity and bipartiteness, and all linear maps used to find the spaces are bounded by finite enumeration. For $m=|G|$ the edge count is at most $m$, the endpoint count at most $2m$, and the vector space $D_L$ has at most $m$ vectors. One can construct $B_y$ by at most $m$ strict enlargements, test paths of length at most $2m$ and test transformations with at most $m^m$ assignments. Ordered basis counts and the elementary matrix operations are products and bounded row reduction with dimensions at most $m$. All arguments transfer by bounded induction in $I\Sigma_1$ using the supplied table, with no unbounded recognition or classification search.
