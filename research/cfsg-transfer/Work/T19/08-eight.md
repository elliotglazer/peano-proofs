# The nine singular points give a generalized hexagon

Assume the $q=8$ conclusion of [§5](05-line.md), with (1)–(11) and (20)–(23). Write $\lambda=1$ or $3$ for the index of $\mathrm{SL}_2(8)$ in $C/Q$. We prove directly that the incidence graph of the conjugates of $Z$ and $V$ is a generalized hexagon of order $(2,8)$. The computation includes a two-class order argument, in which characteristic two controls the centralizer of the second class. The [next note](09-apartment.md) deals with $\lambda$.

## 1. The two centralizers in the amalgam

Use $W=Q\cap D$, $X=W^c$, $E=W\cap X$, $N=T\cap D$. We have
$$
 |C|=258048\lambda,\qquad |T|=4096,\qquad
 |B|=28672\lambda,\qquad |M|=86016\lambda,
 \qquad S=N=WX,\qquad |S|=2048,\qquad |E|=32.             \tag{29}
$$
Indeed $C/Q$ has order $504\lambda$ and is transitive on the nine complement vectors. Their stabilizer at $u$ is $B/Q$, the normalizer of the translations. Both $W$ and $X$ are normal in $D$ as in [§5.2](05-line.md#2-the-nonabelian-orbit-group), and the order of $WX$ given by (10) is already that of $N$. Hence $N=O_2(D)=S$. Moreover
$$
           M/S=(D/S)\times S_3,\qquad
                D/S\simeq C_7\rtimes C_\lambda.           \tag{30}
$$
This follows from (3) and $B/T$ on the projective line. In the case $\lambda=3$ the action on $C_7$ is nontrivial, by field squaring.

Choose a subgroup $K$ of order seven in $D$ over the scalar group, by Sylow lifting. Then $K$ centralizes $V$ and acts transitively on the nonzero elements of each of
$$
                W/E,\qquad X/E,\qquad E/V .
$$
Indeed $X/E$ maps isomorphically to the translations by projection to $C/Q$. Its dual identifies with $E/V$ by (15) and equality of dimensions. The commutator pairing with $W/E$ is also perfect by (11). Thus
$$
                    C_S(K)=V.                            \tag{31}
$$
The group $E$ is normal in $M$. It is normal in $I=\langle Q,Q^c\rangle$ by §2 of [the pair argument](02-pair.md), and $I$ induces the whole $S_3$ on $V$. Together $I,D$ generate $M$.

Call a lift in $Q$ of a complement of a singleton *long*, along with $z$, and call each lift of a weight-four vector *short*. The two lifts of each nonzero vector are conjugate by $Q$ by nondegeneracy. In $C$ the 18 noncentral long elements form one class, and the 252 short elements another by [§5.4](05-line.md#4-the-full-centralizer-at-eight). The long elements are conjugate in $G$ since $c$ moves $z$ to one of them.

## 2. Involutions outside the extraspecial group

The involutions in $C/Q$ are the 63 conjugates of a nonidentity translation. Indeed they all project trivially to the odd quotient by $\mathrm{SL}_2(8)$ and the nine translation groups have disjoint nonidentity sets by the unique fixed point. Each coset over an involution contains an involution of $C$. To see existence it suffices to give one. In $W/Z=u^\perp$ the singular vectors are the zero vector, the affine eight and the 70 affine four-sets. Since $|E/Z|=16$, there is a weight-four lift in $W\setminus E$. Its conjugate by $c$ belongs to $X\setminus E$ and projects nontrivially by $X\cap Q=E$. Thus it is already fused to a short element in $G$.

For every involution lift $h$ the fixed space of $\bar h$ on $F$ equals its displacement space of dimension four, by the four affine transpositions in the permutation model. For any lift $r\in Q$ of a fixed vector, $r=[w,h]$ up to a factor in $Z$, for some $w\in Q$. Thus $h$ inverts $r$. Consequently there are 32 involutions in $hQ$, obtained by multiplying $h$ by these lifts. The restriction of the square form to the fixed space is nonzero linear. The four pair vectors on the affine points are a basis with square value one and all mutual polar products zero. Hence $|C_Q(h)|=16$, so all 32 involutions are conjugate under $Q$. This proves that the $2016=63\cdot32$ involutions of $C\setminus Q$ form a single $C$-class and are fused to the short elements in $G$.

The long and short classes are distinct in $G$. Suppose a short element $t\in Q$ is conjugate to $z$, and write $Q_t=O_2(C_G(t))$, the corresponding extraspecial group. Choose two different complement vectors perpendicular to $tZ$, for example omitting two distinct points outside the weight-four support. Their lifts centralize $t$ and have commutator $z$. The subgroup they generate is a 2-group. Since the Sylow 2-subgroup of $C_G(t)/Q_t$ is abelian, $z\in Q_t$. Now $R=C_{Q_t}(z)$ has order $256$. Its intersection with $Q$ is elementary as squares and commutators lie in both distinct central lines, hence has order at most $32$ by the nondegenerate form on $Q/Z$. Thus its image in $C/Q$ has order at least eight. This 2-group fixes $tZ$, whose stabilizer has order $504\lambda/126=4\lambda$, impossible.

This proves the following complete list, since $T\le C$ is Sylow in $G$.
$$
\begin{array}{c|r|c}
 \text{involutions in }C &\text{size of }C\text{-class}&G\text{-class}\\\hline
 z&1&\text{long}\\
 \text{noncentral in }Q,\ \text{weight eight}&18&\text{long}\\
 \text{in }Q,\ \text{weight four}&252&\text{short}\\
 \text{outside }Q&2016&\text{short}
\end{array}                                                 \tag{32}
$$

## 3. The full centralizer of a short element

Take $t\in E\setminus V$. Then $t$ is short, because $E/Z$ is totally singular and no other nonzero complement vector is perpendicular to $u$. The $S$-orbit of $t$ is exactly $tV$. The two pairings of $E/V$ with $W/E$ and $X/E$ give both independent displacements, and $[E,S]\le V$. Thus $t^M=E\setminus V$ by (31) and the scalar action. Write $X_t=C_M(t)$, $D_t=C_G(t)$. Then
$$
        |X_t|=3072\lambda,\qquad |C_S(t)|=512 .
$$
The natural map of $X_t$ into $M/S$ therefore has image of index seven, and the image on $V$ is the full $S_3$ since the index is odd and divides seven. This gives $[X_t:C_B(t)]=3$, so $|C_B(t)|=1024\lambda=|C_C(t)|$ by (32). Also $|C_T(t)|=1024$, either by this computation and normality of $T$ in $B$, or by taking the 2-part. This is the full 2-part of $D_t$. Indeed take a Sylow 2-subgroup of $D_t$ containing $t$ and conjugate it into $T$ in $G$. By (32) a representative of the short class has centralizer in $C$ of order $1024\lambda$ or $128\lambda$.

Put $P_t=O_2(D_t)$. It lies in $C_T(t)$. Consequently $z$ centralizes $P_t$, so $z\in Z(P_t)$ by characteristic two of this **full** 2-local. Since $X_t$ induces $S_3$ on $V$, we have $V\le Z(P_t)$. Every $D_t$-conjugate of $z$ now belongs to $Z(P_t)\le T$ and centralizes $V$. By (32) every long involution in $T$ lies in $Q$, and only the elements of $V^\#$ among them centralize $V$, by the two-complement pairing. Therefore $D_t$ preserves $V$. This gives
$$
           D_t=X_t,\qquad |D_t|=3072\lambda .              \tag{33}
$$
The use of characteristic two here avoids any recognition argument for a larger possible centralizer.

## 4. Products across the three transpositions of a line

For each long involution $b$ set $Q_b=O_2(C_G(b))$. Call the three nonidentity elements of a conjugate of $V$ a line. All incident point-line pairs are conjugate since $M$ induces $S_3$ on $V$. In particular the lines through $b$ are exactly the nine pairs of long lifts in $Q_b$ together with $b$, by (32). Distinct complements pair to one. Thus if $a,b,c_1$ are successive points joined by distinct lines, then
$$
                   [a,c_1]=b .                           \tag{34}
$$

We claim that for any successive points $a,b,c_1,d_1$ joined by three lines with consecutive lines distinct,
$$
                         |a d_1|=3 .                      \tag{35}
$$
Conjugate the ordered middle pair to $b=z$, $c_1=z^c$, with line $V^\#$. The 16 choices of $a$ are exactly the long elements of $Q\setminus W$, the 16 choices of $d_1$ the corresponding elements of $Q^c\setminus X$. They normalize $V$, inducing the transpositions fixing $z$ and $z^c$ respectively. The group $S=WX$ is transitive on the $16^2$ ordered choices. Indeed an element of $S$ centralizing $a$ lies in $W$ by the displacement isomorphism of [§2](02-pair.md#2-bounds-for-the-two-modules). Similarly one centralizing $d_1$ lies in $X$. The simultaneous centralizer is thus in $E$, where the two commutator homomorphisms into $\langle z\rangle$ and $\langle z^c\rangle$ have joint rank two already on $V$. Its order is eight, giving orbit size $2048/8=256$.

The subgroup $K$ of (31) stabilizes each set of 16 choices and fixes a member of each by reduction modulo seven. Take such a pair. The cube $(a d_1)^3$ belongs to $S$ by (9), and centralizes $K$, so belongs to $V$ by (31). The product acts on $V$ as a 3-cycle, leaving no nonidentity member fixed. This proves (35) by transitivity.

## 5. Two counts of ordered pairs

For long $x$ and short $y$ the product $xy$ has even order, and its cyclic group has a unique involution $w$, which centralizes $x,y$. Let $a(w)$ be the number of ordered pairs giving $w$. As in [§6.4](06-four.md#4-the-two-class-count), counting by the two classes gives
$$
                     |G|=a(z)|D_t|+a(t)|C| .             \tag{36}
$$

For $w=z$ both factors are in $C$. For each of the 252 short elements $y\in Q$, the long elements $x$ giving middle involution $z$ are the eight lifts whose omitted point is in the weight-four support. These are exactly the noncommuting choices by the polar form. A commuting choice cannot have $xy=z$ since $zy$ is short. For each of the 2016 short elements outside $Q$, the 16 lifts of the moved complements give $(xy)^2=xx^y$ projecting to a nonsingular vector, hence $(xy)^4=z$. The two lifts of the fixed complement commute with $y$ by the fixed-lift calculation of §2. Neither these nor $z$ give middle involution $z$. Thus
$$
                     a(z)=252\cdot8+2016\cdot16=34272 .
$$

For $w=t$ all factors lie in $D_t=C_M(t)$. The number of long involutions there is 27, by counting commuting long-short pairs in $G$. Namely $|C|/|D_t|=84$ and the number of short involutions in $C$ is $2268=84\cdot27$ by (32). Three of those 27 are $V^\#$. Every other one induces a transposition on $V$: a long element centralizing $V$ would be in $C$ and hence in $V$. For a given transposition fixing a point $b\in V^\#$, all inducing it lie in $Q_b$ by (32) at $b$. The three sets have eight members each by transitivity of $D_t$ on $V^\#$.

* If $x\in V^\#$ then $[x,y]\in V$, so the only way to give middle involution $t$ is $xy=t$. The choice $y=xt$ works and is short since $E\setminus V$ is short.
* Suppose $x\notin V$ fixes $b\in V^\#$. By conjugating in $D_t$ put $b=z$. Then $x$ is a complement lift in $Q\setminus W$ perpendicular to $tZ$. In particular $xt$ is short: the omitted point of $x$ lies outside the support of $tZ$, so the sum has weight four. If $y$ fixes $z$ then $(xy)^2=[x,y]\in Q$. If this commutator has order four the middle involution is $z$, and if it is $t$ we would have $x^y=xt$, contradicting the two classes. The only possibility is again $y=xt$.
* In the remaining case $x,y$ induce different transpositions on $V$. The cube $(xy)^3$ lies in $S$ by (30), since both involutions project trivially to the odd direct factor. It lies in $E$: on $S/E$ a 3-cycle from the second factor has no nonzero fixed vector. Indeed the two transpositions coming from $Q,Q^c$ act by the two shears of [§2](02-pair.md#2-bounds-for-the-two-modules), fixing the two disjoint summands respectively. Their product has no nonzero fixed vector, since a common value of the two shears forces both displacements zero. Also $S$ acts trivially on $S/E$, so this tests both 3-cycles. Hence $xy$ has order three or six. For middle involution $t$ it must have order six, and then $x(yt)$ has order three. Consequently $yt$ is long by conjugacy in a dihedral group. Conversely, for every long $x'$ in one of the other two transposition sets, $x't$ is short by the preceding weight argument after conjugation. We have $|xx'|=3$ by (35) on the path through the two fixed points of the transpositions. Thus $y=x't$ works. This gives exactly sixteen further choices per $x$.

It follows that
$$
        a(t)=3+24\cdot17=411,\qquad
          [G:C]=34272/84+411=819.                         \tag{37}
$$

## 6. The incidence geometry

Use as points all long elements, as lines the triples just defined, and incidence by inclusion. There are 819 points by (37), with nine lines through each point and three points on each line. From a fixed point there are 18 distinct neighbors and $18\cdot16=288$ nonreturning two-step destinations. They are distinct because the middle point is recovered by (34), and two points determine their line by multiplication. These destinations do not coincide with the starting point or its neighbors because the endpoint product has order four.

The $18\cdot16^2=4608$ nonreturning paths of three steps have endpoint product of order three by (35), so reach different points from the preceding layers. At most nine reach any one destination. Indeed fix a first line of a path $a,b,c_1,d_1$. For a fixed $b$, $c_1$ is recovered from $b,d_1$ by (34). The other possible first neighbor $ab$ on the same line cannot work: on the middle line $\langle b,c_1\rangle$, $a$ and $d_1$ induce distinct transpositions and $b$ acts trivially. Thus $(ab)d_1$ induces a 3-cycle, whereas (34) would require its order to be four. This proves the bound.

Since $1+18+288+4608/9=819$, every bound is attained. All points are reached, and exactly nine paths reach each point in the final layer, one through each initial line. In particular the bipartite incidence graph has no cycle shorter than twelve. Cycles of lengths four, six, eight and ten would respectively violate uniqueness of a line, separation by order four, uniqueness of the two-step path and separation by order three. Two different shortest three-step paths between final-layer points give a twelve-cycle. Every point has incidence distance at most five from every line. For a point on the line this is immediate, and otherwise take any point of the line and use a path of at most two steps if available. If it is at three steps, choose the shortest path ending through the given line by reversing the initial-line assertion. It follows that every pair of lines has incidence distance at most six. This proves diameter six and girth twelve.

All counts use actual conjugations, quotient vectors and subgroup actions. In particular (37) is a finite double count, without a classification input about generalized hexagons. The orbit, fixed-space and incidence constructions use bounded tables as in [§1.6](01-four.md#6-arithmetic-and-provenance). The approach to fusion and the two-class formula compares with Aschbacher–Smith, [submission, I F.4.35 and F.4.40–43](https://homepages.math.uic.edu/~smiths/papers/quasithin/quasithin.pdf#page=303). The centralizer argument in §3 and the counts above do not require the conclusion of their amalgam recognition theorem.
