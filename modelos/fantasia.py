"""Plantas de fantasia: nao existem em lugar nenhum fora deste mundo."""
# IDEIA     plantas que copiaram objetos dos viajantes: uma harpa, um guarda-sol, uma jarra com tampa, um livro e um leque
# SILHUETA  A dois arcos com cordas de cipo; B tres discos empilhados; C jarras de tamanhos diferentes; D folha em espiral; E leque gigante
# CORES     60 verde-azulado #3f6f66 | 30 ameixa #6f5575 | 10 cobre
# ESCALA    x1.2 a x2 no jogo
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
familia("PlantasFantasia", 41)
T = tinta("pele", "#3a655d", cor2="#7fae97"); AM = [("#5d4664", "#8f6f93"), ("#735778", "#b193b0"), ("#8e6f90", "#dbc2d4")]; CO = tinta("pele", "#a8673f", cor2="#ecc08c")

with variante("PlantaHarpa", -12) as v:
    A = [(-.9, 0, -.15), (-1.5, 0, 1.6), (-1.35, 0, 3.6), (-.1, 0, 4.9), (1.3, 0, 4.5), (1.75, 0, 3.7)]; B = [(-.6, .05, -.15), (.3, .05, .5), (1.5, .05, 1.0), (2.1, .05, 2.2), (1.75, 0, 3.75)]; ra, rb = [.34, .27, .22, .18, .13, .10], [.30, .24, .19, .14, .09]
    tubo(v + "arco", A, ra, n=16, lados=6, tinta=T); tubo(v + "base", B, rb, n=12, lados=6, tinta=T); M = Maco(v + "gotas", [("#a8673f", "#f0c795")])
    for i in range(6):
        p, _ = eixo_em(A, ra, .46 + .088 * i); q, _ = eixo_em(B, rb, .14 + .125 * i); tubo(f"{v}corda{i}", [p, p.lerp(q, .5) + Vector((.03, 0, 0)), q], [.030, .026, .030], n=3, lados=3, tinta=CO); m = p.lerp(q, .35 + .1 * (i % 3)); M.folha(0, m + Vector((0, 0, .18)), (0, 0, -1), (0, -1, 0), .46, .26, cair=0, vinco=.5, meio=.6)
    M.fim(.5); M = Maco(v + "fo", AM); R = rnd(v)
    for i, (t, s) in enumerate(((.20, -1), (.34, -1), (.52, -1), (.68, 1), (.82, 1))): p, q = eixo_em(A, ra, t); M.folha(i, p, (-1 + .5 * (i > 2), -.3, .8), (0, -1, .5), 1.15 - .1 * i, .55, cair=.3, vinco=.4); M.folha(i + 1, p, (-.5 + .6 * (i > 2), .6, .7), (0, 1, .5), .9 - .08 * i, .46, cair=.3, vinco=.4)
    for i in range(6): M.folha(i, graus(i * 60, .5, -.05) - Vector((.6, 0, 0)), graus(i * 60, 1, .55), graus(i * 60, -.4, 1), 1.3 * R.uniform(.8, 1.2), .55, cair=.3, vinco=.4)
    M.fim(.5)
with variante("PlantaGuardaSol", -5.5) as v:
    e, r = [(0, 0, -.15), (.18, 0, 1.4), (-.15, 0, 3.0), (.12, 0, 4.7), (.05, 0, 5.6)], [.22, .17, .14, .10, .04]; tubo(v + "talo", e, r, n=10, lados=6, tinta=T); R = rnd(v)
    for i, (t, a, k) in enumerate(((.30, 1.85, 0), (.56, 1.4, 1), (.80, .95, 2))):
        p, _ = eixo_em(e, r, t); n = 9 - i; bm = bmesh.new(); al = {}; c, b = bm.verts.new((0, 0, .20 * a)), bm.verts.new((0, 0, -.02 * a)); V = []
        for j in range(2 * n): g = j * 180 / n; q = a * (1.0 if j % 2 == 0 else .80) * R.uniform(.95, 1.05); V.append(bm.verts.new((*graus(g, q)[:2], -.20 * a if j % 2 == 0 else -.02 * a)))
        for j in range(2 * n): bm.faces.new((V[j], V[(j + 1) % (2 * n)], c)); bm.faces.new((V[(j + 1) % (2 * n)], V[j], b))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); d = fechar(bm, f"{v}d{i}", tinta=tinta("pele", AM[k][0], cor2=AM[k][1]), alt=lambda c, a=a: min(1, Vector((c[0], c[1])).length / a), facetas=True); mover(d, rot=(R.uniform(-8, 8), R.uniform(-9, 9), i * 25), pos=p)
    torno(v + "bola", [(0, -.05), (.17, .1), (.13, .28), (0, .42)], 6, pos=(.05, 0, 5.5), bisel=0, tinta=CO)
with variante("PlantaJarra", .5) as v:
    M = Maco(v + "fo", BREJO); R = rnd(v)
    for i, (a, q, h, e, g) in enumerate(((100, .55, .5, 1.25, 8), (-15, 1.15, .3, .85, -14), (205, 1.15, .25, .70, 12), (-80, 1.25, .1, .55, -8))):
        p = graus(a, q, 0); j = torno(f"{v}j{i}", [(.16, -.12), (.42, .25), (.56, .85), (.40, 1.55), (.46, 1.95), (.60, 2.12), (.44, 2.06), (.34, 1.7), (0, 1.2)], 9, bisel=0, tinta=tinta("pele", "#5b7f66", cor2="#a8697a", pintas=("#6d3f52", .45, .16))); tp = torno(f"{v}t{i}", [(.02, -.02), (.50, .05), (.60, .16), (.36, .30), (0, .36)], 8, rot=(0, -34, 0), pos=(-.14, 0, 2.42), bisel=0, tinta=tinta("pele", AM[1][0], cor2=AM[2][1])); s = tubo(f"{v}s{i}", [(-.54, 0, 1.9), (-.66, 0, 2.25), (-.5, 0, 2.55)], [.10, .08, .06], n=3, lados=4, tinta=T); mover([j, tp, s], esc=e, rot=(0, g, a + 90), pos=p)
    for i in range(9): a = i * 40 + 12; M.folha(i, graus(a, .3, -.05), graus(a, 1, .7), graus(a, -.5, 1), 1.9 * R.uniform(.8, 1.15), .58, cair=.35, vinco=.35)
    M.fim(.5)
with variante("PlantaEspiral", 6.5) as v:
    for k, (x, y, e, g) in enumerate(((0, 0, 1.0, 10), (1.35, -.6, .62, 150), (-1.0, -.75, .48, 260))):
        f = lambda a, b, e=e: (lambda t, w: (math.cos(t * 9.2) * (.20 + w * 1.25 * (1 - t) ** .8) * e, math.sin(t * 9.2) * (.20 + w * 1.25 * (1 - t) ** .8) * e, (t * 4.6 + .35 * w * (1 - t)) * e))(a, b)
        c = chapa(f"{v}e{k}", f, nu=20, nv=2, esp=.07, tinta=tinta("pele", "#3f6f66", cor2="#a9d0b0"), pos=(x, y, 0), rot=(0, 5 * (k - 1), g)); tubo(f"{v}t{k}", [(x, y, -.12), (x, y, 2.3 * e), (x - .1 * e * (k - 1), y, 4.7 * e)], [.20 * e, .15 * e, .05 * e], n=5, lados=5, tinta=tinta("pele", "#7b5b6f", cor2="#c9a0b4")); torno(f"{v}b{k}", [(0, 0), (.16 * e, .14 * e), (.10 * e, .36 * e), (0, .5 * e)], 6, pos=(x - .1 * e * (k - 1), y, 4.55 * e), bisel=0, tinta=CO)
with variante("PlantaLeque", 12.5) as v:
    M = Maco(v + "fo", [("#3a655d", "#7fae97"), ("#4b8074", "#a5cfb2"), ("#735778", "#dbb9c4")]); R = rnd(v)
    for k, (x, y, n, c, g) in enumerate(((0, 0, 11, 3.6, 0), (.9, -.7, 7, 2.1, 35))):
        for i in range(n): a = math.radians(14 + 152 * i / (n - 1)); d = Vector((math.cos(a), 0, math.sin(a))); d.rotate(Euler((0, 0, math.radians(g)))); o = Vector((x, y + .03 * (i % 2), .25)); M.lamina(2 if i % 2 else k, [o, o + d * c * .36, o + d * c * .74, o + d * c * (1 + .06 * (i % 2))], c * .24, Vector((math.sin(math.radians(g)), -math.cos(math.radians(g)), 0)), vinco=.10, perfil=(.22, .62, 1.0, 0))
        torno(f"{v}pe{k}", [(.34, -.35), (.30, .1), (.20, .42), (0, .5)], 7, pos=(x, y, 0), bisel=0, tinta=T)
    M.fim(.5)
fecha(PASTA, textura=1024, foco=(-12, 0, 3, 4), dist=40)
