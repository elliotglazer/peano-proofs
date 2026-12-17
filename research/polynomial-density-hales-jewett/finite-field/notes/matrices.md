# A finite check of the incidence formulas

For a linked matrix $A$ with $m$ distinguished coordinates, fix an ordered list of $k$ pairs $u_i=(d_i,y_i)$. Put $v$ equal to the rank of the row matrix of the $u_i$ and $d$ equal to the rank of the input rows $d_i$ alone. The exact finite moment is zero on failure of the isotropy or total singularity condition. Otherwise its value is
\[
 \sum_{s=v}^k {k-v\brack s-v}_q q^{-ms+a_\eta(s)}
        \prod_{i=0}^{s-d-1}(1-q^{i-(n-m)}),
\]
where a factor with $s-d>n-m$ makes the product zero and the bracket is the number of subspaces of the indicated dimension. To see this, first choose an $s$-space of columns containing the span of the $u$-columns. Such a space contains the fixed $d$-space of prescribed input columns. The new columns in that space must span the quotient by this $d$-space. The exact probability is the displayed product by counting independent rows in the quotient. The remaining factors are the input column count and the prescription probability of ff:images. Keeping $k,m$ fixed and letting $n$ increase removes the product and gives ff:moment.

For the full finite support mass at one Lagrangian $L$ with $t=\dim\pi L$ and exponent $j$, put $h=j+m-t$. If $h>n-m$, take zero. Otherwise multiply the size $n-m$ nullity-$h$ probability by
\[
           q^{-th}(g_h/g_j)q^{-b_\eta(t)} .
\]
The first two factors enforce a prescribed surjection image of the kernel coupling. The last enforces the prescribed form on the projection. This is the finite version of the ff:linked calculation. It is used for inspection against direct enumeration on all the small cases, independently of the product moment formula.

Two checks specific to alternating type help detect a mistaken convention. Over the field of two elements $Q(1,1)=1$, while the polar pairing of this vector with itself is zero. Replacing total singularity by polar isotropy would predict a positive incidence at this pair for the one-site alternating matrix, whose only possible value is zero. Also take $n=2,m=1$ and the zero alternating matrix. The support is horizontal with $\dim\pi L=1$ and $j=1$. The exponent alone has parity opposite to $n$. The sum over the horizontal plane is $2^2$ and over the vertical plane $2^1$, as predicted by ff:parity. Both tests work in the opposite direction from the tempting shortcuts.

The labels used by the later count fields may fix arbitrary nontrivial additive characters. Over a finite field every such character has the form $\psi_K(tx)$ for some nonzero $t$. The rank statement for applying a nonzero prime-field functional is unchanged by this multiplication. For Hermitian diagonals the relevant functional uses the trace to the fixed field, a nonzero map also in characteristic two. No odd-characteristic diagonal formula is being applied in that case.
