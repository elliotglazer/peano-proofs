"""Compile fixed recursive programs into the linked numerical theory."""
import json
from argparse import ArgumentParser
from cardinality import *
from bounded_count import schemas

parent=Path(__file__).resolve().parent
library=parent/"programs.json"

def read_programs(source):
    spec=json.loads(source.read_text(encoding="utf-8"))
    if not isinstance(spec,list): raise ValueError("expected a list of function specifications")
    return load_programs(spec)

def construct():
    programs=read_programs(library)
    assert programs[-3:]==(zeroCount,tick,howMany)
    extend(numerical_data,lambda:compile_programs(programs),counting)
    schemas()
    return b

def compile_library(source,destination):
    """Compile a custom list in isolation. The output directory must be new."""
    programs=read_programs(source)
    extend(numerical_data,lambda:compile_programs(programs))
    spec,proof=b.header(),b.binary()
    destination.mkdir(parents=True,exist_ok=False)
    (destination/"trace.mm0").write_bytes(spec)
    (destination/"trace.mmb").write_bytes(proof)
    (destination/"programs.json").write_bytes(source.read_bytes())
    print(len(programs),"programs",len(b.proofs),"theorems")
    print("Check trace.mmb against trace.mm0 with an independent MM0 verifier.")

if __name__=="__main__":
    p=ArgumentParser()
    p.add_argument("--programs",type=Path)
    p.add_argument("--out",type=Path)
    args=p.parse_args()
    if args.programs is None and args.out is None:
        construct()
        write("data")
    elif args.programs is None or args.out is None:
        p.error("supply both --programs and --out to compile a custom library")
    else:
        compile_library(args.programs,args.out)
