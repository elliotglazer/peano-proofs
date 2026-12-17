"""Exact source mutations and primality controls for TG-G25.
Run with python3 -I -B segment-controls.py. A temporary build appears
beside this file while the tests run. The original program is read-only.
"""
from hashlib import sha256
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory


def need(ok, why):
    if not ok:
        raise AssertionError(why)


def main():
    folder = Path(__file__).resolve().parent
    source = (folder / 'segments.cpp').read_bytes()
    need(sha256(source).hexdigest() ==
         '7284fc292112f9b3f20f32ad7cc1b0b3be4bbdafbbf1825969beb4235428addb',
         'different segmentation source')
    source = source.decode()
    cases = [
        ('int r = int(power(h % d, d-2, d));', 'int r = 1;', 'inverse'),
        ('int delta = j-b*W;', 'int delta = j-b*W+1;',
         'a position has no sum'),
        ('int v = test(1 + U(h)*j, h);',
         'int v = test(1 + U(h)*j, h); if (b == 1 && c == 0) v = 1;',
         'positive witness failed segmented sieve'),
        ('n == 132216273240065ULL', 'n == 132216273240067ULL', 'endpoint'),
    ]
    with TemporaryDirectory(dir=folder) as tmp:
        sample = Path(tmp) / 'sample.cpp'
        exe = Path(tmp) / 'sample'

        def try_text(text):
            sample.write_text(text)
            run(['c++', '-std=c++17', '-O3', str(sample), '-o', str(exe)],
                check=True)
            return run([str(exe)], capture_output=True, text=True)

        # Ensure the actual short test rejects an Euler pseudoprime.
        direct = source.replace('int main() try', 'int replay() try')
        direct += r'''
int main() {
    need(power(2,24570,49141) == 49140, "not a witness");
    need(49141%157 == 0 && test(49141,4) == -1, "divisor test");
    need(test(257,16) == 1, "prime lost");
}
'''
        p = try_text(direct)
        need(p.returncode == 0, p.stderr)
        print('Prime 257 retained, Euler pseudoprime 49141 rejected by divisor')
        for old, new, result in cases:
            need(source.count(old) == 1, 'mutation location')
            p = try_text(source.replace(old, new))
            need(p.returncode == 1 and p.stderr.strip() == 'Rejected: ' + result,
                 (result, p.returncode, p.stderr))
            print('Expected rejection:', result)


if __name__ == '__main__':
    main()
