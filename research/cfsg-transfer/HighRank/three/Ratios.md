# Proportionality of the coset counts at three

Let $G$ be nonabelian simple and $H$ strongly 3-embedded with $r_3(H)\ge3$. Fix an epimorphism
$$
                              \pi:H\to S_3\times S_3 .
$$
Use the counts $u,v,w$ for the three nonidentity projection types of an involution in [Grid, §1](Grid.md), in the order first reflection only, second reflection only, two reflections.

**Theorem.** There is a fixed primitive integer triple $(u_*,v_*,w_*)$, with $u_*,v_*>0$, $w_*\ge0$, such that the count triple of every involution class of $G$ is a positive integer multiple of it. In particular each nonidentity type that occurs in $H$ occurs in every class of $G$. At most one of these three types can have **any** involution with $3\mid|C_H(y)|$. No condition on the image of this centralizing three is required.

This strengthens [Mixed](Mixed.md) in two respects. It applies to all projections of the centralizing three, and it includes the two-reflection type.

## 1. Polarization of the class products

Fix the signed grid and signed degrees of Grid, with
$$
                   D=\begin{pmatrix}
                         1&a&a+1\\ b&c&b+c\\ b+1&a+c&1+a+b+c
                       \end{pmatrix}.
$$
For any class of involutions take the nine normalized traces $\tau_{ij}$ of these characters, dividing signed values by signed degrees. Write $m=[G:H]$ and
$$
                          \alpha_{ij}=\sqrt{m/2}\,(1-\tau_{ij}).
$$
The weighted values $D_{ij}\alpha_{ij}$ are additive along the rows and columns and $\alpha_{00}=0$. We shall use the **real linear span** of the tuples consisting of $u,v,w$ and these nine $\alpha_{ij}$. The positive common square-root scaling may equivalently be suppressed and all the computations made over the rationals before the comparisons of positive squares.

All the linear identities just stated hold throughout this span. So do the six quadratic identities from (4)–(5) of Grid, written in differences of the $\alpha_{ij}$. Indeed the two class averages giving these identities work on two independently chosen classes, with squares replaced by products between the two inputs. For the group-side evaluation multiply the two normalized class scalars. For the count-side evaluation use that a pair of involutions whose product contributes must both lie in the same indicated conjugate of $H$, by the normalizer of the three-part of their product. Conditional on their respective types at that coset, the images for the two classes are separately uniform and independent. This gives the bilinear versions of (4) of Grid. The identity in (5) of Grid is a bilinear identity by the two zero weighted sums. Summing with arbitrary coefficients on the two class variables proves the claim.

In particular, with $p=\sqrt{1+1/b}$ and $q=\sqrt{1+1/a}$, throughout the span we have
$$
                    \alpha_{10}=p(u+w),\qquad
                    \alpha_{01}=q(v+w).                            \tag{1}
$$
These are linear identities on actual classes by strict positivity for the two nonprincipal characters, so the same positive roots apply to every linear combination.

## 2. The boundary of the count cone

We check explicitly which facts about actual classes were used in the zero-count exclusions. **No tuple in the span can have $w>0$ and exactly one of $u,v$ zero with the other positive.** For instance take $v=0$, $u,w>0$. In [Both, §2](Both.md), (1) above gives precisely the positive values $p(u+w)$ and $qw$. The zero average on $M_2$ implies
$$
                 \alpha_{20}=\alpha_{21}=\alpha_{22}=\ell,
                    \qquad \ell=(u+w)/p>0 .
$$
Indeed the coefficient in the difference square is nonzero, and the remaining equality follows by additivity. Thus the positive scale $\ell$ used in Both still exists. Equations (2)–(3) there then follow from the other difference squares and additivity with the very same constants. The arguments in §§2–4 there use only these equations, positivity of $u/\ell,w/\ell$, and the degree bounds in §1 of that note. These bounds concern the fixed degrees and the Sylow group at three, independently of the class combination. Hence the contradiction applies to the entire span. Interchange the coordinates for $u=0$.

Nor can a tuple have $u=v=0$, $w>0$. In this case the two zero averages give a common value $\ell$ on the last row and last column, positive by (1) and additivity. At the three remaining entries the values are
$$
          \alpha_{01}=(1+1/a)\ell,\qquad
          \alpha_{10}=(1+1/b)\ell,\qquad
          \alpha_{11}=(1-1/c)\ell .
$$
The equality of the averages on $L_0,L_1$ and on $M_0,M_1$ gives $1+1/b=1/a+1/c$ and $1+1/a=1/b+1/c$ as in Grid, §4. Their sum gives $c=1$, impossible.

Suppose the projection of the span to the three counts had dimension at least two. If some actual class has $w>0$, scale it to $w=1$. The slice at $w=1$ in the projected span then contains an affine line through an interior point $u,v>0$ of the first quadrant, by Both. This line reaches a point of the boundary $u,v\ge0$, $uv=0$. Such a point has a preimage in the full span, contradicting one of the two preceding exclusions.

If all $w=0$, the projected span would be the full plane $w=0$. The two sign columns give linear identities
$$
                 \alpha_{11}=p u+x v=q v+y u,\qquad
                       x^2=1/b+1/c,\quad y^2=1/a+1/c.
$$
To see that the same $x,y$ work everywhere, polarize the sign-column squares against one actual class, whose $u,v$ are both nonzero by Both. The two coefficients $p-y$ and $q-x$ are positive since $p,q>9/10$ while $|x|,|y|<1/2$ by the degree bounds of Both. Thus even this plane is impossible. The projected span has dimension one. Taking its primitive integer vector in the given orientation proves the first assertion, since the three coordinates are integers.

## 3. Centralizers and the common projection

If $y\in H$ has $3\mid|C_H(y)|$, take a three in that centralizer. Acting on the cosets counted by any one of $u,v,w$, it fixes the original coset if that coset is counted, and is free elsewhere by strong embedding. Thus for a nonidentity projection type the three counts are congruent modulo three to the corresponding coordinate vector. The primitive triple must reduce to a nonzero multiple of that coordinate vector. This can occur for at most one type. More precisely if a Sylow 3-subgroup of $C_H(y)$ has order $b_0$, the same congruence holds modulo $b_0$ by acting with that subgroup.

In the setting of [Lifts](Lifts.md) with elementary $\Sigma$, apply the theorem separately to every pair of different top signs. Then all involutions in $H$ with 3-divisible centralizer in $H$ and **nonzero image in $\Sigma$ have the very same image in $\Sigma$**. Indeed two different nonempty supports can be distinguished by a sign in the first but not the second and any sign in the second, interchanging the two if necessary. Both project nontrivially to this pair and the types differ. The signs span the full dual, so equality of supports gives equality of images.

This common image need not exist by the argument. If it does not, every involution with nonzero image has $3'$-centralizer in $H$. In either case, except possibly for a single nonidentity element of $\Sigma$, **all** involutions with the other nonzero images have $3'$-centralizer in $H$.
