"""Redraw every figure: run each notebook in notebooks/ from top to bottom, in place (the figures go to figures/).

Usage: python make_figures.py            (all notebooks)
       python make_figures.py 1 5        (only notebooks 1 and 5)
Needs Jupyter (nbconvert) and a LaTeX installation; see README.md.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

if __name__ == '__main__':
    pick = sys.argv[1:]
    for nb in sorted((ROOT / 'notebooks').glob('*.ipynb')):
        if pick and nb.name.split('_')[0] not in pick:
            continue
        print(f'running {nb.name} ...', flush=True)
        subprocess.run([sys.executable, '-m', 'jupyter', 'nbconvert', '--to', 'notebook', '--execute', '--inplace',
                        '--ExecutePreprocessor.timeout=1800', str(nb)], check=True, cwd=ROOT / 'notebooks')
    print('done: the figures are in figures/')
