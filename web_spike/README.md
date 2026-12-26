# web_spike: the games in a web page (a test, not a product)

Shows that Vibecode3D game scripts play in a browser, unchanged, with no LiveCode and no raylib.
Results and what they mean: `../WEB_PLAN.md`.

How it works: `xtalk_py` runs inside the page (Pyodide is Python for browsers). `web_backend.py` answers the 22 drawing calls
the games make and writes each picture down as a list of numbers. `index.html` draws those lines.

Build it (needs the OXTBox projects side by side in one folder, and Node for one download):

    npm install --ignore-scripts pyodide@314.0.8
    python3 build.py ~/projects ~/projects/xtalk_py node_modules/pyodide site
    python3 onefile.py site Vibecode3D_Web_Spike.html

Then open `Vibecode3D_Web_Spike.html` by double-clicking it (about 20 MB, needs no network).

Not in it: sound, effects (glow, shadow), text fields such as the game notes, pause menus, mouse-look capture, saving.

The built page contains the xTalk scripts (GPL-3.0) and Pyodide (MPL-2.0). The files in this folder are MIT.
