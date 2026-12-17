"""Replay arithmetic, omitting timing loops. The programs here are probes."""
from pathlib import Path
from runpy import run_path

folder=Path(__file__).resolve().parents[1]/'drafts'
for file,kinds in [('batch',['pow','bound','tight','noisy']),('ferm',['power','combo'])]:
    context=run_path(str(folder/(file+'.py')))
    for kind in kinds:
        context['cover'](kind,True)
