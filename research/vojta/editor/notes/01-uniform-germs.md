# Rank, dimension and two scales

Original mathematical working note, 17 December 2026 Pacific. This records a route to a uniform proof and the checks it needs. The target is Vojta's truncated inequality at bounded degree, with both the bound and dimension coded in the initial model.

## Why a standard generic point would leave a gap

OpenAI's search in §2 of the 11 December Vojta preprint starts with standard geometric data and uses a set theory augmented by a numerical obstruction with explicit thresholds. The same procedure restricted to PA would first give a scheme. In a model of the negation of the uniform arithmetic sentence, even the number of coordinates may exceed all ordinary integers. A proof by ordinary induction on that dimension or an appeal to arbitrary finitely generated subfields of an external field would then fail.

Use any countable M satisfying PA with a counterexample input. For each bound b in M take the product of all nonzero exceptional equations of code at most b in the coordinate domain and use the alleged failure. For a fixed choice of additive constant this gives a definable family of counterexamples. Select the member indexed by a generator a of a conservative elementary end extension N of M. This avoids every M equation which is nonzero in the domain. One can choose the chart and a nonconstant ratio first. Failure at bounded height cannot persist, since the primitive minimal polynomials of its values would have code bounded in M.

## The extension

One variable is enough. For each arithmetic formula φ(t,u) thin the current unbounded definable set of t to an unbounded definable set on which every column becomes eventually constant. At stage j choose the lexicographically first j-bit truth pattern with unbounded fibre. The patterns cohere by finite partition inside M. Recursively take larger t realizing each such prefix. These thinnings are done one formula at a time externally. Use the eventual type and close a realization under definable least witnesses. All traces on M are definable, since each parameter tuple in the hull has a fixed defining formula over a and M. A value below an M number cannot be new. The test for equality with each possible value is simultaneously stabilized below this M number on the corresponding thinning. Check that the starting index of this common tail is in M, by definable collection.
## Induction on families

An N tuple of arbitrary internal size may be a fixed parameter in the trace. To quantify over many such tuples use outputs of programs coded in M on a fixed N input. The universal test is a single computation history formula in N. Mixed assertions built from fixed arithmetic tests in N, quantifiers over M and predicates on M have M-definable truth sets. Thus PA in M can choose a minimal bad rank even where the corresponding list of tests in N can grow.

* The family can include hard-coded M program constants. It cannot include an arbitrary new N witness without showing how to produce it.
* No procedure deciding arithmetic truth is required. The programs produce data, and a fixed formula checks the resulting trace.
* Ranks and lengths of geometric lists lie in M. Sizes of lattices, actual prime lists, heights of numbers and denominators need not.

For a rational tuple z of M length in N, exact dependence is M-definable. Choose a maximal independent subtuple. For each remaining entry take a polynomial over the independent subtuple. The product of their degrees bounds the number of monomials needed for an algebra basis. Dependences among those monomials and multiplication tables are selected in M, uniformly over M-length families through the same trace.

## The smaller height scale

Write o_M(H) for sizes below H/m for every positive m in M, and O_M(H) for sizes bounded by mH for some m in M. The maximum and the sum of M many coefficient heights are interchangeable for this purpose. To ask whether an M-degree relation with o_M(H) coefficient heights holds at x, test for each m in M if an internal relation of that degree exists of coefficient bit size at most H/m. At fixed degree a least bit size exists, so there is one simultaneous witness. Degrees must be fixed *before* the universal m.

Pick a maximal subtuple x of z independent for this smaller scale. Adjoin actual o_M(H) coefficients c for one equation of each remaining entry over x. Take u independent among c over M. Then (u,x) is M-independent and gives a finite extension for z,c. This is a two-step calculation in M using the same trace with the newly adjoined tuple as fixed parameter. No primitive element theorem over an external coefficient field with nonstandard arities is needed.
