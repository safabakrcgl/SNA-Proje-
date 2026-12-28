"""Runs the code cells of the given notebooks in order, each in a clean namespace.

Usage (from notebooks/):  python ../src/run_notebooks.py 03_precision_recall.ipynb 04_error_classes.ipynb
The notebook files are not changed, so they stay free of outputs for Git.
"""
import json
import sys
import time

import matplotlib
matplotlib.use('Agg')

for name in sys.argv[1:]:
    t = time.time()
    ns = {'__name__': '__main__', 'display': lambda *a, **k: None}
    for cell in json.load(open(name, encoding='utf-8'))['cells']:
        if cell['cell_type'] == 'code':
            src = '\n'.join(l for l in ''.join(cell['source']).split('\n') if not l.lstrip().startswith('%'))
            exec(compile(src, name, 'exec'), ns)
    print('OK', name, round(time.time() - t), 's', flush=True)
