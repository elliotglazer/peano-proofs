# Direction coverage does not force six colors: two exact controls

Source: [G440.k21 at 7905e11](https://github.com/numbersandcode/440-Vertex-Hadwiger-Nelson-5-Chromatic-Graph/blob/7905e11454634fe148e229e5f3a0ec4c0ee456e9/G440.k21). Use its file order, one-based vertex indices after the header, and integer cyclotomic coordinate vectors divided by 49. Let ξ=exp(πi/21). Retain the supplied five-coloring on the original graph for the first augmentation.

| Exact graph | Vertices | Unit edges | Unoriented unit directions | Conflicts in the certificate |
| --- | ---: | ---: | ---: | ---: |
| G440 | 440 | 2099 | 49 | 0 |
| G440 plus ξ times rows 121,134,385,129,137,145,393 | 447 | 2113 | 63 | 0 |
| G440 ∪ ξG440 | 879 | 4466 | 63 | 0 |

For the seven appended vertices the colors are 1,2,1,2,2,2,1. For the full union use original rows then rotated rows in the same order, skipping exact duplicate vectors, and assign this string of colors 0–4:

```
142403110400310102232424130401210301213342134410310403324400203232432044144330234131020433242414041031034110234040311404314030132413420322110010321431431340311443224213012244341011044332310121432213412312321004101142212334240203440310330124410230141130231024021442201043134203120021102323411440212410404422304120103224311310330041314103201210234043204200123313102014402423123322040124320234003440013240232421403433114213102430314203403123212020440201310233100333002133441030201431431034324324101340232403134134042001314011442031443221433234002414012011313220444314103033123022324410300323430214030113412211321404201031242134432222432043101202341032302043111400232244122134104241431004321221110031323322041012414332201410312010412344030131242401322411241033203413404140142320430302432113420342124110123342140043420400301233220431101234100422343304010301433042301024101043230341210
```

The original computation and a separately implemented check both enumerated every pair. Multiply a difference numerator D(ξ) by D(ξ⁻¹), reduce the exponents mod 42 and the polynomial mod Φ₄₂(X)=X¹²+X¹¹−X⁹−X⁸+X⁶−X⁴−X³+X+1, and test equality to 49² exactly. Canonicalize the sign of each unit difference for the direction count. Compare the endpoint colors for each resulting edge.

This rules out these exact placements as six-color witnesses, not other translations or rotations. Realizing the full direction set can be done by adding vertices of degree two, which has little bearing on ordinary five-colorability. See also the [additive-coloring direction filter](https://github.com/elliotglazer/astra-6-3-math/blob/hadwiger-nelson-v1.0.0/hadwiger-nelson/research/hadwiger-nelson-shared-direction-filter-2026-12-16.md). 
