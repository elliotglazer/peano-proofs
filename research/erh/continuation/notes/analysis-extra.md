# Optional extension to primitive ray functions and a moving contour

This note records an alternative analytic input for the full contour of the ERH preprint, §3, lines 1718–1873. The article uses a finite contour and needs only the weaker analytic conclusions proved in `analysis.tex`. Here all conventions, in particular the Fourier sign, complex measure, Mellin scale, parity factor and omission of Euler factors, are those of that module. We give the extra argument to distinguish the primitive and imprimitive choices. A finite omission can insert zeros on the line of real part zero. Thus the assertion that the only possible zero in $-1/2\le\Re s\le0$ is at the origin would require a check for any changed choice of Euler factors.

## AX1. Lowering the modulus

For each $\mathfrak p^a\Vert\mathfrak m$ write $\omega_{\mathfrak p}$ for the local factor of the residue character under Chinese remainders. Take the least $j\le a$ such that it factors through the units modulo $\mathfrak p^j$, taking the level zero group to be trivial. The reduction maps are onto because any representative of a unit modulo a positive power is a unit at $\mathfrak p$. This choice is tested on finite groups. Let $\mathfrak f$ be the product of the selected powers and retain exactly the archimedean signs with $\epsilon_v=1$.

The natural map on ray groups from this larger original modulus to the reduced one is onto. To represent a reduced class choose an ideal with order zero at $\mathfrak f$. Multiply it by a principal ideal whose orders cancel the other orders at the original modulus, whose generator is one modulo $\mathfrak f$ and has positive signs at the retained places. These conditions are the finite weak approximation tests of the field section. In the kernel an original representative is $(a)$ with $a$ a unit locally at the original finite modulus and one modulo $\mathfrak f$, with positive retained signs. Formula `an:principal` of the paper gives $\chi((a))=1$. Thus there is a unique character at the reduced level inducing the original one. Its residue character on $\mathfrak f$ is primitive in the local sense just tested, by evaluating on generators chosen with prescribed residues and signs. The original $L$ is the reduced $L$ multiplied by the finitely many missing Euler denominators. From now on write $\chi$ for the reduced character and $\omega$ for its reduced residue character. We allow $\mathfrak f=\mathcal O$.

## AX2. A finite transform with the trace pairing

Let $\mathfrak d^{-1}$ be the trace dual and $Q=D\,N\mathfrak f$. Choose $\lambda\in(\mathfrak f\mathfrak d)^{-1}$ generating this fractional ideal locally at each prime of $\mathfrak f$. Use the same nonzero-residue choices as in `an:ray` and then add a sufficiently large positive rational integer to make every real embedding positive. Addition of an integer leaves the local generator condition intact since $\mathcal O\subseteq\mathfrak d^{-1}$. For $\mathfrak f=\mathcal O$ take $\lambda=1$. Thus $\mathfrak c=(\lambda)\mathfrak f\mathfrak d$ is integral and coprime to $\mathfrak f$, and $N\mathfrak c=Q|N\lambda|$.

On $A=\mathcal O/\mathfrak f$ the pairing
$$
 (x,z)\longmapsto e(\operatorname{Tr}(\lambda xz)),
 \qquad e(u)=\exp(2\pi i u)
$$
is well defined since $\lambda\mathfrak f\subseteq\mathfrak d^{-1}$. For integral $z$ its character in $x$ is trivial exactly when $\lambda z\in\mathfrak d^{-1}$, equivalent by the orders to $z\in\mathfrak f$. Extend $\omega$ by zero on nonunits, using value one on the unique residue if $\mathfrak f=\mathcal O$. Put
$$
 G(z)=\sum_{x\in A}\omega(x)e(\operatorname{Tr}(\lambda xz)),
 \qquad \tau=G(1).
$$
At unit $z$ substitution gives $G(z)=\overline{\omega(z)}\tau$. For a nonunit take a prime $\mathfrak p\mid(z,\mathfrak f)$ with $\mathfrak p^a\Vert\mathfrak f$. Minimality gives a unit of nontrivial character in the kernel of reduction to level $a-1$ there. Choose it to be one on the other components by Chinese remainders. It fixes $z$ by multiplication in $A$. The same substitution forces $G(z)=0$. By finite orthogonality
$$
  |A^\times|\,|\tau|^2=\sum_{z\in A}|G(z)|^2=|A|\,|A^\times|,
$$
so $|\tau|=\sqrt{N\mathfrak f}$ including the modulus-one case.

## AX3. Theta transformation and the completed equation

Use the $A_{\mathfrak b}(t)$ of `analysis.tex` and append a superscript indicating the character. It is convenient to allow fractional ideals prime to $\mathfrak f$. Every element of one is integral at $\mathfrak f$ and has a residue there. When $\mathfrak b$ is replaced by $a\mathfrak b$ for an element $a$ which is a unit at $\mathfrak f$, the change of variable in `an:functional` shows
$$
 A_{a\mathfrak b}^\chi(t)
     =\omega(a)\operatorname{sgn}_\epsilon(a)A_{\mathfrak b}^\chi(t)
     =\chi((a))A_{\mathfrak b}^\chi(t).
$$
In particular the product with $\overline{\chi(\mathfrak b)}$ is independent of the representative. The same holds for the conjugate character.

Take integral coprime $\mathfrak b$ and put $\mathfrak b'=(\mathfrak b\mathfrak c)^{-1}$. The dual lattice of $\mathfrak f\mathfrak b$ is $\lambda\mathfrak b'$. Summing `an:poisson` over residue classes of $\mathfrak b$ introduces $G(z)$ at frequency $\lambda z$ with $z\in\mathfrak b'$. To see that the residue calculation is exact for fractional $z$, choose an integral representative $z_0$ with the same residue. Then $z-z_0\in\mathfrak f\mathfrak b'$ since $\mathfrak b'$ contains $\mathcal O$. Multiplying by $\lambda\mathfrak b$ takes this into $\mathfrak d^{-1}$. We can now replace the input by any integral element of the same residue against $z_0$.

Write $|\lambda|$ for the vector of archimedean moduli. Total positivity and the complex Gaussian imply $\Phi_\epsilon(\lambda z/y)=\Phi_\epsilon(|\lambda| z/y)$. The resulting scale has
$$
          N\mathfrak b'\,V(|\lambda|/y)=1/(Qt).
$$
The log-unit coordinate undergoes inversion followed by a fixed translation. Combining the covolume $\sqrt D\,N\mathfrak f\,t$ at the input and the factor $(-i)^{|\epsilon|}\tau$ gives
$$
 A_{\mathfrak b}^\chi(t)
     =\frac{(-i)^{|\epsilon|}\tau}
            {\sqrt{N\mathfrak f}\sqrt Q\,t}
       A_{\mathfrak b'}^{\bar\chi}(1/(Qt)).
$$
The map $\mathfrak b\mapsto\mathfrak b'$ permutes ordinary classes and
$\overline{\chi(\mathfrak b)}=\chi(\mathfrak c)\chi(\mathfrak b')$.
Consequently, with
$$
         W_\chi=(-i)^{|\epsilon|}\frac{\tau}{\sqrt{N\mathfrak f}}\,
                             \chi(\mathfrak c),
$$
the weighted theta sums are related by the factor $W_\chi/(\sqrt Q\,t)$. This factor is independent of the chosen positive generator. Another generator has ratio $a$ prime to $\mathfrak f$, with positive real signs. Its Gauss sum is multiplied by $\overline{\omega(a)}$ and the ideal character by $\chi((a))=\omega(a)$. We have $|W_\chi|=1$.

For a nonprincipal character the total subtracted constants vanish, so $Z_\chi(t)=F_\chi(t/\sqrt Q)$ satisfies
$$
       Z_\chi(t)=W_\chi t^{-1}Z_{\bar\chi}(1/t).
$$
Both Mellin integrals converge for all complex arguments by `an:large` and `an:small` after cancellation of the constant terms. Change variables $t\mapsto1/t$ and use `an:unfold` to obtain
$$
 \Lambda_\chi(s)=W_\chi\Lambda_{\bar\chi}(1-s),\qquad
 \Lambda_\chi(s)= Q^{s/2}G_\epsilon(s)L_{\mathfrak f}(s,\chi).
$$
For the principal primitive character $\mathfrak f=\mathcal O$, $W_\chi=1$, and `an:functional` supplies precisely the polar terms and identity. The estimates in `an:split` show that $s(s-1)\Lambda_\chi(s)$ is entire with log positive part $O((1+|s|)\log(2+|s|))$.

## AX4. Zero-free boundary and left derivative

In $-1/2\le\Re s\le0$, $s\ne0$, the reciprocal gamma product has no zero. Reflection, `an:nonzero` and `an:log` show that $L_{\mathfrak f}(s,\chi)$ is nonzero there. At zero there may be a zero of $L$ of finite multiplicity. For the left line $\Re s=-1/2$ the differentiated product `an:gamma` gives
$$
       \frac{g'(z)}{g(z)}
        =\frac1z+\gamma+\sum_{n\ge1}\left(\frac1{n+z}-\frac1n\right).
$$
For all real and complex gamma arguments of $s$ and $1-s$ on this line we have $\Re z\ge-1/2$, $|z|\ge1/4$. The series is bounded in absolute sum by $2|z|\sum n^{-2}$. By logarithmic differentiation of the functional equation and absolute convergence of the Euler derivative at real part $3/2$, this gives $|L'/L(s)|\le C(1+|\Im s|)$ there.

## AX5. A polynomial bound on simultaneous horizontal lines

Put $H_\chi=(s-1)^{e_\chi}L_{\mathfrak f}(s,\chi)$ as in `an:continuation`. It satisfies $|H_\chi(2+iT)|\ge c>0$ uniformly in $T$ by absolute convergence of the Euler logarithm. To count its zeros inside $|s|\le R$, $R\ge2$, use the disk of radius $A=2(R+2)$ around $2$. In local coordinate $z=s-2$ remove a zero $a$ by dividing by
$$
       B_a(z)=\frac{A(z-a)}{A^2-\bar a z}.
$$
The factor has modulus one on $|z|=A$ and modulus at most $1/2$ at zero for every zero under consideration. Divide by all such factors with multiplicities. The resulting holomorphic function at zero has modulus at least $c\,2^{N(R)}$, while the log upper bound on the whole disk is $O(R\log(2+R))$ by maximum modulus. Therefore $N(R)=O(R\log(2+R))$. The finite lists exist by the compact zero calculation in the foundations. Dyadic summation also proves convergence of $\sum_{|\rho|\ge1}\operatorname{ord}_\rho H_\chi/|\rho|^2$.

For each integer $n\ge3$, collect all zeros in $|s|\le n+9$ from any specified finite list of primitive characters, allowing different fields. Let $N$ be the total count with multiplicity. Choose a rational $T$ in $[n,n+1]$ with both $T$ and $-T$ at distance $>\delta=1/(8(N+1))$ from every ordinate. The closed exclusions have total length at most $4N\delta<1/2$, so a strict search terminates. The choices over all $n$ use one table.

Use local coordinate $z=s-(2\pm iT)$ in the disks of radius five. Divide $H_\chi$ by the factors $B_a$ with $A=5$ for its zeros strictly inside this disk, obtaining $U$. It has no zero inside, log modulus at most $M-1=O((n+1)\log(n+2))$ on the disk, and $|U(0)|\ge c$. The logarithm of $U(z)/U(0)$ exists on the disk by integrating the holomorphic logarithmic derivative. Put
$$
 v(z)=M-\log|U(0)|-\log(U(z)/U(0)).
$$
Then $\Re v\ge1$ and $v(0)>0$ is real. The disk Schwarz bound applied to $(v-v(0))/(v+v(0))$ gives modulus at most $|z|/5$, by maximum modulus after division by $z$ on smaller disks. Thus $|v|\le9v(0)$ on radius four. Cauchy gives $|U'/U|\le9v(0)$ on radius three. Each removed factor contributes
$$
 \frac{B_a'}{B_a}=\frac1{z-a}
                       +\frac{\bar a}{25-\bar a z}.
$$
On $s=x\pm iT$, $-1/2\le x\le2$, its modulus is at most $\delta^{-1}+1/2$. The total and the pole correction give $|L'/L|\le C(n+1)^4$ on both horizontal segments for every character in the list.

These vertical and horizontal bounds, together with the zero count, justify the unrestricted-height shift in the preprint for compact smooth weights and for a bounded interval convolved with a Gaussian. On a bounded real-part interval the former transforms decay faster than every fixed inverse power by repeated integration by parts, and the latter have the Gaussian factor directly. Absolute convergence of the zero sum follows from the same dyadic count. This alternative requires the primitive Euler factors throughout the shift. The finite-rectangle argument of the article stays in positive real part.
