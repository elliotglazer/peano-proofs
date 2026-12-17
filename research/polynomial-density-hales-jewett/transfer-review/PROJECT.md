# Ordered squares and a simultaneous Gram

This is a targeted finite review under Protocol A, amendment SHA-256 `5171835b01149870c4e49cb547d0f95fb69ad8f4418fd6ff67e971b426f98b75`. It tests the passage from common-exterior switches to a single anisotropic Gram at density near $1/3$. It makes no assertion of a proof for all positive densities.

## HJ-TR01. Inputs and scope

* [Binary sampler](../root/first/binary.tex), SHA-256 `2c5a227b94e25aeed2c59759e5a9325f42925c0569bd7629a20309140f749360`, §§2–6. In particular this version proves a scalar sampler. Its theorem alone would not give the joint claim.
* [Cube obstruction](../root/cubes.tex), SHA-256 `94ce2e56eefc30421ec6e64dff07e51fa1ea36f77dc04c6308477f921c2ce1a4`, cube and PSD estimates. The use is the estimate for $10c-38b$ and the numeric target of its corollary. The argument below proves the comparison to be fed into it.
* [Random restriction](notes/restrict.tex), HJ-TR02, gives the reduction of the ordered sampler to symmetric tests including loops. [Joint test review](notes/joint.md), HJ-TR03–07, gives the independent finite checks, limitations and arithmetic implementation. These mathematical checks use finite inequalities and the arguments in the named sections. No software calculation, asymptotic density theorem or Gaussian representation is a premise.

The parameters include arbitrary coded positive divisibility and lower size bounds and a rational error. Uniformity in the finite test law and all its tables is required. Distinct sites are chosen without replacement in the array, while the kernel models use independent samples with replacement. The moment matrices in this review may be complex, but both displacements in the comparison are involutions, so their averages are real.
