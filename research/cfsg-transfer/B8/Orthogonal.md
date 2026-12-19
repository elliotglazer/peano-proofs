# A four-space obstruction above width four

**Theorem.** Use the hypotheses of [Mutual](Mutual.md) with $w\ge5$, requiring minus type if $w=5$. Suppose
$$
                         \Omega(V_x)\le\Gamma_x\le O(V_x).
$$
Then $\mathcal X\cap Q_x=\{x\}$. This concerns the **natural** orthogonal action in binary dimension $2w$. It does not refer to an abstract product containing a smaller orthogonal group in a tensor action.

The proof uses a variation of [Geometry](Geometry.md). Above width four, the low-rank bound of Mutual prevents an entire orbit of rank-four shears that was essential at width four.

## 1. Consequences of a second class member

Suppose there is a second class member in $Q_x$. The group $\Omega(V_x)$ is transitive on nonzero singular vectors. Complete each to a hyperbolic pair and identify the perpendicular complements by dimension and sign. If necessary adjust the parity of the isometry by a symmetry on the complement. Thus **every involution** of $Q_x$ belongs to $\mathcal X$, since $Q_x$ interchanges the two lifts. The same holds at every conjugate.

For $a\in Q_x\cap\mathcal X-\{x\}$ we have $x\in Q_a$ by Mutual. Write
$$
 L=\langle x,a\rangle,\qquad v=a\langle x\rangle,\qquad
 A_x=C_{Q_x}(a),\quad A_a=C_{Q_a}(x),\qquad
 U_x=v^\perp/\langle v\rangle=A_x/L,\quad U_a=A_a/L .
$$
Both quotient spaces are nonsingular of binary dimension $2w-2$. The stabilizer of $v$ in $\Gamma_x$ has elementary kernel on $U_x$ given by $n_b$ for $b\in U_x$ in [Width §2](Width.md), and contains $\Omega(U_x)$ on the quotient. The kernel elements have difference rank zero or two, so all are present. The even orthogonal group on $U_x$ is irreducible, with no nonidentity commuting invertible linear map. Indeed at every nonzero singular vector $e$ the full elementary kernel at $e$ belongs to this group, with fixed space exactly $\langle e\rangle$ by that same formula. Every nonzero invariant binary space contains a nonzero fixed vector for this 2-group by parity and therefore contains $e$. An invertible commuting map fixes $e$ as well. Singular vectors span $U_x$. In a hyperbolic pair and its complement, add to each nonsingular vector of the complement the sum of the two hyperbolic basis vectors to make it singular.

Now $Q_x\cap Q_a=L$, since its totally singular image in $v^\perp$ projects to an invariant totally singular subspace of $U_x$. By Mutual (1) the image of $A_a$ at $x$ is exactly the elementary kernel, by order and triviality of the quotient's 2-core. Thus the parameter $b$ in $n_b$ gives an equivariant linear isomorphism $f:U_a\to U_x$ for $C_G(x,a)$, and similarly $g:U_x\to U_a$. These are inverse isometries. Their composite is the identity by the commuting-map assertion. To check the norm, the polar forms are nonsingular and invariant. Transporting one polar form to the other defines a commuting invertible map via the two forms, hence the forms agree. The norms then differ by an invariant binary linear functional, zero by irreducibility.

In particular, for $s\in A_x,t\in A_a$, the commutator is
$$
                    [s,t]=(xa)^{(\bar s,f(\bar t))}                        \tag{1}
$$
with bars for classes modulo $L$. Indeed it lies in $L$ by normality in $C_G(x,a)$. Its images at $x$ and at $a$ give the two displayed equal coefficients by the shear formulas and $g=f^{-1}$.

## 2. All commuting class members of rank at most four

Let $y\in\mathcal X\cap M_x$ outside $Q_x$ have moved dimension at most four on $V_x$. Then $Q_x\cap Q_y\ne1$ by Mutual. A nonidentity element $a$ of this intersection is an involution by the different centers and belongs to the class by §1. It differs from $x,y$ by Mutual. Thus both $x,y$ belong to $Q_a$ and $y\in A_a$. Its class in $U_a$ is nonzero singular since $y\notin Q_x$. The action on $V_x$ is $n_b$ at $v$ with $b=f(\bar y)$ nonzero singular. Writing $b$ also for a singular representative in $v^\perp$, this is
$$
                  n_{v\wedge b}: u\mapsto u+(u,v)b+(u,b)v .               \tag{2}
$$
In particular its rank after subtraction of identity is two. Its sign from [Fusion §1](Fusion.md) is zero by (1), since every lift of the perpendicular of $\langle v,b\rangle$ belongs to $A_x$ and has pairing zero in (1).

Conversely for every totally singular plane $P=\langle v,b\rangle$ there are exactly eight zero-sign involution lifts of (2), all in $\mathcal X$. Choose one of the two lifts $a,xa$ of $v$. For $a$ take the four members of $A_a$ over $f^{-1}(\bar b)$, using the class of $b$ modulo $v$. They are all involutions outside $Q_x$ in $Q_a$, hence in $\mathcal X$, and the preceding calculation applies. Do the same with $xa$. The sets are disjoint since $Q_a\cap Q_{xa}=L$ by §1 applied at $a$. These exhaust the possibilities, since any two zero-sign lifts differ by a member of $Q_x$ over $P$ by Fusion §1. This also proves that for either prescribed nonzero direction $v$ of the plane, every such lift is in the core of one of its two lifts at $x$.

## 3. The subgroup determined by a singular four-space

Choose a totally singular four-space $W\le V_x$, possible by the width and sign hypotheses. Let $A$ be its full inverse image in $Q_x$. Define $J_x(W)$ to be generated by $A$ and the eight lifts of §2 for every plane in $W$. This definition differs from taking the entire centralizer of $A$.

Each generator centralizes the full inverse image of $W^\perp$ in $Q_x$. For the rank-two generators this follows from zero sign, for $A$ from commutation. Thus
$$
              J_x(W)\cap Q_x=A\le Z(J_x(W)).
$$
Indeed the centralizer of that inverse image in $Q_x$ is exactly $A$. Its projected group consists of all alternating shears on $W$, a binary space $\Lambda^2W$ of dimension six. This follows directly from (2) since all differences from the identity kill $W^\perp$ and have image in $W$, and the six basis wedges are independent by applying them to dual vectors. In particular $|J_x(W)|=2^{11}$. The group is normalized by $Q_x$ by its definition using all zero-sign lifts.

Write $J=J_x(W)$ and choose $a\in A-\langle x\rangle$. Use the notation of §1 for this pair. We claim
$$
                 J\cap Q_a=\widetilde A_a,\qquad
                 J=J_a(W_a),                                             \tag{3}
$$
where $W_a$ in $V_a$ is the full inverse image of $g(W/\langle v\rangle)$ in the perpendicular of $x\langle a\rangle$ modulo that line, and $\widetilde A_a$ is its full inverse image in $Q_a$. Thus $W_a$ is a totally singular four-space. To verify the intersection formula, any member of $J\cap Q_a$ belongs to $A_a$ and projects at $x$ to $n_b$ with $b=f(\bar t)$ for that member $t$. Its image lies among the shears on $W$, so $b\in W/\langle v\rangle$ by the formula for $n_b$. Conversely all members over these vectors belong to $J$, by §2 and $L\le A$. This proves the first equality.

For the second equality first note $A\le J_a(W_a)$. The elements in $L$ are already in $\widetilde A_a$. The others act at $a$ by the rank-two shears at $x\langle a\rangle$ with parameters in $g(W/\langle v\rangle)$ and zero sign, by §2 with the pair reversed. To generate $J$ over $A$, choose a basis of $W$ starting with $v$ and lift the six basic wedges. For the three wedges through $v$ the lifts can be chosen inside $\widetilde A_a$ by the first equality. For any remaining basic wedge take a zero-sign class lift $j$. It commutes with $x,a$. Its induced action on $U_x$ has moved dimension two with image in $W/\langle v\rangle$. Equivariance of $g$ gives the corresponding action on $U_a$. The rank of $\pi_a(j)-I$ on $V_a$ is at least two and at most four, since passage to a hyperplane and quotient by a line drops rank by at most two. Section 2 at $a$ therefore forces rank exactly two and zero sign. Its moved plane lies in the perpendicular of $x\langle a\rangle$ since $x$ is fixed. The projection of this moved plane to $U_a$ contains the two-dimensional moved space there, hence equals it. Thus the moved plane is contained in $W_a$, giving $j\in J_a(W_a)$. This proves containment and then equality by the common order.

For every $a$ as above, $\widetilde A_a$ is now central in $J$ by its description at $a$. These groups together with $A$ generate $J$, since each basis wedge through any given first vector has a lift in the corresponding group. Thus $J$ is elementary abelian, being generated by these central involutions.

## 4. A forbidden orbit

The class members in $J$ are exactly $A-\{1\}$ and the eight lifts over each of the 35 planes in $W$. Indeed all other candidates have moved rank at most four and are excluded by §2. The number of planes is $(15\cdot14)/(3\cdot2)$. Therefore
$$
                            |\mathcal X\cap J|=31+35\cdot8=311 .
$$

The normalizer of $J$ is transitive on this set. It contains $Q_x$ and each $Q_a$ for $a\in A-\langle x\rangle$ by (3) and normalization in the construction. These groups interchange the other two members of the triple $x,a,xa$ while fixing their own central involution. Thus all of $A-\{1\}$ is in one orbit. For a rank-two lift in the set, §2 puts it inside some $Q_a$ with $a\in A-\langle x\rangle$, hence in $\widetilde A_a$. The same reasoning based at $a$ with $J=J_a(W_a)$ puts it in the orbit of $a$.

But the permutation action on this orbit factors through a subgroup of $\mathrm{GL}_{11}(2)$ acting on the elementary group $J$. Its orbit size would divide that order. The odd number 311 is coprime to $\prod_{i=1}^{11}(2^i-1)$ by direct division. This contradiction proves the theorem.

All linear choices and the basis-wedge calculations are finite and uniform in $w$. The numerical obstruction and small-dimensional tests appear in [saturated_checks.py](saturated_checks.py). The only action-specific input was containment of the natural even orthogonal group.
