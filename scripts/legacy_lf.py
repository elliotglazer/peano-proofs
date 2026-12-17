"""Reproduce the original POSIX text conventions for the old Python checks.

For use only by the fixed program list in protocol_a.py, on Windows. No
source, saved evidence or hashes are edited. Print LF, use LF by default
when creating text files, print native paths as POSIX paths in the old
path listing, and carry this convention into nested Python invocations.
"""
from pathlib import Path
import builtins
import runpy
import subprocess
import sys


def interpreter(cmd):
    if not isinstance(cmd, (list, tuple)) or cmd[0] != sys.executable:
        return cmd
    for i, token in enumerate(cmd[1:], 1):
        if token in ('-c', '-m', '-'):
            break
        if str(token).endswith('.py'):
            return [*cmd[:i], '-X', 'utf8', str(driver), *cmd[i:]]
    return cmd


def run(cmd, *args, **kw):
    job = original_run(interpreter(cmd), *args, **kw)
    # One negative control sends a program via stdin. Preserve the exact
    # input bytes, line numbers, errors and status. Its output is text.
    if cmd == [sys.executable, '-'] and isinstance(job.stdout, bytes):
        job.stdout = job.stdout.replace(b'\r\n', b'\n')
    return job


def print_paths(*args, **kw):
    original_print(*(p.as_posix() if isinstance(p, Path) else p for p in args), **kw)


def write_text(p, data, encoding=None, errors=None, newline=None):
    return original_write(p, data, encoding, errors, '\n' if newline is None else newline)


if __name__ == '__main__':
    driver = Path(__file__).resolve()
    del sys.argv[0]
    program = Path(sys.argv[0]).resolve()
    if not sys.flags.safe_path:
        sys.path[0] = str(program.parent)
    sys.stdout.reconfigure(newline='\n')
    sys.stderr.reconfigure(newline='\n')
    original_run = subprocess.run
    original_write = Path.write_text
    original_print = builtins.print
    subprocess.run = run
    Path.write_text = write_text
    if program.name == 'releases.py' and program.parent.parent.name == 'protocol-energy':
        builtins.print = print_paths
    runpy.run_path(str(program), run_name='__main__')
