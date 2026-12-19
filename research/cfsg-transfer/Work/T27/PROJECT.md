# T27 · Binary recognition

Work under the earlier [plan](../../PLAN-30.md) at revision `a353e318d13a88a08780c78c7e65853d8389bec6`. These are research notes for T25, T29 and T30. The parent project handles assembly and release. No change of earlier releases is intended.

## Target

In $I\Sigma_1$ let $G$ be any table for a finite nonabelian simple group. A 2-local is $N_G(P)$ for $1\ne P$ a 2-subgroup. Require $C_H(O_2(H))\le O_2(H)$ for every such $H$. Write $e_p$ for the largest elementary $p$-rank among these normalizers. Given a maximal 2-local $M$ such that every characteristic abelian subgroup of $Q=O_2(M)$ is cyclic, and $M$ contains an elementary group of order $3^{e_3}$, prove $C(G)$ with the [literal indexed answer](../../../../releases/cfsg-v2.0.0/cfsg.tex#L446-L590). Use $\max_{p\text{ odd}} e_p\ge4$. In particular $e_3\ge4$ alone is sufficient as the rank inequality in the T25 applications. The additional $\Delta_0(3)$ condition of [SourceRoute §1](../../B8/SourceRoute.md) is unnecessary. No premise of accepting answers on sections is intended here.

## Inputs, outputs and checks

The main candidate proofs are [BinaryWitness](../../HighRank/large/BinaryWitness.md), [Residual](../../HighRank/large/Residual.md) and the papers cited there, including the [B8 papers](../../B8/README.md). They supersede the finite-order route in [Bridge](../../HighRank/large/Bridge.md) and [Published](../../HighRank/large/Published.md) if verified. Check that proof, its letter and matrix identifications, and its finite arithmetic. Reproduce the Conway order, local incidences and gluing calculations, including negative tests. Give exact witnesses or constructions in tag 2 and tag 3 position 15. The [result ledger](README.md) links the proof and application audit, replay instructions, evidence and limitations.
