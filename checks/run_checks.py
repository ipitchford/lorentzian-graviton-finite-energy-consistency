"""Replay every check in ordinary and optimized isolated Python.

Author: Anonymous. MIT. Writes logs only to a new --out directory.
"""
import argparse
import ast
from pathlib import Path
import os
import platform
import subprocess
import sys
import time
import json

from check_support import require


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', required=True, type=Path)
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    args.out.mkdir(parents=True, exist_ok=False)
    programs = ['check_alr.py', 'check_model.py', 'check_kernel.py',
                'check_consequences.py', 'reviewer_check.py',
                'check_cut_mass.py', 'certify_band.py']
    for path in root.glob('*.py'):
        require(not any(isinstance(n, ast.Assert) for n in ast.walk(ast.parse(path.read_text()))),
                f'optimization-removable assert in {path.name}')
    env = os.environ.copy()
    for name in ['OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS',
                 'VECLIB_MAXIMUM_THREADS', 'NUMEXPR_NUM_THREADS']:
        env[name] = '1'
    bootstrap = ('import sys,runpy; '
                 'sys.path.insert(0,sys.argv.pop(1)); '
                 'p=sys.argv.pop(1); sys.argv[0]=p; '
                 'runpy.run_path(p,run_name="__main__")')
    records = []
    for optimized in [False, True]:
        mode = 'optimized' if optimized else 'ordinary'
        for program, negative in [(p, False) for p in programs]+[('certify_band.py', True)]:
            cmd = [sys.executable, '-I', '-B']+(['-O'] if optimized else [])
            cmd += ['-c', bootstrap, str(root), str(root/program)]
            if negative:
                cmd += ['--negative-control']
            start = time.monotonic()
            result = subprocess.run(cmd, env=env, text=True, capture_output=True, timeout=60)
            elapsed = time.monotonic()-start
            name = f'{mode}-{Path(program).stem}'+('-negative' if negative else '')
            (args.out/(name+'.txt')).write_text(result.stdout+result.stderr)
            passed = ((result.returncode != 0 and
                       'band exceeds specified pole capacity' in result.stderr)
                      if negative else result.returncode == 0)
            records.append(dict(check=program, mode=mode, negative_control=negative,
                                exit_code=result.returncode, expected_outcome_met=passed,
                                elapsed_seconds=elapsed))
            print(name, 'EXPECTED OUTCOME' if passed else 'FAIL', flush=True)
    report = dict(python=sys.version, platform=platform.platform(),
                  numerical_dependencies={}, checks=records)
    for package in ['numpy', 'scipy', 'sympy', 'mpmath']:
        report['numerical_dependencies'][package] = __import__(package).__version__
    (args.out/'summary.json').write_text(json.dumps(report, indent=2)+'\n')
    require(all(r['expected_outcome_met'] for r in records), 'one or more replay outcomes failed')


if __name__ == '__main__':
    main()
