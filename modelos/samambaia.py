"""Samambaias e fetos da Floresta Ancia."""
# IDEIA     samambaias que ensaiam uma reverencia: umas abrem os bracos, outras ainda estao enroladas de vergonha
# SILHUETA  A coroa aberta; B brotos em caracol; C feto-arvore com tronco peludo; D cascata para parede e tronco; E folhas inteiras tipo lingua
# CORES     60 salvia-escura | 30 verde-claro nas pontas | 10 caracol cobre
# ESCALA    x1.2 a x2 no jogo
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
familia("Samambaias", 36)
FETO = [("#3f6a52", "#7fab74"), ("#527f5e", "#a3c686"), ("#6c9a6c", "#cbe2a4")]

def coroa(M, v, n, c, sobe, cai, W, seg=6, o=(0, 0, 0), de=0, ate=360, sem=0, tom=0):
    R = rnd(v, sem)
    for i in range(n): a = de + (ate - de) * (i + .5) / n + R.uniform(-10, 10); e = R.uniform(.82, 1.12); P = arco(Vector(o) + graus(a, .10, -.06), a, c * e, sobe * e * R.uniform(.85, 1.15), cai * R.uniform(.8, 1.2), seg, R.uniform(-22, 22)); fronde(M, i + tom, P, W * e, graus(a, -.3, 1))

def caracol(v, i, o, a, h, r, e=.10):
    """Broto enrolado como voluta de violino."""
    P = [Vector(o), Vector(o) + graus(a, .12 * h, h * .5)]; c = Vector(o) + graus(a, .16 * h + r, h)
    for k in range(13): g = math.radians(180 - k * 42); q = r * (1 - k / 14.5); P.append(c + graus(a, math.cos(g) * q) + Vector((0, 0, math.sin(g) * q)))
    tubo(f"{v}c{i}", P, [e, e * .9] + [e * (.95 - .045 * k) for k in range(13)], n=17, lados=4, tinta=tinta("pele", "#8b6a45", cor2="#c9a36a"))

with variante("SamambaiaA", -10) as v: M = Maco(v, FETO); coroa(M, v, 7, 2.8, 2.0, 1.6, .98, 8); coroa(M, v, 3, 1.5, 2.2, .3, .62, 5, tom=2, sem=1); M.fim(.5)
with variante("SamambaiaB", -4) as v:
    M = Maco(v, FETO); coroa(M, v, 5, 2.3, 1.5, 1.2, .90, 7); M.fim(.5)
    for i, (a, h, r) in enumerate(((-70, 1.5, .42), (60, 1.15, .32), (185, .8, .26))): caracol(v, i, graus(a, .15, -.05), a, h, r)
with variante("FetoArvore", 3) as v:
    e, r = [(0, 0, -.2), (-.2, 0, 2.0), (.15, 0, 4.2), (.45, 0, 6.0)], [.52, .34, .30, .36]; tubo(v + "tronco", e, r, n=8, lados=7, tinta=tinta("madeira", "#57473f", veio=1.6, escala=.6)); M = Maco(v + "cicatriz", [("#6b5346", "#a07a58")], "madeira")
    for i in range(16): p, q = eixo_em(e, r, .10 + .82 * i / 16); a = i * 137.5; M.folha(0, p + graus(a, q * .7), graus(a, .6, 1), graus(a), .55, .34, cair=-.1, vinco=.4)
    M.fim(.5); M = Maco(v + "fo", FETO); coroa(M, v, 9, 4.3, 2.0, 3.0, 1.35, 7, (.45, 0, 6.0)); coroa(M, v, 5, 2.5, 2.3, .7, .9, 5, (.45, 0, 6.0), sem=1, tom=1); M.fim(.5)
    for i, (a, h) in enumerate(((-60, .8), (110, .6))): caracol(v, i, Vector((.45, 0, 6.0)) + graus(a, .1), a, h, .28, .09)
with variante("SamambaiaPendente", 9.5) as v:
    pedra(v + "base", (1.7, .8, .8), pos=(0, .25, 2.9), cortes=11, bisel=.03, base=False, tinta=tinta("grama", MUSGO, cor2="#93ad60")); M = Maco(v, FETO); R = rnd(v)
    for i in range(8): x = -.7 + .2 * i; a = -90 + x * 42 + R.uniform(-8, 8); c = R.uniform(2.3, 3.5); P = [Vector((x, 0, 3.0)) + graus(a, 1.0 * math.sin(math.pi * .55 * k / 6) * R.uniform(.9, 1.1)) + Vector((0, 0, .45 * math.sin(math.pi * k / 6) - c * (k / 6) ** 1.7)) for k in range(7)]; fronde(M, i, P, .68, (0, -1, .5))
    M.fim(.5)
with variante("LinguaDeVeado", 14) as v:
    M = Maco(v, [("#3f6e5a", "#68a07c"), ("#4f8266", "#8cc095"), ("#68997a", "#bbdfae")]); R = rnd(v)
    for i in range(11): a = i * 137.5; k = i / 11; c = 1.9 - .7 * k; M.lamina(i, arco(graus(a, .1, -.06), a, c * (1 - .35 * k), 1.5 + .9 * k, 1.0 - .7 * k, 4, R.uniform(-25, 25)), .52, graus(a, -.3, 1), vinco=.18, perfil=(.45, .9, 1, .85, 0))
    M.fim(.5)
fecha(PASTA, textura=512, foco=(3, 0, 6, 5), dist=40, sem_chao=("SamambaiaPendente",))
