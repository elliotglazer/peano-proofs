# 2. Spending the numerical margin

20 December 2026 · Exponents and the finite maximum

## Modified contact calculation

Keep all parameters fixed for a given $N$. Write $r=\operatorname{rad}(abc)$. Above $K(N)$ suppose
$$
 c^{100N-99}>r^{100N}.
$$
Now $\eta=99/(100N)$ in [the contact calculation](01-parameters.md). Hence
$$
 \frac{D\eta-6D/s-9s(3s+1)}{\tau}
 >\frac{99}{100}\left(4\cdot\frac{69}{100}+\frac{7}{4N}\right)
       -\frac{2}{5N}-\frac{47}{1000}
 =2.6854+\frac{1.3325}{N}.
$$
Since $\Lambda=2.68\tau$, it is safe to use $\tau/200$ in place of the old $0.03\tau$. The room after division by $\tau$ is at least $1/2500$, even omitting the positive $1/N$ term. Using the older $0.03\tau$ after the change is not justified by this estimate. For $s\ge256$ we have $\tau/200=3s^2>2$ and $4A<k$. This is enough for
$$
 k\big(D(w_a+w_b)+\Lambda\big)P+4AP
 \le k(D_d-1)P.
$$
The elimination estimate on the exceptional row, the lower bound on $m_0$ and the Taylor coefficients only consume this last inequality or the unchanged upper bound $D_d\le3D$.

The new powered conclusion implies the original one by dropping a factor $c$ on the left and cancelling the common exponent 100. At $N=2$ it says $c^{101}\le r^{200}$ and at $N=3$ it says $c^{201}\le r^{300}$. A reindexing is available at no extra cost. For a requested integer $N\ge2$ put $M=\lceil99N/100\rceil=N-\lfloor N/100\rfloor\ge2$. Use the new result at $M$ and raise it to $N$. Since $N(100M-99)\ge100M(N-1)$, the original power inequality holds above $K(M)$. In particular the improvement in the cutoff begins at $N=100$.

## Exact maximal ratio

The PA search in [A §13](../../../releases/v1.28.0/abc4.tex#L4656-L4683) uses the larger of $K(1+2v)$ and $4^{u+v}$ for a rational loss $u/v$. Merely replacing the first index by $N=1+\lceil v/u\rceil$ in that proof yields $c^v/r^{v+u}\le1$ beyond $K(N)$. The comparison with the value $2^{-u}$ at $1+1=2$ needs more.

For the strengthened result take this smaller $N$ and $c>K(N)$. Then
$$
 (100N-99)(v+u)-100Nv
     =Nu+99\big((N-1)u-v\big)\ge Nu .
$$
Raise the strengthened conclusion to $v+u$. It gives
$$
 r^{100N(v+u)}\ge c^{100Nv+Nu}
                 >2^{100Nu}c^{100Nv}
$$
because $c>2^{100}$. This is an integer proof of the strict inequality $2^u c^v<r^{v+u}$. There is a maximizing triple with $c\le K(N)$ and in fact **all** maximizers lie there. A uniform search can return the first in lexicographic order of $(c,a)$, together with the powered ratio by cross multiplication. Its domain is a bounded list computed from $u,v$. No value of a real radical or root needs to be selected inside arithmetic.
