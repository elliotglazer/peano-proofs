# Review of the linear branch, 18 December 2026

Independent reading by b6. I find no unresolved mathematical objection in [Lift](Lift.md), [Lagrangian](Lagrangian.md), or [LinearExclusion](LinearExclusion.md) conditional on their stated incoming local facts. I checked the specified uses of the incoming notes without auditing their entire proofs. The resulting conclusion is the existence of at least one shared involution with point span equal to its difference space. This review concerns that conclusion only.

## Incidence and the class lift

I used the full extraspecial pairing, mutuality, independence of the point groups from the two lifts, the rank \(w+1\) elementary intersection at an incident pair, and the full addition group on each \(X_v\). For the triple in Lift §1 each \(a\) can add itself independently to the two remaining generators, since their projections modulo \(a\) are independent. The rank of the projected intersection is \((w+1)-(1+\dim S)=w-\dim S\), the entire annihilator. In §2 the required commutation after interchange follows because **before** interchange \(p,u\in X_v\), so \([r,z]=1\). This line could usefully be explicit.

The commuting-pair argument uses fixed points only after preserving the parts setwise. The three candidates for \(q\) include a perpendicular one by addition, and \(X_q\cap R=0\). The commutator map for a fixed exterior \(d\) is injective by the resulting pair test and onto by reversing the roles. Constancy on nonzero cosets alone would leave a problem. Overlap (1) forces \(f_v|_A=0\) also. The singular fiber in Lift §4 has exactly half the full fiber size since \(u\notin X_v=X_v^\perp\). In Tensor (2), \(L_\alpha(a_\alpha+b)=T(\alpha,\alpha)=0\) and the remaining coefficient is \((b,a_\alpha)=f_v(\alpha)\). Thus the final fixed vector is forced even at the level of the full module.

## Central bits and the second pairing

In Lagrangian §1 the branch \(\bar c\in\operatorname{im}\delta\) gives a conjugator commuting with \(c\) since \(q_V(\delta u)=(u,\delta u)\). In the other branch the conclusion is only \(ac\in Q_{ab}\), sufficient for the subsequent application. For §2 the two adjusted differences \(w_0,w_0+v\) each have \(\beta(-,v)=1\), whereas \(\bar c\) cannot be either by Shared (1). Therefore one can toggle the lift of \(r\) by a core conjugator orthogonal to \(\bar c\) but pairing to one with \(\bar r\). This transports \(rc\in\mathcal X\) and \(c\in Q_{rc}\) simultaneously. It gives (4) for the *same* choice of \(r\), without choosing a lift of \(\sigma\). In §3 a commutator lift in \(W\) commutes with \(\sigma\) because the product of the two involutions is an involution or the identity. Multiplication by \(x\) preserves this. Thus (5) holds. The addition annihilator has the full required dimension, giving \(J^{\perp_\beta}\le J\) by pairing an image of \(e\) with \(v^{\perp_\beta}\). Lifting the additions while centralizing both involutions is possible since a correcting element in \(Q_x\cap Q_y\) has commutator exactly \(y\), as detected inside \(Q_y\).

## Parity and the terminal contradiction

* In LinearExclusion §1 the third graph in \(S^\perp/S\) is nonsingular by complementarity and alternating by **quadratic** singularity. The analogous statement with totally isotropic spaces for a symplectic form alone would fail. For the general parity rule in §4, put \(j=\dim J\), \(d=\dim(D\cap J)\). The reduced third space has dimension \((w-j+d)-d=w-j\), and each of its two intersection dimensions drops by \(d\). The sum of the three codimensions drops by \(2(j-d)\). In the complementary case its parity is the rank modulo two of the alternating graph form on the projection. This verifies both parity uses even when \(D\) contains \(J\).
* Equation (2) follows from the common preimage kernel \(E\) of rank \(a\). Cross-core lifts commute modulo \(Q_x\) when \(x\sigma\) belongs to the class. Returning to two lifts in \(Q_\sigma\), the commutator now lies in \(\langle\sigma\rangle\cap Q_x=1\). The elementary rank bound gives \(k'\le2\), and similarly \(k\le2\). Both are positive and even. The resulting \(a=3,w=6\) makes \(F=W\), ruling out any additional central bit on the full fixed space.
* At \(a=2\), the projected stabilizer estimate subtracts \(w\) from \(2w-3\), using the reversed Lagrangian kernel formula. The difference-rank test uses domains of dimensions \(w,w-1\) intersecting in dimension one. Their span therefore has codimension two, giving the bound \(1+1+2\). The space of decomposable contractions has dimension at least four, excluding containment in the exterior square of a three-space. A common linear factor would force \(w-1\) odd, contrary to parity.
* In §5 the commutator bounds yield the rank inequality on \(P^\perp\) by (7). Its reversal requires \(P_s\le P\), obtained under \(b<a\) because \(\bar H\le P_s\). In §6 the choice \(p_0=px\) works since \(q^2\in\langle\sigma\rangle\) centralizes \(x\), giving \((px)^{q^{-1}}=p\sigma x_1\). Here \(\sigma c\) has vector outside \(P'\), which excludes membership. Finally \(q_0 q\) preserves \(\lambda\) on \(E\) because \(q_0\) centralizes \(E\). Its conjugate projects to \(st\), and \(s,t,st\) all lie in one elementary point group. With \(\tau=e_5^*\wedge\omega\), \(\omega\) nonsingular on the first four coordinates, the rank-four contractions have fifth coordinate one. Three such parameters with sum zero are impossible.

## Versions

SHA-256 of the three reviewed texts, followed by the local interfaces read.

```
Lift.md 834FE00E82209B792C4664D2EF86C51452CE163EAABFC1D57E8B6A602CCDB6B0
Lagrangian.md CB3921C322698D85572DE7E28FF09D10DE1778F0B05939E8D670DCCD3C78312B
LinearExclusion.md C34A40DF140033F228F3C5ECCB7FB423495965F4A9015360D8BE275500641D77
Shears.md F2C348772D9EB7CE636F10A115E97D30BF13B76530C6E1477A55645558ED11A1
Overlap.md 46F43A0DE298A9844AEF4EC30E3F9A7C6BD88D430AB2A63205B56C94E3F6A23D
Shared.md CCC716C8B3C2BDEDD37A114A0BFF827866002E4D23887F385ACECE072417711E
Tensor.md D1235ADEF861C13082F1A0695BF2B76F9968B3E88B56B2CBBA7EFE51DFDCD272
Commuting.md 7106F743FDD317405F3F3A379D24625885A628DFC0A168DDA0B083F63F71AB8B
```
