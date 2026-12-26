"""One double-click page: python3 onefile.py SITE_DIR OUT.html   (everything inside the file, nothing fetched)"""
import base64, os, re, sys
site, out = sys.argv[1:3]
rd = lambda f: open(os.path.join(site, f), 'rb').read()
page = rd('index.html').decode()
js = rd('pyodide.js').decode().replace('</script', '<\\/script')
js, n = re.subn(r'async e=>await import\((/\*.*?\*/)?\s*e\)', 'async e=>await import(FILES[e.split("/").pop()]||e)', js)
assert n == 1, n
data = {f: (base64.b64encode(rd(f)).decode(), t) for f, t in (
    ('pyodide.asm.mjs', 'text/javascript'), ('pyodide.asm.wasm', 'application/wasm'), ('python_stdlib.zip', 'application/zip'),
    ('pyodide-lock.json', 'application/json'), ('bundle.zip', 'application/zip'))}
head = '<script>const FILES={};\n' + '\n'.join(
    'FILES["%s"]=URL.createObjectURL(new Blob([Uint8Array.from(atob("%s"),c=>c.charCodeAt(0))],{type:"%s"}));' % (f, b, t)
    for f, (b, t) in data.items()) + '''
const realFetch=fetch; window.fetch=(u,o)=>{const f=String(u.url||u).split('/').pop();return realFetch(FILES[f]||u,FILES[f]?{}:o)};
</script>
<script>''' + js + '</script>'
page = page.replace('<script src="pyodide.js"></script>', head)
open(out, 'w').write(page)
print(out, os.path.getsize(out) // 1024, 'KB')
