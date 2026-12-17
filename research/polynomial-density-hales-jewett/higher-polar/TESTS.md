# HP-T · Exact finite diagnostics

Run from the root of `higher-polar/`, using Python 3.9 or later and no installed packages. The working run used CPython 3.9.6. Each command writes only standard output. Compare that text to the indicated receipt. The [checks manifest](checks/SHA256SUMS) has SHA-256 `e9d5e43d86ddb5fd3fa92f8e44ec23ad459157d5f67b6438aabb13a90badf525`. The five files were replayed once with the commands below and once with an extra `-O` before the filename. Every output agreed byte for byte, including the negative controls. All tests are explicit integer or rational comparisons. In the finite fields a character sum is stored by its histogram of exponents of one primitive prime-th root. Quotient by the all-ones vector implements its cyclotomic relation.

|ID|Command|Receipt|
|---|---|---|
|HP-T01|`python3 -B -I -X utf8 checks/frames.py`|[frames.txt](checks/frames.txt)|
|HP-T02|`python3 -B -I -X utf8 checks/states.py`|[states.txt](checks/states.txt)|
|HP-T03|`python3 -B -I -X utf8 checks/cuts.py`|[cuts.txt](checks/cuts.txt)|
|HP-T04|`python3 -B -I -X utf8 checks/restrictions.py`|[restrictions.txt](checks/restrictions.txt)|
|HP-T05|`python3 -B -I -X utf8 checks/interpolation.py`|[interpolation.txt](checks/interpolation.txt)|

The examples address normalization, matrix conventions, sharp exponents and incidences in the paper. They do not by themselves establish any universal convergence or determine a joint law. No random sample or external theorem is used.

## HP-T01 · Products, shears, complete character sums

Use symmetric types over \(q=2,4,3,5,9\), Hermitian types over \(q=4,9\). The quadratic extensions use \(X^2=X+1\) over \(\mathbb F_2\) and \(X^2=-1\) over \(\mathbb F_3\). For each allowed \(c,u\) the arrays of exponents check the Weyl product, commutator, Fourier exchange, shear and the translation sign on a vertical reference. In binary type also test the simultaneous squares for all multiples, distinguishing the singular vectors from the merely isotropic ones. The complete sums at every one-dimensional matrix and linear term are checked against the quadratic-character sign, Hermitian nonzero norm-fiber sum and binary shifted support.

A missing minus in the Fourier labels is detected only in odd characteristic. The modified numerator for \(\omega_c\) matters when \(\kappa(-1)=-1\), as seen at \(q=3\). Omitting the involution is detected also at \(q=4\) in Hermitian type. An initial expectation in the control was that this omission would be invisible in characteristic two. The failed control exposed the distinction \(\operatorname{Tr}(X\bar X)=0\) versus \(\operatorname{Tr}(X^2)=1\). The present control expects a failure at both Hermitian orders. The Weyl convention itself did not change.

## HP-T02 · Corank, state weights, incidence

Enumerate each full form table through the displayed peak dimension, using symmetry or conjugate symmetry with the diagonal prescribed by type. Test the probability recurrence, corank counts for every \(s\) and the signed determinant recurrence over odd fields. The nonzero entries in the first control column disprove exact unbiasedness in finite even sizes, which the limiting state proof does not assume. In dimension four enumerate all reduced two-row systems satisfying the polar tests and, in characteristic two, the extra singularity test. The latter removes 9 and 75 candidates respectively. Compute the incidence lists and test graph connectivity, extension multiplicities, parity and the indicated signed row sum for each extension.

On the corresponding two-dimensional logical space enumerate every linear map to \(K^s\), \(s=0,1,2\), and recover the kernels by point tests. At a fixed projected image \(T\) there must be \(q^{\dim(T)(\dim(T)+e)/2}\) possible planes. The computed kernel frequencies and this multiplicity give the state formula after cancellation of the common constant. The last control tabulates examples where recording \(r\) as the physical parity instead of \(r+j(Z_0)\) would fail.

## HP-T03 · Deleting two directions

Use two translation variables and support containing the first \(a\) of them, with \(r\) further coordinates as in the receipt. For every form on the support, let \(b\) be the rank on the \(a\) variables. Test transversality by the rank of the first \(a\) rows of the whole matrix. Each translation average is calculated by summing on the support at every fixed remaining argument. Nonzero squared sums have size \(q^{2a-b}\). The count of surviving arguments gives the new normalized squared norm. In binary type all linear corrections on the translating variables are included. When transverse, the expected norm is one and the new codimension is \(a-b\). This gives the same parity as \(2-a\) in binary type. The negative control deleting just one direction changes parity in all 14 and 13 transverse cases at \(q=2,4\). For every tested nontransverse form some norm comparison fails. For odd symmetric type the scaled determinant sign is checked to agree across the charges of the same cut. The Hermitian sign is tested by exact histograms.

## HP-T04 · Restriction with a common root

Use \(C=\mathbb Z/b\) mapping onto \(\mathbb Z/t\), with \((b,t)=(4,2),(6,2),(6,3)\), and one output coordinate. Enumerate all uniform rows of the common matrix for one, two and three small coordinates. The integrand on the large group at \(x\) is \((-1)^{x\bmod 3}(x+1)\), taking representatives \(0,\ldots,b-1\). Check the three terms in the conditional square error, requiring equality to the large moment on every generating list in the fiber product, the original group and the root group, respectively. Compute the error again by direct conditional expectation of the squared difference. The nonzero error decreases in each of these examples. One generating input repeated twice never generates the fiber product here. Reversing the row used at the root yields the mismatches recorded in the final column.

## HP-T05 · Interpolation at critical decay

For \(q=2,3,4,5,9\), \(0\le b\le4\), \(1\le n\le14\), expand
\[
 \prod_{t=b}^{b+n-1}(1-zq^{-t}).
\]
Its coefficient of order \(r\) is the critical series coefficient times \(\Delta_n/\Delta_{n-r}\). At the extra point \(q^{b-1}\) the value is \(\Delta_n\). Test all the required zeros, all denominators for the point interpolation \(0\le m\le n\), and the first six tail inequalities with improvement \(q^{-r}\). Dropping alternation fails every zero. An erroneous shift by \(m\) in the denominator exponent fails whenever \(m>0\).

For the last four-state test take signed weights \(2,3,-5,-7\) and up to six exchangeable copies. For every multiset of target point indicators use positive perturbations of the all-ones vector and opposite-color weighted sums for rescaling. Check that the new signed mean vanishes, that the product ratio depends only on the color counts, and that extracting the squarefree coefficient gives the product of the factorials of the repeated-target multiplicities. A two-level difference suffices because the total degree is the number of perturbed variables. Interchanging the multiplicities fails on the entries counted in the final column.
