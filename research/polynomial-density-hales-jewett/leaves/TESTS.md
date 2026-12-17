# Diagnostic replays

These examples help test specific proof steps. None is an essential computation or an inference to general validity. The scripts use exact integers and fractions in the Python 3 standard library. The verification run used CPython 3.9.6, first normally and then with optimization. [Replay table](checks/replay.tsv), paths relative to this directory. Each prints deterministic output. For instance

```
python3 -I -B -X utf8 checks/projection.py | cmp - checks/projection.txt
python3 -I -B -X utf8 checks/hamming.py | cmp - checks/hamming.txt
python3 -I -B -X utf8 checks/trials.py | cmp - checks/trials.txt
```

## HL-T1. [Projection](checks/projection.py), [result](checks/projection.txt)

For \(3\le m\le6\), let \(Z\) be uniform signs of product one, \(D\) independent of \(Z\) with weights
\[
 8^{-m}\left(\prod_j(4+D_j)+q\prod_jD_j\right),\qquad q=15\text{ or }0.
\]
They are positive since \(3^m>15\) and sum to one. Put \(V_j=Z_jD_j\). The ambient role is \((Z_j,V_j)\), the old role \(V_j\). All proper sublists of roles are independent, tested by deleting one at a time. Projecting \(Z_j\) to its old role gives \(tV_j\) with \(t=1/4\). The old joint coefficient is \(c_0=(1+q)4^{-m}\). Conditional on an ambient pair \((Z_l,D_l)\) the other \(V\)'s have product mean
\[
       Z_l(t^{m-1}+D_l c_0)/(1+D_lt).
\]
It equals \(c_0V_l\) iff \(t c_0=t^{m-1}\), exactly the corrected law \(q=15\). The iid-mask control \(q=0\) violates the old range at every ambient pair despite proper independence and perfectness. Separate fourth-root rotations on both sets of vectors check the coefficient conjugation and detect the sign reversal.

## HL-T2. [Coordinate lines](checks/hamming.py), [result](checks/hamming.txt)

Use independent signs indexed by vertices in \([p]^n\) for \(p=1,2,3\) and \(1\le n\le4\). Products of endpoint signs represent directions, with signed relations equivalent to binary addition. The rank \(p^n-(p-1)^n\) follows also by using in each coordinate a basis containing the all-one vector. Lines span all tensors with this vector in at least one position. For every rejected direction after binary elimination the script recovers an explicit relation and checks decomposition over endpoints, including disjointness of all other parallel copies. A six-sign saturation example checks the product mean one after cell-dependent but globally fixed rotations. An added dependent sign breaks this mean. The full three-sign list \(U,V,UV\) has dependent product although pairs are independent. At \(m=2\) equal biased signs make a perfect product with nonconstant monomial of nonzero mean. On two independent bits the function \((-1)^{XY}\) detects constants but has nonzero determinant, so arbitrary unit functions do not split.

## HL-T3. [Trials and marks](checks/trials.py), [result](checks/trials.txt)

For zero through seven doublings check that all addresses are distinct and that the repeated-placement error fails. The elementary iid toy law has trial success \(p=1/(8n)\), mean variance \(p(1-p)/n\), and failure of all \(n\) trials with probability at least \(7/8\). This separates positivity from a uniform success assertion. Finally use three orthogonal nonconstant unit variables \(U,V,aUV\) for two unbiased independent signs and fixed phase \(a=1,-1\). The separate laws have the full monomial property. The mixture with probabilities \(3/4,1/4\) has that property on every proper subset yet the triple product has mean \(1/2\) and nonzero variance. This tests both holding the incoming law fixed and using actual positive mark sets.
