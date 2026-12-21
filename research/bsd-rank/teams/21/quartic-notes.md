# Inverted quartic working notes

## Starting at the correct subgroup

The desired input for projector transport is a selected parabolic period with the prescribed residual traces in the image of the actual quartic idempotent at \(256M\). A formal coefficient congruence or a nonzero period at an unspecified subgroup would leave the projection step unresolved.

Two tempting approaches have mismatched domains. An unscaled weight-two input at \(64M\) has the right Fourier indices for the translation sums, but the upper shear by four in the rescaled coordinate becomes a matrix with upper entry \(1/2\). It cannot be used as one of the integral equations of VP. Also, individual translations by \(a/16\) generally do not normalize a principal congruence subgroup. For example conjugating a lower shear by \(a/16\) can divide its lower parameter in the upper entry by \(256\). Increasing the principal level by another factor of \(256\) leaves the same relative problem.

The workable order is to rescale first, impose integral character equations, select using good lists, and untwist the resulting exact periods. Set \(N=256M,\ \Gamma=\langle-I,\Gamma(N)\rangle\). On \(B\) consisting of elements of \(\Gamma_0(M)\) diagonal modulo four the single sign is
\[
                        A(g)=\beta(d)(-1)^{b/4+c/4}.
\]
It combines the action of the scalar subgroup modulo eight with the trace-zero kernel character on \(I+4X\). Use one function \(F(z)=\Theta(z)f_\chi(z/8)\), so its marked nonzero term has frequency \(1/8\). The finitely many equations expressing this sign on \(B/\Gamma\) give the desired solution space exactly on the VP principal table. The compact proof for the inverted quartic row supplies the approximate sign on every requested lift.

## Constructing the lists and replacing them formally

For a good prime \(q\) use shifts \(Nj\) on the short representatives. On the long one put a left integral correction \(g_q\) congruent to \(\operatorname{diag}(q^{-1},q)\) modulo \(N\). All the representatives now have one and the same diagonal reduction \(\operatorname{diag}(1,q)\). Correcting a right matrix \(g\in B\) gives a conjugate of \(g\) by that diagonal modulo \(N\). This preserves \(A(g)\), since the two off-diagonal entries divided by four are multiplied by odd units. It also preserves membership in \(\Gamma\). Thus the list is admissible in VP and acts on the character periods.

The long correction cannot simply be replaced by its character in a product of operators on approximate forms. After one actual Hecke application, the function is not yet known to obey the same error estimates. Instead replace letters from the right. At position \(i\) the prefix is still actual and the suffix is formal. Move \(g_{q_i}\) back through all earlier letters by their kernel permutations. For each actual product \(b\) before the letter one gets \(b g_{q_i}=\delta b'\), with \(b'\) running once over the same choices, keeping multiplicities, and \(A(\delta)=\beta(q_i)\). Sorting one letter at a time accommodates repeated primes. After reindexing the entire prefix, a single error is
\[
                    (F|_2\delta-A(\delta)F)|_2 b'D_{q_i}u
\]
where \(u\) is a formal suffix. This requires only a finite enlargement of the original compact test list. All matrices and their norms can be calculated before estimating any function.

On the strip of width eight and heights one to two, a determinant-normalized weight-two multiplier costs at most the largest imaginary part of the argument, since the original height is at least one. Use \(Y=4\cdot10^3 J_0^2\) on the matrices \(b'D_{q_i}u\). Taking \(H_0\ge1+\sum_w|c_w|l_wn_w\) over the polynomial words counts every corrected place, with \(n_w\) the number of representative choices. Thus error \(\zeta/(YH_0)\) on the enlarged list suffices. There is no smallness assumption on the entries of the correcting matrices beyond including them in the compact requests.

## Projection before any analytic input

Build the characteristic polynomials on the ordinary level \(N\), where the final residual question is posed. At each good prime append \(X-a_q\), then split the roots into those reducing to the target and all others. Bezout for these two factors is integral at three because all cross differences are units. The resulting projector polynomial \(P_q\) takes the exact value one at \(a_q\). Omitting the artificial factor would permit an identically zero polynomial when the target does not yet occur, making the coefficient witness disappear precisely in the case requiring a contradiction.

The formal operation corresponding to \(S_q\) on the rescaled function has coefficients \(h_{qn}+q\beta(q)h_{n/q}\). Modulo the chosen prime it gives \(\chi(q)a_q\) times the series. Thus the word uses \(P_q(\chi(q)^{-1}S_q)\). Choose a central prime \(p\equiv1\bmod N\), so \(\chi(p)=1\). In the inverted dihedral image the local reflection and rotation already have commutator \(-I\). A lift of this commutator to the cyclotomic compositum fixes the cyclotomic field. The prime search therefore works also for a proper global image. VP uses \(T_p-(p+1)\). It gives \(-1\) after reduction, the negative of the sign used in the positive first-coefficient convention for the compact Hecke estimate.

The resulting formal coefficient \(d_1\) at frequency \(1/8\) is a unit at the chosen prime. This alone gives no useful lower bound at the chosen complex embedding. Compute it exactly by the finite recurrence through index \(p\prod q^{\deg P_q}\), clear denominators, bound all other conjugates and use the norm. The resulting \(\tau>0\) determines \(\zeta=2^{-23}\tau\). The observation has modulus at least \(2^{-20}\tau-\zeta=7\zeta\), which covers the extra slack in VP 5.1.

## Untwisting on periods

A rational translate of a period can be evaluated on a deep common subgroup using the determinant of a cleared representative. Equality on that subgroup suffices in characteristic zero, by restricting to powers. To extend an invariant sum back up use the finite average of the corrections. For the twist itself the deep subgroup \(\Gamma_0(M)\cap\Gamma(256)\) has index a power of two in the relevant group at \(256M\). This particular bound matters. Averaging from an arbitrary principal group before reducing could introduce a factor of three.

Write \(u=\lambda|D_8\) for a selected rescaled period. It has character \(\beta\) at \(64M\), is fixed by the product projector \(\Pi\), and transforms by minus one under \(U_{1/2}\). Then \(J\lambda=u|\mathcal D_{\chi^{-1}}\) belongs to the ordinary periods at \(256M\). On periods fixed by the unit translation,
\[
             \mathcal D_{\chi^{-1}}\mathcal D_\chi
                       =8\chi(-1)(1-U_{1/2}).
\]
This follows in the cyclic translation algebra, without Fourier expansions of the periods themselves. On this source the product is \(16\chi(-1)\), giving an injection. The trace divided by four acts as the identity on \(u\). Hence \(E_\chi\) fixes \(J\lambda\). Twisting \(u\) by the quadratic character at eight preserves the same sign conditions because its scaled translations conjugate the trace-zero kernel character to itself. The finite Gauss product gives the other projector equation.

For the good-prime intertwining, in the short terms change \(r\) to \(qr\bmod16\) and shift the short representative index by the resulting integer. In the long one change \(r\) to \(q^{-1}r\bmod16\). The two coefficients become \(\chi(q)^{-1}\) and \(\chi(q)^{-1}\beta(q)\). This proves the intertwining with the ordinary operators and explains why the projector on the scaled table has the inverse scalar.

Finally saturate the detected vector before reducing by dividing by a coordinate of minimum valuation. Its good translates stay fixed by both projectors, and the joint generalized eigenspace provides a nonzero common eigenvector by successive kernels. The two conjugate equations split into rational equations by adding and taking the difference divided by \(i\). The nonzero kernel descends to \(\mathbb F_3\). This supplies the projected source used in MI 28.3, independently of any transfer of a nonzero image down through a power of three.
