"""Kit das cidades: paredes, vaos, telhados e enfeites para montar casas por andar.
Desenho em unidades de 2 studs (K). Medidas comuns: planta A 8x8, planta B 12x8, terreo 6 de altura, andar 5; o telhado apoia em z = 0.
Peca repetida vira Molde: todas as copias usam o mesmo pedaco da textura, que por isso fica ate 3 vezes mais nitida."""
from kit import *
import numpy as np, sys
import forja.textura as TX
from forja.nucleo import C as FC
K, HT, HA = 2.0, 6.0, 5.0
PL_A, PL_B = (8, 8), (12, 8)

# ------------------------------------------------ textura compartilhada entre copias
_abrir = TX.abrir_uv
def _le(me, n, t=np.float32, d=0): 
    a = np.full(len(me.polygons), d, t)
    if n in me.attributes: me.attributes[n].data.foreach_get("value", a)
    return a
def _abrir_partilhado(obj, margem, px=1024):
    me = obj.data; rep, rf, corta = _le(me, "f_rep", np.int32), _le(me, "f_rfi", np.int32), _le(me, "f_corta")
    if corta.any() and "f_peso" in me.attributes: me.attributes["f_peso"].data.foreach_set("value", np.round(_le(me, "f_peso", d=1) * (1 - corta), 3))
    dono, clone = {}, {}
    for i, (a, b) in enumerate(zip(rep.tolist(), rf.tolist())):
        if a: m = dono.setdefault((a, b), i); 
        if a and m != i: clone[i] = m
    if not clone: return _abrir(obj, margem, px)
    bm = bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table(); l = bm.faces.layers.int.new("f_oid")
    for i, f in enumerate(bm.faces): f[l] = i
    bmesh.ops.delete(bm, geom=[bm.faces[i] for i in clone], context="FACES"); t = bpy.data.meshes.new("uvtmp"); bm.to_mesh(t); bm.free(); o = bpy.data.objects.new("uvtmp", t); FC.cena.collection.objects.link(o); n = _abrir(o, margem, px)
    uv = np.empty(len(t.loops) * 2, np.float32); t.uv_layers["UVMap"].data.foreach_get("uv", uv); uv = uv.reshape(-1, 2); oid = _le(t, "f_oid", np.int32)
    uvs = me.uv_layers
    for x in [u.name for u in uvs if u.name not in ("f_orig", "UVMap")]: uvs.remove(uvs[x])
    if "UVMap" not in uvs: uvs.new(name="UVMap", do_init=False)
    uvs.active = uvs["UVMap"]; uvs["UVMap"].active_render = True
    U = np.zeros((len(me.loops), 2), np.float32); ini = np.empty(len(me.polygons), np.int32); tot = ini.copy(); me.polygons.foreach_get("loop_start", ini); me.polygons.foreach_get("loop_total", tot)
    for p, i in zip(t.polygons, oid.tolist()): U[ini[i]:ini[i] + tot[i]] = uv[p.loop_start:p.loop_start + p.loop_total]
    for i, m in clone.items():
        if tot[i] == tot[m]: U[ini[i]:ini[i] + tot[i]] = U[ini[m]:ini[m] + tot[m]]
    uvs["UVMap"].data.foreach_set("uv", U.ravel()); bpy.data.objects.remove(o); bpy.data.meshes.remove(t); print(f"[forja] textura: {len(clone)} de {len(me.polygons)} faces reaproveitam desenho"); return n
TX.abrir_uv = _abrir_partilhado

# a sombra pintada tem alcance fixo (3 studs) e o escurecido do chao tambem (3 studs): sem isto ela cresce com a familia toda enfileirada
import forja.pintura as PI
_mont = PI.montar_material
def _mont_fixo(ch, t, E, s): return _mont(ch, t, E, (30.0, 6.5))
for _m in list(sys.modules.values()):
    if getattr(_m, "__name__", "").startswith("forja") and getattr(_m, "montar_material", None) is _mont: _m.montar_material = _mont_fixo

def _atr(me, n, v, t="INT"):
    a = me.attributes.get(n) or me.attributes.new(n, t, "FACE"); a.data.foreach_set("value", v)

class Molde:
    """Molde(faz): faz() cria as pecas na origem, de frente para -Y. poe() espalha copias que dividem a mesma textura."""
    n = 0
    def __init__(s, faz):
        antes = {o.name for o in pecas()}; faz(); s.p = [o for o in pecas() if o.name not in antes]
        for o in s.p: Molde.n += 1; q = len(o.data.polygons); _atr(o.data, "f_rep", np.full(q, Molde.n, np.int32)); _atr(o.data, "f_rfi", np.arange(q, dtype=np.int32)); FC.colecao.objects.unlink(o)
    def poe(s, v, pos=(0, 0, 0), rot=(0, 0, 0), esc=1.0):
        r = []
        for o in s.p: n = o.copy(); n.data = o.data.copy(); n.name = v + o.name; FC.colecao.objects.link(n); r.append(n)
        mover(r, rot=rot, esc=esc); mover(r, pos=pos); return r
    def em(s, v, lado, x, z, y=0, esc=1.0, gira=0):
        """Na parede: lado = Lado; x = posicao ao longo; z = altura; gira = graus no plano da parede."""
        r = s.poe(v, esc=esc, rot=(0, gira, 0)); mover(r, rot=(0, 0, lado.a), pos=lado.p(x, z, y)); return r

class Lado:
    """Uma parede: a = angulo (0 frente, 90 direita, 180 tras, 270 esquerda), off = distancia do centro, L = comprimento."""
    def __init__(s, a, off, L, c=(0, 0)): s.a, s.off, s.L, r = a, off, L, math.radians(a); s.u = Vector((math.cos(r), math.sin(r), 0)); s.n = Vector((math.sin(r), -math.cos(r), 0)); s.c = Vector((c[0], c[1], 0))
    def p(s, x, z, y=0): return s.c + s.u * x + s.n * (s.off + y) + Vector((0, 0, z))
def lados(W, D, c=(0, 0)): return {"f": Lado(0, D / 2, W, c), "d": Lado(90, W / 2, D, c), "t": Lado(180, D / 2, W, c), "e": Lado(270, W / 2, D, c)}
Z = Vector((0, 0, 1))

class _sem_virar:
    def __enter__(s): import forja.nucleo as N; s.N, s.g = N, N.virar_para_fora; N.virar_para_fora = lambda *_a, **_k: None
    def __exit__(s, *a): s.N.virar_para_fora = s.g

class Blocos:
    """Muitos blocos chanfrados numa peca so, 10 triangulos cada (sem fundo): pedras, tabuas, vigas, tijolos. Cada um com tom e veio proprios."""
    def __init__(s, nome, tinta, bis=.07, irr=.03, peso=1.0, tom=1.0): s.n, s.t, s.b, s.i, s.w, s.k, s.R = nome, tinta, bis, irr, peso, tom, rnd(nome); s.V, s.F, s.U, s.T, s.A = [], [], [], [], []
    def poe(s, c, u, v, n, w, h, p, bis=None, irr=None, tom=None, tras=0.0):
        """c = meio da base na parede; u, v = eixos da largura e da altura; n = para fora; p = quanto salta."""
        R, b, i = s.R, min(s.b if bis is None else bis, w * .3, h * .3), s.i if irr is None else irr; c, u, v, n = Vector(c), Vector(u), Vector(v), Vector(n); u = u if u.cross(v).dot(n) > 0 else -u; q = len(s.V); o = R.uniform(0, 40); deitado = w >= h; t = R.uniform(-1, 1) * s.k if tom is None else tom; J = [(R.uniform(-i, i), R.uniform(-i, i)) for _ in range(4)]
        for k, (m, y) in enumerate(((0, -tras), (b, p))):
            for (a, e), (ja, je) in zip(((-1, -1), (1, -1), (1, 1), (-1, 1)), J):
                x, zz = a * (w / 2 - m) + ja, e * (h / 2 - m) + je; yy = y + (R.uniform(-i, i) * .5 if k else 0); s.V.append(c + u * x + v * zz + n * yy); s.U.append(((x, yy, zz) if deitado else (zz, yy, x))); s.U[-1] = (s.U[-1][0] + o, s.U[-1][1] + o * .37, s.U[-1][2] + o * .71); s.A.append(e * .5 + .5)
        s.F += [((q + 4, q + 5, q + 6, q + 7), 0)] + [((q + k, q + (k + 1) % 4, q + 4 + (k + 1) % 4, q + 4 + k), 1) for k in range(4)]; s.T += [(t, o)] * 5
    def em(s, L, x, z, w, h, p, y=0, gira=0, **k):
        """Na parede L, centrado em (x, z); gira em graus no plano da parede."""
        g = math.radians(gira); s.poe(L.p(x, z, y), L.u * math.cos(g) + Z * math.sin(g), Z * math.cos(g) - L.u * math.sin(g), L.n, w, h, p, **k)
    def viga(s, L, a, b, larg, p, y=0, **k):
        """Viga na parede, do ponto a = (x, z) ao ponto b."""
        dx, dz = b[0] - a[0], b[1] - a[1]; s.em(L, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, math.hypot(dx, dz), larg, p, y, math.degrees(math.atan2(dz, dx)), **k)
    def fiada(s, L, z, h, p, larg=(1.1, 2.0), x0=None, x1=None, fuga=.05, pula=(), y=0, falha=0.0):
        """Uma fileira de pedras ou tijolos; pula = trechos (de, ate) que ficam livres."""
        x, x1 = -L.L / 2 if x0 is None else x0, L.L / 2 if x1 is None else x1
        while x < x1 - .05:
            w = s.R.uniform(*larg); w = x1 - x if x1 - x - w < larg[0] * .6 else w; a, b = x, x + w; x = b
            for d, e in pula:
                if a < e and b > d: a, b = (a, d) if d - a > b - e else (e, b)
            if b - a > .25 and s.R.random() >= falha: s.em(L, (a + b) / 2, z + h / 2, b - a - fuga, h - fuga, p * s.R.uniform(.85, 1.25), y)
    def fim(s, grupo=None):
        if not s.F: return None
        bm = bmesh.new(); V = [bm.verts.new(v) for v in s.V]; B = {}
        for f, e in s.F:
            q = bm.faces.new([V[i] for i in f])
            if e: B[q] = .55
        bm.faces.index_update()
        with _sem_virar(): o = fechar(bm, s.n, tinta=s.t, bordas=B, peso_uv=s.w, grupo=grupo, angulo=20); me = o.data
        if len(me.vertices) == len(s.V): me.attributes["f_uvw"].data.foreach_set("vector", np.array(s.U, np.float32).ravel()); me.attributes["f_alt"].data.foreach_set("value", np.array(s.A, np.float32))
        if len(me.polygons) == len(s.F): _atr(me, "f_var", np.array([t for t, _ in s.T], np.float32), "FLOAT"); _atr(me, "f_sem", np.array([o for _, o in s.T], np.float32), "FLOAT")
        return o

# ------------------------------------------------ corpo e vaos
def corpo(nome, W, D, z0, h, tinta, peso=.55, afinar=(1, 1), c=(0, 0), tampa=.95):
    """Volume da parede. Topo e fundo quase nao gastam textura."""
    o = caixa(nome, (W, D, h), pos=(c[0], c[1], z0), bisel=0, afinar=afinar, tinta=tinta); o["f_peso_uv"] = peso; N = np.empty(len(o.data.polygons) * 3, np.float32); o.data.polygons.foreach_get("normal", N); _atr(o.data, "f_corta", np.where(np.abs(N[2::3]) > .8, tampa, 0).astype(np.float32), "FLOAT"); return o

def vao(w, h, tipo="reta", n=8, sobe=None):
    """Contorno (x, z) de porta ou janela, com a base em z = 0, da direita para a esquerda."""
    r = w / 2
    if tipo == "reta": return [(r, 0), (r, h), (-r, h), (-r, 0)]
    if tipo == "redonda": return [(math.cos(a) * r, h / 2 + math.sin(a) * h / 2) for a in (-math.pi / 2 + math.tau * (i + .5) / (2 * n) for i in range(2 * n))]
    if tipo == "ogiva": zs = h - .866 * w; d = [(-r + w * math.cos(a), zs + w * math.sin(a)) for a in (math.pi / 3 * i / (n // 2) for i in range(n // 2 + 1))]; return [(r, 0)] + d + [(-x, z) for x, z in d[-2::-1]] + [(-r, 0)]
    s = r if sobe is None else sobe; return [(r, 0)] + [(r * math.cos(a), h - s + s * math.sin(a)) for a in (math.pi * i / n for i in range(n + 1))] + [(-r, 0)]

def _fora(C, g, fecha):
    r, n = [], len(C)
    for i, p in enumerate(C):
        a, b = C[i - 1] if (i or fecha) else p, C[(i + 1) % n] if (i < n - 1 or fecha) else p; d1, d2 = Vector((p[0] - a[0], p[1] - a[1])), Vector((b[0] - p[0], b[1] - p[1])); d1, d2 = (d1 if d1.length > 1e-6 else d2).normalized(), (d2 if d2.length > 1e-6 else d1).normalized(); m = Vector((d1.y + d2.y, -d1.x - d2.x)); m = m.normalized() if m.length > 1e-6 else Vector((d1.y, -d1.x)); k = 1 / max(.5, m.dot(Vector((d1.y, -d1.x)))); r.append((p[0] + m.x * g * k, p[1] + m.y * g * k))
    return r

def marco(nome, C, g, p, tinta, fecha=True, dentro=.06, chanfro=.05, grupo=None):
    """Moldura que acompanha o contorno: frente, lado de fora e lado de dentro."""
    E = _fora(C, g, fecha); E1, C1 = _fora(C, g - chanfro, fecha), _fora(C, chanfro, fecha); bm = bmesh.new(); n = len(C); A = [[bm.verts.new((x, y, z)) for x, z in Q] for Q, y in ((E, dentro), (E1, -p), (C1, -p), (C, dentro))]; B = {}; L = [0]
    for i in range(1, n + 1): L.append(L[-1] + math.hypot(C[i % n][0] - C[i - 1][0], C[i % n][1] - C[i - 1][1]))
    for i in range(n if fecha else n - 1):
        j = (i + 1) % n
        for k in range(3): f = bm.faces.new((A[k][i], A[k][j], A[k + 1][j], A[k + 1][i])); B[f] = 0 if k == 1 else .5
    if not fecha:
        for i in (0, n - 1): bm.faces.new([A[k][i] for k in range(4)])
    bm.faces.index_update(); pos = {}
    for Q in (E, E1, C1, C):
        for i, (x, z) in enumerate(Q): pos[(round(x, 3), round(z, 3))] = (L[i], i)
    o = fechar(bm, nome, tinta=tinta, bordas={f: b for f, b in B.items() if b}, uvw=lambda c: (pos.get((round(c[0], 3), round(c[2], 3)), (c[2], 0))[0], c[1], c[0] + c[2]), grupo=grupo, angulo=35); return o

def vidro(nome, C, tinta, y=0.0, esp=.10, grupo=None): return placa(nome, [(x, z) for x, z in C], esp, centro=False, bisel=0, pos=(0, y, 0), tinta=tinta, grupo=grupo)

def altura_em(C, x):
    z = [a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0]) for a, b in zip(C, C[1:]) if abs(b[0] - a[0]) > 1e-6 and min(a[0], b[0]) - 1e-6 <= x <= max(a[0], b[0]) + 1e-6]; return max(z) if z else max(p[1] for p in C)

def folha_tabuas(nome, C, n, p, tinta, y=0, fuga=.03, z0=.02):
    """Porta de tabuas verticais que segue o topo do contorno."""
    B = Blocos(nome, tinta, bis=.05, irr=.008); w = max(x for x, _ in C) * 2; L = Lado(0, -y, w)
    for i in range(n): x = -w / 2 + w * (i + .5) / n; h = min(max(altura_em(C, x - w / n * .45), altura_em(C, x + w / n * .45)), altura_em(C, x) + .1); B.em(L, x, (h + z0) / 2, w / n - fuga, h - z0, p)
    return B.fim()

def ferragem(nome, larg, z, p, tinta, h=.20, y=0, lado=-1):
    """Dobradica de ferro em ponta, com dois cravos."""
    B = Blocos(nome, tinta, bis=.03, irr=.004, tom=.4); L = Lado(0, -y, 1); B.em(L, 0, z, larg, h, p); B.em(L, lado * larg * .36, z, h * .9, h * 1.5, p * 1.25); B.em(L, -lado * larg * .44, z, h * .55, h * .55, p * 1.5, gira=45); B.fim()

# ------------------------------------------------ telhados
def agua(W, D, h, b=.9, bl=.7, p=1.25, sela=0.0):
    """Uma agua de frente para -Y. u de -1 a 1 ao longo da cumeeira, t de 0 (beiral) a 1. p > 1 levanta o beiral; sela > 0 ergue as pontas da cumeeira."""
    t0 = b / (D / 2 + b); H = h / (1 - t0 ** p); return lambda u, t: Vector((u * (W / 2 + bl), -(D / 2 + b) * (1 - t), H * (max(t, 0) ** p - t0 ** p) + sela * u * u * (.25 + .75 * t) - (.5 * (-t) if t < 0 else 0)))
def agua4(W, D, h, b=1.1, p=1.5, canto=.7, topo=(0, 0), lado="f"):
    """Uma das quatro aguas de um telhado com os cantos erguidos. topo = meia medida do alto (x, y)."""
    X, Y = (W / 2 + b, D / 2 + b) if lado in "ft" else (D / 2 + b, W / 2 + b); tx, ty = topo if lado in "ft" else topo[::-1]; t0 = b / (D / 2 + b - topo[1]); H = h / (1 - t0 ** p); a = math.radians({"f": 0, "d": 90, "t": 180, "e": 270}[lado]); ca, sa = math.cos(a), math.sin(a)
    def S(u, t):
        k = canto * abs(u) ** 3 * (1 - t) ** 2; x, y = u * (X * (1 - t) + tx * t + k * .45), -(Y * (1 - t) + ty * t + k * .45); return Vector((x * ca - y * sa, x * sa + y * ca, H * (max(t, 0) ** p - t0 ** p) + k))
    return S
def cone(r, h, p=1.5, b=.5, torto=(0, 0), lados=None):
    """Telhado redondo (chapeu de torre): u da a volta. torto = desvio da ponta."""
    t0 = b / (r + b); H = h / (1 - t0 ** p)
    def S(u, t): a = u * math.pi; q = (r + b) * (1 - t) ** .96; k = max(t, 0) ** 2.2; return Vector((math.sin(a) * q + torto[0] * k, -math.cos(a) * q + torto[1] * k, H * (max(t, 0) ** p - t0 ** p)))
    return S
def _normal(S, u, t, e=.01): return ((S(u + e, t) - S(u - e, t)).cross(S(u, min(t + e, .999)) - S(u, min(t + e, .999) - 2 * e))).normalized()

def telhas(nome, S, larg, fi, tw, tinta, esp=.17, jit=.06, volta=False, bico=0.0, ate=1.0, fuga=.02, peso=1.0, tom=1.0, sobra=.32, de=0.0):
    """Telhas grossas em fileiras desencontradas sobre a superficie S(u, t). larg(t) = largura da fileira em studs; bico > 0 faz escama em ponta."""
    R = rnd(nome); V, F, U, T, A = [], [], [], [], []
    for i in range(fi):
        q0, q1 = de + (ate - de) * i / fi, min(ate, de + (ate - de) * (i + 1 + sobra) / fi); n = max(3 if volta else 1, round(larg(q0) / tw)); du = 2 / n; o = .5 if i % 2 else 0
        for j in range(n if volta or not o else n + 1):
            a = -1 + du * (j - (o if not volta else -o)); c = a + du
            if not volta:
                a, c = max(a, -1), min(c, 1)
                if c - a < du * .2: continue
            a, c = a + du * fuga, c - du * fuga; m = (a + c) / 2; z0 = q0 - R.uniform(0, jit) * (ate - de) * 2 / fi; N = _normal(S, m, max(q0, .01)); N1 = _normal(S, m, q1 - .02); e = esp * R.uniform(.8, 1.3); k = len(V); off = R.uniform(0, 40)
            P = [S(a, z0) + N * e, S(c, z0) + N * e, S(c, q1) + N1 * .03, S(a, q1) + N1 * .03, S(a, z0) - N * .03, S(c, z0) - N * .03]; Lw = (P[1] - P[0]).length; Lh = (P[3] - P[0]).length; uv = [(0, 0), (Lw, 0), (Lw, Lh), (0, Lh), (0, -e), (Lw, -e)]; al = [1, 1, .1, .1, .9, .9]
            if bico: z2 = z0 - bico * (ate - de) / fi; P += [S(m, z2) + N * e * 1.05, S(m, z2) - N * .03]; uv += [(Lw / 2, -bico), (Lw / 2, -bico - e)]; al += [1, .9]; F += [((k, k + 6, k + 1, k + 2, k + 3), 0), ((k + 4, k + 7, k + 6, k), 1), ((k + 7, k + 5, k + 1, k + 6), 1), ((k + 4, k, k + 3), 0), ((k + 5, k + 2, k + 1), 0)]; T += [(0, 0)] * 5
            else: F += [((k, k + 1, k + 2, k + 3), 0), ((k + 4, k + 5, k + 1, k), 1), ((k + 4, k, k + 3), 0), ((k + 5, k + 2, k + 1), 0)]; T += [(0, 0)] * 4
            t = (R.uniform(-1, 1) * tom, off); T[-(5 if bico else 4):] = [t] * (5 if bico else 4); V += P; U += [(y + off, 0, x + off * .3) for x, y in uv]; A += al
    bm = bmesh.new(); W = [bm.verts.new(v) for v in V]; B = {}
    for f, e in F:
        q = bm.faces.new([W[i] for i in f])
        if e: B[q] = .6
    bm.faces.index_update()
    with _sem_virar(): ob = fechar(bm, nome, tinta=tinta, bordas=B, peso_uv=peso, angulo=25)
    me = ob.data
    if len(me.vertices) == len(V): me.attributes["f_uvw"].data.foreach_set("vector", np.array(U, np.float32).ravel()); me.attributes["f_alt"].data.foreach_set("value", np.array(A, np.float32))
    if len(me.polygons) == len(F): _atr(me, "f_var", np.array([t for t, _ in T], np.float32), "FLOAT"); _atr(me, "f_sem", np.array([o for _, o in T], np.float32), "FLOAT")
    return ob

def laje(nome, S, tinta, nu=4, nv=4, esp=.22, ate=1.0, peso=.35, cima=-.02, u0=-1, u1=1):
    """Forro fechado embaixo das telhas."""
    bm = bmesh.new(); G = []
    for k in (cima, cima - esp): G.append([[bm.verts.new(S(u0 + (u1 - u0) * i / nu, ate * j / nv) + _normal(S, u0 + (u1 - u0) * i / nu, max(.02, min(.97, ate * j / nv))) * k) for j in range(nv + 1)] for i in range(nu + 1)])
    for i in range(nu):
        for j in range(nv): bm.faces.new((G[0][i][j], G[0][i + 1][j], G[0][i + 1][j + 1], G[0][i][j + 1])); bm.faces.new((G[1][i][j + 1], G[1][i + 1][j + 1], G[1][i + 1][j], G[1][i][j]))
    for i in range(nu):
        for j in (0, nv): bm.faces.new((G[0][i][j], G[1][i][j], G[1][i + 1][j], G[0][i + 1][j]))
    for j in range(nv):
        for i in (0, nu): bm.faces.new((G[0][i][j], G[0][i][j + 1], G[1][i][j + 1], G[1][i][j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return fechar(bm, nome, tinta=tinta, peso_uv=peso, angulo=30)

def tabeira(nome, S, u, tinta, alto=.55, esp=.22, sobe=.16, passa=0.0, n=3, fora=0.0, de=-.02, bisel=0):
    """Tabua grossa na ponta do telhado. passa > 0 cruza a cumeeira e sai pelo outro lado."""
    A = []
    for i in range(n + 1):
        t = de + (1 - de) * i / n; p, N = S(u, t), _normal(S, u * .98, max(.02, min(.96, t))); x = Vector((1, 0, 0)) * (1 if u > 0 else -1); A.append([p + x * (fora + a * esp) + N * b for a, b in ((-.5, sobe - alto), (.5, sobe - alto), (.5, sobe), (-.5, sobe))])
    if passa: d = (A[-1][2] - A[-2][2]).normalized(); A.append([q + d * passa for q in A[-1]])
    return loft(nome, [[tuple(q) for q in a] for a in A], bisel=bisel, tinta=tinta)

def empena(nome, S, x, D, tinta, esp=.3, n=6, peso=.55, baixo=0.0, desce=.15):
    """Parede triangular embaixo do telhado, no lado x."""
    E = []
    for i in range(n + 1):
        y = -D / 2 * (1 - i / n); lo, hi = 0.0, 1.0
        for _ in range(18):
            m = (lo + hi) / 2
            if S(0, m).y < y: lo = m
            else: hi = m
        E.append((y, S(x / max(1e-6, S(1, .5).x), lo).z - desce))
    C = [(y, z) for y, z in E] + [(-y, z) for y, z in E[-2::-1]]; C = [(-D / 2, baixo)] + [q for q in C if q[1] > baixo + .02] + [(D / 2, baixo)]
    o = placa(nome, C if x > 0 else [(-a, b) for a, b in C][::-1], esp, centro=False, bisel=0, rot=(0, 0, 90 if x > 0 else -90), pos=(x - (esp / 2 if x > 0 else -esp / 2), 0, 0), tinta=tinta); o["f_peso_uv"] = peso; return o

def duas_aguas(v, W, D, h, tinta, forro, madeira, b=.9, bl=.7, p=1.25, sela=.25, fi=7, tw=1.15, parede=None, empenas=True, capa=True, bico=0.0, alto=.55, passa=0.0, esp=.17, tom=1.0, tcapa=None, tab=True):
    """Telhado completo de duas aguas: telhas, forro, tabeiras, cumeeira e empenas."""
    S = agua(W, D, h, b, bl, p, sela); Lw = W + 2 * bl
    M = Molde(lambda: (telhas("telha", S, lambda t: Lw, fi, tw, tinta, bico=bico, esp=esp, tom=tom), laje("forro", S, forro), *([tabeira("tab1", S, 1, madeira, alto, passa=passa), tabeira("tab2", S, -1, madeira, alto, passa=passa)] if tab else [])))
    M.poe(v); M.poe(v + "b", rot=(0, 0, 180))
    if empenas and parede: [empena(v + f"emp{k}", S, s * (W / 2 - .02), D, parede) for k, s in enumerate((1, -1))]
    if capa:
        n = max(4, round(Lw / 1.3)); 
        for i in range(n): u = -1 + (2 * i + 1) / n; q = S(u, 1); MC = _capa(tcapa or tinta); MC.poe(f"{v}cp{i}", pos=(q.x, 0, q.z - .10), rot=(0, -math.degrees(math.atan2(S(min(1, u + .1), 1).z - S(max(-1, u - .1), 1).z, S(min(1, u + .1), 1).x - S(max(-1, u - .1), 1).x)), 0), esc=(Lw / n / 1.3, 1, 1))
    return S
_cp = {}
def _capa(t):
    k = str(t)
    if k not in _cp: _cp[k] = Molde(lambda: loft("capa", [[(x, y * e, z * e) for y, z in ((-.42, -.12), (-.30, .20), (0, .36), (.30, .20), (.42, -.12))] for x, e in ((-.68, 1.0), (.68, .9))], bisel=0, tinta=t))
    return _cp[k]

def quatro_aguas(v, W, D, h, tinta, forro, aresta, b=1.1, p=1.5, canto=.7, topo=(0, 0), fi=6, tw=1.15, bico=0.0, esp=.17, tom=1.0, raio=.2, ate=1.0, ponta=True):
    """Telhado de quatro aguas com cantos erguidos e espigao grosso nas quinas."""
    for a, c in (("f", "t"), ("d", "e")):
        S = agua4(W, D, h, b, p, canto, topo, a); g = lambda t, S=S: (S(1, t) - S(-1, t)).length
        M = Molde(lambda: (telhas("telha" + a, S, g, fi, tw, tinta, bico=bico, esp=esp, tom=tom, ate=ate), laje("forro" + a, S, forro, nu=6, ate=ate))); M.poe(v + a); M.poe(v + c, rot=(0, 0, 180))
    for a in "fdte":
        S = agua4(W, D, h, b, p, canto, topo, a); P = [S(1, t) + Vector((0, 0, .10)) for t in (-.0, .12, .3, .55, .8, ate)]
        if ponta: P[0] = P[0] + (P[0] - P[1]) * .25 + Vector((0, 0, .18))
        tubo(f"{v}esp{a}", P, [raio * q for q in (.75, 1, 1, 1, .95, .9)], n=7, lados=6, ponta="reta", tinta=aresta)

def chapeu(v, r, h, tinta, forro, c=(0, 0), z=0, p=1.5, b=.5, torto=(0, 0), fi=7, tw=1.0, bico=.45, esp=.15, tom=1.0, ate=.97):
    """Telhado de torre redonda."""
    S0 = cone(r, h, p, b, torto); S = lambda u, t: S0(u, t) + Vector((c[0], c[1], z)); telhas(v + "telha", S, lambda t: math.tau * (r + b) * (1 - t), fi, tw, tinta, volta=True, bico=bico, esp=esp, tom=tom, ate=ate); n = 12
    loft(v + "forro", [[tuple(S(2 * i / n, t) * 1 - Vector((0, 0, .06 + .0 * t))) for i in range(n)] for t in (0, .25, .5, .8, .96)], bisel=0, tinta=forro)["f_peso_uv"] = .4; return S

# ------------------------------------------------ enfeites comuns
def enxaimel(B, L, z0, z1, postes, diag=(), meio=None, larg=.42, p=.15):
    """Vigas a mostra: soleira, frechal, postes em x e diagonais (x0, x1, sobe)."""
    h = larg / 2; B.em(L, 0, z0 + h, L.L + p * 1.6, larg, p * 1.25); B.em(L, 0, z1 - h, L.L + p * 1.6, larg, p * 1.25)
    for x in postes: B.em(L, max(-L.L / 2 + h, min(L.L / 2 - h, x)), (z0 + z1) / 2, larg, z1 - z0 - 2 * larg, p)
    if meio: [B.em(L, (a + b) / 2, meio if c is None else c, b - a, larg * .8, p * .85) for a, b, c in ((q + (None,))[:3] for q in (meio if isinstance(meio, list) else []))]
    for a, b, s in diag: B.viga(L, (a, z0 + larg if s else z1 - larg), (b, z1 - larg if s else z0 + larg), larg * .8, p * .75)

def degraus(v, L, x, w, n, h, prof, tinta, y=0):
    """Escada de lajes grossas encostada na parede."""
    for i in range(n): o = caixa(f"{v}deg{i}", (w + i * .4, prof + .5, h * (n - i)), pos=(0, 0, 0), rot=(0, 0, rnd(v, i).uniform(-2, 2)), afinar=(.97, .95), bisel=.05, tinta=tinta); mover(o, rot=(0, 0, L.a), pos=L.p(x, -.02, y + prof * (i + .3)))

def pilar(nome, x, y, h, r0, r1, tinta, z=0, bisel=.07, lados=4, gira=45):
    """Pilar que afina para cima. r = meia largura."""
    k = 1.4142 if lados == 4 else 1; return torno(nome, [(r0 * k, 0), (r0 * k, h * .08), (r1 * k, h), (0, h)], lados, bisel=bisel, rot=(0, 0, gira), pos=(x, y, z), tinta=tinta)
def pilar_blocos(nome, h, r0, r1, tinta, n=5, pos=(0, 0, 0), g=.07):
    """Pilar quadrado de blocos empilhados, com junta funda entre eles."""
    P = []; 
    for i in range(n): a, b = i / n, (i + 1) / n; f = lambda t: (r0 + (r1 - r0) * t) * 1.4142; P += [(f(a) - g, h * a), (f(a), h * a + g), (f(b), h * b - g), (f(b) - g, h * b)]
    return torno(nome, P + [(0, h)], 4, bisel=0, rot=(0, 0, 45), pos=pos, tinta=tinta)
def cantos(W, D): return [(sx * W / 2, sy * D / 2) for sx in (-1, 1) for sy in (-1, 1)]
def cravos(nome, L, xs, z, tinta, r=.13, p=.12, y=0):
    B = Blocos(nome, tinta, bis=r * .6, irr=0, tom=.3); [B.em(L, x, z, r * 2, r * 2, p, y=y) for x in xs]; B.fim()
def cava(v, W, D, H, tinta_, piso, esp=.5, teto=None):
    """Oficina aberta na frente: fundo, dois lados, piso e forro. Devolve os lados de dentro."""
    o = [caixa(v + "cf", (W, esp, H), pos=(0, D / 2 - esp / 2, 0), bisel=0, tinta=tinta_)] + [caixa(f"{v}cl{s}", (esp, D - esp, H), pos=(s * (W - esp) / 2, -esp / 2, 0), bisel=0, tinta=tinta_) for s in (-1, 1)]; [sobre(q, .5) for q in o]
    sobre(caixa(v + "cp", (W - .02, D - .02, .3), pos=(0, 0, 0), bisel=0, tinta=piso), .5); sobre(caixa(v + "ct", (W - .02, D - .02, .3), pos=(0, 0, H - .3), bisel=0, tinta=teto or piso), .25)

def sobre(o, v): o["f_peso_uv"] = v; return o
def chamas(nome, r=.4, h=1.2, cor="#ffb04a", n=4, pos=(0, 0, 0)):
    """Fogo estilizado para o grupo de luz."""
    R = rnd(nome)
    for i in range(n): a = i * 2.4; q = 0 if i == 0 else r * .55; k = 1 if i == 0 else R.uniform(.45, .7); torno(f"{nome}{i}", [(r * .35 * k, 0), (r * .62 * k, h * .22 * k), (r * .30 * k, h * .62 * k), (0, h * k)], 5, bisel=0, pos=(pos[0] + math.cos(a) * q, pos[1] + math.sin(a) * q, pos[2]), rot=(R.uniform(-9, 9), R.uniform(-9, 9), i * 40), tinta=tinta("neon", cor), grupo="Luz")
def escudo(nome, r, c1, c2, ferro, ouro, n=10, gomos=4):
    """Escudo redondo de madeira, de frente para -Y."""
    torno(nome + "a", [(r, 0), (r, .10), (r * .86, .16), (r * .86, .10), (0, .20)], n, bisel=0, rot=(90, 0, 0), tinta=c1); torno(nome + "b", [(r * .30, .14), (r * .26, .32), (0, .42)], 8, bisel=0, rot=(90, 0, 0), tinta=ouro); B = Blocos(nome + "c", c2, bis=.03, irr=0, tom=.3); L = Lado(0, .13, 1)
    for i in range(gomos): a = i * 360 / gomos + 45; B.em(L, math.cos(math.radians(a)) * r * .56, math.sin(math.radians(a)) * r * .56, r * .58, r * .22, .08, gira=a)
    B.fim()

def hera(nome, L, pts, n, tons=None, comp=.62, y=.03, flores=None):
    """Trepadeira colada na parede: folhas em volta dos pontos (x, z, raio)."""
    M = Maco(nome, tons or SALVIA); R = rnd(nome)
    for i in range(n):
        x, z, r = pts[i % len(pts)]; a, q = R.uniform(0, math.tau), r * math.sqrt(R.random()); o = L.p(x + math.cos(a) * q, z + math.sin(a) * q, y); M.folha(i, o, L.u * R.uniform(-.8, .8) + Vector((0, 0, -1)) + L.n * R.uniform(.25, .7), L.n, comp * R.uniform(.7, 1.25), comp * .85, cair=.1)
    M.fim(.5)
    if flores: F = Blocos(nome + "fl", tinta("petala", flores[0], cor2=flores[1]), bis=.10, irr=.02); [F.poe(L.p(pts[i % len(pts)][0] + R.uniform(-.5, .5), pts[i % len(pts)][1] + R.uniform(-.5, .5), .22), L.u, Z, L.n, .28, .28, .12, tom=R.uniform(-1, 1)) for i in range(flores[2])]; F.fim()

def pano(nome, w, h, tinta, pos=(0, 0, 0), rot=(0, 0, 0), ponta=.0, onda=.10, nu=6, nv=5, recorte=0, esp=.05, grupo=None):
    """Bandeira pendurada em pe, de frente para -Y; ponta = bico embaixo; recorte = dentes."""
    def f(u, t): q = abs(u - .5) * 2; return ((u - .5) * w * (1 - .05 * t), math.sin(u * 5 + 1) * onda * t + onda * .5 * math.sin(t * 5), -h * t * (1 - (ponta * q if ponta > 0 else -ponta * (1 - q))))
    return chapa(nome, f, nu=nu, nv=nv, esp=esp, pos=pos, rot=rot, tinta=tinta, grupo=grupo)

def lanterna(nome, h=.9, r=.26, ferro="#3c3a46", cor="#ffd89a", lados=6, chapeu=.7):
    """Lanterna pendurada: o gancho fica na origem e o corpo desce. O miolo vai para o grupo de luz."""
    F = tinta("metal", ferro); z = -h
    torno(nome + "t", [(0, 0), (r * 1.45, -h * .30), (r * 1.3, -h * .37), (0, -h * .37)], lados, bisel=0, tinta=F); torno(nome + "b", [(0, z - .03), (r * .75, z - .02), (r * 1.2, z + .14), (0, z + .15)], lados, bisel=0, tinta=F)
    torno(nome + "v", [(r * .86, z + .14), (r, -h * .36)], lados, bisel=0, tinta=tinta("neon", cor), grupo="Luz")
    for i in range(0, lados, 2): a = 360 / lados * i; tubo(f"{nome}g{i}", [graus(a, r * 1.02, z + .12), graus(a, r * 1.12, -h * .34)], .04, n=2, lados=3, ponta="reta", tinta=F)

def entrega(pasta, luz="#ffd89a", sem_chao=(), soltos=(), textura=1024, clarao=.38, luzes=None, **foto):
    """Escala para studs, confere, exporta e fotografa."""
    from retrato import retratos
    for o in pecas():
        g = str(o["f_grupo"])
        if g.endswith("Luz"): neon(g, (luzes or {}).get(g[:-3], luz))
    no_ar(tuple(sem_chao) + tuple(soltos)); mover(pecas(), esc=K)
    for g in list(FC.pivos): FC.pivos[g] = tuple(K * x for x in FC.pivos[g])
    d = finalizar(pasta, textura=textura, fbx=False, dist_jogo=90, clarao=clarao, solto_ok=tuple(o.name for o in pecas())); retratos(os.path.abspath(pasta), lado=420 if os.environ.get("FORJA_RASCUNHO") == "1" else 620, sem_chao=sem_chao, **foto); return d

def flores(nome, pts, r=.17, tons=("#9d86c9", "#e9dff5"), n=(0, -.75, .66), esp=.12):
    """Flores de canteiro: losangos grossos de 10 triangulos."""
    F = Blocos(nome, tinta("petala", tons[0], cor2=tons[1]), bis=r * .55, irr=.02); n = Vector(n).normalized(); R = rnd(nome)
    for p in pts: a = R.uniform(0, 1.5); u = Vector((math.cos(a), 0, math.sin(a))); u = (u - n * u.dot(n)).normalized(); F.poe(p, u, n.cross(u), n, r * 2, r * 2, esp, tom=R.uniform(-.6, .6))
    return F.fim()

def paredao(v, W, D, z0, h, pinta, pedra_, lin=.95, p=.16, falha=.6, pula=None, faces="ft", larg=(1.2, 2.2), c=(0, 0), ponta=0.0, afinar=(1, 1)):
    """Muro grosso: volume com os blocos pintados e parte deles em relevo."""
    corpo(v + "c", W, D, z0, h, pinta, peso=.7, c=c, afinar=afinar); L = lados(W, D, c); B = Blocos(v + "b", pedra_, bis=.08, irr=.04, tom=1.1); n = max(1, round(h / lin)); q = h / n
    for k in faces:
        for i in range(n): B.fiada(L[k], z0 + i * q, q, p, larg, pula=(pula or {}).get((k, i), (pula or {}).get(k, ())), falha=falha if i else falha * .25, x0=-L[k].L / 2 - ponta, x1=L[k].L / 2 + ponta)
    B.fim(); return L

def ameias(B, L, z, n, w, h, p, y=0, tras=.0): [B.em(L, -L.L / 2 + L.L * (i + .5) / n, z + h / 2, w, h, p, y=y, tras=tras) for i in range(n)]

def arco_pedras(B, L, x, z, C, g, p, y=0, n=None, chave=1.25):
    """Aduelas em volta de um vao: blocos que seguem o contorno."""
    E = _fora(C, g / 2, False); m = len(E)
    for i in range(1, m - 2):
        a, b = E[i], E[i + 1]; k = chave if i == (m - 2) // 2 and m % 2 == 0 else 1; dx, dz = b[0] - a[0], b[1] - a[1]; w = math.hypot(dx, dz); ang = math.degrees(math.atan2(dz, dx)) + 180; B.em(L, x + (a[0] + b[0]) / 2, z + (a[1] + b[1]) / 2, w * 1.05, g * k, p * k, y=y, gira=ang)

def passagem(nome, W, D, H, w, h, tipo, tinta, n=8, sobe=None, z0=0, peso=.7):
    """Bloco com um tunel em arco atravessando de frente a tras."""
    C = vao(w, h, tipo, n, sobe); P = [(W / 2, 0), (W / 2, H), (-W / 2, H), (-W / 2, 0)] + [(x, z) for x, z in C[::-1]]; o = placa(nome, P, D, centro=False, bisel=0, pos=(0, 0, z0), tinta=tinta); o["f_peso_uv"] = peso; return C

GLIFOS = (((0, 0, 0, 1), (0, 1, .5, .7), (.5, .7, 0, .45)), ((-.25, 0, -.25, 1), (.25, 0, .25, 1), (-.25, .65, .25, .35)), ((0, 0, 0, 1), (0, .55, -.38, .95), (0, .55, .38, .95)), ((-.3, 0, .3, 1), (-.3, 1, .3, 0)), ((0, 0, 0, .55), (0, .55, -.35, 1), (0, .55, .35, 1), (-.2, .2, .2, .2)), ((-.25, 0, -.25, 1), (-.25, 1, .3, .6), (.3, .6, -.25, .3)))
def glifo(B, L, x, z, k, h, g=.12, p=.07, y=0):
    """Runa em riscos grossos; usar um Blocos de neon e fechar com fim('Luz')."""
    for a, b, c, d in GLIFOS[k % len(GLIFOS)]: B.viga(L, (x + a * h, z + b * h), (x + c * h, z + d * h), g, p, y=y, bis=.02, irr=0)

def gr(a, r, z=0):
    """Ponto em volta do centro com o mesmo angulo de Lado: 0 = frente (-Y), 90 = direita."""
    a = math.radians(a); return (math.sin(a) * r, -math.cos(a) * r, z)
