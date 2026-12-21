# Repeated horizontal marks and modified return objects

Proof (`teams/09/default.tex`) · Review (`teams/09/default-review.md`) · Finite checks (`teams/09/default_checks.py`)

## Why a new comparison was needed

The activated construction of b27a:node (`teams/27/activation.tex`) names one horizontal family and lets the receiving data vary. The signed lift lives over several positions of that family. The first return acts on that product and a new position, the subsequent threshold calculation first uses two positions, and the lower frequency test must remember the chosen cut on one particular position. Neutral factors cannot just be removed in these identifications. A rank-one object in a category with real ranks need not even be simple.

There are two problems with different solutions.

* At an unused position retain the actual zero object of the **width parameter**, namely the positive-rank bundle \(H(0)\). Control full optimizations on its cylinders by the tilted convolution rule.
* When a change of two occurrences introduces a correction square of zero energy, identify the two widths by maps on the same product. This is a condition on the sections and degrees of that product. A statement about values of unmodified calls misses the naturality with the origin flags.

A useful warning is b23:mincidence (`teams/23/matched.tex`). Restricting two sign labels to match the same reference gives conditional mean one for their pair product. Matching each with an independent reference gives mean zero. The event probabilities agree. This is why the proof starts only after the repeated Gram entries on the actual product have been determined. The two successive selections of b23:dtwo (`teams/23/separate.tex`) and the common axis in b11f:axis (`teams/11/placement.tex`) are relevant here.

## The scalar choice and the two sections

I, lines 44490–44494 (`I.tex`) uses an uncountable field to choose one coefficient avoiding every positive kernel. On an arithmetic list the finite part of that argument gives b12:short (`teams/12/proof.tex`). From \(L\) choices one obtains a sum of generic kernel ranks at most the sum of the ambient ranks divided by \(L\). This need not vanish.

For example take countably many rational vector spaces of dimension one with weighted ranks \(2^{-j}\), \(j\ge1\), and all spaces at every twist unchanged. On the \(j\)-th atom take the two scalar sections \((s_j,t_j)\) spanning the \(j\)-th line of \(\mathbb P^1(\mathbb Q)\). A rational linear combination of the two sections kills at least one atom. All the pencils are exact since \((s_j,t_j)\ne(0,0)\). Ranks are complete on the product lattice of the indicated subspaces, and one can give all cuts degree zero in this generic example. A single rational linear combination need never implement the required isomorphism. Taking \(t\) on atoms where \(s=0\) and \(s\) elsewhere does implement it.

For an endomorphism in a complete rank category the Fitting decomposition in R, lines 54647–54651 (`rank.tex`) uses kernels and images of powers. In the present application the source of a power is a different width at every step. For a bi-infinite pencil let
\[
 N_i(n)=\ker(s^n:B_i\to B_{i+n}),\qquad
 P_i(n)=\operatorname{im}(s^n:B_{i-n}\to B_i).
\]
The main new step is equality of the **saturated degrees** of \(N_i(n)\) at different \(i\). A clear argument uses a triangular array of lifts. Starting with \(y\in N_{i+1}(n)\) and \(x_n=0\), lift each pair \((s^ky,x_{k+1})\) along \((t,s)\). Compatibility holds at the top since \(s^ny=0\), and at the next step by the lift just made. The exact left column is strict, so \(x_0\) is the value of an integral map. It is the inverse to \(t\) on the kernel intervals.

Consequently \(a_n=|N_i(n)|\) and \(e_n=d(N_i(n))\) are independent of \(i\). The overlap is \(a_{2n}-a_n\). For the two different directions of the string the graph inequality reads
\[
   d(P_i(n))+e_n\ \ge\ d(B_{i-n}).
\]
If the right side is constant, the limiting kernel and image have finite degrees whose sum is at least the whole degree by upper semicontinuity. Since their sum map is already an integral generic isomorphism, the reverse bound holds and its inverse is integral. I had initially expected to need semistability on every twist. That estimate became unnecessary once the kernel degrees were identified before taking the rank limits. In particular on a residual width it suffices to know the same rank and the same degree along the null square.

The resulting map is \(t\) on the limiting kernel and \(s\) on the limiting image. Each is an isomorphism on that part. Preservation of the two filtrations by commuting maps yields naturality. If another square has commuting sections, both of those sections commute with this map. Applying naturality a second time proves commutation of the two new isomorphisms. This gives a useful order-independent identification on any rectangular family of these twists.

## Why the local calculation needs its own proof

Reduction of a saturated kernel can be smaller than the kernel on reduction. For a simple example use \(s(x,y,z)=(p y,0,z)\) and \(t=1\) on a free integral module. The first kernel has rank one. Modulo \(p\) its reduction is a proper part of the two-dimensional kernel. On the second power the nilpotent block has been killed and the two descriptions agree.

In the proof \(s\) acts invertibly on \(P_i\), so the actual kernel of the reduced power lies inside the reduction of \(N_i\). It contains the specialization of \(N_i(n)\). Both outer lengths differ by \(b(a-a_n)\) at duration \(b\). The reversed bound holds for the image using factorization through \(P_i(n)\). Thus the specialized two summands are intrinsic to the local pencils. This gives naturality for maps of the local pencils, including when those maps have no chosen generic lift. It avoids any assertion that the first kernel reduces exactly.

## Finite stages and order of choices

It is possible to choose the splitting while the length of the available strings grows. At index \(m\) ask for steps through \(2^{m+1}+2\). For each \(n=2^j\), \(0\le j<m\), add the overlap losses on all requested strings, including all residuals. The resulting \(m\) numbers sum to at most the total ambient rank. Choose a common exponent with loss at most that bound plus one divided by \(m\), using strict slack. The small overlap gives complementary cuts in the last limit. The only defect in the displayed degree argument is \(n c\) for the one-step slope \(c=d(B_1)-d(B_0)\) of the total degree along a string. A bound \(2^m\sum |c|\to0\) disposes of all these terms.

The correction at a string is \(b_l u_l^2\). For rank bound \(r_l\) choose
\[
 B\ge 1+\sum_l r_l b_l \|u_l\|_1^2.
\]
The Gram accuracy \(1/(m2^m B)\) gives the required bound. This uses the actual measured Gram table before the last limit. Include every sign word in the finite menu if the sign is still unknown. At the cost of larger ordinary levels one can therefore specify the finite enlargement before choosing a winning lift. Large intermediate twists have no uniform degree tail requirement in this version. The central vertices and arrows still need admissibility. The argument uses a single joint family of diagrams for the enlarged requests.

## Moving a copy which has the same vector

An even more useful calculation came from comparing a single common occurrence with an independent tensor of several occurrences. Before doing this, put all positions on both sides, with unused positions at zero width. Write the difference of the two quadratic forms as \(2\sum_j n_jv_j\), where the \(n_j\) are differences of copies and hence null. A single centered term has second factor \(v=b(x-(p+p')/2)\). The Schur complements have the same degree because every changed term has a null factor.

A correction by a square is exact using the splitting above. A mixed term including a marker has no such pencil. Put \(V=\sum v_j^2\), \(U=\sum n_j^2\) and take \(\epsilon=\eta/(L+2)^2\) with \(4\eta V\) inside all marker margins. With \(Q'=Q+2\sum n_jv_j\) use the dual paths
\[
 Q\ \simeq\ Q+\epsilon^{-1}U
        \longrightarrow Q'-\epsilon V
        \longleftarrow Q'.
\]
The first shortening steps are \(\epsilon(v_j-\epsilon^{-1}n_j)^2\). Only their small marker parts restrict how many times one can take them. At every step use \(L\) scalar choices and the finite estimate from b12:short. The two composites have vanishing generic kernel and their end degrees converge to the same value. The common target embeds into \(2^k\) copies on \(Q'-\eta V\) and is a quotient of \(2^k\) copies on \(Q'\). These two *fixed* comparisons control both tails. In the extra limit the composites are bundle isomorphisms. At no point is the large intermediate \(Q+\epsilon^{-1}U\) required to have been represented by an admissible family of primitive inputs. Only the composites with their fixed sources and controlled targets are passed to the limit.

For primal activated slots use \(Q\to Q+\epsilon V\) and \(Q'\simeq Q'-\epsilon^{-1}U\to Q+\epsilon V\). Changing a centered row separately at each marker leaves each step diagonal in the marker coordinates. Hence the actual grade and degree rule b27a:change (`teams/27/activation.tex`) suffices. The same difference of forms is retained at residuals by subtracting an ordinary marker increment from both sides. The construction does not give arbitrary equivariance under changes in that difference. For the first return and the diagonal comparison on actual separate products the square comparison alone suffices.

## Modification, products and the quantities retained

The local condition of a modification is a preimage in a single window on each component. After summing repeats as in b30j:one (`teams/30/w-joint.tex`), take that preimage on the whole ambient. The enlarged optimization then becomes an ordinary tilt on the intermediate form. Neutral tensor convolution gives its value even against competitors acting on the spare position. Generic penalties for endpoint and graph incidence fit into the same comparison. By b12:rclosed (`teams/12/registration.tex`) the extremal tuples are the original ones under this operation, including at jumps. This controls the four lower observations in b29r:profile (`teams/29/realization.tex`). It would be false to use it for a new test operator which acts inside the spare position.

The first correction is \(w(a\sum_j e_j b_j(\mu_j-\mu_*))^2\). The second is \(M(A_1-A_2)^2\). Each is null at the common exact real Gram. Apply the isomorphism also on every residual, including the shortened origin and torsion vertices. The inverse commutes with their tests and carries the flagged modification. Thus the detector returns a cut on the actual last factor and the adjusted-arrow proof can use ordinary product flags on its target. To pass to the full threshold of R 15.4 one uses greatest prefixes on the modified tensor. Any nonzero subobject of the quotient at the target strike must have strictly smaller slope. Equality would enlarge that greatest prefix. This yields the formula even at a slope atom.

The proof of b09:daxis (`teams/09/default.tex`) records the dependencies on actual selected words, the signed lift and the detector. It uses the receiving hypotheses of b25:receiver (`teams/25/carrier.tex`) and the diagonal and coordinate tests on the selected system. It gives no construction of those inputs on an unrelated system.
