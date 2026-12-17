"""Check the 33 specified earlier releases against their own evidence.

Run in a complete checkout. --replay additionally runs each fixed historical
driver on the original files in a separate temporary directory. No command
in an evidence file is used to select what to execute.
"""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path, PurePosixPath
from tempfile import TemporaryDirectory
import argparse
import json
import re
import subprocess
import sys
import tarfile

TABLE = Path(__file__).resolve().with_name('tags.txt')
TAG_HASH = '5794037d4683681a31d61ed88cb7abb1b1b2306bd275146e0dd73c23b217a6ed'

def checked(test, text):
    if not test:
        raise ValueError(text)

def digest(x):
    return sha256(x).hexdigest()

def get_names():
    tags = TABLE.read_bytes()
    checked(digest(tags)==TAG_HASH,'unexpected history')
    pairs = [x.split() for x in tags.decode('ascii').splitlines()]
    checked(len(pairs)==33 and len({v for v,_ in pairs})==33,'tag count')
    return pairs

def verify(pair, args):
    version, commit = pair
    def read(*argv):
        return subprocess.check_output(['git', *argv], cwd=args.repo)
    checked(read('rev-parse','refs/tags/'+version+'^{commit}').decode().strip()==commit,version)
    record = 'verification/evidence/'+version+'.json'
    with TemporaryDirectory() as d:
        root = Path(d)
        proc = subprocess.Popen(['git','archive','--format=tar',commit],stdout=subprocess.PIPE,cwd=args.repo)
        with tarfile.open(fileobj=proc.stdout,mode='r|') as tf:
            for member in tf:
                if member.isdir():
                    continue
                parts = PurePosixPath(member.name)
                checked(member.isfile() and not parts.is_absolute() and '..' not in parts.parts,'path')
                saved = root / parts
                saved.parent.mkdir(parents=True,exist_ok=True)
                with saved.open('xb') as f:
                    f.write(tf.extractfile(member).read())
        checked(proc.wait()==0,version)
        raw = (root/record).read_bytes()
        checked((args.repo/record).read_bytes()==raw,'modified evidence '+version)
        data = json.loads(raw)
        checked(data['version']==version,'release')
        files = data['files']
        actual = {f.relative_to(root).as_posix():digest(f.read_bytes())
                  for f in root.rglob('*') if f.is_file()}
        checked(all(actual.get(k)==v for k,v in files.items()),'snapshot '+version)
        rows = data['computations']
        for row in rows:
            checked(row['exit']==0 and digest(row['output'].encode())==row['output_sha256'],'receipt')
        releases = set(f for f in actual if f.startswith('releases/') and f.endswith(('.pdf','.tex')))
        checked(releases <= files.keys(),'article coverage')
        extras = sorted(set(actual)-files.keys()-{record})
        out = dict(tag=version,commit=commit,record=digest(raw),inputs=len(files),
                   articles=len([f for f in releases if f.endswith('.tex')]),
                   computations=len(rows),unlisted=extras)
        if args.replay:
            argv = [sys.executable,'-B','-E','-X','utf8','scripts/protocol_a.py']
            replay = subprocess.run(argv,cwd=root,capture_output=True)
            report = replay.stdout+replay.stderr
            out.update(status=replay.returncode,output=digest(report))
            if args.logs:
                (args.logs/(version+'.txt')).write_bytes(report)
            if replay.returncode:
                print(version,'failed',repr(report[-360:]),file=sys.stderr,flush=True)
        print(version,'checked',len(files),len(rows),file=sys.stderr,flush=True)
        return out

def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--repo',type=Path,default=Path.cwd())
    cli.add_argument('--replay',action='store_true')
    cli.add_argument('--logs',type=Path)
    cli.add_argument('--jobs',type=int,default=1)
    args=cli.parse_args()
    args.repo=args.repo.resolve()
    checked(sys.version_info>=(3,11) and __debug__,'CPython 3.11+ with assertions required')
    if args.logs:
        args.logs.mkdir(parents=True,exist_ok=True)
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        rows=list(pool.map(lambda v:verify(v,args),get_names()))
    print(json.dumps(rows,indent=2))
    if any(row.get('status') for row in rows):
        sys.exit(1)

if __name__=='__main__':
    main()
