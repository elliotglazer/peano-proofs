# Finite diagnostics and assembly

17 December 2026 UTC. Commands use CPython 3.9.6, ordinary assertions enabled and the standard library, in the package root. They have no random inputs. Exact ranks use integer arithmetic modulo a prime, phases use integer roots-of-unity codes and squared rational comparisons. No software is a premise of the universal proof.

```sh
python3 checks/pack.py | diff -u checks/pack.log -
python3 checks/projection.py | diff -u checks/projection.log -
python3 checks/ann.py | diff -u checks/ann.log -
shasum -a 256 -c SHA256SUMS
```

* **LO-T1.** [pack.py](pack.py), [output](pack.log). On binary vector spaces of dimensions \(1,2,3\) enumerate respectively \(6,60,1080\) pure rays. Use each center and every overlapping ray, checking translated coordinates and all reconstructed subgroup restrictions. The dimension-three run uses 826200 ordered overlapping pairs and 10118520 subgroup restrictions. Multiple finite matrix tests include ties with two or more columns. The coordinate-vector test has \(4,12,28\) rays at the wider \(1/\sqrt2\) score. The nontrivial square with an unavailable edge and the idempotent permutation test distinguish the clique and global conclusions of LO-S1 and LO-S3.
* **LO-T2.** [projection.py](projection.py), [output](projection.log). Take two positions on the indicated cyclic groups and products, each displayed prime, every subgroup at those two positions, the listed restricted bilinear forms and the additional mixed-order form. Record the base relation, Fourier interchange and one coded edge shear. Check the scaled pairing, isotropy and both index bounds, shear sign, projection before and after compression, and the finite injection with genuine sections. In \(\mathbb Z/4\oplus\mathbb Z/2\), 2991 relation records include 274 discrepancies without the witness condition and 17 even under both weaker domain hypotheses. None occurs under the witness test. In \(\mathbb Z/4\) one saturated false lift defeats the injection on a record where both incidence conditions hold. The signs can coincide in characteristic two, so the tests include odd moduli. See [LO-P2–3](../notes/projection.md) for explicit examples. The forms tested do not purport to exhaust all possible polars.
* **LO-T3.** [ann.py](ann.py), [output](ann.log). Exhaust all \(67,212\) subspaces in dimension four over \(\mathbb F_2,\mathbb F_3\), both initial diagonal choices, all 64 binary graphs, and four probes on two designated coordinates. Of \(34304,108544\) trials, \(11904,56736\) satisfy both hypotheses and all pass. Omitting either surjectivity or sparsity produces false kernels. The pivot inequalities are checked for each prescribed witness. Removing all cross edges in the full-space test invalidates sparsity. These are finite checks of the linear core; the asymptotic probabilities use the separate argument in LO-P4.

## LO-T4. Version check and typesetting

The working assembly used [assemble.py](../../letters-root/assemble.py), SHA-256 `9ed2ae24b9c2af6f77832f197b3ceb7a3c008883abc0f55f82a1e10a3094315c`, and Tectonic 0.17.0 with a local cached bundle. With the recorded sibling sources available the equivalent commands are

```sh
python3 ../letters-root/assemble.py --build build/full
python3 ../letters-root/assemble.py --check build/full
cmp build/full/INPUTS.sha256 checks/INPUTS.sha256
cmp build/full/lines.tsv checks/lines.tsv
tectonic -C --keep-logs -o build/full build/full/quadratic.tex
```

[Build and check output](integration.log) gives the same input, offset and manuscript hashes, with 55 modules, 314 labels, 970 references and 83 citations. The TeX pass completed with no overfull, unresolved or multiply defined entries reported. The generated paper source agrees with [the retained manuscript](../../letters-root/drafts/1b64605a/quadratic.tex). For later edited source trees use the archived manuscript and compare the input map before expecting identical output. Temporary build files, typesetting cache and scratch harnesses are omitted. The full paper PDF belongs to the integrated edition.

A subsequent comparison of all sibling inputs found one editorial update, `letters-root/references.tex` SHA-256 `b43344f930533c53b4e4c2a408b12c8af71762aca84b373c5e31abab487eecfa`. Relative to the earlier reference list this changes only the URL component of R35 from `v1.31.0` to commit `77e85e46929c85c6bbbc98cc02a7f47fda9d5e19`. The earlier printed mathematical hypotheses and their use here are unchanged. The archived line map and hashes remain those of the earlier assembled proof.
