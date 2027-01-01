"""Kit de natureza: varias formas por arquivo, cada uma em um grupo, todas na mesma textura.
Com variante("CarvalhoA", x): tudo que for criado dentro vai para o grupo e para o lugar certo da fila."""
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bmesh, bpy, math
from mathutils import Vector, Matrix, Euler
from mathutils.bvhtree import BVHTree
from forja import *
from natureza import SALVIA, COBRE, folhagem, nuvem

# paletas do bioma: fundo, meio, topo (cor da folha, cor da ponta)
PINHO = [("#2f5350", "#4b7568"), ("#3d6a5f", "#6a957c"), ("#54856d", "#a3c29a")]
PRATA = [("#7d8650", "#a3a768"), ("#9ba062", "#c6c283"), ("#bdb878", "#eae3b0")]
SALGO = [("#56754f", "#7f9a5f"), ("#739460", "#a3b774"), ("#94ab6b", "#d0d693")]
LUAR = [("#2c4a5c", "#3f7480"), ("#3a6173", "#5f9c9f"), ("#4c7c8a", "#9fd6cb")]
LILAS = [("#5d547e", "#8577a8"), ("#776b9d", "#a99ac8"), ("#9486b8", "#d5c8e6")]
RELVA = [("#566f45", "#87a05b"), ("#6c8850", "#a4b86e"), ("#87a05f", "#ced597")]
PALHA = [("#8d7748", "#b89f62"), ("#a88f57", "#d3bd80"), ("#c4ab6f", "#eddca8")]
BREJO = [("#3f6455", "#65907a"), ("#52806a", "#86ad8c"), ("#6c9c7e", "#b5d2a6")]
LAV, MUSGO = "#8b869b", "#6b8446"
CASCA, CASCA_CLARA, CASCA_ESCURA = "#6d5c52", "#8b7766", "#4f444a"

class variante:
    def __init__(s, nome, x=0, y=0, esc=1.0, gira=0, assenta=None, teto=None): s.n, s.p, s.e, s.g, s.a, s.t = nome, (x, y, 0), esc, gira, assenta, teto   # assenta = quanto o ponto mais baixo entra no chao; teto = altura do pivo de peca pendurada
    def __enter__(s): s.antes = {o.name for o in pecas()}; return s.n + "_"
    def __exit__(s, t, v, tb):
        if t: return False
        novas = [o for o in pecas() if o.name not in s.antes]
        for o in novas:
            g = o.get("f_grupo") or ""; o["f_grupo"] = s.n + "Luz" if "luz" in str(g).lower() else s.n
        if s.a is not None: bpy.context.view_layer.update(); mover(novas, pos=(0, 0, -s.a - min((o.matrix_world @ v.co).z for o in novas for v in o.data.vertices)))
        mover(novas, pos=s.p, rot=(0, 0, s.g), esc=s.e); s.p = (s.p[0], s.p[1], (s.t or 0) * s.e); pivo(s.n, s.p)
        if any(o["f_grupo"] == s.n + "Luz" for o in novas): pivo(s.n + "Luz", s.p)

def rnd(*a): return random.Random("".join(map(str, a)))

class Maco:
    """Junta muitas folhas de 6 triangulos em ate tres pecas, uma por tom."""
    def __init__(s, nome, tons, tipo="pele", **op): s.n, s.t, s.tipo, s.op = nome, tons, tipo, op; s.b = [bmesh.new() for _ in tons]; s.a = [{} for _ in tons]; s.q = 0
    def poe(s, k, co, faces, alt):
        bm = s.b[k]; V = [bm.verts.new(c) for c in co]
        for f in faces: bm.faces.new([V[i] for i in f])
        for c, t in zip(co, alt): s.a[k][tuple(round(w, 3) for w in c)] = t
        s.q += 1
    def folha(s, k, o, d, n, L, W, cair=.2, vinco=.34, meio=.46):
        o, d, n = Vector(o), Vector(d).normalized(), Vector(n); l = d.cross(n)
        if l.length < 1e-4: l = d.cross(Vector((.3, .5, .8)))
        l.normalize(); n = l.cross(d).normalized(); W /= 2
        s.poe(k % len(s.t), [o, o + d * L * meio - l * W - n * .05 * L, o + d * L * meio + l * W - n * .05 * L, o + d * L - n * L * cair, o + d * L * (meio - .04) + n * W * vinco],
              ((0, 2, 4), (2, 3, 4), (3, 1, 4), (1, 0, 4), (0, 1, 3), (0, 3, 2)), (0, .45, .45, 1, .4))
    def lamina(s, k, pts, W, n, vinco=.3, perfil=(.55, 1, .8, 0)):
        """Folha comprida que segue uma curva: capim, junco, iris."""
        P = [Vector(p) for p in pts]; C = [P[0]]; co, al = [], []; m = len(P) - 1
        for i, p in enumerate(P):
            d = (P[min(i + 1, m)] - P[max(i - 1, 0)]).normalized(); l = d.cross(Vector(n)); l = (l if l.length > 1e-3 else d.cross(Vector((.4, .6, .1)))).normalized(); nn = l.cross(d)
            w = W / 2 * perfil[min(i * (len(perfil) - 1) // m if m else 0, len(perfil) - 1)] if i < m else 0
            if i == m: co.append(p); al.append(1)
            else: co += [p - l * w, p + nn * w * vinco * 2, p + l * w]; al += [i / m] * 3
        F = []
        for i in range(m - 1):
            a, b = i * 3, i * 3 + 3
            for x, y in ((0, 1), (1, 2), (2, 0)): F += [(a + x, b + x, b + y), (a + x, b + y, a + y)]
        a, t = (m - 1) * 3, m * 3; F += [(a, t, a + 1), (a + 1, t, a + 2), (a + 2, t, a), (0, 1, 2)]
        s.poe(k % len(s.t), co, F, al)
    def fim(s, peso_uv=.6, grupo=None):
        r = []
        for k, bm in enumerate(s.b):
            if not bm.faces: bm.free(); continue
            bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
            r.append(fechar(bm, f"{s.n}_{k}", tinta=tinta(s.tipo, s.t[k][0], cor2=s.t[k][1], **s.op), alt=lambda c, A=s.a[k]: A.get(tuple(round(w, 3) for w in c), .5), facetas=True, peso_uv=peso_uv, grupo=grupo))
        return r

def graus(a, r=1, z=0): a = math.radians(a); return Vector((math.cos(a) * r, math.sin(a) * r, z))

def raizes(v, casca, r0, angs, comp=(1.6, 2.6), z0=1.0, lados=5, fundo=-.35, curva=18):
    """Pe da arvore: raizes que descem do tronco, fazem joelho e entram no chao."""
    R = rnd(v, "raiz")
    for i, a in enumerate(angs):
        c = r0 + R.uniform(*comp); g = R.uniform(-curva, curva); h = z0 * R.uniform(.75, 1.25)
        tubo(f"{v}rz{i}", [graus(a, r0 * .35, h), graus(a + g * .3, r0 * 1.05, h * .52), graus(a + g * .7, r0 + (c - r0) * .55, h * .24), graus(a + g, c, fundo)], [min(r0, 1.05) * q for q in (.50, .40, .27, .08)], n=5, lados=lados, ponta="fina", tinta=casca)

def eixo_em(eixo, raios, t):
    """Ponto e raio do tronco em t de 0 a 1."""
    p, d, r = trilho(eixo, t, raios); return Vector(p), r

def galho(v, i, eixo, raios, t, alvo, casca, r=None, subir=.25, lados=5, n=5):
    p, q = eixo_em(eixo, raios, t); a = Vector(alvo); r = r or q * .62; m = p.lerp(a, .5) + Vector((0, 0, (a - p).length * subir * .5))
    return tubo(f"{v}g{i}", [p, m, a], [r, r * .72, r * .40], n=n, lados=lados, tinta=casca)

def familia(nome, semente=7): novo(nome, "fantasia", semente)

def no_ar(livres=()):
    """Confere por variacao: todo conjunto de pecas que se tocam precisa chegar ao chao (z = 0). livres = variacoes de parede e teto, que so precisam ser um bloco so."""
    bpy.context.view_layer.update(); gr, ruim = {}, []
    for o in pecas(): g = str(o["f_grupo"]); gr.setdefault(g[:-3] if g.endswith("Luz") else g, []).append(o)
    for g, L in gr.items():
        co = [[o.matrix_world @ v.co for v in o.data.vertices] for o in L]; bv = [BVHTree.FromPolygons(c, [tuple(p.vertices) for p in o.data.polygons]) for c, o in zip(co, L)]; cx = [([min(v[k] for v in c) for k in range(3)], [max(v[k] for v in c) for k in range(3)]) for c in co]; pai = list(range(len(L)))
        def raiz(i):
            while pai[i] != i: i = pai[i]
            return i
        for i in range(len(L)):
            for j in range(i + 1, len(L)):
                if raiz(i) == raiz(j) or any(cx[i][0][k] - .03 > cx[j][1][k] or cx[j][0][k] - .03 > cx[i][1][k] for k in range(3)): continue
                if bv[i].overlap(bv[j]) or any(bv[j].find_nearest(p, .03)[0] for p in co[i][::3]) or any(bv[i].find_nearest(p, .03)[0] for p in co[j][::3]): pai[raiz(i)] = raiz(j)
        # folhas de um mesmo maco sao ilhas soltas entre si: conferimos cada ilha contra o resto
        c = {}; [c.setdefault(raiz(i), []).append(i) for i in range(len(L))]; maior = max(c.values(), key=len)
        ruim += [L[i].name for q in c.values() if (q is not maior if g in livres else min(cx[i][0][2] for i in q) > .0) for i in q]
    print(f"[forja] chao: {len(ruim)} peca(s) no ar" + (": " + ", ".join(ruim[:10]) if ruim else "")); return ruim

def fecha(pasta, textura=1024, foco=None, dist=40, luz=None, soltos=(), clarao=1.0, **foto):
    from retrato import retratos
    for o in pecas():
        if str(o["f_grupo"]).endswith("Luz"): neon(o["f_grupo"], luz or "#7fe6e0")
    no_ar(tuple(foto.get('sem_chao', ())) + tuple(soltos)); d = finalizar(pasta, textura=textura, fbx=True, foco=foco, dist_jogo=dist, clarao=clarao, solto_ok=tuple(o.name for o in pecas()))
    retratos(os.path.abspath(pasta), lado=420 if os.environ.get("FORJA_RASCUNHO") == "1" else 620, **foto); return d

def coluna(nome, c, tam, lados=7, camadas=4, topo=14, inc=(0, 0), tinta=None, bisel=.16, sem=0):
    """Coluna de penhasco: poligono torto que sobe em camadas, com degraus e topo cortado na diagonal."""
    R = rnd(nome, sem); (x, y, z), (a, b, h) = c, tam; base = [(i + R.uniform(-.28, .28)) * 360 / lados for i in range(lados)]; q0 = [R.uniform(.86, 1.10) for _ in base]; A = []; g = R.uniform(0, 360); zz = 0; cortes = sorted(R.uniform(.18, .92) for _ in range(camadas - 1))
    for k, t in enumerate([0] + cortes + [1]):
        e = 1.06 - .22 * t; dx, dy = inc[0] * t * h, inc[1] * t * h; esp = .035 * h * R.uniform(.5, 1)
        for f, s in (((0, 1),) if k in (0, camadas) else ((-esp, 1.02), (esp, R.uniform(.86, .95)))):
            A.append([(x + dx + math.cos(math.radians(w)) * a / 2 * e * s * m, y + dy + math.sin(math.radians(w)) * b / 2 * e * s * m, z + h * t + f + (math.cos(math.radians(w - g)) * min(a, b) * .5 * math.tan(math.radians(topo)) if k == camadas else 0)) for w, m in zip(base, q0)])
    return loft(nome, A, bisel=bisel, tinta=tinta)

def manto(nome, c, t, rot=(0, 0, 0), cor=(MUSGO, "#93ad60"), franja=10, queda=.5):
    """Almofada de musgo com franja que escorre pela borda."""
    c = Vector(c) - Vector((0, 0, t[2] * .26))
    p = pedra(nome, t, pos=c, rot=rot, cortes=13, bisel=0, base=False, tinta=tinta("grama", cor[0], cor2=cor[1])); M = Maco(nome + "fr", [(cor[0], cor[1]), (cor[1], "#b9cb84")]); R = rnd(nome); m = Matrix.Translation(Vector(c)) @ Euler([math.radians(q) for q in rot]).to_matrix().to_4x4()
    for i in range(franja): a = math.radians(i * 360 / franja + R.uniform(-12, 12)); o = m @ Vector((math.cos(a) * t[0] * .36, math.sin(a) * t[1] * .36, t[2] * .10)); d = m.to_3x3() @ Vector((math.cos(a) * .75, math.sin(a) * .75, 0)); M.folha(i, o, d + Vector((0, 0, -queda * R.uniform(.7, 1.5))), (0, 0, 1), min(t[:2]) * R.uniform(.34, .52), min(t[:2]) * .34, cair=.2, vinco=.35)
    M.fim(.5); return p

def corola(nome, n, r, rin=.42, alto=.12, miolo=.18, tons=("#a99ac8", "#e6dcf2"), centro="#e6bb88", p=(0, 0, 0), d=(0, 0, 1), giro=0):
    """Flor inteira em uma estrela fechada: 4 triangulos por petala, mais o miolo."""
    bm = bmesh.new(); alt = {}; V = []
    for i in range(2 * n): a = math.radians(i * 180 / n + giro); q = r if i % 2 == 0 else r * rin; V.append(bm.verts.new((math.cos(a) * q, math.sin(a) * q, alto if i % 2 == 0 else alto * .35)))
    t, b = bm.verts.new((0, 0, alto * .05)), bm.verts.new((0, 0, -alto * .9 - r * .10))
    for i in range(2 * n): j = (i + 1) % (2 * n); bm.faces.new((V[i], V[j], t)); bm.faces.new((V[j], V[i], b))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    f = fechar(bm, nome, tinta=tinta("petala", tons[0], cor2=tons[1]), alt=lambda c: min(1, Vector((c[0], c[1])).length / r), facetas=True, peso_uv=.6)
    m = torno(nome + "m", [(miolo, -.02), (miolo * .75, miolo * .5), (0, miolo * .75)], 5, pos=(0, 0, alto * .1), bisel=0, tinta=tinta("pele", centro)); q = Vector(d).to_track_quat("Z", "Y").to_matrix().to_4x4()
    for o in (f, m): o.data.transform(Matrix.Translation(Vector(p)) @ q)
    return [f, m]

def fronde(M, k, pts, W, n=(0, 0, 1), dente=.26, perfil=(.45, .85, 1, .85, .6)):
    """Folha de samambaia: nervura em relevo e borda em dentes virados para a ponta. 10 triangulos por trecho."""
    P = [Vector(p) for p in pts]; m = len(P) - 1; co, al, F = [], [], []; n = Vector(n)
    for i, p in enumerate(P):
        d = (P[min(i + 1, m)] - P[max(i - 1, 0)]).normalized(); l = d.cross(n); l = (l if l.length > 1e-3 else d.cross(Vector((.4, .6, .1)))).normalized(); nn = l.cross(d); t = i / m
        w = W / 2 * perfil[min(int(t * len(perfil)), len(perfil) - 1)]; c = (P[min(i + 1, m)] - p).length
        if i == m: co.append(p); al.append(1); break
        co += [p + nn * W * .07, p - l * w * dente, p + l * w * dente, p - l * w + d * c * .78 - nn * W * .05, p + l * w + d * c * .78 - nn * W * .05]; al += [t * .5, .3 + t * .4, .3 + t * .4, .7 + t * .3, .7 + t * .3]
    for i in range(m):
        a = i * 5; b = a + 5; f = i == m - 1; c2, l2, r2 = (b, b, b) if f else (b, b + 1, b + 2)
        F += [(a, a + 3, a + 1), (a, l2, a + 3), (a, a + 2, a + 4), (a, a + 4, r2), (a + 1, a + 3, l2), (a + 2, r2, a + 4)] + ([(a + 1, l2, a + 2)] if f else [(a, c2, l2), (a, r2, c2), (a + 1, l2, r2), (a + 1, r2, a + 2)])
    F.append((0, 1, 2)); M.poe(k % len(M.t), co, F, al)

def arco(o, a, comp, sobe, cai, n=5, torce=0):
    """Pontos de um talo que sobe e tomba para o angulo a."""
    return [Vector(o) + graus(a + torce * (i / n), comp * (i / n)) + Vector((0, 0, sobe * math.sin(math.pi * .62 * i / n) - cai * (i / n) ** 2.4)) for i in range(n + 1)]

def rocha_bvh(v):
    """Superficie de tudo que ja existe na variacao, para colar planta na pedra."""
    bpy.context.view_layer.update(); V, F = [], []
    for o in pecas():
        if o.name.startswith(v): n = len(V); V += [o.matrix_world @ q.co for q in o.data.vertices]; F += [tuple(i + n for i in p.vertices) for p in o.data.polygons]
    return BVHTree.FromPolygons(V, F)

def escorre(v, sem, x0, x1, z, n, c, tons, larg=(.5, .75), alvo=None):
    """Folhas que nascem na borda da pedra e descem coladas nela: cada ponto acha a face da frente por raio."""
    B = alvo or rocha_bvh(v); M = Maco(f"{v}pg{sem}", tons); R = rnd(v, sem); q = 0
    for i in range(n * 2):
        x = x0 + (x1 - x0) * ((i % n) + R.uniform(.1, .9)) / n; h = c * R.uniform(.55, 1.15); topo = B.ray_cast(Vector((x, -30, z + R.uniform(-.5, .1))), Vector((0, 1, 0)))
        if q >= n: break
        if topo[0] is None: continue
        o = topo[0]; P = [o + Vector((0, .15, .05))]
        for k in range(1, 6):
            zz = o.z - h * (k / 5) ** 1.35; f = B.ray_cast(Vector((x, -30, zz)), Vector((0, 1, 0))); y = min(f[0].y if f[0] is not None else P[-1].y, P[-1].y + .12); P.append(Vector((x + .07 * k * R.uniform(-1, 1), max(y, P[-1].y - .5) - .10 - .10 * math.sin(math.pi * k / 5), zz)))
        fronde(M, i, P, R.uniform(*larg), (0, -1, .25)) if i % 2 else M.lamina(i, P[::2] + [P[-1]], .36, (0, -1, .2), vinco=.2); q += 1
    M.fim(.5)
