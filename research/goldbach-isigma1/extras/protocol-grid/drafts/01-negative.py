#!/usr/bin/env python3
"""Arithmetic mutation controls for the fifth-draft comparison."""
import contextlib, hashlib, io, pathlib
root=pathlib.Path(__file__).resolve().parent
raw=(root/'numerical.py').read_bytes()
if hashlib.sha256(raw).hexdigest()!='72e3fbfbc59b510c485dfca594b8c4c5f4362b1e98db24b8e16fdb8422c82d33':
    raise ValueError('unexpected arithmetic source')
src=raw.decode()
def run(s):
    out=io.StringIO()
    with contextlib.redirect_stdout(out):
        exec(compile(s,'numerical.py','exec'),{})
    return out.getvalue()
if run(src)!=(root/'numerical.txt').read_text():
    raise ValueError('baseline output')
for name,old,new,msg in [
    ('gamma constant',"c=F('.595')","c=F('.594')",'gamma maximum'),
    ('parity endpoint',"2*pl/(u+1)","2*pl*F('.65')/(u+1)",'psi'),
    ('mid active bound','12.26 1.128','12.26 1.127','minor'),
    ('last allowance','.0041 .0095 .00172','.0041 .0095 .001719','secondary allowance'),
    ('small gain','.003 10.33','.003 10.34','harmonic credits'),
    ('large active bound','10.6 1.057','10.6 1.056','minor'),
    ('minimal count','100\n    below','97\n    below','ordered count'),
    ('prime tail','8)>F(\'.663\')','9)>F(\'.663\')','singular loss')]:
    if src.count(old)!=1:
        raise ValueError((name,'edit count'))
    try:
        run(src.replace(old,new))
    except ArithmeticError as e:
        reason=e.args[0]
        if isinstance(reason,tuple): reason=reason[0]
        if reason!=msg: raise
        print('rejected',name,'at',reason)
    else:
        raise ValueError((name,'unexpected acceptance'))

