# Walsh products · from pairs to arbitrary even moments

Edited mathematical development, 17 December 2026. The [complete upper and lower proofs](../moments.tex) are independent of the kernel extension.

## PB-N5 · The special fourth moment

Write $V=\mathbb F_2^n$, and index the retained support polynomials by $d$-spaces $U\le V^*$ via $q_U=1+\mathbf1_{U^\perp}$. In this note $d\ge2$. Two distinct spaces $U,T$ give a sum of masks supported on $D=U^\perp\triangle T^\perp$. Let $C=U\cap T$ and $r=d-\dim C$. The fraction of points in $D$ is
\[
                       2^{1-d}(1-2^{-r}).
\]
This is smaller than the weight of a single retained mask, so the projected cubic moment vanishes. To recover a pair from its sum, pass to the quotient by $(U+T)^\perp$. On the locus where the coordinates for $C$ vanish, the sum is the XOR of the two singleton indicators in the remaining two blocks of $r$ variables. If $r\ge2$ its period subgroup there is zero. Indeed any period would make both differences of singleton indicators constant, which for nonzero translation would require that a two-point set be the whole $r$-space. Shifting off that locus cannot preserve the nonempty support. Consequently the period in $V$ is exactly $(U+T)^\perp$. In this quotient, adding zero to the support gives a union of two complementary $r$-planes in the locus. These are recovered as its maximal linear subspaces, since a vector from each side produces a sum outside. Thus there is only one unordered pair with that sum.

If $r=1$ the argument by periods would lose a direction. Here $D$ spans $C^\perp$, so the common $C$ is still unique. On the word space with one bit per support the retained masks through $C$ together with $q_C$ are a single affine space $q_C+\{\mathbf1_{C^\perp}u:u\in V^*\}$. For $|f|\le1$ its projection has absolute value at most one by modulation and averaging. Deleting $q_C$ costs another one. Thus for real $f$ and $h$ its full projection, $H=\mathbb E h^2$,
\[
              \mathbb E h^4\le3H^2+4(2^d-1)H .
\]
Indeed the constant term of $h^2$ costs $H^2$, the unique-pair terms cost at most $2H^2$, and every $U$ occurs in $2^d-1$ of the affine groups. For indicator inputs subtracting $1/2$ halves the uniform input bound, reducing $4$ to $1$. The primary cubic section uses a connected-component proof of the same uniqueness fact. The [pair tests](../checks/moments.txt) verify the precise collision pattern in several small dimensions.

## PB-N6 · The obstruction to just counting tuples

On a chart with zero planes given by graphs, a zero sum of an even number $k$ of masks says that the symbols of each vector in a linear image $U\le(\mathbb F_2^d)^k$ have even multiplicity. A naive absolute value bound would try to use the coordinate dimension inequality
$2\dim S\le\sum_i\dim\pi_i S$ for $S\le U$. Already at $k=4$ it fails for the even-weight code on one fixed line of the alphabet. Its dimension is three and its four slot dimensions are one. Large families of this type make an argument using only squared Fourier mass impossible. Modulating and averaging on the corresponding affine Fourier space uses the additional hypothesis that the original function is bounded.

The next issue is simultaneous losses among slots. Choose a subspace with largest deficiency $2\dim S-\sum_i\dim\pi_i S$. One wants to remove all coordinates of dimension at least two at no cost in deficiency. Even multiplicity implies the total pairing is zero for every alternating bilinear form by polarizing coordinate products. For even-dimensional images a generic alternating form is nondegenerate. This fails in odd dimension. The working repair takes two copies and four independently specified alternating forms. On a final triple of coordinates take the common blocks in positions $12,13,23$ to be the identity and the two opposite matrix units. The interchanged slots have the **same** blocks because each of the four scalar forms is alternating in characteristic two. Imposing transposition of those blocks instead would change the construction. The resulting kernel calculation is the identity $E_{12}E_{21}+E_{21}E_{12}=I$. A single symbolic choice works for every slot. Taking the kernel of all the high-dimensional coordinates now leaves a maximizing subspace supported on lines. The remaining quotient has the required dimension inequality.

## PB-N7 · Keep the cancellation inside each line

Absolute values may be taken after summing the affine fibers, not before. Insert one common word character in the tuple and independent linear character averages on the stacked columns. On the constrained tuples the former has product one. The latter enforce the constraint while contributing only linear twists of the fiber sums. One can now sum on the quotient with counting measure, paying one square function per slot. Separated matrices indexing these fibers can have many shared directions. The joint restriction to the affine difference spaces has controlled codimension after retaining only an affine basis of their list. For a single-row quotient, four matrices $0,e_1,e_2,e_1+e_2$ give a counterexample if the affine-basis qualification is dropped. With a common row $x$, the four functions
\[
               \mathbf1_{\{z'=Yw\}}\langle x,w\rangle
\]
sum to zero because each binary indicator is affine in $Y$. Thus one already gets $m$ dimensions of relations for arbitrarily large $m$. The [explicit check](../checks/moments.py) gives eighteen for $m=17$, whereas the proposed bound without independence would be sixteen. Other members of a list lie in the affine span and can be bounded by one, paying only a number of choices depending on $k$.

## PB-N8 · An exponential loss is intrinsic

In the two moving rows of a graph the independent dual coordinates contain a uniform symmetric bilinear form with a freely prescribed diagonal. The complete character sum over both rows is large exactly when the associated linear system is soluble in both arguments. A direct use of this sum as input would violate the uniform bound. Taking its sign solves that difficulty. The sign has other frequencies, but its retained part consists precisely of the original graph list with constant coefficient. The test at the dual zero matrix and zero right sides has probability $2^{-(m^2+5m)/2}$ and size $2^m$ before the fixed lower coefficient. Optimizing over $m$ gives the growth bound in the proposition. The odd-product criterion uses parity of membership instead. At the first allowed length the excess multiplicity is already exhausted on any one zero plane by the pairwise dimension bound. This forces the common intersection and the partition of its quotient.

