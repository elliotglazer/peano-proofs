# Central covers of the split linear labels

## C1. Statement

Let $n\ge4$, $q=2^f\ge4$ and let $A$ be a finite perfect group with a supplied isomorphism $A/Z(A)\simeq\mathrm{PSL}_n(q)$. There exists a surjection

$$
              \mathrm{SL}_n(q)\longrightarrow A
$$

whose composite with the supplied projection is the ordinary projective map. Its kernel is central. This is a uniform finite proof, including $n=4,q=4$. We do not assume a multiplier calculation. We use $[u,v]=uvu^{-1}v^{-1}$ and left conjugation for actions.

## C2. Commuting lifts and consistent root groups

Write $X_{ij}(s)=1+sE_{ij}$ for the elementary matrices. First consider distinct root positions $(i,j),(k,l)$ with $j\ne k$ and $i\ne l$. The commutator of arbitrary lifts in $A$ of the projective root elements is central, hence independent of lifts and biadditive on the two parameters by the commutator identities. It vanishes. Indeed there is a determinant-one diagonal element scaling the first root nontrivially and fixing the second. With four distinct indices take multipliers $a,a^{-1}$ at $i,j$ for $a\ne1$, hence ratio $a^2\ne1$. For a common row change just the first root's column and use a spare position to correct determinant. For a common column change just the first root's row and correct in the spare position. A lift of the diagonal conjugates the two lifts while acting trivially on their central commutator. Invariance and additivity give zero because multiplication by the nonzero difference of the scaling factor from one is onto.

Two lifts in the **same** root position also commute. One can be taken up to center to be the commutator of lifts at $(i,k),(k,j)$ with $k\notin\{i,j\}$, by the elementary matrix relation. The other commutes with both of these by the preceding paragraph.

For any distinct $i,j,k$ put

$$
      u_{ij}^{(k)}(s)=
                  [\,\widetilde X_{ik}(s),\widetilde X_{kj}(1)\,] ,
$$

where tildes mean arbitrary lifts of the corresponding projective images. This is an additive lift of $X_{ij}(s)$. In fact commutators of these two root positions commute with each input group by the common-row and common-column results, so the commutator is additive in both parameters. In particular each value has square one.

For any determinant-one diagonal element with $i$th and $j$th multipliers equal, every lift of that diagonal fixes the values $u_{ij}^{(k)}(s)$. Its action on the indicated root preimage is trivial modulo the center and its conjugation has odd order. The central displacements have order dividing two, since the lifts in question square to one. Iteration to the odd order kills them. We may choose the $k$th multiplier freely when the $i$th and $j$th are one, using a fourth position to correct determinant. Hence

$$
           [\,\widetilde X_{ik}(s),\widetilde X_{kj}(t)\,]
                           =u_{ij}^{(k)}(st).
$$

For $t\ne0$ this follows by conjugating the pair at parameters $(st,1)$ to $(s,t)$ and for $t=0$ by centrality. It follows for any determinant-one diagonal with entries $d_a$ that the action on this additive lift is $s\mapsto d_i d_j^{-1}s$.

Different $k$ give the same lift. Their pointwise ratio is a homomorphism from the additive field to the center by commutation in one root preimage. It is invariant under every scaling of its argument by the common diagonal action, and hence trivial by subtraction as above. Write the common values as $u_{ij}(s)$. These values satisfy

$$
        [u_{ik}(s),u_{kj}(t)]=u_{ij}(st)
$$

along with the additivity and commuting relations already obtained. A determinant-one monomial matrix conjugates these letters by the usual matrix formula, exactly. In fact permutation matrices act by relabelling the commutator defining a letter, with no dependence on the intermediate index. All permutation matrices have determinant one in this characteristic. The diagonal calculation handles the remaining multipliers.

## C3. Rank-one identities without a scalar error

In a fixed pair of coordinates abbreviate $u_{ij}(s)$ by $u(s)$ and $u_{ji}(s)$ by $v(s)$. For $t\ne0$ put

$$
               n(t)=u(t)v(t^{-1})u(t),\qquad h(t)=n(t)n(1).
$$

The first element is an involution by its word and has monomial image with off-diagonal entries $t,t^{-1}$. It interchanges $u(t)$ and $v(t^{-1})$ by C2. Writing these two letters as $a,b$ gives $(aba)a=b(aba)$ and hence $aba=bab$. Thus

$$
     n(t)=v(t^{-1})u(t)v(t^{-1}),\quad
     n(1)n(t)n(1)=n(t^{-1}),\quad
     n(1)h(t)n(1)=h(t)^{-1}.
$$

The $h(t)$ commute with each other in this pair, since their projections belong to a cyclic group and the kernel is central. The cyclicity here follows by combining maximal prime-power parts of orders in the field's multiplicative group and using the root bound for its exponent polynomial. Conjugating the defining words by $h(a)$ gives

$$
          h(a)n(t)h(a)^{-1}=n(a^2t),\qquad
          h(a^2t)=h(a)^2h(t).
$$

As $h(1)=1$ and squaring is bijective on the field, $h$ is multiplicative. In particular $h_{ji}(t)=h_{ij}(t^{-1})$ by the reverse word.

All $h_{ij}$ commute, also for distinct pairs. Conjugation by one of them on another pair scales the upper parameters by some $c\ne0$ and the lower by $c^{-1}$. It therefore takes $n(t)n(1)$ to $n(ct)n(c)=h(ct)h(c)^{-1}=h(t)$. For distinct $i,j,k$ the commutator of $h_{ij}(t)$ with $n_{jk}(1)$ can be evaluated by either conjugation. This gives

$$
               h_{ij}(t)h_{ik}(t)^{-1}=h_{jk}(t^{-1}).
$$

The swaps $n_{ij}(1)$ are involutions, symmetric in the two labels and conjugate each other by relabelling, by C2. Finally,

$$
              u(t)n(1)=v(t^{-1})h(t)u(t^{-1})\qquad (t\ne0).
$$

Indeed move the final letter on the right through $n(1)$ and use the reverse word for $n(t)$.

## C4. The group and the finite bound

Use the simultaneous group in $\mathrm{SL}_n(q)\times A$ generated by the pairs $(X_{ij}(s),u_{ij}(s))$. The order argument of [A5](LinearRoots.md) now applies directly even at $n=4$. For clarity, its precise required identities are the upper-root commutations, additivity and three-index commutator for height collection, the commuting multiplicative diagonal pairs with the three-index diagonal relation, the swap conjugations and involution identities, the diagonal and permutation actions on roots and the two-letter Bruhat calculation in the last display of C3. These were all proved in C2–C3 independently of the existence of larger charts. In particular the bound is

$$
            (q-1)^{n-1} q^{n(n-1)/2}
                 \prod_{i=1}^n(1+q+\cdots+q^{i-1})=|\mathrm{SL}_n(q)|.
$$

The first projection is onto, hence an isomorphism. The second image contains all the root lifts and projects onto $A/Z(A)$. Therefore it is all of $A$, since the commutator of any two elements of $A$ equals the commutator of representatives in this image, and $A$ is perfect. The asserted surjection is obtained by inverting the first projection and applying the second. Its kernel is contained in the scalar kernel of the ordinary projective map.

For a supplied action on $A$ inducing a specified projective diagonal action, the surjection intertwines it with diagonal conjugation. Indeed the two maps from $\mathrm{SL}_n(q)$ have equal projection and differ by a homomorphism into $Z(A)$, trivial by perfection. The same argument gives intertwining for field, graph and linear conjugations, using the corresponding maps on the special linear group.

The construction chooses a lift by scanning $A$ for each designated root element. The full product table has at most $q^{n^2}|A|$ group elements. All comparisons, including the collection proof, are finite by A6. The field operations and the odd-order and square argument are on the supplied tables. Thus the implication is uniform in $I\Sigma_1$.

## C5. Three positions over a larger field

The same result holds at $n=3$ when $q\ge8$ is even. In C2 for a common row choose multiplier $a$ on that row and the second root's column, and $a^{-2}$ on the other column. This scales the first root by $a^3$, nontrivially for some $a$ since $q-1>3$. Use the reciprocal calculation for a common column. The commuting and additivity arguments therefore still hold.

For the product identity in C2 choose equal multipliers $a$ on $i,j$ and $a^{-2}$ on $k$. This proves the identity for $t=a^{-3}$. The additive span of the nonzero cubes is the full field. It contains one and is closed under products by distributivity, so is a subfield by finiteness. If proper it has at most $\sqrt q$ elements by the vector-space degree. But it has at least $1+(q-1)/3>\sqrt q$ for $q>4$, by squaring or factoring $(\sqrt q-1)(\sqrt q-2)>0$. Thus additivity gives the product identity for every $t$. There is only one intermediate position for each root. No fourth position is needed thereafter, as the upper bound in C4 uses the actual commutations and monomial actions. The extra span computation uses at most $q$ entries and the inequalities can be checked by integer arithmetic.
