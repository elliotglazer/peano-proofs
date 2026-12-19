# A concrete obstruction to importing all of Noetherianity

Original calculation, 18 December 2026 UTC. The immediate question is about the unrestricted lemma in the proof. It is important to distinguish it from the finite classification theorem and from the particular consequences used in the proof.

## Two ways to encode descent

The first idea was to track the usual stack evaluation of Péter's function. At each level record the count of pending continuations, then the current argument plus one if this is the active level, zero otherwise. Read from the highest level down. Expanding a successor case decreases the active argument before it adds a continuation one level lower. Returning decreases a continuation count before it inserts its argument. Both moves decrease lexicographically. The switch from $A(m,0)$ to $A(m-1,1)$ also decreases. For the last return the machine can simply enter the zero state.

The following alternative removes the stack and uses just one entry per level. Let
$$
F_0(x)=x+1,\qquad F_{i+1}(x)=F_i^{\,x+1}(x)
$$
where the superscript denotes iteration. Start with $x=n$ and $(a_n,\ldots,a_0)=(1,0,\ldots,0)$. Choose the least subscript $i$ with $a_i>0$. Decrease $a_i$ by one. If $i=0$ increase $x$ by one, otherwise set $a_{i-1}=x+1$. The old $a_{i-1}$ was zero. Freeze at the zero vector. The time-$t$ state is primitive recursive and all entries are at most $n+t+1$.

In ordinary mathematics the process terminates by fixed finite lexicographic descent for each input. The value $F_n^{a_n}(\cdots F_0^{a_0}(x)\cdots)$ is invariant. The output is $F_n(n)$. No uniform assertion of termination in weak arithmetic is used to verify the equations for any one step.

Each primitive recursive function $g$ is bounded by some $F_i(M)$ with $M$ the maximum of 2 and the inputs. Indeed each $F_i$ is increasing, exceeds its argument, and $F_{i+1}(M)>F_i(M)$ for $M\ge2$. The initial functions satisfy the assertion at level zero. Take a common level for the constituents. A composition costs at most two iterates. A primitive recursion costs at most one initial iterate and one for each step, since the argument of each next step is bounded by the preceding majorant. At most $M+1$ iterates suffice in both cases. This proves the claim by induction over the construction of $g$. In particular the diagonal is not primitive recursive.

## Geometric coding

An ideal-chain example using only powers of single variables would be inadequate. The supports of such monomials ignore multiplicities, and the lemma about the Zariski topology concerns actual closed sets.

Take distinct field elements $c_0,c_1,\ldots$ and use the first-row unipotent copy of affine $d$-space in $\mathrm{GL}_{d+1}$. The unspecified entries of the matrix are those of the identity. Write $y_1,\ldots,y_d$ for the free entries in columns $2,\ldots,d+1$. This copy is closed in the induced topology. For a vector $a$ of length $d$ read from the left, set
$$
X(a)=\bigcup_{j=1}^{d}\bigcup_{h<a[j]}
\{y:y_i=c_{a[i]}\ (i<j),\ y_j=c_h\}.
$$
If $b$ is lexicographically less than $a$ then $X(b)\subsetneq X(a)$. For an element of $X(b)$ compare its first specified strict decrease with the first difference of $a,b$. The earlier position witnesses membership in $X(a)$, including when both positions coincide. The tuple with coordinates $c_{b[i]}$ belongs to $X(a)$ but misses $X(b)$. This is a bounded verification on a list of coordinate equalities.

Rationals $c_h=h$ suffice. To work in characteristic two start at $\mathbb F_2$ and go from $K$ to $K[T]/(T^2+T+b)$ with $b$ outside the image of $x^2+x$. Each image point has two inverse images since the kernel has size two. The quadratic has no root and is irreducible. If $K$ has $q$ elements labelled below $q$, label $u+vT$ by the code of $u$ plus $q$ times the code of $v$, with zero coded by zero. This preserves all old codes, and squaring the field size at each step is primitive recursion. Take elements labelled by the required indices in a sufficiently high field. The tests and witnesses commute with every further field extension. We do not require the tower itself to be algebraically closed.

## Strength of the unrestricted assertion

Put $d=n+1$. The family $X(a(t))$ is primitive recursive from $(n,t)$. Equal consecutive members force a zero state at time $t$ by the bounded witness just given. Even the claim of existence of a single non-strict comparison in this specific descending family would give
$$
\forall n\,\exists t\quad a(n,t)=0.
$$
This is a $\Pi_2$ sentence with primitive recursive matrix. A proof in $I\Sigma_1$ would give a primitive recursive witness by [Ferreira, *Notre Dame Journal of Formal Logic* 46 (2005), Theorems 1.1 and 2.1(1)](https://projecteuclid.org/journals/notre-dame-journal-of-formal-logic/volume-46/issue-1/A-Simple-Proof-of-Parsons-Theorem/10.1305/ndjfl/1107220675.pdf). Use first the conservation over the universal presentation of PRA, then take the first successful member of the finite list of terms. Reading $x$ at that time would give a primitive recursive diagonal function. This contradicts the domination calculation.

The result concerns a proposed unrestricted arithmetic replacement for the general Noetherian-space lemma in [the Axiom code](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/SeminaireExp3Basic.lean#L303-L309). The obstruction needs growing dimension and arbitrary reducible closed sets. It gives no separation for a fixed rank, for the required word products in that proof or for the exhaustiveness statement of CFSG.
