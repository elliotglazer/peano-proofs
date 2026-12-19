# Higman–Sims calculation and recognition interface

## 1. Model results

The calculation [hs_image.py](hs_image.py) constructs a permutation model of the exact binary matrix image at index 9. It uses the input of [SmallImages](SmallImages.md), the orbit and stabilizer routines in [small_images.py](small_images.py), and the finite presentation upper bound in [Presentations](../transfer/Presentations.md). Run with Python and NumPy from this directory.

~~~text
python -B -X utf8 hs_image.py ../../B5/eights.json
~~~

The two raw permutations are the byte strings \(a,b\) at the start of the script, with zero-based labels and product \(xy\) meaning \(x\) after \(y\). The helper \(c(x,y)\) returns \(xyx^{-1}\). Importing the script constructs the local groups as sets of these byte strings. Import in a separate interpreter if another script has set a different multiplication in the helper module.

Take the two binary vector orbits of \(243,3\) under the given matrix pair, bit \(i\) being the coefficient in position \(i\), starting at zero. The resulting lists have sizes 1100 and 3850. In the first join two members when their sum is in the second. At each vertex, take the first neighbor and form the set consisting of the pair and all their common neighbors. Repeat with the first neighbor outside this set. This gives 100 distinct sets of size 22. The script checks the two generator permutations on these sets. No further graph search is needed since these images already give a quotient action. Its order \(44352000\) by orbit and stabilizer equals the full matrix order. Hence the action is faithful.

* There are exactly two involution classes, \(\mathcal Z\) of size \(5775\) with 20 fixed points and \(\mathcal T\) of size \(15400\) with no fixed points. Coverage is checked on a Sylow subgroup by the odd orbit size.
* Put \(H=C(t)\) for \(t\in\mathcal T\). Its derived subgroup \(L\) is perfect of order 360 and has a core-free subgroup of index six, hence \(L=A_6\). The conjugation kernel of \(H\) on \(L\) is \(\langle t\rangle\), and the image is \({\rm Aut}(A_6)\) by the outer order four, equivalently [III.8](../../RankTwo/08-four-recognition.tex) at \(\mathrm{PSL}_2(9)\). The quotient \(H/L\) is elementary abelian of order eight by the squares test, so \(H=\langle t\rangle\times{\rm Aut}(A_6)\), taking a complement to \(tL\) in the quotient.
* In a Sylow \(S\) of \(H\) at two put \(D=S\cap L\). Its central involution \(z\) lies in \(\mathcal Z\). Put \(K=C(z)\) and take \(P\) Sylow in \(K\) through \(S\). This is Sylow globally. We have \(K\cap H=S\). Intersecting \(P\) downwards with its conjugates by generators of \(K\) until stable gives \(Y=O_2(K)\). This group has cyclic center of order four, derived group \(\langle z\rangle\), squares in \(\langle z\rangle\), and \(C_K(Y)=Z(Y)\).
* Let \(h\in S\) be the selected field involution of type \(\mathcal T\) centralizing \(D\), \(v=th,\ W=\langle z,v\rangle\). Then \(N=N_G(W)\) intersects \(K\) in \(P\). Compute \(N_K(W)\) directly and obtain an element of \(N\) moving \(z\) to \(v\) by a search in one coset of \(K\). The resulting order \(3|P|\) proves this is the full normalizer. The subgroup \(C_K(v)\) has order 256. With \(J=D\langle t,h\rangle\), take one of the elementary order-16 subgroups \(E\) there. Then \(R=N_P(E)\) has order 128, center \(W\), and is normal in \(N\).
* Both \(H,K\) and \(N,K\) generate the group. For each pair repeat the orbit and stabilizer calculation from a known involution to obtain the full order.

| Subgroup | Order | \(\mathcal T\) | \(\mathcal Z\) |
|---|---:|---:|---:|
| \(H\) | 2880 | 148 | 75 |
| \(K\) | 7680 | 200 | 111 |
| \(P\) | 512 | 40 | 47 |
| \(N\) | 1536 | 72 | 79 |
| \(S\) | 64 | 20 | 11 |
| \(Y\) | 64 | 0 | 31 |

## 2. Interface for recognition

The intended comparison input is a nonabelian simple group of this order with these two involution classes and the indicated local groups and intersections. Further expected assertions are \(K/Y=S_5\), natural action of \(A_5=\mathrm{SL}_2(4)\) on \(Y/Z(Y)\), and \(N/R=C_2\times S_3\). These statements are a target on the arbitrary group side. One must still match the subgroup embeddings and check generation. No maximality assumption about the subgroups is supplied.

For a degree-22 approach, the model graph gives a candidate. Its 100 vertices were obtained from the 1100 edges by the calculation above. The action on its permutation module and adjacency operators is explicit. Any assertion of a corresponding character of an arbitrary input must be proved independently. Once the groups have been identified one can transport the generators and the signed normal form verification of the presentation.
