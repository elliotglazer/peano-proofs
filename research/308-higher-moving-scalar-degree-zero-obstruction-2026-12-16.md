# An ordinary degree-zero obstruction in a higher moving weight

The low-stem scalar comparison along pλ₀w₀+δ cannot simply be extended to pλ+δ when higher components of λ are allowed. In a free ordinary closed-generator test using colors already present at index two, the scalar comparison has a nonzero fiber in normalized stem zero **at every odd prime**. This is not an obstruction to the paper's actual full algebra, signed map, or theorem.

Use the four closed symbols a=z_{0,∅}, X₁, C=z_{2,{0,1}}, and u=z_{1,{0}}. Take the positive free commutative algebra on them over the p-local sphere, with all four in order 2. Their weights and degree shifts, after subtracting d(weight), are respectively

    a     w₀              0
    X₁    w₁              0
    C     w₂−w₁−w₀       -2
    u     w₁−w₀           -1

The comparison replaces only the free scalar a by the strict unit-labeled polynomial scalar, as in the [bounded window construction](308-scalar-window-change-of-base-2026-12-16.md). Keep one summand by the number of copies of each generator:

    (#a,#X₁,#C,#u) = (p,p,p−2,1).

The total weight is p w₂+δ with fixed δ=w₀+3w₁−2w₂. Its exact order is 6p−2 and its normalized cell shift is −2p+3. This is an honest summand of both free color diagrams, not merely a choice of basis for ordinary chains: there are no attaching differentials and the four multiplicity labels are respected by multiplication and the comparison. It can also be seen at that order in the associated graded. The test can be presented before adding the lower nonclosed coefficient generators; it does not include them.

On this summand, the ordinary fiber of the comparison is the reduced scalar augmentation fiber A_p∧Σ∞`BΣ_p` smashed with the three unchanged positive symmetric-power factors. This follows by the positive free orbit formula and the direct product of the independent arity groups for distinct labels. The scalar factor has first nonzero mod-p homology in degree 2p−3. One way to see nonvanishing is to transfer the class x y^{p−2} of the cyclic Sylow subgroup C_p. It is normalizer-invariant; the non-normalizer Mackey terms restrict through the trivial group and vanish in positive degree. Thus restriction of transfer multiplies it by p−1. The independent scaling calculation also excludes lower degrees. See [Nakaoka’s p-fold calculation](https://doi.org/10.2969/jmsj/00940417).

After subtracting their stated cell shifts, the X₁ and C symmetric powers have bottom mod-p homology F_p: their stable degrees are even and so the arity group acts on the bottom orientation trivially. The u factor occurs only once. The ordinary Künneth formula therefore gives a nonzero first mod-p class for the fiber at normalized degree `(2p−3)−2(p−2)−1=0`. These bounded-below factors have finite type in each ordinary homology degree. The coefficient exact sequence and stable bottom-cell Hurewicz show this yields nonzero normalized π₀ of the p-local ordinary fiber. The scalar augmentation has a section in this individual ordinary summand from the base vertex before smashing, so the comparison itself is not injective on normalized π₀ there. This is a contrast with the [pure w₀ moving direction](308-moving-w0-scalar-connectivity-2026-12-16.md), where the non-scalar losses were bounded independently of p.

The entire test uses a free closed four-generator prefix. The later dB=−Ca, du=0 and dz=ua, dA=Bu+Cz, and enlarged differentials may change or kill the diagnostic summand; the calculation makes no claim that this class survives them. It also says nothing about the Euler-inverted target. What it rules out is a blanket ordinary moving-weight scalar rectification in low degrees based merely on positivity and the list of allowed normalized generator shifts. To go further one must use the specific attachments, an adapted order window, or a genuinely different comparison.
