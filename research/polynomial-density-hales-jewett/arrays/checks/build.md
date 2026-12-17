# Reproduction

17 December 2026. The proofs have no essential numerical step. Tectonic 0.17.0 was used to check the four TeX drivers and their references. The files in this directory named with a driver followed by -build.txt are the latest build output. The archive includes the corresponding PDFs. These checks concern document assembly.

From this directory's parent use the following commands with a local Tectonic bundle. If the bundle is absent, omit the cached-only option to allow the program to obtain TeX packages in an environment with access.

    tectonic -C --keep-logs flat.tex
    tectonic -C --keep-logs saturation.tex
    tectonic -C --keep-logs weyl.tex
    tectonic -C --keep-logs bernoulli.tex

The source enumeration and allocation of math fonts can differ across distributions. Rendered PDFs are identified by the manifest at the time of the check. No bit-identical PDF recreation is a premise of a proof.

An optional PDF navigation aid used Python 3.9.6 and Poppler pdftotext 26.11.0. With the versioned HJ-H PDF in a directory named source as hexagon.pdf, run the following in the same working directory.

    python3 extract.py

The extraction, local source PDFs, TeX logs and intermediate cache files are not selected for inclusion. The cited PDF version and digest identify the original text. Arithmetic in the mathematical arguments is by the proofs. The artifact enumeration below uses the Python standard library. Run from the directory containing the manifest.

    python3 - <<'PY'
    from hashlib import sha256
    from pathlib import Path
    for row in Path('SHA256SUMS').read_text().splitlines():
        digest, path = row.split('  ', 1)
        assert sha256(Path(path).read_bytes()).hexdigest() == digest, path
    print('All recorded digests match')
    PY
