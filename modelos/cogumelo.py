"""Cogumelos da Floresta Ancia e das grutas."""
# IDEIA     uma vila de chapeus: o prefeito, o bebado, a fofoqueira com as filhas, os guardas, o gigante e os inquilinos da parede
# SILHUETA  A chapeu largo inclinado; B funil; C cacho; D lancas; E gigante com saia rasgada; F prateleiras; G bolotas
# CORES     60 creme #d9cbb4 | 30 cobre #b0683f, violeta #75648f | 10 pintas claras
# ESCALA    x1 a x3 no jogo; o gigante passa de 14 studs
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
familia("Cogumelos", 37)
PE = tinta("pele", "#b9a78f", cor2="#ece0c9"); LAM = tinta("pele", "#8f7766", cor2="#d8c2a2")
def chapeu(n, p, r, h, cor, cor2, rot=(0, 0, 0), lados=9, borda=.16, pintas=None, aba=0):
    """Chapeu facetado com borda virada e a parte de baixo clara."""
    a = mover(torno(n, [(r * .96, -h * borda - aba), (r, 0), (r * .80, h * .48), (r * .42, h * .86), (0, h)], lados, bisel=0, tinta=tinta("pele", cor, cor2=cor2)), rot=rot, pos=p); b = mover(torno(n + "lam", [(r * .95, -h * borda - aba), (r * .5, h * .03), (r * .2, h * .06), (0, h * .06)], lados, bisel=0, tinta=LAM), rot=rot, pos=p)
    if pintas:
        q = Euler([math.radians(w) for w in rot]).to_matrix(); R = rnd(n)
        for i in range(pintas): g, t = i * 137.5 + 20, (i + .7) / pintas; m = r * (.28 + .62 * t); z = h * (1 - .98 * (m / r) ** 2.2); e = r * R.uniform(.09, .16); o = Vector(p) + q @ graus(g, m, z * .97); d = q @ (graus(g, m / r * 1.1, .85)).normalized(); apontar(torno(f"{n}p{i}", [(e, -.02), (e * .7, e * .45), (0, e * .55)], 5, bisel=0, tinta=tinta("pele", "#e9dcc4")), o, o + d)
    return a
def pe(n, pts, r, lados=7): return tubo(n, pts, r, n=5, lados=lados, tinta=PE)

with variante("CogumeloA", -13) as v:
    pe(v + "pe", [(0, 0, -.1), (-.15, 0, 1.0), (.25, 0, 2.2)], [.42, .27, .24]); torno(v + "anel", [(.26, .12), (.52, -.12), (.44, -.16), (.2, 0)], 8, pos=(.08, 0, 1.55), rot=(0, 10, 0), bisel=0, tinta=PE); chapeu(v + "c", (.3, 0, 2.2), 1.45, 1.05, "#9c5738", "#d28e5c", (4, 12, 0), 10, .14, 11); pe(v + "pe2", [(-.9, -.5, -.1), (-1.0, -.55, .4), (-1.1, -.55, .8)], [.18, .13, .12], 5); chapeu(v + "c2", (-1.1, -.55, .8), .55, .45, "#9c5738", "#d28e5c", (0, -10, 0), 7, .14, 4)
with variante("CogumeloB", -8.5) as v:
    for i, (x, y, h, r, rx, ry) in enumerate(((0, 0, 2.0, 1.15, 0, 9), (-1.2, -.3, 1.3, .8, 6, -12), (.9, -.8, .95, .62, 10, 8))): mover(torno(f"{v}f{i}", [(.20 * r + .05, -.1), (.17 * r, h * .35), (.34 * r, h * .62), (.80 * r, h * .90), (r, h), (r * .82, h * .97), (.30 * r, h * .70), (0, h * .62)], 9, bisel=0, gomos=5, fundo_gomo=.08, tinta=tinta("pele", "#a9743f", cor2="#ecc98a")), rot=(rx, ry, i * 40), pos=(x, y, 0))
with variante("CogumeloC", -4) as v:
    R = rnd(v)
    for i in range(9): q = .95 * math.sqrt(i / 9); a = i * 137.5; h = 1.75 - .95 * q + R.uniform(-.15, .2); r = .40 - .02 * i + R.uniform(0, .08); t = graus(a, q * 1.35, h); pe(f"{v}p{i}", [graus(a, q * .55, -.08), graus(a, q * .8, h * .5), t], [.10, .08, .075], 4); chapeu(f"{v}c{i}", t, r, r * .85, "#9a7445", "#ecd09a", (0, 0, a), 6, .2)
with variante("CogumeloD", .2) as v:
    for i, (x, y, h, r, k) in enumerate(((0, 0, 3.5, .58, .10), (-.7, -.3, 2.5, .48, -.2), (.65, -.4, 2.0, .42, .2), (.15, .65, 1.5, .36, .1), (-.35, -.95, 1.1, .30, -.1))): t = Vector((x + k, y, h)); pe(f"{v}p{i}", [(x, y, -.08), (x - k * .4, y, h * .5), t], [.12, .085, .075], 5); mover(torno(f"{v}c{i}", [(r * .92, -.30 * r), (r, -.05), (r * .62, r * .95), (r * .24, r * 1.7), (0, r * 2.15)], 7, bisel=0, tinta=tinta("pele", "#5f5279", cor2="#a899c4")), rot=(0, k * 40, i * 20), pos=t); mover(torno(f"{v}l{i}", [(r * .9, -.30 * r), (r * .3, .1), (0, .1)], 7, bisel=0, tinta=LAM), rot=(0, k * 40, i * 20), pos=t)
with variante("CogumeloGigante", 6.5) as v:
    pe(v + "pe", [(0, 0, -.2), (-.35, 0, 1.6), (-.1, 0, 3.6), (.5, 0, 5.2)], [1.15, .78, .62, .60], 9); torno(v + "saia", [(.60, .25), (1.30, -.45), (1.22, -.66), (.5, 0)], 11, pos=(.18, 0, 4.0), rot=(0, 12, 0), bisel=0, gomos=5, fundo_gomo=.14, tinta=PE); chapeu(v + "c", (.6, 0, 5.2), 3.5, 2.1, "#6d5b86", "#b3a0c9", (4, 9, 0), 13, .20, 14); manto(v + "mg", (-.7, .5, 7.0), (2.5, 2.0, .55), (-6, -10, 20), queda=.6)
    pe(v + "pe2", [(1.7, -1.0, -.15), (2.1, -1.2, .9), (2.4, -1.25, 1.8)], [.36, .25, .22], 6); chapeu(v + "c2", (2.4, -1.25, 1.8), 1.05, .8, "#6d5b86", "#b3a0c9", (6, 14, 0), 9, .18, 6)
    for i, a in enumerate((-120, 30, 150, 220)): tubo(f"{v}rz{i}", [graus(a, .5, .7), graus(a, 1.15, .25), graus(a + 12, 1.9, -.25)], [.36, .24, .06], n=4, lados=5, ponta="fina", tinta=PE)
with variante("CogumeloParede", 13) as v:
    for i, (x, z, r, g) in enumerate(((0, 2.5, 1.15, 0), (-.9, 1.7, .9, 14), (.7, 1.35, .95, -12), (-.2, .7, .7, 6), (1.3, 2.3, .6, -20))):
        n = 11; P = lambda q, zz: [(math.cos(math.radians(180 + 180 * j / (n - 1))) * q, math.sin(math.radians(180 + 180 * j / (n - 1))) * q * .92 + .12, zz + .05 * math.sin(j * 1.9)) for j in range(n)]
        mover(loft(f"{v}c{i}", [P(r * .55, -.20), P(r * .98, -.05), P(r, .04), P(r * .60, .24), P(r * .15, .30)], bisel=0, tinta=tinta("pele", "#8d5a3c", cor2="#e0b27c")), rot=(6, 0, g), pos=(x, 0, z))
with variante("CogumeloBola", 17) as v:
    for i, (x, y, r, h) in enumerate(((0, 0, .85, 1.35), (1.1, -.35, .6, .95), (-.85, -.6, .5, .78), (.35, -1.05, .36, .55))): torno(f"{v}b{i}", [(r * .5, -.12), (r * .86, h * .16), (r, h * .44), (r * .88, h * .72), (r * .5, h * .93), (r * .16, h * .98), (r * .12, h * 1.07), (0, h * .96)], 9, pos=(x, y, 0), rot=(0, 5 * (i % 3 - 1), i * 30), bisel=0, tinta=tinta("pele", "#b3a18b", cor2="#f0e6d3", pintas=("#8a7460", .55, .20)))
fecha(PASTA, textura=1024, foco=(6.5, 0, 5, 7), dist=40, sem_chao=("CogumeloParede",), soltos=())
