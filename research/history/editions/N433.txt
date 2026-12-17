# A quantitative nine-colour bound in three dimensions

**Research draft.** The lower bound is due to [Nico Pelleriti](https://lemmata.iol.berlin/three-space-nine). We propose a finite version with an explicit graph, adapting his spatial and spherical arguments. The proof is informal. The geometric conclusions in this note depend on the paper arguments in the companion notes linked below.

**Theorem.** Define $u$ by (N2) below. The exact unit-distance graph (Y3) in dimension three with this $u$ needs at least nine colours. Its first two coordinates are straightedge and compass values and its last coordinate is dyadic. The same $u$ gives a finite rational colour-labelled Fourier certificate for eight colours. The bounds are primitive recursive. No search for a successful Fourier test or qualitative rainbow-circle theorem is required.

### Reading the proof

* The [spatial reduction](hadwiger-nelson-spatial.md) turns a periodic eight-colouring of very small unit conflict into a finite family of triples and one map on the sphere. Section 1 here gives four possibilities for the family.
* The [four-colour sphere estimate](hadwiger-nelson-sphere.md) and [triangle and latitude estimates](hadwiger-nelson-rainbow.md) reduce them to one five-colour problem, (N1). A random unit chord almost never has equal endpoint labels, and the mean smallest colour fraction on a random plane circle is small.
* The [pencil and annulus argument](hadwiger-nelson-pencils.md) gives the positive energy bound (H1). Its §1.1 and §5 specify a finite recursion. It calls the [angular estimates](hadwiger-nelson-angular.md) and [sector argument](hadwiger-nelson-sectors.md). The first six approximation requests determine the angular masks, before the packing and annular scales are set. Two more approximations give the high-purity set and a set with every unit chord properly coloured.
* Section 3 here combines the numbers. For the final graph apply the [two-coordinate construction](hadwiger-nelson-slices.md).

## 1. The finite combinatorial step

Let $\mathcal F$ be a nonempty family of triples on the eight labels $0,\ldots,7$. Assume that every occurring pair belongs to at least two triples. A state is a nonempty subset of at most three labels contained in no triple of $\mathcal F$. Join states when they are disjoint.

We need just four templates. This proof of their sufficiency replaces the table of permutations in the argument of [Pelleriti, Theorem 9](https://lemmata.iol.berlin/three-space-nine). A triple written $abc$ denotes an unordered set.

**Link argument.** At a label $x$ occurring in a triple, form a graph on its neighbours with edge $ab$ whenever $xab\in\mathcal F$. Every link has minimum degree at least two.

* If some link has at least five vertices, it contains disjoint copies of a three-vertex path and an edge. For a vertex with at least four neighbours, choose an edge avoiding it and two of its neighbours avoiding that edge. For a vertex of degree three, take an edge through a different vertex outside its neighbourhood, leaving at least two of its neighbours unused. If every degree is two, take both pieces in one cycle of length at least five, or take them in different cycles. The triples so obtained can be named $014,015,023$.
* Henceforth every occurring vertex has three or four neighbours. If some vertex $x$ has exactly three, say $a,b,c$, its link is a triangle. If $abc$ occurs we have a tetrahedral boundary. Otherwise each of $ab,bc,ca$ needs another third label outside $\{x,a,b,c\}$. Each of $a,b,c$ has room for only one further neighbour, so all three new labels coincide. This gives a triangular bipyramid.
* Otherwise every occurring vertex has four neighbours. If $xy$ belongs to three triples, the other three neighbours $a,b,c$ of $x$ are also the other three neighbours of $y$. In each link at $x$ and $y$ there are at least two edges among $a,b,c$, by the minimum degree. A shared edge gives a tetrahedral boundary with $x,y$.
* In the remaining case every occurring pair occurs exactly twice and each link is a four-cycle. Write one such cycle as $abcd$ in the link at $x$. The other face on $ab$ cannot use $c$ or $d$, since that would give a triangle in the link at $b$ or $a$. Each cycle vertex has room for only one neighbour outside its two cycle neighbours and $x$. Thus the second faces along the four cycle edges have one common outside label. We have the octahedral boundary.

The argument only requires the indicated faces as a subfamily. Additional faces remove possible states.

**State maps.** For the chosen template select in each state a minimal subset that is contained in no face of that template. Under this choice disjoint pairs remain disjoint. These smaller sets have a simple description.

| Template | Possible minimal sets |
| --- | --- |
| Tetrahedron | The four outside singletons |
| Triangular bipyramid | Three outside singletons, the pair of tips and the base triple |
| Octahedron | Two outside singletons and the three opposite pairs |
| $014,015,023$ | $6,7,12,13,24,25,34,35,45$ |

In the tetrahedron all subsets of its four vertices of size at most three are faces. In the bipyramid the faces use at most two base labels and one tip. In the octahedron a face contains at most one label from each opposite pair. In the last row the link at $0$ has no triangle. A triple of used vertices which avoids all the indicated missing pairs would therefore have to be one of the listed faces.

The first row gives a four-colouring of the disjointness graph. In the middle rows the five groups partition all eight labels. In the last row keep $6,7$ as the two vertices of $K_2$ and use the cycle

$$
 12,\ 34,\ 25,\ 13,\ 45,\ 12 .
$$

Send $35$ to $34$ and $24$ to $25$. This maps every disjoint pair to an edge of $K_2\vee C_5$. Indeed $35$ has just $12,24$ as disjoint pairs in the list, and $24$ has just $13,35$. The five retained pairs span exactly the displayed cycle.

## 2. Reduction to five spherical colours

Use the [spatial reduction](hadwiger-nelson-spatial.md) at a parameter $e\ge10$. For clarity relabel its palette by $0,\ldots,7$. A periodic table of eight colours with mean unit conflict below $\gamma_8(e)$ would give (V4) with $\epsilon=2^{-e}$. Apply §1 to the state map $A(u)$ there. The chord errors in the three alternatives are at most $\epsilon$, since only an intersecting pair can fail.

* A four-colouring with chord conflict at most $\epsilon$ is excluded for $\epsilon\le\eta_4$ by [(S11)](hadwiger-nelson-sphere.md).
* The map to $K_2\vee C_5$ is excluded for $3\epsilon\le\eta_\triangle$ by [(Q2)](hadwiger-nelson-rainbow.md).
* In the remaining case write $a(u)$ for the index of the selected group and $c(w)$ for the group containing the spatial label $f(z+w)$ from (V4). Since a selected group is a subset of $A(u)$, we have

$$
 \Pr_{\rm chord}\{a(u)=a(v)\}\le\epsilon,\qquad
 \Pr_{u,v\ {\rm independent}}\{a(u)=c(u+v)\}\le\epsilon .
\tag{N1}
$$

The second event uses **one** function of the sum. This point is essential to the circle argument. Given $u+v$, the direction $u$ is uniform on the corresponding circle. Thus the five-colour field in (N1) has energy $E\le2\epsilon$ in the notation of (Q3)–(Q4). A quantitative lower bound for $E$ is all that remains of the geometry.

## 3. From a spherical number to the graph

Compute $\epsilon_5$ by [(H1)](hadwiger-nelson-pencils.md). Take $j$ the least nonnegative integer with $2^{-j}\le\epsilon_5$. Then $E>2^{-j}$ on all finite five-colour spherical tables, at arbitrary dyadic depth. Write $\eta_4=2^{-h}$, $\eta_\triangle=2^{-h_\triangle}$ from (S11) and (Q2). Set

$$
 e=\max(10,h,h_\triangle+2,j+1),\qquad u=2^{q_L},
 \qquad \mu_{3,8}\ge 1/u ,
\tag{N2}
$$

where $q_L$ is defined by (V1)–(V3) at this value of $e$. The displayed lower bound follows by contradiction from §2. In fact $3\epsilon<\eta_\triangle$ and $2\epsilon\le 2^{-j}$. There is no change of $e$ after choosing the spatial scales.

For an explicit labelled Fourier certificate take the rational matrices of [(U18)–(U19)](hadwiger-nelson-universal.md) at $\gamma=1/u$. To get the exact finite graph directly use $n=3$ and the same $u$ in [(Y1)–(Y3)](hadwiger-nelson-slices.md). Every third coordinate has denominator dividing the least power of two at least $3\cdot2^{16}u^2$. With $Y=2^{56}\lceil\log_2(65584+u)\rceil^2$ the graph has at most $E_6(Y)$ vertices, each coordinate has degree at most $E_6(Y)$, and heights and isolating data are bounded by $E_7(Y)$. Here $E_0(x)=x$ and $E_{i+1}(x)=2^{E_i(x)}$, unrelated to the energy $E$. It needs at least nine colours. If exactly nine are desired, delete vertices while eight-colourability still fails. The last vertex of a minimal obstruction can use a fresh colour after the others have been eight-coloured.

The [spatial checks](../scripts/check_hn_spatial.py) cover the budget in (V1)–(V15). The [template checks](../scripts/check_hn_nine.py) verify the link assertion by exhaustive enumeration for five through seven vertices, the four state maps, and selected sector inequalities. The [angular](../scripts/check_hn_angular.py) and [pencil](../scripts/check_hn_pencils.py) checks cover the possible masks, line profiles and numerical inequalities. These checks do not certify the operator estimates, changes of variables or crossing arguments. The [single-level test (Q7)](hadwiger-nelson-rainbow.md) gives another sufficient condition at any depth that passes, independent of (H1). We use (H1) here to give a bound without executing that search.
