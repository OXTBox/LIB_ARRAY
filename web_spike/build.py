"""Packs the page: python3 build.py PROJECTS XTALK_PY PYODIDE_DIR OUT_DIR   (PROJECTS holds LIB_GAMES, LIB_SCREENS ...)
Text files only, unchanged; the page unpacks them in the browser's memory in the same folder layout."""
import os, shutil, sys, zipfile
projects, xt, pyo, out = sys.argv[1:5]
here = os.path.dirname(os.path.abspath(__file__))
os.makedirs(out, exist_ok=True)
SMALL = ('.livecodescript', '.txt', '.cellmap', '.tsv', '.json')
LIBS = ('LIB_GAMES', 'LIB_SCREENS', 'LIB_AUDIO', 'LIB_CONFIG', 'LIB_INPUT', 'LIB_BIT', 'LIB_MAP', 'LIB_MOCAP', 'LIB_EDITOR',
        'LIB_THEME', 'LIB_MENU', 'LIB_ig3d', 'LIB_DATA')
with zipfile.ZipFile(os.path.join(out, 'bundle.zip'), 'w', zipfile.ZIP_DEFLATED) as z:
    def tree(src, dst, keep):
        for d, ds, fs in os.walk(src):
            ds[:] = [x for x in ds if x not in ('.git', '__pycache__', 'run_files', '.venv', 'tests', 'corpus')]
            for f in fs:
                p = os.path.join(d, f)
                if keep(f) and os.path.getsize(p) < 2_000_000:
                    z.write(p, os.path.join(dst, os.path.relpath(p, src)))
    tree(os.path.join(xt, 'xtalk'), 'xtalk_py/xtalk', lambda f: f.endswith(('.py', '.json')))
    z.write(os.path.join(xt, 'data/oxt_stacks.txt'), 'xtalk_py/data/oxt_stacks.txt')
    for lib in LIBS:
        if os.path.isdir(os.path.join(projects, lib)):
            tree(os.path.join(projects, lib), 'projects/' + lib, lambda f: f.endswith(SMALL))
    b = 'xt3D_Raylib_Livecode_Bridge/testbench'
    for f in ('vibe_engine_xt3d.livecodescript', 'xt3d_testBench_lib_mcp.livecodescript'):
        z.write(os.path.join(projects, b, f), 'projects/%s/%s' % (b, f))
    z.write(os.path.join(here, 'web_backend.py'), 'web_backend.py')
for f in ('pyodide.js', 'pyodide.asm.mjs', 'pyodide.asm.wasm', 'python_stdlib.zip', 'pyodide-lock.json', 'pyodide.mjs'):
    shutil.copy(os.path.join(pyo, f), out)
g = os.path.join(projects, 'LIB_GAMES/Vibecode3D_Games')
names = sorted(f[16:-15] for f in os.listdir(g) if f.startswith('Vibecode3D_Play_') and f.endswith('.livecodescript'))
page = open(os.path.join(here, 'index.html')).read().replace('/*GAMES*/', ','.join('"%s"' % n for n in names))
open(os.path.join(out, 'index.html'), 'w').write(page)
print('built', {f: os.path.getsize(os.path.join(out, f)) // 1024 for f in sorted(os.listdir(out))}, 'KB')
