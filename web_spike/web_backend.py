"""The browser stand-in for raylib: the drawing calls the games make, written down as numbers for the page to draw.
Spike for WEB_PLAN.md. The game scripts, the engine and xtalk_py are used exactly as they are."""
import os, re, sys
from array import array

FLOAT = re.compile(r'[+-]?(?:\d+\.?\d*|\.\d+)(?:[eE][+-]?\d+)?')
IDENT = [1.0 if i % 5 == 0 else 0.0 for i in range(16)]


class Page:
    """one frame = a list of numbers: 1 clear r,g,b | 2 camera 10 numbers | 3 mesh id r,g,b + 16 | 4 line x,y,x,y,w,r,g,b,a"""
    def __init__(self):
        self.next = {'mesh': 0, 'tex': 0, 'rt': 0, 'cam': 0, 'shader': 0}
        self.cams, self.meshes, self.at, self.shaders = {}, {}, {}, {}
        self.new_meshes, self.out, self.done, self.unknown = [], [], None, set()

    def new(self, kind):
        self.next[kind] += 1
        return str(self.next[kind])


P = Page()


def num(x):
    if type(x) is float:
        return x
    try:
        return float(str(x) or 0)
    except ValueError:
        return 0.0


def camera(a):
    v = [num(x) for x in a]
    return v + [0.0] * (11 - len(v))


def camera_create(*a):
    h = P.new('cam')
    P.cams[h] = camera(a)
    return h


def camera_set(h, *a):
    P.cams[str(h)] = camera(a)
    return ''


def mesh_from_text(verts, tex='', index='', *_):
    v = [float(m.group()) for m in FLOAT.finditer(str(verts))]
    ix = [int(float(m.group())) for m in FLOAT.finditer(str(index))] or list(range(len(v) // 3))
    edges, seen = [], set()
    for t in range(0, len(ix) - 2, 3):               # raylib's wires: the three sides of each triangle, each once
        for a, b in ((ix[t], ix[t + 1]), (ix[t + 1], ix[t + 2]), (ix[t + 2], ix[t])):
            pa, pb = tuple(v[3 * a:3 * a + 3]), tuple(v[3 * b:3 * b + 3])
            k = (pa, pb) if pa < pb else (pb, pa)
            if pa != pb and k not in seen:
                seen.add(k)
                edges.extend(pa + pb)
    h = P.new('mesh')
    P.meshes[h] = edges
    return h


def model_from_mesh(h, *_):
    P.at[str(h)] = IDENT
    P.new_meshes.append((int(h), P.meshes[str(h)]))
    return str(h)


def model_transform(h, *m):
    P.at[str(h)] = [num(x) for x in m]
    return ''


def draw_model(h, *a):
    c = [num(x) for x in a[10:14]] if len(a) >= 14 else [255.0] * 4
    P.out.append(3.0); P.out.append(num(h)); P.out.extend(c[:3]); P.out.extend(P.at.get(str(h), IDENT))
    return ''


def draw_line(*a):
    P.out.append(4.0); P.out.extend([num(x) for x in a[:9]])
    return ''


def clear(r, g, b, *_):
    P.out = [1.0, num(r), num(g), num(b)]            # a clear starts the picture
    return ''


def begin3d(h, *_):
    P.out.append(2.0); P.out.extend(P.cams[str(h)][:10])
    return ''


def frame_done(*_):
    P.done = P.out
    return ''


def nothing(*_):
    return ''


def load_shader(*_):                                 # the glow: handles only, as LIB_WEB/src/draw.ts gives them; nothing is drawn
    h = P.new('shader')
    P.shaders[h] = []
    return h


def unload_shader(h, *_):
    P.shaders.pop(str(h), None)
    return ''


def shader_location(h, name, *_):
    names = P.shaders.get(str(h))
    if names is None:
        return -1
    names.append(str(name))
    return len(names) - 1


CALLS = {
    'version': lambda *a: 'xt3d web spike', 'settracelogfile': lambda *a: 'true', 'settraceloglevel': nothing,
    'inithidden': nothing, 'iswindowready': lambda *a: 'true', 'settexturefilter': nothing, 'setbackfaceculling': nothing,
    'loadrendertexture': lambda *a: P.new('rt'), 'rendertexturegettexture': lambda *a: P.new('tex'),
    'unloadrendertexture': nothing, 'unloadtexture': nothing, 'unloadmodel': nothing,
    'cameracreate': camera_create, 'cameraset': camera_set,
    'begintexturemode': nothing, 'endtexturemode': nothing, 'clearbackground': clear, 'beginmode3d': begin3d, 'endmode3d': nothing,
    'meshfromtext': mesh_from_text, 'loadmodelfrommesh': model_from_mesh, 'modelsettransform': model_transform,
    'drawmodelwiresex': draw_model, 'drawlineex': draw_line, 'drawtexturepro': nothing, 'rendertextureimagedata': frame_done,
    'loadshader': load_shader, 'unloadshader': unload_shader, 'getshaderlocation': shader_location,
    'setshadervaluefloats': nothing, 'setshadervalueint': nothing, 'setshadervaluetexture': nothing,
    'beginshadermode': nothing, 'endshadermode': nothing, 'beginblendmode': nothing, 'endblendmode': nothing,
}


def install():
    from xtalk import interp
    interp.EXTERNALS.update({'xt3d_' + k: f for k, f in CALLS.items()})


class Game:
    def __init__(self, name, root):
        sys.path.insert(0, root)
        install()
        from xtalk.session import Session
        self.s = Session(name, window=False)
        self.rt = self.s.rt

    def tick(self, ms):
        self.rt.tick(ms)
        d, P.done = P.done, None
        return array('f', d).tobytes() if d else b''

    def meshes(self):
        m, P.new_meshes = P.new_meshes, []
        return m

    def key(self, code, down):
        code, t = int(code), self.rt.held_codes          # the keysDown (a window fills it; here the page does)
        if down and code not in t:
            self.rt.held_codes = list(t) + [code]
            if not self.rt.press_code(code) and 32 <= code < 127:
                self.rt.key(chr(code))
        elif not down:
            self.rt.held_codes = [k for k in t if k != code]

    def mouse(self, kind, x, y):
        self.rt.mouse_move(int(x), int(y))
        if kind == 1:
            self.rt.buttons_down = {'1'}
            self.on = self.rt.mouse_down(int(x), int(y))
        elif kind == 2:
            self.rt.buttons_down = set()
            self.rt.mouse_up(int(x), int(y), down_on=getattr(self, 'on', None))

    def errors(self):
        return self.s.step('errors')[1]
