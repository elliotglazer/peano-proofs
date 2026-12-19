# An odd normalizer and the two Sylow tests

**Theorem.** Use the hypotheses of [TwoPart](TwoPart.md), up to and excluding its conclusion. Take $T$ Sylow at two in $H$ and write
$$
    A=\Omega_1 Z(T),\qquad J_T=\langle B\le T:
                     B\text{ elementary abelian of maximum order}\rangle .
$$
Then
$$
 \begin{split}
 &r_3(N_H(T))\le1,\\
 &N_G(A),N_G(J_T)\le H
                  \quad\Longrightarrow\quad 3\nmid |N_H(T)|.        \tag{1}
 \end{split}
$$
The two normalizer containments in the second line are separate assumptions. There is no bound on the order of $T/(T\cap O_{3'}(H))$ in this theorem.

If $D=H/O_{3'}(H)$ and $B$ is Sylow at two in $D$, this gives the same conclusions on $N_D(B)$. Indeed the map $N_H(T)\to N_D(B)$ is onto for the image $B$ of $T$, by Sylow conjugacy inside $TO_{3'}(H)$, and the kernel is prime to three. In particular $C_D(B)$ has 3-rank at most one.

## 1. A natural action with its central summand

It suffices to prove the second assertion. A plane in $N_H(T)$ would normalize both characteristic subgroups in (1), so the local intersection hypothesis would give both containments. Suppose therefore that the containments hold and $z$ has order three in $N_H(T)$. Then $N_G(T)\le H$. Apply [Primitive, §4](Primitive.md) to get $T$ Sylow in $G$ and an escaping subgroup $X$ minimal over $T$ inside a maximal escaping 2-local. Write
$$
          R=O_2(X),\qquad M=X\cap H,\qquad V=\Omega_1 Z(R).
$$
The characteristic-two condition gives $A\le V$, and $C_X(V)\le H$ since $N_G(A)\le H$. Also $J_T\not\le R$, since otherwise $J_T=J_R$ is normal in $X$, contradicting $N_G(J_T)\le H$.

Every maximum-order elementary abelian subgroup $B$ of $T$ outside $R$ gives an offender on $V$ by comparison with $(B\cap R)V$. Use Primitive, §§1–3, and the strong-embedding argument of [Generating, §2](Generating.md) through the assertion $3\nmid|M|$. This gives
$$
                X/R=\operatorname{SL}_2(q),\quad q=2^n,\quad
      n\text{ odd},\qquad M=N_X(T),\qquad 3\nmid |M|.               \tag{2}
$$
Here $q=2$ includes the solvable case. In the cyclic rotation alternative of Primitive the rotation subgroup of index three would be in the core of $M$, so is trivial by strong 3-embedding. In the other case the intersection of opposite point stabilizers has order divisible by $q-1$, forcing $n$ odd and ruling out the field 2-group.

Put $F=C_V(X)$. If $q>2$, Primitive shows $V/F$ is the natural module, $A=C_V(T)$ is the full preimage of the translation-fixed line and every $B$ as above maps onto $T/R$. Moreover each member of $T\setminus R$ fixes exactly $A$ in $V$. For this last claim one can compare its displacement, at least $n$ on the natural quotient, with the displacement at most $n$ for all translations from the offender inequality. If $q=2$, use the normal subgroup of order three in $X/R=S_3$. Its moving space in $V$ is a binary plane, since the reflection exchanges the two nontrivial weight spaces over $\mathbf F_4$ and has displacement one. It fixes the remaining summand. Thus precisely the same natural quotient and translation assertions hold, including the fixed summand $F$.

Every three $x$ of $X$ has displacement $2n$ on $V$, since on the natural quotient it has no nonzero fixed vector. Indeed a determinant-one element fixing a nonzero vector belongs to a translation group. The equality of the displacement uses the coprime splitting for $\langle x\rangle$ and $F$ fixed pointwise.

## 2. A pair that cannot be interchanged by the odd group

Write $N=N_H(T)$. We form all the conjugate lists
$$
                 (X_i,R_i,V_i,F_i)
$$
under $N$, and put $L_i=[V_i,T]$. Thus $T,A$ are common to the lists, $V_i=\Omega_1 Z(R_i)$, $R_i=C_T(V_i)$, $A\le V_i$ and $L_i\le A$. The action of $N$ on the distinct subgroups $V_i$ is transitive of odd degree, since $N/T$ has odd order. We claim
$$
                            [V_i,V_j]=1\qquad\text{for all }i,j.     \tag{3}
$$

Suppose $[V_i,V_j]\ne1$. Each action fixes exactly $A$ in the other module, so $V_j\cap R_i=A$ and $V_j R_i=T$, with the symmetric equalities. For $K=R_i\cap R_j$ this gives
$$
                 R_i=V_i K,\qquad R_j=V_j K,\qquad
             \Phi(R_i)=\Phi(K)=\Phi(R_j).                           \tag{4}
$$
The last equalities use $V_i,V_j$ elementary and centralizing $K$. The group $\Phi(R_i)$ intersects $V_i$ inside $F_i$. To see this, the group $V_j$ centralizes $R_i/V_i$ since $[R_i,V_j]\le A$. It centralizes $\Phi(R_i)$ itself, as changing elements of $R_i$ by central involutions leaves their squares unchanged. Thus all its $X_i$-conjugates centralize $\Phi(R_i)$. They project onto generators of $X_i/R_i$ by the opposite translations, and $R_i$ centralizes $V_i$. This proves the intersection assertion. In particular,
$$
          u\in V_i\setminus A,\ v\in V_j\setminus A
                      \quad\Longrightarrow\quad [u,v]\notin\Phi(K),
$$
by the natural commutator $b_i(u)t_i(v)\ne0$ modulo $F_i$, with $b_i$ the coordinate on $V_i/A$ and $t_i$ the parameter on $T/R_i$.

It follows that **every involution** of $T$ lies in $R_i\cup R_j$. Indeed $T=V_i V_j K$ and the square of $uvk$ is $[u,v]\,k^2$, since $[V_i,V_j]\le A\le Z(T)$ and $K$ centralizes both. It cannot be one for $u,v$ as in the last display.

If $[V_i,V_k]\ne1$ for another label $k$, then $V_k\le R_j$ since it is a subgroup in that union and is not contained in $R_i$. Hence
$$
        [V_k,R_j]\le V_k\cap\Phi(R_j)
                      = V_k\cap\Phi(R_k)\le F_k ,
$$
using (4) for the pairs $(i,j)$ and $(i,k)$ and normality of $V_k$ in $T$. The natural action now gives $R_j\le R_k$, so equality holds, and $V_k=V_j$. Thus in the graph on **distinct** modules with edges for noncommuting pairs, every vertex incident to an edge has just one neighbor. By transitivity an edge would partition the vertices into pairs, contradicting their odd number. This proves (3).

## 3. Joining the commuting conjugates

Set
$$
                      W=\langle V_i:\text{all }i\rangle .
$$
It is elementary abelian by (3), is normalized by $N$, and lies in every $R_i$. We need the following two consequences of [FieldTranslate, §§1–4](../../B6/FieldTranslate.md).
$$
 \begin{split}
          J_{R_i}\ne J_{R_j} &\quad\Longrightarrow\quad L_j\le F_i,\\
                           &[W,X_i]\le V_i.                         \tag{5}
 \end{split}
$$

Here are the details of that application, including two changes to the hypotheses. With its notation $H,B,Q,X,Z,K,D,E$, substitute
$$
                     X_i,T,R_i,V_i,F_i,A,J_T,J_{R_i}
$$
respectively. The equal-order replacement, its membership conclusion, and the coordinate formula (31) hold by §1 above. Use just the automorphisms of $T$ induced by $N$ for transport. All the needed changes of labels exist in this group. In the treatment of an upper triangular element in §3 there, the conjugating member of $X_i$ normalizes $T$, so belongs to $N$ by (2). Thus this use of the family of all translates is also justified. Its assumption 3, concerning a nonidentity characteristic subgroup normal in the overgroup, occurs only **after** (34) in the conclusion of §5 there and is unnecessary here.

For $q=2$ the very same proof through (34) applies. The opposite translations are two distinct reflections generating $S_3$, and an involutory lift exists by an element in a largest elementary subgroup projecting onto the order-two translations. The common-central-subgroup argument uses only two distinct lines, the equality $b_i(u)t_i(s)$ and the resulting index $q$ for a nonzero parameter map. The coset test in the normal-closure argument uses that a matrix with nonzero lower left entry can be made trace zero by adding a multiple of its second row to its first. This holds also over $\mathbf F_2$. The second transport uses the two projected translation groups generating the quotient and the fact that the opposite translations move the fixed line off itself. Both hold for the pair of reflections. Perfectness of $\operatorname{SL}_2(q)$ is used in the conclusions after (34), which we do not take. Thus (32) gives the first assertion of (5), and (34) gives the second for the normal closure of $J_T$ in $X_i$. This normal closure together with $R_i$ is $X_i$. Since $[W,R_i]\le A\le V_i$, the second assertion follows in full.

In particular $Y=\langle X,N\rangle$ is contained in the escaping 2-local $N_G(W)$ through $T$, so $r_3(Y)\le1$ by Primitive, §4. Every three in $Y$ is conjugate to a three in $X$, since its Sylow 3-subgroups are cyclic. By (5) each three in $X$ has displacement exactly $2n$ on $W$. Indeed it acts trivially on $W/V$ and has that displacement on $V$, so use coprime splitting. Consequently
$$
                                d_W(z)=2n.                          \tag{6}
$$

## 4. Separating distinct modules

In fact
$$
                    V_i\ne V_j\quad\Longrightarrow\quad L_j\le F_i. \tag{7}
$$
In view of (5) suppose $J_{R_i}=J_{R_j}$. Let $B$ be a largest elementary abelian subgroup of $T$ outside $R_i$. Then $B$ is outside $R_j$ as well. Otherwise $B\le J_{R_j}=J_{R_i}\le R_i$. The largest subgroup $(B\cap R_i)V_i$ inside $R_i$ contains $V_j$, since $V_j\le J_{R_j}$ by replacement and centralizes $J_{R_j}$. Thus
$$
                         [V_j,b]\le [V_i,b]\qquad(b\in B).
$$
For $b\notin R_i$, $[V_i,b]\cap F_i=1$ by the natural coordinates and $C_{V_i}(b)=A$.

On the other hand $[W,R_i]\le F_i$, since this subgroup lies in $A$ and is $X_i$-invariant. To check the latter implication, its image on the natural quotient would be an invariant subgroup inside a fixed line, hence zero by the opposite translations. For $s\in R_j$, choose $b\in B$ with $sR_i=b R_i$. Then $[V_j,b]\le F_i$ since $s$ centralizes $V_j$. The preceding paragraph forces $b\in R_j$. Now $B\cap R_j=B\cap R_i$ by $B\cap R_j\le J_{R_j}=J_{R_i}$ and symmetry, whence $s\in R_i$. Thus $R_j=R_i$ and $V_j=V_i$, proving (7).

The natural and central coordinates separate the translates in both directions. The spaces $V_i/A$ for distinct $V_i$ form a direct sum in $W/A$. Indeed in any dependence the member of $V_i$ commutes with every member of $T$ modulo $F_i$, by (7), so belongs to $A$ by the natural action. Also the map
$$
                      A\longrightarrow\bigoplus_i A/F_i
$$
for distinct $V_i$, choosing one label per module, is surjective. Each $L_i$ maps onto its own summand and is killed in all the others. 

Suppose $z$ moves $V$. The three modules $V,V^z,V^{z^2}$ are distinct. Use these three labels only, transported by $z$. On their direct sum modulo $A$, $z$ has displacement $2n$ by cyclic permutation, and on the three corresponding quotient spaces of $A$ together it has displacement $2n$ for the same reason. Thus $d_W(z)\ge4n$, contrary to (6). We conclude $z$ normalizes $V$.

## 5. The fixed module implies strong embedding at two

The group $Y_0=\langle X,z\rangle$ lies in $Y$ and acts on $V$. Its image $I$ contains a copy $S_0$ of $\operatorname{SL}_2(q)$ induced by $X$, and the image $B$ of $T$ is Sylow at two in $I$, of order $q$. The image of $z$ has order three since $z$ is conjugate up to power to a three of $X$ in $Y_0$, which also has cyclic Sylow 3-subgroups.

If $q=2$, the image of $z$ centralizes $B$ since it normalizes $B$. But the element of order three of $S_0$ is inverted by an involution, so its centralizer has even index. Its conjugate or inverse conjugate cannot centralize a Sylow 2-subgroup. This excludes $q=2$.

Let $q>2$. Distinct Sylow 2-subgroups of $I$ intersect trivially. In fact every nonidentity member of $B$ has fixed space $A$ and all displacements in $A$. Thus if $B^g$ meets $B$ nontrivially they have the same fixed space and both act trivially on it and modulo it. Together they generate a 2-group of shears, so are equal.

Pass to $\bar I=I/O_{2'}(I)$. The copy $S_0$ embeds since it is simple of even order, as follows from the doubly transitive action, row reduction and perfectness. The Sylow subgroup $\bar B$ retains order $q$, is nonnormal by $S_0$, and distinct conjugates still meet trivially. For the latter, lift a common involution to the two Sylow subgroups and conjugate one lift to the other inside the preimage of the order-two subgroup by Sylow conjugacy. This conjugation can be made by the odd kernel, by writing the preimage as that kernel times the target order-two subgroup. The two Sylow subgroups then agree before projection, proving the assertion after it.

Take a minimal nontrivial normal subgroup $L$ of $\bar I$. It is even by removal of the odd core. Thus $L\cap\bar B\ne1$ and the diagonal torus of $\bar S_0$ makes this intersection all of $\bar B$. It follows that $\bar S_0\le L$ by generation by the conjugates of the translations. The minimal normal subgroup is a product of isomorphic nonabelian simple groups, by [Descent, §4](Descent.md) or the usual minimal-normal proof, since it contains $\bar S_0$. There is only one factor. Otherwise changing a Sylow subgroup in just one factor would produce two different Sylow 2-subgroups of $L$ with nontrivial intersection, also Sylow in $\bar I$. Here each factor has even order and no nonidentity normal 2-subgroup.

The normalizer of $\bar B$ in $L$ is strongly embedded, since $\bar B$ is its unique Sylow 2-subgroup and distinct Sylow subgroups of $L$ meet trivially. [Volume II](../../Embedding/12-recognition.tex) and its [model table](../../Embedding/02-models.tex) give $L\simeq\operatorname{SL}_2(q)$, since only the linear model has abelian Sylow 2-subgroups and their order determines the field. Thus $L=\bar S_0$ by order. The image of $z$ in $\bar I$ still has order three by its conjugacy to a three of $S_0$. It belongs to $L$ by the same conjugacy and normality, and normalizes $\bar B$. This contradicts $3\nmid q(q-1)$. This completes (1).

## 6. Checks and scope

A point in the proof is the use of **both** the quotient $W/A$ and the subspace $A$ in the rank calculation. On either one alone a cycle of three $n$-spaces would have displacement $2n$ and give no contradiction. The equality of Frattini subgroups in (4) is used only on incident edges. One cannot take it for granted on independent commuting pairs.

The cases $n=1$ and $n=3$ illustrate different boundaries. An automorphism of order three cannot move the nonidentity translation at $q=2$, but a field automorphism of order three could normalize the translations at $q=8$. The proof for $q>2$ uses the cyclic Sylow 3-subgroup of the containing local to force the element into the simple socle. It does not presume the absence of field automorphisms.

The labels here lie in the conjugacy action of $N$ on subgroups, so there are at most $|N|$. The group $Y$ is a subgroup of $G$ in the proof, not an abstract completion, and its action on $W$ has a finite table. The use of Volume II concerns a simple section of a proper 2-local. None of this proves either of the two normalizer containments in the second line of (1) in general.
