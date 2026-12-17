# Independent check of variable histories and gate projections

17 December 2026 UTC. This is an additional scope review of [Atoms draft 07](../higher-atoms/notes/07.sha256) in the variable-degree density Hales–Jewett project. [Input versions](inputs.sha256) have manifest SHA-256 `42c0ee9f066c51a581d4ee5475bdf1ad8934275ddee469f898743fa1c5efce06`. They name the exact versions read, including the companion lemmas and the additional check of [HP-A07–11](../higher-polar/notes/atoms-review.md). The D7 Atoms manifest digest is `d00f0734528c12eb808757575ef2cdc3fc20a333ce6382b2b78da22141f39d80`. D5 and D6 use identical texts of the stochastic argument, history transfer, gates and support lift. The support argument from D6 through D7 changed two reference titles. The [first review of the harmonic lift](../higher-shifts/notes/transfers.md) is retained separately.

* [HX-H1–6](history.md) verify the one-step argument, compact feasibility predicate, common-vector recovery and passage to deterministic histories with numerical $h$.
* [HX-G1–7](gates.md) check the two support laws in §66, the direct construction of fields at all depths, support independence and conditioning, gate projections, support induction and the pertinent applications in §§69 and 75.

The review found no open issue in the recorded scope under the stated hypotheses. The numerical implementation needs both arithmetic inductions described in the notes. This is not a claim of formal verification or of completion of the entire paper. The project authors retain responsibility for the other chapters and the final integrated argument. The originating proposal is Ryan Alweiss (submitting contributor), [Polynomial density Hales–Jewett](https://hexagonmath.org/pdf/2612.02600v1), Hexagon preprint 2612.02600v1, chapters 66–67. The checks here are on the project proofs. No external theorem or software result is imported into the argument by this review.

## Exact diagnostic controls

[controls.py](controls.py), SHA-256 `a528d3198939dc849e7bac8391a40132b0bff9e79da2c5f7183b05e20caee615`, uses only the standard library. It was run with Python 3.9.6. A rerun matched [controls.txt](controls.txt), SHA-256 `04e4908efbee239ea38649e8509ddb5fc07bcee5c4adcdb5b1e7cdfd6fa22b62`. Run from this folder.

```sh
python3 controls.py | cmp - controls.txt
shasum -a 256 -c SHA256SUMS
```

1. **T1** checks independent pivot charges over three prime fields with $p-1$ copies and $p-2$ copies. The latter fail to span all Boolean values.
2. **T2** checks every pair of subspaces in $\mathbb F_2^3$ on all nested coordinate subsets. The quotient dimension is monotone, but testing just the first coordinate falsely certifies full containment 135 times.
3. **T3** computes all possible tree sums and terminal nodes on every family of one, two or three distinct nonzero subspaces of $\mathbb F_2^3$, with each member having positive mass. Dynamic programming enumerates every choice of qualifying subspace and all choices in each child subtree. Every shortest reachable stop was inside the intersection of sums. Nonminimal stops can fail. The displayed example uses vectors as bit masks with addition by xor.
4. **T4** models an increasingly spread family. Let $u=e_0$ and $v_z=e_1+z$ with $z$ uniform on the last $r$ coordinates. Use $L=\langle u,v_z\rangle$ on $\mathbb F_2^{r+2}$, the constant test and endpoints zero and $e_1$. The full agreement density has weight four, so its mean is one. In the difference of the two endpoint readings, the terms on $\langle u\rangle$ cancel. The remaining terms have mean squared mask average $8/2^r$, vanishing with the overlap probability of the two independent choices of $z$. Every finite law is atomic. This tests the cancellation and the normalization, without identifying the complement of $\langle u\rangle$ with noncommon vectors at a fixed finite size.
5. **T5** tests heavy-chain selection at threshold $3/8$ on three paths of conditional masses $1/2,1/3,1/6$. The first two may have parent zero and the last a parent on which agreement fails. Restriction keeps just the first path heavy, whereas renormalizing incorrectly makes the second heavy.
6. **T6** tests the proper-face calculation against a weakening. For four bits on a two-by-two box the parity product has mean zero for independent bits, but mean one for the pairwise independent bits $U_i+V_j$ of independent uniform bits modulo two.
7. **T7** contrasts the spectral argument with an incompatible rare projection. Use $\operatorname{diag}(1/100,1)$, input $e_1$, and projection onto the line spanned by $(1,99)$. Its mass is $1/9802$ and its normalized mean exceeds $0.99$. The loss is avoided by commuting projections in the actual gate proof.

These are small controls for particular logical and normalization hazards. The mathematical statements about arbitrary numerical parameters do not use a computational premise.
