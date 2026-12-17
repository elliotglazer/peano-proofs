# Two nonnested fixed faces: principal-angle obstruction for the linear swap

Extension of [the flagged rank test](308-flagged-block-swap-rank-test-2026-12-16.md), for a supplied common linear carrier. Work on the negative eigenspace of the swap and suppose the track must preserve each of two named linear faces, neither necessarily containing the other. Let P,Q be their orthogonal projections. A common orthogonal map preserves both faces exactly when it commutes with P,Q.

Split off the four simultaneous 0/1 eigenspaces, each giving an independent O(r) factor. For an acute eigenvalue 0<λ<1 of PQP on im P, write U_λ for the eigenspace and identify a partner space V_λ in ker P by

    u ↦ (Qu−λu) / sqrt(λ(1−λ)).

In this formula PQu=λu and ||Qu||²=<u,Qu>=λ||u||², so it is an isometry. Applying Q to the numerator gives (1−λ)Qu. Thus, on U_λ⊕V_λ, after the identification,

    P = diag(I,0),   Q = [[λI, sqrt(λ(1−λ)) I], [sqrt(λ(1−λ)) I, (1−λ)I]].

Distinct λ do not mix. Commuting with P forces independent orthogonal blocks on U and V, and commuting with Q's nonzero off-diagonal forces exactly the same matrix on both. Conversely those matrices work. The remaining space is exhausted: the orthogonal complement of all these blocks and of im P lies in ker P and is Q-invariant, giving only the simultaneous 0/1 pieces. This is the finite two-projection decomposition ([Halmos, Two Subspaces, Theorems 2–3](https://www.ams.org/tran/1969-144-00/S0002-9947-1969-0251519-5/S0002-9947-1969-0251519-5.pdf)). Hence an acute block of total real rank 2m contributes **one O(m)**, not O(2m).

Apply the earlier linear test on each factor. In rank four use one face span(e₁,e₂) and the other span((3e₁+4e₃)/5,(5e₂+12e₄)/13). The two acute eigenvalues are exactly 9/25 and 25/169, each simple. Either face alone permits a path to −I, but both together have O(1)×O(1), with −I not in the identity component. Taking an equal acute angle of multiplicity two instead gives O(2): the endpoint is connected, but the double has odd winding in that multiplicity factor, so no finite translated multiple contracts there. An orthogonal extra summand on which P,Q commute contributes only λ=0,1 pieces, and cannot remove either acute obstruction. To change an acute multiplicity one needs matching angles or a different presentation.

For rational inputs an exact certificate can give the displayed simultaneous intersection bases and the real algebraic λ-bases, or compute multiplicities by root isolation on the rational compression. For any finite list of individually preserved linear faces one can replace each face by its reflection 2P−I; then the required orthogonal group is their common centralizer with the other specified symmetries. That reduction does not itself supply a new common carrier or a uniform decomposition algorithm for one. A face interchanged by the endpoint cannot be preserved individually at every time. This is a negative diagnostic only if the actual relative Z condition reduces to these independently fixed linear subspaces, and gives no signed-multiplication or ACA₀ closure.
