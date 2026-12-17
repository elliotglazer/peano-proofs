# The first nontrivial raised coefficient attachment on a common product collar

This is an ordinary finite representative of the coefficient relation in (22) at indices 0 and 1. It supplies the raised factorization needed for [the order-two singleton projections](308-order-two-singleton-projections-2026-12-15.md) in this universal coefficient pilot. It is not an evaluation homotopy in the actual MU target or a moving-weight statement.

Write a=z_{0,∅}, z=z_{1,∅}, u=z_{1,{0}}, b=X₀, y=X₁, k=h_{0,∅}, v=h_{1,{0}}, h=h_{1,∅}. The first-index relations, under the manuscript's signs of (22), are

    da=du=db=dy=0,
    dz=u a,   dk=a−b,   dv=u,
    dh=z−v a−y.

The relevant orders are a,u,z,b,y at 2 and k,v,h at 1. Thus da etc. need no factorization; the requested higher placements for dz, dk, dv, dh are respectively 4, 2, 2, 2. The equality d(v a)=u a is the issue for keeping the last sphere as an actual map, rather than asserting a chain identity after the fact.

## Ordinary collar

Use based free shifted spheres for a,u,b,y, shifted cones for attachments and representable filtration steps. Work in a common ordinary ordered-slot carrier for the smash of the **distinct** labeled slots u and a; in this ordered color component there is no permutation quotient of repeated copies. Use the same chosen map representing u⊗a, unit comparison and ordered suspension coordinates in both of the following characteristic disks.

- Attach z at order 2 along the product u a carried at order 4, using the inclusion of the same map into order 2. Call its characteristic disk D_z. Do this already in the non-enlarged coefficient subdiagram, and retain that disk when adding X,k,v,h.
- Attach v at order 1 with attaching sphere u carried at order 2, and smash its chosen characteristic cone with the unchanged sphere representing a. Since C(S^m)∧S^r is the reduced cone on S^m∧S^r, the resulting ordered product disk D_{va} is at order 3 and its boundary is the very same product map u a at order 4. In particular one does not need to identify two independently approximated representatives of that boundary. No interchange of the factors is performed.

In stage 2, glue D_z and the oppositely oriented D_{va} along their common boundary. Both relative disks have nominal sphere dimension d(w₁) after including the common stabilization, and gluing produces the corresponding represented sphere. If using subdivided simplicial cones, take the common subdivision on the boundary and cone it to the two tips; this makes the map strict on the glued equator. The sphere represents z−v a, with the signs read from the two characteristic disks, including their prescribed boundary. By pinch-and-fold subtract the separate y sphere. Use this whole sphere as the stage-2 factorization of the order-one h attachment. The k attachment is simpler: a−b is the ordered signed pinch of two closed stage-2 spheres. These moves use cell gluings, smash with a fixed sphere, and an ordinary sphere inverse; no division by an integer or recognition of a stable equivalence is invoked. Finite characteristic representatives of the spheres and their lengths can be carried by common suspension; the construction is uniform in that supplied degree shift.

Under the quotient from stage 2 to grade 2 the equator u a and the entire D_{va} collar collapse (orders 4 and 3). Thus the first cap and y are exactly the two named surviving singleton coordinates in the normalized h boundary; the collar witnesses the equality **before** that collapse and cannot simply be deleted in the filtered diagram. The h attachment itself has positive raise, so its image in grade 1 is zero by the specified factoring route.

This pilot illustrates the condition to enforce for the general triangular induction: use the *same ordered product face* as the equator in both relative disks, not ordinary homology equality of their boundaries. More complicated j,S involve sums of products and overlapping face relations; one needs a finite common higher collar for them and for the evaluation arrows, not just this two-disk gluing. The construction only claims the ordinary universal first-index coefficient step and leaves that higher compatibility and the signed detector open.
