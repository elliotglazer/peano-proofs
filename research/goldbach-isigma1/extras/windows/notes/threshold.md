# TG-W09. Reaching the end of the second finite row

17 December 2026. This is the working argument for [the threshold supplement](../threshold.tex). The preceding [energy calculation](first.md) sought a count with coefficient one at the original analytic boundary. The question here is how low a positive estimate can start without a larger conductor search.

## Why this endpoint

With $W=2^{22}$ in [B, Lemma 2.1](../../../v2/goldbach-isigma1.tex), the row $h=1024$ reaches $2^{32}+1$. Starting the analytic argument at $2^{32}$ would dispense with the entire $h=65536$ row, including its progression and residue checks. The target is at least one ordered representation. There is no need to give coefficient one in this new interval. I used the original unrestricted-in-height numerical exclusion to retain the constant $.62$ of the paired residue calculation. A proof using a different premise has to justify this constant afresh or revise the estimates below.

Set $T=N/2$, $L=\log T$, $\alpha=b/q+\beta$, $r=|1-2\pi iT\beta|$, $X=qr$. At the new endpoint $L^4/\sqrt T$ is about $4.60$. Even with the parity improvement, the shortest lattice vector only gives a minor bound near $T/L$. An error allowance of nearly $.5T^2$ from the full square integral exceeds the model contribution $.35T^2$. Changing the finite denominator cutoff in the model itself barely affects this difference.

## Two radii at the same center

At a squarefree denominator let $I_q$ have the same radius $1/T$ as in [W](../windows.tex), but only use $q\le16384$. The additive estimate then applies *with the prescribed center*, since $6.4\cdot16384<2.7\sqrt T$. Its error grows about as $\sqrt{qr}\log(qr)$. Charging the full interval at $r=6.4$ overstates the loss where the square mass is greatest. At radius $1/(4T)$ the cost has only $r<2$ and the integrand model $T^2/r^2$ already contributes over $.319T$ per unit denominator weight. On the outer part the principal term itself improves via $r>1.86$. Both parts have identical numerator correction bounds before taking a square. I used $.315T$ and $.125T$ after losses since they leave room for rounded arctangent bounds.

The best weights are obtained at small denominators while the complete inner interval is major for $q\le128$. For $q$ just beyond the major cutoff the principal term $L/(\varphi(q)r)$ can be noticeable. Those denominators need a distinct row. For larger $q$ one can spend an increasing fraction of the original $D$. In the very last outer row the local $.91$ exceeds the smallest global $.87$. Thus subtract only $(D-d)_+$ and check every use of monotonicity with that positive part.

## Avoiding another enumeration

The first calculation used trial values of the cumulative mass $\sum_{q\le x}\mu(q)^2/\varphi(q)$. A simpler analytic approach, from the difference identity in the accompanying review of W, adds the restrictions for two and three first. It yields at least $\log x+1.02-8/x$. The mixed term from first differencing at 3 and then at 2 contributes at worst $(18+36)/(12x)$. Interchanging those roles improves it to $(12+36)/(12x)$, which is unnecessary here. Lower bounds on cumulative mass cannot individually bound the mass between adjacent endpoints. Make the local cost columns nondecreasing, then sum by parts on the savings. This gives every printed lower bound the right sign. The [printed-table replay](../checks/printed.py) also computes the true integer floors as a diagnostic. No table of those floors is required by the proof.

## Size of the margin

The more sensitive case is $L\le21.7$. The term $DC$ is $.493$, and the energy credit is $(.315\cdot8.64+.125\cdot7.5972)/21.7>.169$. Subtract $.005$ for cubic loss and $.0051$ for proper powers. From $.3506$ this gives $181/10850>.0166$. Against the logarithm bound $.665\,l(N)$ the last comparison with ten needs just under $.01592$. With nine this same rounded comparison would need more than $.01768$. That last observation is a check on the chosen constants, not an obstruction to improving other estimates.

