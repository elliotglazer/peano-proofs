# Research notes on relative saturation and the order of the limits

## Which numbers are standard in a rank argument?

The base is a countable countermodel M of a proposed numerical consequence of PA. All its elements play the role of ordinary integers for the next level. For a putative counterexample to exclusion this includes the index j, the tuple, the successful precision and every rank occurring inside the tuple test. For a failure of matching it includes the curve and all j below J(E). A witness in an elementary extension to the original numerical formula would already contradict the failure in M. An object in a quotient called a witness need not supply such a numerical witness.

A plain ultrapower over the ordinary natural numbers fails a useful test. If b in M exceeds every ordinary integer, the class of the sequence 0,1,2,... lies below b and is greater than each ordinary integer. It is not a constant M-element. A finite list of length b has therefore acquired an index outside its original interpretation. A separate problem is that arbitrary subsets of [0,b) need not be coded. The ordinary cut restricted to that interval is a counterexample by bounded induction. This also disproves any plan that combines end extension with saturation for all externally listed types over M. The type giving the bits of that cut below b is externally finitely satisfiable, and an end extension cannot contain the code.

The replacement works on a single joint table at a time. A block of b bits has 2^b possible values in M. For a fixed arithmetic formula over an unbounded arithmetic reservoir, choose the lexicographically greatest block occurring unboundedly often. PA bounds all failed alternatives and ensures coherent restrictions. Thin the reservoir arithmetically. Do this externally once for each ordinary formula template, leaving its parameters free. The resulting ultrafilter decides each template by one arithmetic predicate and preserves intersections of all jointly given model-finite lists. It does not decide a uniformly coded list of all formulas. Iteration is composition on formulas, of externally fixed depth.

## An external graph with enough witnesses

The main difficulty with the optimization graph is that a later table may use answers fixed earlier, but a large candidate row need not have its whole value vector in the upper model N. Ordinary compactness for the expanded language does not ensure that N still end-extends M or that the induced answer tables are arithmetic in M.

Write P for internal partial commitments which retain feasibility through every floor ρ_k for k in M. Every single allowed choice is dense in P. To see this use the one-step finite implication at each k, then overspill in the original language. For a test Φ(t,x) of the form "there is a finite code with a correct list of graph calls" ask which positions in the first m can be made true together in an extension of the current commitments. At floor k take the lexicographically greatest feasible positive pattern B(m,k). For fixed m in M, this value lies in M because N is an end extension. Its graph on M is arithmetic by conservativity. As k increases it can only decrease. The range in M has a least member by arithmetic induction. The stabilized patterns B(m) are coherent across m, including nonstandard m. Their arithmetic definition can be lifted to N.

Now require a commitment through floor m for all the ones in B(m). Each m in M works. One overspill yields a commitment for an h above M, hence one internal array of positive witnesses for all base indices. A later positive answer at a zero position t would improve B(t+1) at its stabilized floors. To rule out a positive appearing first in the final union, every internal query list, even one of nonstandard length up to the allowed bound, is required to be prescribed as a whole at some step.

There is a second dense requirement for a variable x shared by all tests. If arbitrary base prefixes have a common x in some stronger commitment, overspill gives x for all base indices. Otherwise some prefix must stay false in the final union. The preceding positive-pattern construction for a putative final x supplies one stage witnessing all its positive positions. Taking the later of that stage and the current stage gives the contradiction. Taking a maximum of externally many stages would be invalid.

For the additional family parameter i, the test for the first m questions at i concatenates answer lists. Reserve a ratio of locality length to individual list length greater than every element of M. The truth of all concatenated tests is arithmetic on (i,m). A universal number quantifier in M detects exactly the indices admitting a common x. A second application of the shared-variable argument supplies one array of all x_i. This is the part needed when passing to suprema over admissible representatives.

For countable real constraint families, quantifying over all new real tables would spoil the arithmetic pattern test. The repair uses singleton answer prescriptions. An extension witnessing a block can be weakened to the initial commitments and one singleton per queried occurrence. A chosen sublist of r singletons and old bundles uses at most r original bundles. Project each such sublist onto its unknown real answers and intersect all the resulting weak rows. Uniform compactness in the bounded box is equivalent to success of every finite rational feasibility test. This works for closed affine conditions and specified compact auxiliary coordinates. General quantification over real tables has not been eliminated.

## The order matters at two different levels

The product filter with i outermost evaluates j first. The bit i<j has limit one in that order and zero in the reverse order. A replacement with a single diagonal j=i gives zero. For the inner-boundedness ring, the error 1/(i+1) tends to zero in the product but is a positive constant at each fixed i. Its inverse is inner-bounded and the error is outside the maximal ideal. The ideal condition is instead inner limit zero on an outer large set. It is an arithmetic test of the outer index when all entries are tables. Include that test before making the diagonal choice.

A related trap concerns arrows. A product graph may have nonzero inner projection defects for every i. The represented subobject survives as an inner relation. Its limiting outer projection defects vanish, which is exactly the outer graph condition. The relation calculus proves this independently of the existence of abelian quotient categories in a weak formal system.

For a cut X and upper-bounded possibly minus-infinite score d, normalize to h=1/(1+C-d). The test that scores close to u are possible at the class of X is

    for every k, on a large set of s, there exists y
    with distance(y,X_s) ≤ 2^(-k) and h(y) ≥ u - 2^(-k).

The projection over y must be arithmetic with joint witnesses. Take the supremum of passing rational u by dyadic meshes and then one diagonal of the witnesses. This gives an attaining representative across all precisions. To flatten two relaxations the easy inequality is from increasing the inner score. The reverse uses one arithmetic array of inner recoveries indexed by i. A pointwise collection of externally selected representatives would not suffice.

## Two repairs to the strong-extension argument

The large-cardinal closure in the elliptic RH companion is used to realize diagrams constructed in later extensions while fixing old parameters. For bounded observables governed by closed laws this can be done in a countable union of arithmetically presented stages.

Start with an enumeration of forbidden open patterns and infinitely many reserve names. Given finite commitments, compatibility is an arithmetic question. Assign binary digits to all bounded atomic values. A finite digit string is rejected if it certifies a forbidden open pattern or misses a prescribed closed interval. The assertion that all levels survive is arithmetic. PA constructs the leftmost infinite path by checking for arbitrarily long extensions. For a forbidden open conjunction with nonstandardly many entries the common witnessing level uses arithmetic collection in M.

Process all finite requests over names by accepting each compatible request with fresh witnesses. If a request were realized in an extension, assigning the fresh names at its step to those witnesses would have preserved all earlier commitments. That proves the finite request property. Initially it appeared necessary to lift each countable diagram to an ultrapower and restart there. The obstacle is that a new parameter of the ultrapower need not inherit the same extension property.

Instead construct a chain externally. Each stage has the finite request property. Schedule every arithmetic diagram over every old stage. Whenever all bounded prefixes occur in its parameter stage, adjoin its complete conditions with new distinguished names and preserve the entire current table. Each finite part is compatible because the witnesses already exist in the earlier stage. The same tree test and finite-request preparation work again. At the union, an admissible joint family is one living in one stage and given by one table. Realizability over a parameter stage is equivalent to bounded-prefix realizability there. Thus it is arithmetic. All positive indices of a family can be combined into one diagram, yielding joint realizations. This permits reuse of newly realized parameters.

One can also map an extension back, under an explicit presentation condition on the extension. When mapping a new chart, include all finite requests over it realizable in the extension. Keep the variables for chart names shared and rename each request's extra witnesses separately. Finite joint witnesses in the extension make every bounded part a realizable request over the previous chart. Realize the combined diagram in the prepared system and retain only the images of the chart names. Repeat externally for the remaining charts. Arithmetic truth of these finite requests and the simultaneous witness property are real assumptions. Without either, the list of obligations need not be an arithmetic table.

This gives an actual closure result for the normalized lattice and cylinder profiles. The geometric problem remains to enforce the full arithmetic category, its exactness, quantitative specializations and all tilted transforms by a presentation with the same properties. In particular an unbounded degree, an unknown integrability modulus or a merely positive rank cannot be silently treated as bounded closed data.

## Descent without a joint mixed table

Let L_n(X)=inf_Y [ρ(X,Y)+n c(Y)] with nonnegative submodular cost c, and write L=sup L_n. The calls determine all L_n. At precision 2^(-q), maximize rank approximately among Y with cost at most 2^(-q) and distance to X at most L+2^(-q). The suprema A_q decrease to A. For any ε choose q with A_q ≤ A+ε and n with L_n ≥ L-2^(-q-1). Two such near-optimal cuts with tolerances at most min(ε,2^(-q-2)/(n+1)) have join in the q-th feasible set. Submodularity gives the cost bound, and the meet's distance lower bound controls the join's distance. Their ranks are at least A-ε, so their mutual distance is at most 4ε. This yields a joint Cauchy construction of a nearest zero-cost cut.

For X_ij one might try to choose j(i) by comparing with the extension's witness W_i. This requires a mixed table of distances after extension. Use instead

    f_i(j) = L(X_ij) + lim_k ρ(X_ij,X_ik).

If W is within ε at an inner-large set of j, the first term is at most ε there by preservation of the calls and the second term at most 2ε by the triangle inequality. A minimizing choice up to outer error o(1) and a nearest original clear cut at the chosen X_ij give inner error at most 3ε+o(1). This needs no defining formula for W. With rational finite data and cost gap γ, choose n greater than the rank bound divided by γ. L_n then equals distance to a clear cut exactly. Replacing the inner limit by a weighted mean proves the factor-three statement by averaging.

## Weak arithmetic

One layer of bounded decisions uses cofinal pigeonhole from BΣ₂. Two nested layers for arbitrary primitive recursive Boolean tests already encode Σ₂ truth. The array

    A(x,i,j) = [there is u ≤ i such that for all v ≤ j, θ(x,u,v)]

stabilizes in j by BΣ₁, then stabilizes in i to the truth bit of ∃u∀v θ. A number code for those bits on every bounded x-interval yields IΣ₂ by bounded induction. Thus even ordinary stabilized limits cannot be treated as arbitrary admission of bounded truth patterns after two layers.

For fixed-depth inequalities with numerical intermediate values one can pick the indices in order. At a fixed prefix collect the Π₁ tail thresholds by BΣ₂ for the current finite list, then choose the next index. The list may depend on choices already made. If the thresholds are supplied by total calculations, BΣ₁ suffices. The obstruction concerns unrestricted iteration and does not settle the strength of the BSD rank sentence.
