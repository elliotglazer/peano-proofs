# T10 replay record

Run from the directory containing [PLAN-30](../../PLAN-30.md). The observed versions were Node.js 24.24.0 and Python 3.12.16. All commands below completed with exit code zero. Only the standard libraries and the relative project files listed below are needed. Use the Python executable on the machine in place of the command name if necessary.

~~~text
python -B -X utf8 HighRank/projective/diagram_words.py
node Work/T11/subdiagram.mjs
node Work/T10/rank.mjs
node Work/T10/affine.mjs
node Work/T10/characteristic.mjs
python -B -X utf8 Work/T10/spider.py
python -B -X utf8 Work/T10/reduce.py
node Work/T10/neighborhood.mjs
node Work/T10/even.mjs
node Work/T10/triple.mjs
node Work/T10/overlap.mjs
node Work/T10/inner.mjs
node Work/T10/nine.mjs
~~~

The catalogue uses zero-based rows. The [verifier](../../../../releases/cfsg-v2.0.0/cfsg.tex#L496-L573) is the source for the meanings of the signed words. The [word data](../../Shared/catalogue_data/words.json) are read as bytes and checked by digest in the scripts that consume them. No external databases, precomputed coset tables, random samples for deciding group membership, or order or multiplier tables are inputs. In the large action the fixed sample words merely propose generators for subsequent stabilizers. Exhaustive edge tests certify the chain as in [D2](../T11/Diagrams.md).

## Files at replay

SHA-256 digests here are on the file bytes, with no line-ending conversion. The last line names the text inspected for the verifier, which is not an executable input. The libraries [subdiagram.mjs](../T11/subdiagram.mjs) and [paired.mjs](../T11/paired.mjs) are part of T11. The latter checks the hash of the reviewed [action program](../../HighRank/projective/diagram_action.mjs) before adding the suborbit tests in memory. The remaining scripts below are in this folder unless otherwise indicated.

~~~text
574f54d3a9467845183b6ff7ccc80d39db58e25990e916e3b2f9469ad1b9bade  rank.mjs
4738c37cc3c15c04238992b6175c633f12bc0c33b64482051f2277ddf815d44c  affine.mjs
c3e8568994824cc737390b2411401e7dfa3939c86c6622c21b9492a7843ed0f6  characteristic.mjs
ab5fb3434aa1f27cb55dc10cfc8f5f942d0dc0c0f11acb53ee6f48b56ad99e5f  spider.py
5b009add70e3ff3bba2ff59c0e0d28c9d6ad3d2625c8b94a1c080a75fc5445a0  reduce.py
30bb54d84550ed11de06ce91740811c75479fb24bbdf0305e234d60bed9a3c3a  neighborhood.mjs
7a024558646feac46fc8a6a7a65b4a93228af0996dc63a0180a7365186ab234c  even.mjs
9c14d453e5c0c44b059755cccee80cd4af5279115afa291974fc2ce694f8e4bf  triple.mjs
21d51b871808471ab5b5358622c14ae2b540249e07d584067eaee81ed48a54eb  overlap.mjs
4f8dc6352c98d071358cc4ed94c30e5a2a22edf0e153b41382f15e48ba8d1696  inner.mjs
ea22a693530ef6859b3f658c58c6b32fc058edaadeb987bd5fe3a04eabb03b72  nine.mjs
fb261a16ce7e62e6a588ccbd7c940ddda2863bb8332eb409c58867a78218a736  ../T11/subdiagram.mjs
c1d4e0c915b17c54556e3fefec4777b1090e370caf484f803006908cbc40e6e3  ../T11/paired.mjs
b8a4240ba3715bc4d92c4c4ed129871c785b96be749676abc270d6395f5feb88  ../../HighRank/projective/diagram_action.mjs
121f989b27429b3561a31da5dea2bb2ef590ed546df09d5fc67f22497e7b7684  ../../HighRank/projective/diagram_words.py
49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198  ../../Shared/catalogue_data/words.json
5fa688dbc613ec707a868e1eac2103eddf3404f27fa057c6e906af57262eb594  ../../../../releases/cfsg-v2.0.0/cfsg.tex
~~~

## Observed outputs and controls

**The two preliminary comparisons.** The first four lines are row, key, generator count, relator count and total signed length. The next four are numerical products in the upstream script, which by themselves give no group-order or presentation theorem. The direct work here does not use the last two products. The remaining lines are the subdiagram comparisons and upper indices. The order of deletion and reason for the upper direction are in D4.

~~~text
19 Fi23 10 57 371
20 Fi24Prime 11 136 1076
24 B 11 69 478
25 M 12 80 463
4089470473293004800
1255205709190661721292800
4154781481226426191177580544000000
808017424794512875886459904961710757005754368000000000
Y432 map 19 abcdefghij dcbdefdhi dcbdefdhi
Y432 map 24 hgfedcbija efgedceij edcefgeij
Y432 map 25 hgfabcdjke afgabcajk abcafgajk
abcdefghij j 236886 205215 31671
abcdefghi g 119750 91590 28160
abcdefhi a 12483 11755 728
bcdefhi i 1562 1319 243
bcdefh h 72 0 72
bcdef f 6 0 6
bcde e 5 0 5
bcd d 4 0 4
bc c 3 0 3
b b 2 0 2
Y432 upper 8178940946586009600
~~~

**[rank.mjs](rank.mjs), C2 and S2.** The controls reject an out-of-alphabet letter, a repeated generator, an adjacent pair substituted for a commuting pair, and a wrong coordinate whose full permutation does not agree. The point order is that returned by T11, so these coordinates must not be substituted into a different ordering of the same action.

~~~text
row 19 words 57, degree 31671 root conjugator BACDEFGHDCEDFEHDCBJGFEDCHDEFGJ
11 labels 11589,8005,8002,8004,3156,2666,8000,899,750,727,7162
four-point tuples 2048
successive lower bounds 31671,3510,693,180,48
basic set 1,2,4,8,16,32,64,128,256,512,459,725,63,870,1024,1273,1835,1996,1718,1367,952,1445,1626
negative controls passed 4
~~~

**[affine.mjs](affine.mjs), S3–S5.** The controls use a duplicate, a pair-sum collision, a shortened octad, a generating set missing the translation, and a nonpermutation. The vector list here and in the following check is regenerated by the preceding program, including its controls.

~~~text
octads 759 first 0,1,2,3,4,5,6,13
outside 7,8,9,11,10,12,14,21,15,16,20,22,23,19,17,18
elementary subgroups by rank 1,191,2091,3643,1449,130,2
largest fixed space sizes 2048,128,64,64,64,8,8
negative controls passed 5
~~~

**[characteristic.mjs](characteristic.mjs), alternative at 19 in [Research](RESEARCH.md).** The controls use a duplicate, a pair-sum collision and a shortened heptad.

~~~text
heptads 253
nonidentity affine involutions 1695
survivors per heptad 435
negative controls passed 3
~~~

**[spider.py](spider.py), M2–M3.** The controls choose the center as a spare letter in each of the three diagrams, truncate the first translation word and omit the third translation in the product.

~~~text
19 57 dcbdefdhi
24 69 edcefgeij
25 80 abcafgajk
1 [-3, -3, 3, 0, 3, 3, 3]
ABAE [3, 3, -3, -3, -3, -3, 3]
BFADG [0, 0, 0, 3, 0, 0, -6]
triangle identity, negative controls passed 5
~~~

**[reduce.py](reduce.py), M2, M6 and E5.** The fields are the alphabet, starting length, number of short moves, number of single insertions or deletions, and SHA-256 of the actual word trace. Hash each word as uppercase ASCII followed by one line feed, including the initial and empty final words. The first input is the product of the three words of M2 and the second is the spider with the conjugate substituted for its final letter in each block as in E5. Both tests reject a last move omitted, a nonrelator inserted and a square inserted beyond the end.

~~~text
ABCDEFG 288 2888 9068 7629dde7f7ae073eb3cc4dc67e10d911d72d51decc5d8bb3001300af86267d6c
BCDEFH 290 1181 3543 2fdaef25885fe67f89ec2983bf1069baa8143fb0a457c044496b06771a03b827
negative controls passed 6
~~~

**[neighborhood.mjs](neighborhood.mjs), S3 and M4.** The first fourteen lines are emitted by the T11 library and the reviewed upstream action. The two extra controls exchange unequal orbits and plant an unwanted edge.

~~~text
allocated, merged, action 307881 945 306936
Fi23 57 literal relators
Fi24Prime 136 literal relators
all stabilizer edges pass 8 1 2
all stabilizer edges pass 7 4 3
all stabilizer edges pass 6 7 8
all stabilizer edges pass 5 7 3
all stabilizer edges pass 4 7 35
all stabilizer edges pass 3 7 288
all stabilizer edges pass 2 7 3159
all stabilizer edges pass 1 7 28160
all stabilizer edges pass 0 10 31671
images of 19,20 4089470473293004800 1255205709190661721292800
F suborbits at 0,8,3 1 31671 275264
neighbors at K 31671 also at L 3240
B through J orbit lengths 1080 2160 28431
negative controls passed 2
~~~

**[even.mjs](even.mjs), E2–E5.** Controls remove the longer additional word before the signed comparison, supply an odd parent word, reduce a coset cap to eight, give a wrong position to the dependent ternary root, remove a basis seed, and truncate the word producing the highest root. The supplementary replay by T11 reached the same conclusion. Neither this program nor the larger program below takes a purported relator derivation as an axiom.

~~~text
a 2 0 2
ab 3 0 3
abc 4 0 4
abcd 5 0 5
abcde 6 0 6
abcdef 7 0 7
abcdefh 288 0 288
abcdefhi 26610 17133 9477
abcdefghi 691520 663360 28160
upper bound on nine letters 387370509926400
ten labels 11589,8006,8005,8003,8002,8001,8000,8004,8007,7999
norm lines, perpendicular, projected 1080 351 117
seed closure and distinct pairing tuples 117 729
signed comparison, highest root, negative controls passed 6
~~~

**[triple.mjs](triple.mjs), Q2.** Controls reduce the cap to eight and try the omitted seventeenth power as a putative relator. The affirmative run uses a cap of $1450000$. The extra kernel test evaluates the omitted word on the whole domain.

~~~text
allocated, merged, surviving 921796 988 920808
kernel cycles 306936 inverted by all twelve letters
transitive, all 80 words, negative controls passed 2
~~~

**[overlap.mjs](overlap.mjs), Q3.** Controls exchange two vertices in the alternate map and substitute the ninth power already trivial at 19.

~~~text
24 and two 19 diagrams edcbafghjkl hgfabcdjke dcbafghjki
z1 DEFGCBH 0 7999 J moves 0 to 1
negative controls passed 2
~~~

**[inner.mjs](inner.mjs), L2.** The program also replays the rank comparison. The controls transpose two diagram vertices, exchange the two central words, replace the nontrivial word by the identity word, try an independent seven-set in place of the heptad, and substitute the initial label for the seventh. The first four controls and both central words passed in the earlier script of digest 54348fa637a4ca8c2af7bf3d13f86ff37e4b108fc1fd2da8b303a7cb2ca92927. The recorded version adds the explicit point for the paper and repeats the whole calculation.

~~~text
nine letters hgfeijkdc, central words 1 and root label
heptad 1,2,4,8,16,32,63
seventh label 2527, negative controls passed 5
~~~

**[nine.mjs](nine.mjs), N1–N3.** The first three controls remove a seed, change the Coxeter diagram by replacing one vertex, and try all identity matrices as a putative witness for the spider. The other two submit a single letter as a putative central residual in the matrix and permutation tests. The base data are the nine rows in [N2](Nine.md), the fixed T11 permutations and the original word lists. Matrix digits $2,3$ mean $\omega,1+\omega$ respectively.

~~~text
GF4 dimension 27, defining words 46 S=3I, R=I
row 18 S exponents 0,1,0,0,0,0,0,0,0,0,0,0,0
row 18 R exponents 0,0,1,0,0,0,0,0,0,0,0,0,0
negative controls passed 5
~~~

These tests implement fixed calculations in the proofs. They do not constitute a proof assistant check or a full expansion of the catalogue derivation lists. For fixed versus variable lists and the applicable arithmetic arguments see C6, S5, M6–M7, E7, Q4, L5 and N4.

## Standalone article

The [paper](paper.tex) at SHA-256 6e0bad2ca52c394f8a0906d2e3b3fe70f94baa5935e33e2712cd6f83eb7b1f71 was built with Tectonic 0.17.0+20260731 using the cached TeX bundle. In this folder, with an existing separate output directory named by the variable below, the command was

~~~text
tectonic --untrusted --only-cached --outdir "$buildDir" --keep-logs --keep-intermediates paper.tex
~~~

The result had 12 A4 pages. All were rendered with Poppler and inspected. The host emitted a Fontconfig configuration notice, but the final TeX log had no missing characters, unresolved references or box diagnostics. The first cached-font trial lacked bold math font metrics. The article now uses the available Latin Modern math font. The marked word of Section 3.2 and all nine numerical seed rows were also compared with the input of the matrix replay. The article is a source file for the assembly, with the build output kept separate.

The assembly uses the same mathematics with the standard article title, black text and plain pagination. The source for this typesetting has SHA-256 3e97c28643b11da89f0affe24cfc873668ef3f756f7363c0c5b167f2e1d6087a.
