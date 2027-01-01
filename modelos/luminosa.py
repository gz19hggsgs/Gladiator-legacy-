"""Plantas luminosas: sombra, vale umido e cavernas. Brilho pequeno, sempre com um motivo."""
# IDEIA     cada uma guarda luz de um jeito: no sino, na gaiola, na ponta dos dedos, debaixo do chapeu, no colo e no cordao
# SILHUETA  A sinos; B gaiolas de papel; C coral; D cogumelos de lamela acesa; E flor-lua; F cordoes pendurados; G tapete de estrelas
# CORES     60 petroleo #35596a | 30 lavanda #6a6696 | 10 ciano aceso #7fe6e0 (lilas #c3a8ff em duas)
# ESCALA    x1 a x1.6 no jogo; grupos ...Luz em neon
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
familia("PlantasLuminosas", 42)
T = tinta("pele", "#35615f", cor2="#6fa79a"); N = tinta("neon", "#7fe6e0"); L = tinta("neon", "#c3a8ff"); AZ = [("#2f5560", "#4f8a8b"), ("#3c6b73", "#73b0a8"), ("#4f8588", "#a5d8c8")]
def luz(n, perfil, lados, t=N, **k): return torno(n, perfil, lados, bisel=0, tinta=t, grupo="luz", **k)
def pes(v, n, c, W, sobe=.5, tons=AZ):
    M = Maco(v + "fo", tons); R = rnd(v, "pes")
    for i in range(n): a = i * 360 / n + R.uniform(-14, 14); M.folha(i, graus(a, .12, -.05), graus(a, 1, sobe * R.uniform(.7, 1.3)), graus(a, -.5, 1), c * R.uniform(.8, 1.2), W, cair=.3, vinco=.38)
    M.fim(.5)

with variante("SinoLumeB", -13) as v:
    pes(v, 6, 1.5, .55)
    for i, (a, c, h, e) in enumerate(((-25, 1.1, 3.9, 1.0), (95, .9, 2.6, .72), (205, .8, 1.9, .6))):
        P = arco((0, 0, -.05), a, c, h, h * .28, 5); tubo(f"{v}t{i}", P, [.11 * e, .09 * e, .08 * e, .07 * e, .06 * e, .05 * e], n=6, lados=3, tinta=T); mover([torno(f"{v}s{i}", [(.08, .06), (.34, -.16), (.42, -.55), (.66, -.86), (0, -.50)], 6, bisel=0, tinta=tinta("pele", "#6a6696", cor2="#a6a3cc")), luz(f"{v}luz{i}", [(0, -.45), (.36, -.92), (.24, -1.20), (0, -1.55)], 6)], esc=e, pos=P[-1], rot=(0, 0, a))
with variante("LanternaDeBrejo", -8) as v:
    pes(v, 5, 1.3, .5, .8)
    for i, (a, c, h, e) in enumerate(((-60, .95, 2.9, 1.0), (60, .9, 3.6, .85), (180, 1.0, 2.2, .78))):
        P = arco((0, 0, -.05), a, c, h, h * .2, 5, 30); tubo(f"{v}t{i}", P, [.10, .085, .07, .06, .05, .045], n=6, lados=3, tinta=T); q = P[-1]; M = Maco(f"{v}g{i}", [("#8a5b46", "#d99a66"), ("#6f5a7c", "#b79cc0")])
        for j in range(5): M.folha(j, q + graus(j * 72, .05), graus(j * 72, .56, -1), graus(j * 72), 1.20 * e, .30 * e, cair=.34, vinco=.55, meio=.5)
        M.fim(.5); luz(f"{v}luz{i}", [(0, -.22 * e), (.34 * e, -.58 * e), (.24 * e, -.90 * e), (0, -1.06 * e)], 7, pos=q)
with variante("CoralEstrela", -3) as v:
    R = rnd(v); G = tinta("pele", "#54507c", cor2="#9b93c4")
    def ramo_(o, d, c, r, k, n):
        o = Vector(o); d = Vector(d).normalized(); m = o + d * c * .5 + graus(R.uniform(0, 360), .08 * c); p = o + d * c; tubo(f"{v}r{n}", [o, m, p], [r, r * .78, r * .62], n=4, lados=5, tinta=G)
        if k == 0: luz(f"{v}luz{n}", [(0, -.06), (r * 1.05, .06), (r * .75, .22), (0, .34)], 5, pos=p); return
        g = R.uniform(0, 360)
        for j in range(2 if k < 2 else 3): ramo_(p - d * .05, d * .75 + graus(g + j * (180 if k < 2 else 120) + R.uniform(-25, 25), .75, .25), c * R.uniform(.62, .82), r * .68, k - 1, f"{n}{j}")
    ramo_((0, 0, -.15), (.1, 0, 1), 1.25, .24, 2, "a"); ramo_((.35, -.3, -.15), (.8, -.5, .8), .9, .17, 1, "b"); ramo_((-.3, .1, -.15), (-.9, .2, .8), .95, .17, 1, "c")
with variante("CogumeloLume", 2) as v:
    for i, (x, y, h, r, k) in enumerate(((0, 0, 2.6, 1.05, .15), (-1.05, -.4, 1.6, .72, -.2), (.85, -.75, 1.15, .58, .2), (.3, .9, 1.0, .46, .1), (-.35, -1.05, .7, .36, 0))):
        t = Vector((x + k, y, h)); tubo(f"{v}p{i}", [(x, y, -.1), (x - k * .5, y, h * .5), t], [.19 * r + .05, .13 * r + .03, .12 * r + .03], n=5, lados=5, tinta=tinta("pele", "#5f7c8b", cor2="#b9d7d8")); g = (0, k * 50, i * 25); mover(torno(f"{v}c{i}", [(r * .97, -.10 * r), (r, .02), (r * .72, .42 * r), (r * .30, .66 * r), (0, .74 * r)], 9, bisel=0, tinta=tinta("pele", "#3d4f78", cor2="#8fa6cf")), rot=g, pos=t); mover(luz(f"{v}luz{i}", [(r * .93, -.09 * r), (r * .60, -.17 * r), (r * .18, -.05), (0, -.05)], 9), rot=g, pos=t)
        q = Euler([math.radians(w) for w in g]).to_matrix()
        for j in range((7, 4, 3, 0, 0)[i]): b = j * 137.5 + 200; m = r * (.34 + .40 * ((j * 5) % 7) / 7); o = t + q @ graus(b, m, r * (.76 - .78 * (m / r) ** 2)); apontar(luz(f"{v}luzp{i}{j}", [(.10 * r, -.03), (.06 * r, .05 * r), (0, .06 * r)], 5), o, o + q @ graus(b, m / r * 1.1, 1))
with variante("FlorLua", 7.3) as v:
    M = Maco(v + "p", [("#3b4470", "#7f8cc0"), ("#565e92", "#b0b6e0"), ("#7d84b6", "#e2e4fa")], "petala"); R = rnd(v)
    for k, (n, c, s, z) in enumerate(((8, 2.0, .22, .30), (7, 1.5, .75, .40), (5, 1.0, 1.9, .48))):
        for j in range(n): a = j * 360 / n + k * 24 + R.uniform(-5, 5); M.folha(k, graus(a, .18, z), graus(a, 1, s), graus(a, -.6, .9), c * R.uniform(.92, 1.08), c * .52, cair=.05 if k else .20, vinco=.38, meio=.56)
    M.fim(.5); pes(v, 7, 2.1, .66, .12); torno(v + "calice", [(.45, -.15), (.52, .25), (.25, .5), (0, .5)], 8, bisel=0, tinta=T); luz(v + "luz", [(0, .42), (.38, .66), (.28, 1.05), (0, 1.32)], 7, t=L)
with variante("CordaoLume", 12, teto=4.2) as v:
    pedra(v + "no", (1.5, 1.0, .6), pos=(0, 0, 3.95), cortes=11, bisel=0, base=False, tinta=tinta("grama", "#3c6b60", cor2="#79ab8c")); R = rnd(v); M = Maco(v + "fo", AZ)
    for i, (x, y, c) in enumerate(((-.48, 0, 2.6), (-.18, -.2, 3.7), (.15, .12, 3.0), (.45, -.1, 2.1), (.0, .25, 1.5))):
        P = [Vector((x + .10 * math.sin(k * 1.7 + i), y, 4.05 - c * k / 5)) for k in range(6)]; tubo(f"{v}t{i}", P, [.05, .045, .04, .04, .035, .03], n=6, lados=3, tinta=T)
        for k in range(1, 5): M.folha(i + k, P[k], graus(k * 110 + i * 40, 1, -.5), (0, 0, 1), .40, .24, cair=.2, vinco=.35)
        luz(f"{v}luz{i}", [(0, .05), (.13, -.16), (.09, -.34), (0, -.48)], 5, pos=P[-1])
        if c > 2.5: luz(f"{v}luzb{i}", [(0, .1), (.085, -.02), (0, -.16)], 4, pos=P[3])
    M.fim(.5)
with variante("TapeteDeEstrelas", 16.5) as v:
    M = Maco(v + "fo", AZ); R = rnd(v)
    for i in range(26): o = graus(i * 137.5, .15 + 1.55 * math.sqrt(i / 26)); a = i * 137.5 + R.uniform(-40, 40); M.folha(i, o + Vector((0, 0, -.06)), graus(a, 1, R.uniform(.45, 1.1)), graus(a, -.5, 1), R.uniform(.75, 1.15), .44, cair=.28, vinco=.35)
    M.fim(.5)
    for i in range(7): o = graus(i * 137.5 + 50, .25 + 1.3 * math.sqrt(i / 7)); h = R.uniform(.55, .9); tubo(f"{v}t{i}", [o, o + Vector((.05, 0, h))], [.03, .025], n=2, lados=3, tinta=T); luz(f"{v}luz{i}", [(0, -.04), (.14, .04), (.05, .10), (0, .22)], 5, t=L, pos=o + Vector((.05, 0, h)))
fecha(PASTA, textura=1024, foco=(2, 0, 1.6, 3.6), dist=40, sem_chao=("CordaoLume",), escuro=True, clarao=.55, chao="#3f5148")
