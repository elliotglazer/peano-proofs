# P4-T01 — finite examples for the geometric construction

Command in the project directory, using Python 3.9.6 and its standard library.

```sh
python3 checks/check_geometry.py > checks/check_geometry.txt
LC_ALL=C shasum -a 256 checks/check_geometry.py checks/check_geometry.txt
```

| File | SHA-256 |
| --- | --- |
| [Program](check_geometry.py) | `77d5c927f21716de458c6bc87e791335eb711e5d231de70841126d934118262a` |
| [Output](check_geometry.txt) | `6a6151dccbb8ea2b094c09350750a006069951ab4c74af2242a7a58ecdfee053` |

The program contains the input data, represented by tuples of integers (slopes, incidence and gluing signs), finite sets of vertex sets (simplices and complexes), and the exponents and substitutions given by the displayed matrix and trace formulas. It uses arbitrary-precision integer arithmetic. It checks the leg sums, the monodromies around all four polygons, the cyclic slot orders and the residual graph words, the elementary edge/triangle subdivisions of closed three-complexes on link cycles of length 3 through 10 (54 bistellar moves), the free-pair projections in the simplex for every edge and every size from two to five vertices (20 cases), and trace identities on all 729 triples from the integer interval from −4 to 4.

Negative controls demand that the indicated call fail on a doubled slope, an omitted leg pair, an altered twist, a reversed sign, a wrong midpoint, an already present target, a mismatched link and a nonfree incidence. These checks would detect some transcription, sign, incidence or indexing errors. The program reads no TeX and tests an independent transcription, so manuscript comparison remains an author check. None of these computations is an assumption of the proof. The tests neither generate the entire complex nor establish universal identities, unrestricted subdivision or collapse comparison, lower bounds, or dimensions of skein groups.
