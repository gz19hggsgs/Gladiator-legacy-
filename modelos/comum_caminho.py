"""Caminhos das seis cidades: trecho reto 16 x 16, curva de 90 graus e largo redondo com o simbolo da cidade."""
# IDEIA     da para saber em que cidade se esta so olhando para o chao
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from urbe import *
familia("ComumCaminho", 163)
W2, LG, E_ = 3.0, 8.0, .16      # meia largura, comprimento, altura
def leito(v, tipo, t):
    """Base fina de terra ou argamassa, que fecha o vao entre as pedras."""
    if tipo == "reto": caixa(v + "l", (2 * W2, LG, .5), pos=(0, 0, -.42), bisel=0, tinta=t)["f_peso_uv"] = .5
    elif tipo == "curva": n = 8; A = [math.pi / 2 * i / n for i in range(n + 1)]; loft(v + "l", [[(math.cos(a) * r - 4, math.sin(a) * r - 4, z) for r, z in ((1, -.42), (7, -.42), (7, .08), (1, .08))] for a in A], bisel=0, tinta=t)["f_peso_uv"] = .5
    else: torno(v + "l", [(4.9, -.42), (4.9, .08), (0, .081)], 24, bisel=0, tinta=t)["f_peso_uv"] = .5
def plano(tipo):
    """Leva (x, s) do trecho reto para o lugar certo. Devolve ponto, eixo da largura e eixo do comprimento."""
    if tipo == "reto": return lambda x, s: (Vector((x, s - LG / 2, .06)), Vector((1, 0, 0)), Vector((0, 1, 0)))
    def f(x, s): a = s / (4 * math.pi / 2) * math.pi / 2; r = 4 + x; return Vector((math.cos(a) * r - 4, math.sin(a) * r - 4, .06)), Vector((math.cos(a), math.sin(a), 0)), Vector((-math.sin(a), math.cos(a), 0))
    return f
CP = 4 * math.pi / 2          # comprimento no meio da curva
def poe(B, f, x, s, w, l, gira=0, k=1.0, curva=False, h=.10):
    p, u, v = f(x, s); l = l * (1 + x / 4) if curva else l; g = math.radians(gira); B.poe(p, u * math.cos(g) + v * math.sin(g), v * math.cos(g) - u * math.sin(g), (0, 0, 1), w, l, h * k)
def trecho(v, tipo, est, t1, t2, tb):
    f = plano(tipo); L = LG if tipo == "reto" else CP; cv = tipo == "curva"; R = rnd(v); A = Blocos(v + "a", t1, bis=.07, irr=.05, tom=1.3); B = Blocos(v + "b", t2, bis=.07, irr=.03, tom=1.0)
    if est == "laje":          # lajes irregulares
        s = 0
        while s < L - .1:
            l = R.uniform(.95, 1.45); l = L - s if L - s - l < .7 else l; x = -W2
            while x < W2 - .1: w = R.uniform(1.0, 2.0); w = W2 - x if W2 - x - w < .8 else w; poe(A, f, x + w / 2, s + l / 2, w - .08, l - .08, k=R.uniform(.7, 1.3), curva=cv); x += w
            s += l
    elif est == "placa":       # placas de basalto com trilho de ferro
        n = round(L / 1.55); [poe(A, f, x, L * (i + .5) / n, 1.62, L / n - .07, k=R.uniform(.8, 1.2), curva=cv) for i in range(n) for x in (-1.68, 0, 1.68)]; m = round(L / 1.0); [poe(B, f, x, L * (i + .5) / m, .40, L / m - .02, k=1.5, curva=cv) for i in range(m) for x in (-2.78, 2.78)]
    elif est == "espinha" and cv:      # na curva, tijolo em fiadas que acompanham o raio
        for j in range(7):
            x = -2.2 + .733 * j; n = max(4, round((4 + x) * math.pi / 2 / 1.15)); [A.poe(f(x, CP * (i + .5) / n)[0], *f(x, CP * (i + .5) / n)[1:], (0, 0, 1), .68, (4 + x) * math.pi / 2 / n - .06, .10 * R.uniform(.8, 1.2)) for i in range(n)]
        m = round(L / 1.35); [poe(B, f, x, L * (i + .5) / m, .44, L / m - .05, k=1.5, curva=cv) for i in range(m) for x in (-2.76, 2.76)]
    elif est == "espinha":     # tijolo em espinha
        m = round(L / .74); [poe(A, f, -2.1 + .84 * j, L * (i + .5) / m, .98, .44, gira=45 if (i + j) % 2 else -45, k=R.uniform(.8, 1.2)) for i in range(m) for j in range(6)]; m = round(L / 1.35); [poe(B, f, x, L * (i + .5) / m, .44, L / m - .05, k=1.5, curva=cv) for i in range(m) for x in (-2.76, 2.76)]
    elif est == "tabua":       # passarela de tronco rachado
        n = round(L / .78); [poe(A, f, R.uniform(-.08, .08), L * (i + .5) / n, 5.1 + R.uniform(-.3, .2), L / n - .05, k=R.uniform(.9, 1.5), curva=False, h=.14) for i in range(n)]; m = round(L / 1.2); [poe(B, f, x + R.uniform(-.06, .06), L * (i + .5) / m, .62, L / m - .1, gira=R.uniform(-8, 8), k=1.9, curva=cv) for i in range(m) for x in (-2.75, 2.75)]
    elif est == "hex":         # losangos claros e escuros
        m = round(L / 1.3); [poe(A if (i + j) % 2 else B, f, -2.25 + 1.5 * j, L * (i + .5) / m, 1.42, L / m - .07, curva=cv) for i in range(m) for j in range(4)]
    elif est == "passo":       # pedras soltas no musgo
        n = round(L / 1.28)
        for i in range(n): d = (.55 if i % 2 else -.55); poe(A, f, d * 1.5, L * (i + .5) / n, 2.7 + R.uniform(-.3, .3), L / n - .16, gira=R.uniform(-9, 9), k=1.5); poe(A, f, -d * 3.5 + R.uniform(-.1, .1), L * (i + .5) / n, 1.5, L / n * .74, gira=R.uniform(-16, 16), k=1.1)
    A.fim(); B.fim()
def largo(v, t1, t2, t3, emb, aneis=((1.95, 2.0, 9, 0), (3.25, 1.28, 14, 1), (4.45, 1.12, 20, 0))):
    """Largo redondo: aneis de pedra em volta do simbolo."""
    R = rnd(v); Bs = [Blocos(v + c, t, bis=.07, irr=.03, tom=1.2) for c, t in (("a", t1), ("b", t2))]
    for r, l, n, k in aneis:
        for i in range(n): a = 360 * (i + .5 * k) / n; g = math.radians(a); Bs[k].poe(gr(a, r, .06), (math.cos(g), math.sin(g), 0), (math.sin(g), -math.cos(g), 0), (0, 0, 1), 2 * r * math.sin(math.pi / n) - .06, l if r > 2 else 1.25, .10 * R.uniform(.8, 1.2))
    [b.fim() for b in Bs]; torno(v + "c", [(1.32, .05), (1.28, .16), (0, .165)], 16, bisel=0, tinta=t3); o = emb(); mover(o, rot=(-90, 0, 0)); mover(o, pos=(0, 0, .19))
def emb(f):
    def g(): antes = {o.name for o in pecas()}; f(); return [o for o in pecas() if o.name not in antes]
    return g
def pl(n, P, t, e=.06): return placa(n, P, e, centro=False, bisel=0, tinta=t)
OU, CO, PR = tinta("ouro", "#d9a24c"), tinta("metal", "#c0713c"), tinta("metal", "#b9c3d2")
pol = lambda r, n, a0=0: [(math.cos(a0 + math.tau * i / n) * r, math.sin(a0 + math.tau * i / n) * r) for i in range(n)]
EMBS = dict(
    Valdora=emb(lambda: pl("e", [(math.cos(math.pi / 2 + i * math.pi / 8) * 1.1 * k, math.sin(math.pi / 2 + i * math.pi / 8) * 1.1 * k) for i in range(16) for k in ((1, .30, .62, .30)[i % 4],)], OU)),
    Ironhold=emb(lambda: (pl("e", [(math.cos(a) * 1.08 * k, math.sin(a) * 1.08 * k) for i in range(9) for a, k in ((math.tau * (i + d) / 9, q) for d, q in ((-.27, .8), (-.17, 1), (.17, 1), (.27, .8)))], CO), pl("e2", pol(.45, 9), tinta("metal", "#3b3a46"), .14))),
    Silverbrook=emb(lambda: (torno("e", [(1.05, 0), (1.05, .07), (.88, .07), (.88, 0)], 16, bisel=0, rot=(90, 0, 0), tinta=PR), caixa("e1", (1.15, .08, .12), pos=(0, 0, .25), bisel=0, tinta=OU), caixa("e2", (.12, .08, 1.15), pos=(0, 0, -.6), bisel=0, tinta=OU), *[pl(f"e3{s}", [(x + s * .45, z - .15) for x, z in pol(.27, 7)], OU, .09) for s in (-1, 1)])),
    Stonehaven=emb(lambda: escudo("e", 1.1, tinta("pintura", "#a8463a"), tinta("pintura", "#e6d6b4"), OU, OU)),
    Eldoria=emb(lambda: (pl("e", [(math.cos(a) * 1.02, math.sin(a) * 1.02) for a in [math.radians(40 + i * 28) for i in range(11)]] + [(math.cos(a) * .8 + .27, math.sin(a) * .8) for a in [math.radians(310 - i * 26) for i in range(1, 10)]], OU), placa("ec", [(.28, -.52), (.5, .05), (.28, .55), (.06, .05)], .1, centro=False, bisel=0, tinta=tinta("neon", "#7fe6e0"), grupo="Luz"))),
    Ravenwood=emb(lambda: (pl("e", pol(.98, 16), tinta("pintura", "#a8484a")), pl("e2", [(x * .86, z * .86) for x, z in ((-1.0, -.35), (-.35, -.15), (-.55, .45), (-.1, .30), (.12, .72), (.45, .78), (.58, .62), (.95, .52), (.58, .42), (.38, .05), (.05, -.28), (-.45, -.42))], tinta("madeira", "#46323c"), .16))))
P = lambda c, **k: tinta("pedra", c, **{"rachaduras": .28, **k}); MUS = {}
EST = dict(
    Valdora=("laje", P("#a79d97", **MUS), P("#8f8a9c", **MUS), tinta("grama", "#7d8458"), P("#6f8f78")), Ironhold=("placa", P("#6f6873"), tinta("metal", "#4a4955", ferrugem=.3), tinta("terra", "#453d41"), P("#5a5460")),
    Silverbrook=("espinha", tinta("telha", "#b9857a"), P("#ded6dc"), tinta("pedra", "#cbbfc0"), tinta("pintura", "#40648c")), Stonehaven=("tabua", tinta("madeira", "#9a7350", veio=1.2), P(LAV, **MUS), tinta("terra", "#5f4d3e"), P("#8b869b")),
    Eldoria=("hex", P("#d6cce0", cor2="#b5a6cc"), P("#8c7cae", cor2="#6a5a90"), tinta("pedra", "#a597bd"), P("#5f4f88")), Ravenwood=("passo", P("#a99fb4"), P("#857d90"), tinta("grama", "#66804a"), P("#5b4a5e")))
x = -96
for c, (est, t1, t2, tb, t3) in EST.items():
    with variante(f"{c}CaminhoReto", x) as v: leito(v, "reto", tb); trecho(v, "reto", est, t1, t2, tb)
    with variante(f"{c}CaminhoCurva", x + 10.5) as v: leito(v, "curva", tb); trecho(v, "curva", est, t1, t2, tb)
    with variante(f"{c}CaminhoLargo", x + 21.5) as v: leito(v, "largo", tb); largo(v, t1, t2 if est not in ("tabua", "placa") else P("#7f788a"), t3, EMBS[c]); 
    x += 33
entrega(PASTA, luz="#7fe6e0", clarao=.1, sem_chao=tuple(f"{c}Caminho{t}" for c in EST for t in ("Reto", "Curva", "Largo")), colunas=6)
