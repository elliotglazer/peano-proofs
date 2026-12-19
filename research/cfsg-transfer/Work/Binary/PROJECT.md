# A paper on recognition from a binary 2-local

The manuscript is **Binary.tex**. This is a research article and an application of [the binary case](../T27/README.md). The versioned [notes](../T27/ProofHashes.txt) are retained unchanged. The parent project determines integration and release.

For a finite nonabelian simple multiplication table $G$, take 2-locals to mean all $N_G(P)$ for nontrivial 2-subgroups $P$. Require $C_H(O_2(H))\le O_2(H)$ at each such $H$. Let $e_p$ be the maximum elementary abelian $p$-rank of a 2-local and assume $\max_{p\ {\rm odd}} e_p\ge4$. A single maximal 2-local $M$ is specified with $3^{e_3}$ realized by an elementary abelian subgroup of $M$, and all characteristic abelian subgroups of $O_2(M)$ cyclic.

The objective is the accepting table witness $C(G)$ of [the catalogue](../../../../releases/cfsg-v2.0.0/cfsg.tex#L446-L590) in $I\Sigma_1$. It includes the full fixed-group computation for the indicated matrix indices and both presentation bounds at sporadic position 15. The signed transition lists are specified by finite recursion. No hypothesis on proper simple sections, locality of weak cores, balance or a classification theorem is allowed.

Use the fixed program inputs and acceptance checks of [C1–C7](../T27/Replay.md). The source and application ledger accompanies the manuscript. Build files belong in a separate scratch directory. The article is a paper proof. A formal derivation and a release of the assembled classification are beyond its scope.
